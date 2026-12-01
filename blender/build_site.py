"""Builds the work crew for the home page's "Under the street" 3D scene: excavator, dump truck, five crew and site props.

  blender -b -P blender/build_site.py                      (or: npm run build:models)
  blender -b -P blender/build_site.py -- --preview DIR     also renders still pictures of the models into DIR

Writes public/assets/site3d.glb (loaded by scripts/under3d.src.mjs) and blender/site.blend (open it in Blender to look
at or edit the objects by hand). Positions here are the street's own coordinates: X along the street, Blender Y = minus
the scene's Z, ground at 0, one unit about one metre. The page script only animates; it does not move things into place.
"""
import math
import os
import sys

import bpy
from mathutils import Vector

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, "parts")]
import kit                                                     # noqa: E402
import crew                                                    # noqa: E402
import excavator                                               # noqa: E402
import props                                                   # noqa: E402
import truck                                                   # noqa: E402

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
PREVIEW = argv[argv.index("--preview") + 1] if "--preview" in argv else None
OUT = os.path.join(os.path.dirname(HERE), "public", "assets", "site3d.glb")
TRENCH_Y = -1.45                                               # the storm main's line (scene z = +1.45)

bpy.ops.wm.read_factory_settings(use_empty=True)
site = kit.empty("site")
# The street model is a schematic and not to scale, so the crew is drawn a little larger than life to read clearly from
# the scene's camera. It is enlarged about a point on the trench line, which keeps the excavator over the storm main.
# The whole work zone sits between the manhole pairs at x = -21 and x = 0.
# Safety, as on a real NSC site (and as in the Dec 1 2026 photo review): nobody stands inside the bucket's reach or
# beside the tracks, the spotter is on the sidewalk in the operator's view, and the trench ahead is shored.
SCALE, PIVOT = 1.15, (-10.5, TRENCH_Y)
site.scale = (SCALE,) * 3
site.location = (PIVOT[0] * (1 - SCALE), PIVOT[1] * (1 - SCALE), 0)

ex = excavator.build(site)
ex["root"].location, ex["root"].rotation_euler = (-6.2, TRENCH_Y, 0), (0, 0, math.pi)           # faces down the street, digging the trench line
op = crew.build("crew_operator", ex["house"], seated=True)
op["root"].location = (0.72, 0.89, 0.93)
for a in (op["armL"], op["armR"]):
    a.rotation_euler = (0, -1.1, 0)                            # hands forward on the levers

tr = truck.build(site)
tr["root"].location, tr["root"].rotation_euler = (-11.83, 1.9, 0), (0, 0, math.pi)            # far lane, box a short swing from the dig

people = {}
for name, x, y, z, yaw, tool in (("crew_spotter", -11.5, -4.6, 0.235, 0.55, None), ("crew_labourer", -18.0, -3.3, 0, 1.2, "shovel"),
                                 ("crew_pipe_a", -17.1, -2.9, 0, 1.35, None), ("crew_pipe_b", -15.9, -2.9, 0, 1.8, None)):
    p = crew.build(name, site, tool=tool)                      # the spotter stands on the sidewalk, which is a step above the road
    p["root"].location, p["root"].rotation_euler = (x, y, z), (0, 0, yaw)
    people[name] = p
people["crew_spotter"]["armR"].rotation_euler = (0, -2.6, 0)   # signalling the operator
people["crew_labourer"]["armR"].rotation_euler = (0, -0.5, 0)
people["crew_pipe_a"]["torso"].rotation_euler = (0, 0.35, 0)

props.trench_box(site, (-16.6, TRENCH_Y, 0))
props.spoil(site, (-3.3, 1.7, 0))
props.pipe_length(site, (-16.5, -3.7, 0))
props.cones(site, [(-18.2 + i * 3.0, -3.45) for i in range(6)] + [(-18.6, -2.5), (-18.8, -0.4), (-2.8, -2.5), (-2.6, -0.4)])
props.barricade("barricade_1", site, (-18.5, TRENCH_Y, 0))
props.barricade("barricade_2", site, (-2.9, TRENCH_Y, 0))

# a working pose for the saved file and the pictures (the page script sets its own angles every frame)
ex["boom"].rotation_euler = (0, -math.radians(14), 0)
ex["stick"].rotation_euler = (0, math.radians(88), 0)
ex["bucket"].rotation_euler = (0, -math.radians(25), 0)
kit.aim(ex["rams"])


def tree(o):
    yield o
    for c in o.children:
        yield from tree(c)


for o in bpy.data.objects:
    o.select_set(False)
for o in tree(site):
    o.select_set(True)
bpy.ops.export_scene.gltf(filepath=OUT, export_format="GLB", use_selection=True, export_yup=True, export_apply=False,
                          export_animations=False, export_cameras=False, export_lights=False, export_extras=False)
tris = sum(len(p.vertices) - 2 for o in tree(site) if o.type == "MESH" for p in o.data.polygons)
print(f"wrote {OUT}: {os.path.getsize(OUT) / 1024:.0f} KB, {tris} triangles")

# a camera, a sun and a ground plane so the saved file opens as a finished picture
sc = bpy.context.scene
engines = [e.identifier for e in bpy.types.RenderSettings.bl_rna.properties["engine"].enum_items]
sc.render.engine = "BLENDER_EEVEE_NEXT" if "BLENDER_EEVEE_NEXT" in engines else "BLENDER_EEVEE"
sc.view_settings.view_transform = "Standard"
world = bpy.data.worlds.new("sky")
sc.world = world
if not world.node_tree:
    world.use_nodes = True
bgn = world.node_tree.nodes.get("Background")
if bgn:
    bgn.inputs[0].default_value, bgn.inputs[1].default_value = (0.72, 0.78, 0.9, 1), 0.9
sun = bpy.data.objects.new("sun", bpy.data.lights.new("sun", "SUN"))
sun.data.energy, sun.rotation_euler = 3.2, (math.radians(52), 0, math.radians(-35))
sc.collection.objects.link(sun)
g = kit.Part("ground")
g.box(kit.material("ground", 0x7c838f, 0.9), (80, 30, 0.02), (-10, 0, -0.012))
g.finish()
cam = bpy.data.objects.new("camera", bpy.data.cameras.new("camera"))
sc.collection.objects.link(cam)
sc.camera = cam


def look(pos, at, lens=50):
    cam.location, cam.data.lens = pos, lens
    cam.rotation_euler = (Vector(at) - Vector(pos)).to_track_quat("-Z", "Y").to_euler()


look((-30, -20, 9), (-10, 0, 1.2), 45)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(HERE, "site.blend"), compress=True)

if PREVIEW:
    os.makedirs(PREVIEW, exist_ok=True)
    sc.render.resolution_x, sc.render.resolution_y = 1400, 900
    sc.render.image_settings.file_format = "PNG"
    for name, pos, at, lens in (("site", (-34, -19, 8), (-11, 0, 1), 40), ("excavator", (-17, -11, 4.5), (-9.5, -1.4, 1.8), 45),
                                ("excavator_far_side", (-16, 9, 5), (-9, -1, 2), 40), ("truck", (-14, -6.5, 3), (-5.5, 2.5, 1.5), 50),
                                ("truck_rear", (4, 9, 4), (-4.5, 2.5, 1.4), 45), ("crew", (-17.5, -7.5, 1.9), (-17.6, -2.6, 0.95), 50),
                                ("crew_back", (-19.5, 0.6, 1.8), (-18.9, -2.9, 1.0), 50), ("boom_sticker", (-12.5, -6, 4.2), (-11, -1.4, 3.2), 70)):
        look(pos, at, lens)
        sc.render.filepath = os.path.join(PREVIEW, name + ".png")
        bpy.ops.render.render(write_still=True)
    print("pictures in", PREVIEW)
