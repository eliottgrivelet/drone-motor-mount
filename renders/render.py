"""Renders of the final mount on a stub of carbon tube.

cad run renders/render.py [draft|final] [hero|under]
"""
import math
import sys
from pathlib import Path

import bpy
from mathutils import Vector

from cad.blender import load

HERE = Path(__file__).resolve().parent
quality = sys.argv[1] if len(sys.argv) > 1 else "draft"
shot = sys.argv[2] if len(sys.argv) > 2 else "hero"

bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
model = load(HERE / "mount-v4.glb")

# Machined aluminium for the mount
for mat in bpy.data.materials:
    bsdf = mat.node_tree.nodes.get("Principled BSDF") if mat.use_nodes else None
    if bsdf:
        bsdf.inputs["Base Color"].default_value = (0.62, 0.64, 0.67, 1)
        bsdf.inputs["Metallic"].default_value = 1.0
        bsdf.inputs["Roughness"].default_value = 0.32

# A stub of the 16 mm carbon tube the mount clamps onto (model mm -> metres)
tube_len = 0.12
bpy.ops.mesh.primitive_cylinder_add(radius=0.008, depth=tube_len, vertices=96,
                                    location=(-0.023 - tube_len / 2, 0, -0.0155), rotation=(0, math.pi / 2, 0))
tube = bpy.context.object
bpy.ops.object.shade_smooth()
carbon = bpy.data.materials.new("carbon")
carbon.use_nodes = True
cb = carbon.node_tree.nodes["Principled BSDF"]
cb.inputs["Base Color"].default_value = (0.02, 0.02, 0.025, 1)
cb.inputs["Roughness"].default_value = 0.25
cb.inputs["Coat Weight"].default_value = 0.4
tube.data.materials.append(carbon)

# Camera on the mount (not the tube)
scene.render.resolution_x, scene.render.resolution_y = 1920, 1200
aim = bpy.data.objects.new("aim", None)
aim.location = model.center + Vector((0.004, 0, 0.011 if shot == "hero" else -0.004))
camera = bpy.data.objects.new("camera", bpy.data.cameras.new("camera"))
camera.data.lens = 70
view = math.tan(camera.data.angle / 2) * min(1, scene.render.resolution_y / scene.render.resolution_x)
distance = model.size.length / 2 / view * 0.85
direction = Vector((1.0, -0.85, 0.62)) if shot == "hero" else Vector((0.75, -1.0, -0.55))
camera.location = aim.location + distance * direction.normalized()
camera.constraints.new("TRACK_TO").target = aim

# Soft studio light: a big key, a fill and a rim
def area(name, energy, size, loc, colour=(1, 1, 1)):
    light = bpy.data.objects.new(name, bpy.data.lights.new(name, "AREA"))
    light.data.energy, light.data.size, light.data.color = energy * (1 if shot == "hero" else 0.45), size, colour
    light.location = Vector(loc)
    light.constraints.new("TRACK_TO").target = aim
    scene.collection.objects.link(light)

flip = 1 if shot == "hero" else -1
area("key", 6, 0.35, (0.25, -0.30, 0.30 * flip))
area("fill", 2.5, 0.5, (-0.30, -0.25, 0.10 * flip), (0.92, 0.96, 1.0))
area("rim", 6, 0.25, (-0.10, 0.35, 0.25 * flip))
for item in (aim, camera):
    scene.collection.objects.link(item)
scene.camera = camera

# The camera sees a plain pale background (the portfolio's paper colour); the metal is lit
# by a much dimmer, neutral world, so it keeps its contrast instead of turning white
scene.world = bpy.data.worlds.new("world")
scene.world.use_nodes = True
nt = scene.world.node_tree
bg = nt.nodes["Background"]
bg.inputs["Color"].default_value = (0.5, 0.52, 0.55, 1)
bg.inputs["Strength"].default_value = 0.35
seen = nt.nodes.new("ShaderNodeBackground")
seen.inputs["Color"].default_value = (0.91, 0.94, 0.955, 1)
seen.inputs["Strength"].default_value = 1.0
path = nt.nodes.new("ShaderNodeLightPath")
mix = nt.nodes.new("ShaderNodeMixShader")
nt.links.new(path.outputs["Is Camera Ray"], mix.inputs["Fac"])
nt.links.new(bg.outputs["Background"], mix.inputs[1])
nt.links.new(seen.outputs["Background"], mix.inputs[2])
nt.links.new(mix.outputs["Shader"], nt.nodes["World Output"].inputs["Surface"])
scene.view_settings.view_transform = "Standard"
scene.view_settings.look = "None"

if quality == "final":
    scene.render.engine = "CYCLES"
    scene.cycles.samples = 160
    scene.cycles.use_denoising = True
else:
    scene.render.engine = "CYCLES"
    scene.cycles.samples = 24
    scene.cycles.use_denoising = True
    scene.render.resolution_percentage = 50
scene.render.filepath = str(HERE / f"{shot}-{quality}.png")
bpy.ops.render.render(write_still=True)
print("wrote", scene.render.filepath)
