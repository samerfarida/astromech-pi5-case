"""Render the complete V5.6 assembly in the four sliced filament colors."""
import json
import os
import tempfile
from pathlib import Path

import bpy
from mathutils import Vector

root = Path(__file__).resolve().parents[1]
work = Path(os.environ.get("PI5_MEDIA_WORK", str(Path(tempfile.gettempdir()) / "pi5-v56-media")))
output = root / "MakerWorld_Post_Assets"
palette = {
    "white": "#DCDCDC",
    "gray": "#898989",
    "black": "#282828",  # Near-black display swatch to preserve surface detail.
    "orange": "#FF9016",
}
color_groups = {
    "white": {"Dome"},
    "gray": {"Chassis", "Long antenna", "Short antenna", "Face accent"},
    "black": {"Stand", "Hatch", "Crown"},
    "orange": {"Collar", "Badge", "Eye", "Utility left", "Utility right",
               "Left knee", "Right knee", "Left tread", "Right tread"},
}

def linear(channel):
    return channel / 12.92 if channel <= 0.04045 else ((channel + 0.055) / 1.055) ** 2.4

bpy.ops.object.select_all(action="SELECT")
bpy.ops.object.delete(use_global=False)
scene = bpy.context.scene
materials = {}
for name, hex_value in palette.items():
    channels = [int(hex_value[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    material = bpy.data.materials.new(name)
    material.diffuse_color = (*map(linear, channels), 1)
    materials[name] = material

assigned = {group: color for color, groups in color_groups.items() for group in groups}
rendered = set()
for item in json.loads((work / "manifest.json").read_text()):
    group = item["group"]
    if group not in assigned:
        continue
    bpy.ops.wm.ply_import(filepath=item["file"])
    part = bpy.context.object
    part.name = item["name"]
    part.data.materials.clear()
    part.data.materials.append(materials[assigned[group]])
    rendered.add(group)
    if group == "Dome":
        for polygon in part.data.polygons:
            polygon.use_smooth = True
assert rendered == set(assigned), sorted(set(assigned) - rendered)

camera_data = bpy.data.cameras.new("Assembly camera")
camera = bpy.data.objects.new("Assembly camera", camera_data)
scene.collection.objects.link(camera)
scene.camera = camera
camera_data.type = "ORTHO"
camera_data.clip_end = 2000
scene.render.engine = "BLENDER_WORKBENCH"
sh = scene.display.shading
sh.light = "STUDIO"
sh.studio_light = "paint.sl"
sh.color_type = "MATERIAL"
sh.show_shadows = True
sh.show_cavity = True
sh.cavity_type = "BOTH"
sh.show_specular_highlight = True
sh.background_type = "WORLD"
scene.world.color = (.12, .14, .17)
scene.view_settings.view_transform = "Standard"
scene.render.resolution_x = 1920
scene.render.resolution_y = 1800
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = "PNG"

target = Vector((0, 0, 65))
for name, view in [
    ("Front", (190, -380, 165)),
    ("Left_IO", (-340, -170, 160)),
    ("Rear_IO", (230, 360, 165)),
]:
    camera.location = target + Vector(view)
    camera.rotation_euler = (-Vector(view)).to_track_quat("-Z", "Y").to_euler()
    camera_data.ortho_scale = 255
    scene.render.filepath = str(output / f"V5_6_Single_Color_Assembly_{name}_UNTESTED.png")
    bpy.ops.render.render(write_still=True)
