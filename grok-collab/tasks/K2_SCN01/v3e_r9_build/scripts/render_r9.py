import bpy
import json
import os
import sys
from mathutils import Vector

def arg(flag):
    return sys.argv[sys.argv.index(flag)+1]

def aim_camera(cam, target, distance):
    t = Vector(target)
    direction = (t - cam.location).normalized()
    cam.location = t - direction * distance
    cam.rotation_euler = direction.to_track_quat('-Z', 'Y').to_euler()

blend = arg('--blend')
outdir = arg('--outdir')
bpy.ops.wm.open_mainfile(filepath=blend)
scene = bpy.context.scene
scene.render.engine = 'BLENDER_EEVEE'
scene.render.resolution_x = 1600
scene.render.resolution_y = 1290
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = 'PNG'
cam = bpy.data.objects.get('CAM_V3E') or scene.camera
scene.camera = cam
cam.data.type = 'ORTHO'
cam.data.ortho_scale = 56.0
scene.render.filepath = os.path.join(outdir, 'K2_SCN01_street_grey_panorama_v3e_r9.png')
bpy.ops.render.render(write_still=True)

base_loc = cam.location.copy()
base_rot = cam.rotation_euler.copy()
base_scale = cam.data.ortho_scale
base_target = Vector((17.0, 15.0, 0.5))
base_distance = (base_target - cam.location).length
closeups = {
    'police': (9.1990003586, 23.3929996490, 0.6),
    'warehouse': (30.4379997253, 12.2040000992, 0.6),
    'clinic': (4.8060002327, 7.0710000992, 0.6),
}
for name, target in closeups.items():
    cam.data.ortho_scale = 25.5
    aim_camera(cam, target, base_distance)
    scene.render.filepath = os.path.join(outdir, f'K2_SCN01_closeup_{name}_v3e_r9.png')
    bpy.ops.render.render(write_still=True)
cam.location = base_loc
cam.rotation_euler = base_rot
cam.data.ortho_scale = base_scale
scene.render.filepath = os.path.join(outdir, 'K2_SCN01_street_grey_panorama_v3e_r9.png')
bpy.ops.wm.save_as_mainfile(filepath=blend)
print(json.dumps({'rendered': ['K2_SCN01_street_grey_panorama_v3e_r9.png'] + [f'K2_SCN01_closeup_{n}_v3e_r9.png' for n in closeups], 'resolution': [1600,1290], 'camera_ortho': 56.0}, ensure_ascii=False))
