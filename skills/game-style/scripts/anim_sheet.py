"""Turn an animation into a picture of its frames, with measurements, using Blender.

  blender -b --python-exit-code 1 -P anim_sheet.py -- IN.glb --list
  blender -b --python-exit-code 1 -P anim_sheet.py -- IN.glb OUT.png --action Jump [options]
  blender -b --python-exit-code 1 -P anim_sheet.py -- FRAMES_FOLDER OUT.png [--start 0 --end 1]

Reads .glb, .gltf and .blend, or a folder of .png frames captured from the running game
(set --fps to the capture rate). The picture shows evenly spaced frames from a fixed camera.
The numbers are hints about timing, not a verdict: look at the picture too.
"""
import argparse, glob, math, os, sys, tempfile
import bpy
import numpy as np
from mathutils import Vector

ap = argparse.ArgumentParser(prog="anim_sheet.py")
ap.add_argument("source")
ap.add_argument("out", nargs="?")
ap.add_argument("--action", help="animation name; not needed if there is only one")
ap.add_argument("--list", action="store_true", help="print the animation names and stop")
ap.add_argument("--fps", type=float, default=30, help="frames per second to sample (30)")
ap.add_argument("--max-frames", type=int, default=24, help="most frames to draw (24)")
ap.add_argument("--start", type=float, default=0, help="first second to draw (0)")
ap.add_argument("--end", type=float, help="last second to draw")
ap.add_argument("--view", choices=["side", "front", "back", "corner", "behind"], default="side",
                help="corner is from the front and side, behind is from the back and side")
ap.add_argument("--silhouette", action="store_true", help="solid black, to test how poses read")
ap.add_argument("--size", type=int, default=200, help="width of each frame in pixels (200)")
a = ap.parse_args(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else [])



def tile(files, w, h, out):
    """Join pictures into rows of six."""
    cols = min(6, len(files))
    rows = math.ceil(len(files) / cols)
    sheet = np.ones((rows * (h + 4), cols * (w + 4), 4), np.float32)
    for n, f in enumerate(files):
        img = bpy.data.images.load(f)
        if tuple(img.size) != (w, h):
            img.scale(w, h)
        px = np.empty(w * h * 4, np.float32)
        img.pixels.foreach_get(px)
        top = (rows - 1 - n // cols) * (h + 4) + 2  # image rows run bottom to top
        left = n % cols * (w + 4) + 2
        sheet[top:top + h, left:left + w] = px.reshape(h, w, 4)
        bpy.data.images.remove(img)
    img = bpy.data.images.new("sheet", sheet.shape[1], sheet.shape[0])
    img.pixels.foreach_set(sheet.ravel())
    img.filepath_raw, img.file_format = os.path.abspath(out), "PNG"
    img.save()


def pick(total):
    """The frame numbers to draw."""
    lo = min(total - 1, max(0, round(a.start * a.fps)))
    hi = min(total - 1, round(a.end * a.fps)) if a.end else total - 1
    return sorted({round(x) for x in np.linspace(lo, hi, max(1, min(a.max_frames, hi - lo + 1)))})


if os.path.isdir(a.source):
    files = sorted(glob.glob(os.path.join(os.path.abspath(a.source), "*.png")))
    if not files or not a.out:
        sys.exit("give a folder with .png frames, and an output picture")
    shown = pick(len(files))
    size = bpy.data.images.load(files[0]).size
    tile([files[i] for i in shown], a.size, max(1, round(a.size * size[1] / size[0])), a.out)
    print(f"{a.out}: frames " + ", ".join(map(str, shown)) + f" of {len(files)}, left to right, top to bottom")
    sys.exit(0)

if a.source.endswith(".blend"):
    bpy.ops.wm.open_mainfile(filepath=os.path.abspath(a.source))
else:
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.context.scene.render.fps = 60  # fine enough not to blur the keys on import
    bpy.ops.import_scene.gltf(filepath=a.source)
scene = bpy.context.scene
helpers = bpy.data.collections.get("glTF_not_exported")  # bone shapes that the importer adds
for o in list(helpers.objects) if helpers else []:
    bpy.data.objects.remove(o)

# An animation is an NLA track name (as glTF files import) or an action name.
animated = [o for o in bpy.data.objects if o.animation_data]
animated += [o.data.shape_keys for o in bpy.data.objects
             if o.type == "MESH" and o.data.shape_keys and o.data.shape_keys.animation_data]
found = {}
for o in animated:
    d = o.animation_data
    for t in d.nla_tracks:
        if t.strips:
            found.setdefault(t.name, []).append((o, t))
    if d.action and not d.nla_tracks:
        found.setdefault(d.action.name, []).append((o, None))
if not found:
    sys.exit("no animations in the file")
if a.list:
    for name in sorted(found):
        print("animation:", name)
    sys.exit(0)
name = a.action or (next(iter(found)) if len(found) == 1 else None)
if name not in found:
    sys.exit(f"choose one with --action: {', '.join(sorted(found))}")
if not a.out:
    sys.exit("give an output picture, for example sheet.png")

first, last = math.inf, -math.inf
used = {id(o): t for o, t in found[name]}
for o in animated:
    d, keep = o.animation_data, used.get(id(o), False)
    if d.nla_tracks:
        d.action = None
        for t in d.nla_tracks:
            t.is_solo = False
            t.mute = t != keep
    elif keep is False:
        d.action = None
    if keep is None:
        first, last = min(first, d.action.frame_range[0]), max(last, d.action.frame_range[1])
    elif keep:
        first = min(first, min(s.frame_start for s in keep.strips))
        last = max(last, max(s.frame_end for s in keep.strips))
rate = scene.render.fps / scene.render.fps_base
length = (last - first) / rate
count = max(2, round(length * a.fps) + 1)
meshes = [o for o in scene.objects if o.type == "MESH" and not o.hide_render]


def pose(i):
    f = first + min(i / a.fps, length) * rate
    scene.frame_set(math.floor(f), subframe=f % 1)
    return bpy.context.evaluated_depsgraph_get()


# Measure every frame.
parts, floor, low, high = {}, [], Vector([math.inf] * 3), Vector([-math.inf] * 3)
for i in range(count):
    deps = pose(i)
    for o in scene.objects:
        e = o.evaluated_get(deps)
        if o.type == "ARMATURE":
            for b in e.pose.bones:
                parts.setdefault(b.name, []).append([*(e.matrix_world @ b.head), *(e.matrix_world @ b.tail)])
        elif o.type == "MESH" and not any(m.type == "ARMATURE" for m in o.modifiers):
            box = [e.matrix_world @ Vector(c) for c in e.bound_box]
            parts.setdefault(o.name, []).append([*box[0], *box[6]])
    floor.append(math.inf)
    for o in meshes:
        e = o.evaluated_get(deps)
        mesh = e.to_mesh()
        if mesh.vertices:
            v = np.empty(len(mesh.vertices) * 3, np.float32)
            mesh.vertices.foreach_get("co", v)
            v = v.reshape(-1, 3) @ np.array(e.matrix_world.to_3x3()).T + np.array(e.matrix_world.translation)
            low, high = Vector(map(min, low, v.min(axis=0))), Vector(map(max, high, v.max(axis=0)))
            floor[-1] = min(floor[-1], float(v[:, 2].min()))
        e.to_mesh_clear()
    if i == 0:
        height = max(high.z - low.z, 1e-6)
P = np.array(list(parts.values()))  # part, frame, 6 numbers
step = np.linalg.norm(np.diff(P, axis=1).reshape(len(P), -1, 2, 3), axis=3).max(axis=2) / height
motion = step.mean(axis=0)
peak = int(motion.argmax())
still = step.max(axis=0) * a.fps < 0.005  # under half a percent of the height per second
bars = " .:-=+*#%@"
print(f"\n{name}: {length:.2f} s, {count} frames at {a.fps:g} fps, {len(P)} moving parts measured")
print("movement per frame: |" + "".join(bars[round(v / max(motion.max(), 1e-9) * 9)] for v in motion) + "|")
if motion.max() < 1e-4:
    print("nothing moves")
else:
    print(f"fastest at frame {peak}-{peak + 1} ({peak / a.fps:.2f} s), {motion.max() / motion.mean():.1f} times the average"
          + ("  <- even speed: may look floaty or mechanical" if motion.max() / motion.mean() < 1.4 else ""))
    runs, i = [], 0
    while i < len(still):
        j = i
        while j < len(still) and still[j]:
            j += 1
        if j - i >= 2:
            runs.append(f"{i}-{j}")
        i = max(j, i + 1)
    print("completely still: frames " + ", ".join(runs) if runs else "completely still: never")
    gap = np.linalg.norm((P[:, 0] - P[:, -1]).reshape(len(P), 2, 3), axis=2).max() / height
    print(f"first and last pose differ by {gap * 100:.1f}% of the height" + (" (loops)" if gap < 0.01 else " (a loop would jump)"))
    sunk = int(np.argmin(floor))
    if floor[0] - floor[sunk] > height * 0.01:
        print(f"lowest point at frame {sunk} is {(floor[0] - floor[sunk]) / height * 100:.0f}% of the height below the first frame"
              "  <- through the floor?")
    # A part counts if it travels at least 3% of the height, and stops once below a tenth of its own top speed.
    moving = sorted((int(np.flatnonzero(s > s.max() / 10)[-1]) + 1, n) for s, n in zip(step, parts) if s.sum() > 0.03)
    ends = [f for f, _ in moving]
    if gap >= 0.01 and len(moving) > 3 and max(ends) - np.percentile(ends, 10) < 2:
        print(f"all parts stop together at frame {max(ends)}  <- let some parts arrive later")
    elif gap >= 0.01 and moving:
        print(f"first to stop: {moving[0][1]} (frame {moving[0][0]}); last: {moving[-1][1]} (frame {moving[-1][0]})")

# Draw.
shown = pick(count)
centre = (low + high) / 2
towards = {"side": Vector((-1, 0, 0)), "front": Vector((0, -1, 0)), "back": Vector((0, 1, 0)),
           "corner": Vector((-1, -1, 0.5)).normalized(), "behind": Vector((-1, 1, 0.5)).normalized()}[a.view]
cam = bpy.data.objects.new("SheetCamera", bpy.data.cameras.new("SheetCamera"))
scene.collection.objects.link(cam)
reach = (high - low).length
cam.location = centre + towards * reach * 2
cam.rotation_euler = towards.to_track_quat("Z", "Y").to_euler()
right, up = cam.rotation_euler.to_matrix().col[0], cam.rotation_euler.to_matrix().col[1]
corners = [Vector((x, y, z)) - centre for x in (low.x, high.x) for y in (low.y, high.y) for z in (low.z, high.z)]
wide = max(abs(c.dot(right)) for c in corners) * 2.15
tall = max(abs(c.dot(up)) for c in corners) * 2.15
w, h = a.size, min(a.size * 2, max(a.size // 2, round(a.size * tall / max(wide, 1e-6))))
cam.data.type, cam.data.sensor_fit = "ORTHO", "HORIZONTAL"
cam.data.ortho_scale = max(wide, tall * w / h)
cam.data.clip_end = reach * 5
scene.camera = cam
r = scene.render
r.engine, r.resolution_x, r.resolution_y, r.resolution_percentage = "BLENDER_WORKBENCH", w, h, 100
r.film_transparent, r.image_settings.file_format = False, "PNG"
for flag in [p for p in dir(r) if p.startswith("use_stamp_")]:
    setattr(r, flag, flag == "use_stamp_note")
r.use_stamp, r.use_stamp_labels, r.stamp_font_size = True, False, max(12, a.size // 14)
r.stamp_foreground, r.stamp_background = (0, 0, 0, 1), (1, 1, 1, 0.5)
scene.world = scene.world or bpy.data.worlds.new("World")
scene.world.color = (0.8, 0.8, 0.8)
scene.view_settings.view_transform = "Standard"
shade = scene.display.shading
shade.background_type, shade.background_color = "VIEWPORT", (0.8, 0.8, 0.8)
shade.light = "FLAT" if a.silhouette else "STUDIO"
shade.color_type = "SINGLE" if a.silhouette else "MATERIAL"
shade.single_color = (0, 0, 0)
with tempfile.TemporaryDirectory() as tmp:
    for i in shown:
        pose(i)
        r.stamp_note_text = f"{i}  {i / a.fps:.2f}s"
        r.filepath = os.path.join(tmp, f"{i}.png")
        bpy.ops.render.render(write_still=True)
    tile([os.path.join(tmp, f"{i}.png") for i in shown], w, h, a.out)
print(f"{a.out}: {len(shown)} of {count} frames, {a.view} view")
