#!/usr/bin/env python3
"""Check textures (.png) and models (.glb, .gltf) against a style profile.

Usage:
  check_assets.py --profile styles/n64/profile.json PATH [PATH ...]

The model budget comes from the file or folder name (hero, npc, enemy, prop,
level); use --kind to set it. Standard library only. Exits 1 if anything fails.
"""
import argparse, json, re, struct, sys
from pathlib import Path


def check_png(data, profile):
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        return "not a PNG", ["cannot read the file"]
    w, h = struct.unpack(">II", data[16:24])
    t, bad = profile["texture"], []
    if t.get("power_of_two") and (w & (w - 1) or h & (h - 1)):
        bad.append("sides are not powers of two")
    if t.get("max_side") and max(w, h) > t["max_side"]:
        bad.append(f"longest side is over {t['max_side']}")
    fits = [n for n, f in t.get("formats", {}).items() if w * h <= f["max_texels"]]
    if t.get("formats") and not fits:
        bad.append("too many texels for every format")
    return f"{w}x{h}" + (f", size fits {'/'.join(fits)}" if fits else ""), bad


def load_gltf(path):
    data = path.read_bytes()
    if data[:4] == b"glTF":
        size = struct.unpack("<I", data[12:16])[0]
        return json.loads(data[20:20 + size])
    return json.loads(data)


def check_model(path, profile, kind):
    g, bad = load_gltf(path), []
    per_mesh, colored = [], []
    for mesh in g.get("meshes", []):
        tris = 0
        for p in mesh["primitives"]:
            acc = p.get("indices", p["attributes"]["POSITION"])
            n = g["accessors"][acc]["count"]
            mode = p.get("mode", 4)
            tris += n // 3 if mode == 4 else max(n - 2, 0) if mode in (5, 6) else 0
            colored.append("COLOR_0" in p["attributes"])
        per_mesh.append(tris)
    # Count each placed copy, because that is what gets drawn.
    used = [n["mesh"] for n in g.get("nodes", []) if "mesh" in n]
    total = sum(per_mesh[i] for i in used) if used else sum(per_mesh)
    kinds = profile.get("models", {})
    if not kind:
        # Nearest name wins: the file first, then its parent folders.
        for part in [path.stem, *(p.name for p in path.parents)]:
            words = re.split(r"[^a-z]+", part.lower())
            kind = next((k for k in kinds if k in words or k + "s" in words), None)
            if kind:
                break
    info = f"{total} triangles, {len(g.get('materials', []))} materials, kind={kind or 'unknown'}"
    if kind:
        limit = kinds[kind]
        if total > limit["max_triangles"]:
            bad.append(f"over the {kind} budget of {limit['max_triangles']} triangles")
        if limit.get("needs_vertex_color") and not all(colored):
            bad.append("some meshes have no vertex colours")
    return info, bad


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--profile", required=True, type=Path)
    ap.add_argument("--kind", help="model budget to use for every model")
    ap.add_argument("paths", nargs="+", type=Path)
    a = ap.parse_args()
    profile = json.loads(a.profile.read_text())
    if a.kind and a.kind not in profile.get("models", {}):
        ap.error(f"unknown kind '{a.kind}'; the profile has: {', '.join(profile.get('models', {}))}")
    files = []
    for p in a.paths:
        if not p.exists():
            ap.error(f"{p} does not exist")
        files += sorted(f for f in p.rglob("*") if f.is_file()) if p.is_dir() else [p]
    files = [f for f in files if f.suffix.lower() in (".png", ".glb", ".gltf")]
    failed = 0
    for f in files:
        try:
            if f.suffix.lower() == ".png":
                info, bad = check_png(f.read_bytes(), profile)
            else:
                info, bad = check_model(f, profile, a.kind)
        except (ValueError, KeyError, IndexError, struct.error) as e:
            info, bad = "unreadable", [f"{type(e).__name__}: {e}"]
        failed += bool(bad)
        print(f"{'FAIL' if bad else 'ok  '} {f}: {info}" + "".join(f"\n     - {b}" for b in bad))
    print(f"{len(files)} files checked, {failed} over budget or unreadable")
    sys.exit(1 if failed or not files else 0)


if __name__ == "__main__":
    main()
