# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy>=1.26"]
# ///
"""Prepare samples and build a SoundFont within a style's limits.

  uv run sound.py prep IN.wav OUT.wav --profile styles/n64/profile.json [--rate 16000] [--loop]
      Mono, resampled, trimmed, levelled and passed through 4-bit ADPCM for the era's grain.
      --loop finds a repeating section, smooths its join and prints the points for BANK.json.
  uv run sound.py bank BANK.json OUT.sf2 [--profile styles/n64/profile.json]
      Build a SoundFont from WAV files. styles/n64/audio.md describes BANK.json.
"""
import argparse, json, struct, sys, wave
from pathlib import Path
import numpy as np


def read_wav(path):
    try:
        with wave.open(str(path)) as w:
            n, width, rate = w.getnchannels(), w.getsampwidth(), w.getframerate()
            raw = w.readframes(w.getnframes())
    except wave.Error as e:
        sys.exit(f"{path}: {e}. Use PCM WAV files (16 or 24 bit).")
    if width == 2:
        x = np.frombuffer(raw, "<i2") / 32768
    elif width == 3:
        b = np.frombuffer(raw, np.uint8).reshape(-1, 3).astype(np.int32)
        x = ((b[:, 0] << 8 | b[:, 1] << 16 | b[:, 2] << 24) >> 8) / 8388608
    elif width == 1:
        x = (np.frombuffer(raw, np.uint8) - 128.0) / 128
    else:
        x = np.frombuffer(raw, "<i4") / 2147483648
    return x.reshape(-1, n), rate


def write_wav(path, x, rate):
    x = np.atleast_2d(np.asarray(x).T).T
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(x.shape[1]); w.setsampwidth(2); w.setframerate(rate)
        w.writeframes((np.clip(x, -1, 1) * 32767).round().astype("<i2").tobytes())


def resample(x, src, dst):
    """Windowed-sinc resampling, which removes pitches the new rate can't hold."""
    if src == dst:
        return x
    cut, half = min(1.0, dst / src) * 0.95, 32
    n = int(len(x) * dst / src)
    pos = np.arange(n) * src / dst
    base = np.floor(pos).astype(int)
    width = int(np.ceil(half / cut))
    pad = np.pad(x, (width, width + 1))
    out, total = np.zeros(n), np.zeros(n)
    for k in range(-width + 1, width + 1):
        d = pos - (base + k)
        w = np.sinc(d * cut) * np.cos(np.clip(d / width, -1, 1) * np.pi / 2) ** 2
        out += pad[base + k + width] * w
        total += w
    return out / total


def adpcm(x):
    """Encode and decode with 4-bit blocks of 16 samples (9 bytes each, as VADPCM uses).
    The predictors are fixed here; the console's tools fitted them to each sound."""
    filters = [(0, 0), (0.9375, 0), (1.796875, -0.8125), (1.90625, -0.9375)]
    s = np.pad(np.round(np.clip(x, -1, 1) * 32767), (0, -len(x) % 16)).tolist()
    out, p1, p2 = [], 0.0, 0.0
    for b in range(0, len(s), 16):
        block, best = s[b:b + 16], None
        for c1, c2 in filters:
            h1, h2, peak = p1, p2, 1.0
            for v in block:
                peak = max(peak, abs(v - c1 * h1 - c2 * h2))
                h1, h2 = v, h1
            for step in {2 ** max(0, int(np.ceil(np.log2(peak / 7.5)))), 2 ** max(0, int(np.ceil(np.log2(peak / 7.5))) - 1)}:
                d1, d2, err, dec = p1, p2, 0.0, []
                for v in block:
                    guess = c1 * d1 + c2 * d2
                    q = max(-8, min(7, round((v - guess) / step)))
                    y = max(-32768, min(32767, guess + q * step))
                    err += (v - y) ** 2
                    dec.append(y)
                    d1, d2 = y, d1
                if best is None or err < best[0]:
                    best = (err, dec, d1, d2)
        out += best[1]
        p1, p2 = best[2], best[3]
    return np.array(out[:len(x)]) / 32768


def make_loop(x, rate, longest):
    """Pick a loop from the steady middle of a held note and blend its join."""
    end, win = min(int(len(x) * 0.85), int(longest * rate)), int(rate * 0.04)
    lo, hi = max(win, int(end * 0.3)), end - max(win, int(rate * 0.1))
    if hi <= lo:
        sys.exit("too short to loop; record a held note of a second or more")
    tail = x[end - win:end]
    score = np.array([np.dot(x[s - win:s], tail) / (np.linalg.norm(x[s - win:s]) * np.linalg.norm(tail) + 1e-9)
                      for s in range(lo, hi)])
    # Among near-equal matches take the earliest start: a longer loop sounds less mechanical.
    start = lo + int(np.flatnonzero(score >= score.max() - 0.002)[0])
    mix, y = np.linspace(0, 1, win), x[:end].copy()
    y[end - win:end] = tail * (1 - mix) + x[start - win:start] * mix
    return y, [start, end], score.max()


def cmd_prep(a):
    limits = json.loads(a.profile.read_text())["audio"]
    rate = a.rate or limits["sample_rate"]
    x, src = read_wav(a.source)
    x = resample(x.mean(axis=1), src, rate)
    loud = np.flatnonzero(np.abs(x) > 0.003)
    if not len(loud):
        sys.exit(f"{a.source} is silent")
    x = x[max(0, loud[0] - 8):loud[-1] + 1]
    x = x / np.abs(x).max() * 0.9
    if a.loop:
        x, loop, match = make_loop(x, rate, limits["max_sample_seconds"])
    else:
        fade = min(64, len(x))
        x[-fade:] *= np.linspace(1, 0, fade)
    if not a.clean:
        x = adpcm(x)
    write_wav(a.out, x, rate)
    size = int(np.ceil(len(x) / 16)) * 9
    print(f"{a.out}: {len(x) / rate:.2f} s at {rate} Hz, about {size / 1024:.1f} KB compressed")
    if a.loop:
        print(f'  "loop": [{loop[0]}, {loop[1]}]   match {match:.2f}' + ("" if match > 0.9 else " (poor: try a steadier note)"))
    if len(x) / rate > limits["max_sample_seconds"]:
        print(f"  note: longer than {limits['max_sample_seconds']} s; loop it or cut it up")


def timecents(seconds):
    return int(round(max(-12000, min(8000, 1200 * np.log2(max(seconds, 0.001))))))


def cmd_bank(a):
    spec = json.loads(a.bank.read_text())
    smpl, shdr, ids = bytearray(), bytearray(), {}

    def name(s):
        return s.encode("ascii", "replace")[:19].ljust(20, b"\0")

    def sample(z):
        loop = tuple(z["loop"]) if z.get("loop") else None
        key = (z["wav"], z["root"], loop)
        if key not in ids:
            x, rate = read_wav(a.bank.parent / z["wav"])
            data = (np.clip(x.mean(axis=1), -1, 1) * 32767).round().astype("<i2")
            if loop and not 0 <= loop[0] < loop[1] <= len(data):
                sys.exit(f"{z['wav']}: loop {loop} is outside its {len(data)} samples")
            if loop and loop[1] + 8 > len(data):  # players read a little past the loop end
                n = loop[1] - loop[0]
                data = np.concatenate([data[:loop[1]], data[loop[0] + np.arange(8) % n]])
            start = len(smpl) // 2
            s, e = loop or (0, len(data))
            shdr.extend(name(Path(z["wav"]).stem) + struct.pack("<IIIIIBbHH", start, start + len(data),
                        start + s, start + e, rate, z["root"], z.get("tune_cents", 0), 0, 1))
            smpl.extend(data.tobytes() + bytes(92))  # the format asks for 46 silent samples
            ids[key] = len(ids)
        return ids[key]

    phdr, pbag, pgen, inst, ibag, igen = (bytearray() for _ in range(6))
    presets = sorted(spec["presets"], key=lambda p: (p.get("bank", 0), p["program"]))
    for i, p in enumerate(presets):
        phdr += name(p["name"]) + struct.pack("<HHHIII", p["program"], p.get("bank", 0), len(pbag) // 4, 0, 0, 0)
        pbag += struct.pack("<HH", len(pgen) // 4, 0)
        pgen += struct.pack("<HH", 41, i)
        inst += name(p["name"]) + struct.pack("<H", len(ibag) // 4)
        for z in p["zones"]:
            ibag += struct.pack("<HH", len(igen) // 4, 0)
            gens = [(34, timecents(z.get("attack", 0.001))), (36, timecents(z.get("decay", 0.001))),
                    (37, int(z.get("sustain_db", 0) * 10)), (38, timecents(z.get("release", 0.1))),
                    (48, int(max(0, -z.get("volume_db", 0)) * 10)), (17, int(z.get("pan", 0) * 500)),
                    (54, 1 if z.get("loop") else 0), (58, z["root"])]
            if z.get("group"):
                gens.append((57, z["group"]))  # a new sound in the group cuts off the last
            igen += struct.pack("<HBB", 43, z.get("lo", 0), z.get("hi", 127))
            for op, v in gens:
                igen += struct.pack("<Hh", op, v)
            igen += struct.pack("<HH", 53, sample(z))
    # Each list ends with a closing record.
    phdr += name("EOP") + struct.pack("<HHHIII", 0, 0, len(pbag) // 4, 0, 0, 0)
    pbag += struct.pack("<HH", len(pgen) // 4, 0); pgen += bytes(4)
    inst += name("EOI") + struct.pack("<H", len(ibag) // 4)
    ibag += struct.pack("<HH", len(igen) // 4, 0); igen += bytes(4)
    shdr += name("EOS") + bytes(26)

    def chunk(tag, data):
        return tag + struct.pack("<I", len(data)) + bytes(data) + bytes(len(data) % 2)

    def text(s):
        b = s.encode("ascii", "replace")[:254] + b"\0"
        return b + bytes(len(b) % 2)

    info = (chunk(b"ifil", struct.pack("<HH", 2, 1)) + chunk(b"isng", text("EMU8000"))
            + chunk(b"INAM", text(spec["name"])))
    if spec.get("copyright"):
        info += chunk(b"ICOP", text(spec["copyright"]))
    pdta = b"".join(chunk(t, d) for t, d in [(b"phdr", phdr), (b"pbag", pbag), (b"pmod", bytes(10)), (b"pgen", pgen),
                                             (b"inst", inst), (b"ibag", ibag), (b"imod", bytes(10)), (b"igen", igen),
                                             (b"shdr", shdr)])
    body = (b"sfbk" + chunk(b"LIST", b"INFO" + info) + chunk(b"LIST", b"sdta" + chunk(b"smpl", smpl))
            + chunk(b"LIST", b"pdta" + pdta))
    a.out.parent.mkdir(parents=True, exist_ok=True)
    a.out.write_bytes(chunk(b"RIFF", body))
    packed = len(smpl) // 2 * 9 // 16 // 1024
    print(f"{a.out}: {len(presets)} instruments, {len(ids)} samples, about {packed} KB if 4-bit compressed")
    limit = json.loads(a.profile.read_text())["audio"]["bank_kb"] if a.profile else None
    if limit and packed > limit:
        print(f"  note: over the style's {limit} KB; shorten samples, lower rates or share roots")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("prep"); p.set_defaults(run=cmd_prep)
    p.add_argument("source", type=Path); p.add_argument("out", type=Path)
    p.add_argument("--profile", type=Path, required=True); p.add_argument("--rate", type=int)
    p.add_argument("--clean", action="store_true", help="skip the ADPCM step")
    p.add_argument("--loop", action="store_true", help="make a sustaining loop")
    p = sub.add_parser("bank"); p.set_defaults(run=cmd_bank)
    p.add_argument("bank", type=Path); p.add_argument("out", type=Path); p.add_argument("--profile", type=Path)
    a = ap.parse_args()
    a.run(a)


if __name__ == "__main__":
    main()
