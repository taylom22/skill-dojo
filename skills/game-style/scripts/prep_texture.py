# /// script
# requires-python = ">=3.10"
# dependencies = ["pillow>=10"]
# ///
"""Shrink a source image to a style's texture limits: size, colours and bit depth.

Usage:
  uv run prep_texture.py SOURCE OUT.png --profile styles/n64/profile.json \
      --size 32x32 [--format ci4] [--mipmaps] [--preview tiled.png]

--preview writes a 3x3 tiled, enlarged copy for checking seams and repetition.
"""
import argparse, json, sys
from pathlib import Path
from PIL import Image


def levels(bits_or_levels, as_levels=False):
    n = (bits_or_levels if as_levels else 2 ** bits_or_levels) - 1
    return [round(round(i / 255 * n) / n * 255) for i in range(256)]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("source", type=Path)
    ap.add_argument("out", type=Path)
    ap.add_argument("--profile", required=True, type=Path)
    ap.add_argument("--size", required=True, help="WIDTHxHEIGHT")
    ap.add_argument("--format")
    ap.add_argument("--mipmaps", action="store_true", help="leave room for mipmaps")
    ap.add_argument("--preview", type=Path)
    a = ap.parse_args()
    t = json.loads(a.profile.read_text())["texture"]
    name = a.format or t["default_format"]
    if name not in t["formats"]:
        ap.error(f"unknown format '{name}'; choose from {', '.join(t['formats'])}")
    f = t["formats"][name]
    try:
        w, h = (int(v) for v in a.size.lower().split("x"))
        assert w > 0 and h > 0
    except (ValueError, AssertionError):
        ap.error("--size must look like 32x64")
    if t.get("power_of_two") and (w & (w - 1) or h & (h - 1)):
        ap.error("both sides must be powers of two")
    if t.get("max_side") and max(w, h) > t["max_side"]:
        ap.error(f"longest side must be {t['max_side']} or less")
    room = f["max_texels"] * (t.get("mipmap_factor", 1) if a.mipmaps else 1)
    if w * h > room:
        ap.error(f"{w}x{h} is {w * h} texels; {name} allows {int(room)}" + (" with mipmaps" if a.mipmaps else ""))

    src = Image.open(a.source).convert("RGBA")
    # Crop to the target shape first, so nothing is stretched.
    scale = min(src.width / w, src.height / h)
    cw, ch = max(1, round(w * scale)), max(1, round(h * scale))
    x, y = (src.width - cw) // 2, (src.height - ch) // 2
    # Premultiply so transparent pixels don't bleed into edges while shrinking.
    img = src.crop((x, y, x + cw, y + ch)).convert("RGBa").resize((w, h), Image.Resampling.BOX).convert("RGBA")

    alpha = img.getchannel("A")
    if f["alpha"] == "cutout":
        alpha = alpha.point(lambda v: 255 if v >= 128 else 0)
    elif f["alpha"] == "none":
        alpha = Image.new("L", (w, h), 255)
    elif "alpha_levels" in f:
        alpha = alpha.point(levels(f["alpha_levels"], True))

    if "gray" in f:
        rgb = img.convert("L").point(levels(f["gray"], True)).convert("RGB")
    else:
        rgb = img.convert("RGB")
        if "colors" in f:
            # One palette entry is needed for transparency when there is any.
            n = f["colors"] - (1 if alpha.getextrema()[0] < 255 else 0)
            rgb = rgb.quantize(n, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).convert("RGB")
        rgb = rgb.point(levels(f.get("channel_bits", t["channel_bits"])) * 3)
    out = rgb.convert("RGBA")
    out.putalpha(alpha)
    a.out.parent.mkdir(parents=True, exist_ok=True)
    out.save(a.out)
    if a.preview:
        sheet = Image.new("RGBA", (w * 3, h * 3))
        for i in range(9):
            sheet.paste(out, (i % 3 * w, i // 3 * h))
        k = max(1, 768 // max(sheet.size))
        sheet.resize((sheet.width * k, sheet.height * k), Image.Resampling.BILINEAR).save(a.preview)
    used = len(set(c for _, c in rgb.getcolors(w * h)))
    print(f"{a.out}: {w}x{h} {name}, {used} colours, {w * h * f['bits'] // 8} bytes of texels")


if __name__ == "__main__":
    main()
