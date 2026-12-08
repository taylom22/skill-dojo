"""Bake sun, sky and ambient occlusion into vertex colours with Blender.

Usage:
  blender -b --python-exit-code 1 -P bake_vertex_light.py -- IN.glb OUT.glb [options]

Existing vertex colours are treated as paint and multiplied by the light, and
their alpha (for example a terrain blend mask) is kept. Always bake from the
painted source file, not from an earlier bake, or the light is applied twice.
"""
import argparse, math, sys
import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree


def rgb(text):
    v = [int(text.lstrip("#")[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return Vector(v)


def to_linear(c):
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def to_srgb(c):
    c = min(max(c, 0.0), 1.0)
    return c * 12.92 if c <= 0.0031308 else 1.055 * c ** (1 / 2.4) - 0.055


def hemisphere(n):
    """Evenly spread, cosine-weighted directions around +Z."""
    out = []
    for i in range(n):
        r, a = math.sqrt((i + 0.5) / n), i * math.pi * (3 - math.sqrt(5))
        out.append(Vector((r * math.cos(a), r * math.sin(a), math.sqrt(1 - r * r))))
    return out


ap = argparse.ArgumentParser(prog="bake_vertex_light.py")
ap.add_argument("source")
ap.add_argument("out")
ap.add_argument("--sun", default="#ffe2b0", help="warm key colour")
ap.add_argument("--sky", default="#8fa8e0", help="cool fill colour from above")
ap.add_argument("--ground", default="#5a4a52", help="bounce colour from below")
ap.add_argument("--sun-dir", nargs=3, type=float, default=(0.5, -0.4, 0.8), help="towards the sun, Z up")
ap.add_argument("--ao-distance", type=float, default=2.0)
ap.add_argument("--ao-strength", type=float, default=0.8)
ap.add_argument("--rays", type=int, default=48)
ap.add_argument("--no-shadows", action="store_true")
args = ap.parse_args(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else [])

bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=args.source)
objects = [o for o in bpy.context.scene.objects if o.type == "MESH"]
if not objects:
    sys.exit("no meshes in the file")

verts, polys = [], []
for o in objects:
    base = len(verts)
    verts += [o.matrix_world @ v.co for v in o.data.vertices]
    polys += [[base + i for i in p.vertices] for p in o.data.polygons]
tree = BVHTree.FromPolygons(verts, polys)
sun_dir = Vector(args.sun_dir).normalized()
sun, sky, ground = rgb(args.sun), rgb(args.sky), rgb(args.ground)
dirs = hemisphere(args.rays)
size = max(max(v[i] for v in verts) - min(v[i] for v in verts) for i in range(3))
eps = size * 1e-4


def light(pos, n):
    start = pos + n * eps * 4
    turn = Vector((0, 0, 1)).rotation_difference(n)
    hits = sum(tree.ray_cast(start, turn @ d, args.ao_distance)[0] is not None for d in dirs)
    open_sky = 1 - args.ao_strength * hits / len(dirs)
    key = max(n.dot(sun_dir), 0.0)
    if key and not args.no_shadows and tree.ray_cast(start, sun_dir)[0] is not None:
        key = 0.0
    return ground.lerp(sky, n.z * 0.5 + 0.5) * open_sky + sun * key * 0.7


for done in {o.data.name: o for o in objects}.values():
    mesh, world = done.data, done.matrix_world
    if mesh.users > 1:
        print(f"note: {mesh.name} is shared by {mesh.users} objects; they all get the light of {done.name}")
    normal_matrix = world.to_3x3().inverted_safe().transposed()
    old = mesh.color_attributes.active_color
    paint = None
    if old:
        per_corner = old.domain == "CORNER"
        paint = [tuple(old.data[l.index if per_corner else l.vertex_index].color) for l in mesh.loops]
        for attribute in [c.name for c in mesh.color_attributes]:
            mesh.color_attributes.remove(mesh.color_attributes[attribute])
    attr = mesh.color_attributes.new(name="Col", type="FLOAT_COLOR", domain="CORNER")
    cache = {}
    for loop in mesh.loops:
        n = (normal_matrix @ mesh.corner_normals[loop.index].vector).normalized()
        key = (loop.vertex_index, tuple(round(c, 3) for c in n))
        if key not in cache:
            cache[key] = light(world @ mesh.vertices[loop.vertex_index].co, n)
        p = paint[loop.index] if paint else (1, 1, 1, 1)
        # Light and paint are multiplied in display space, as the console did.
        attr.data[loop.index].color = [to_linear(min(l * to_srgb(c), 1)) for l, c in zip(cache[key], p)] + [p[3]]
    mesh.color_attributes.active_color = attr
    mesh.color_attributes.render_color_index = mesh.color_attributes.find("Col")

bpy.ops.export_scene.gltf(filepath=args.out, export_format="GLB", export_vertex_color="ACTIVE",
                          export_all_vertex_colors=False)
print(f"baked {len(objects)} objects to {args.out}")
