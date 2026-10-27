# -*- coding: utf-8 -*-
"""v2.1 cam2: ORTHO ~55°, hide large ground plane so building+street margin readable."""
import bpy, math, json, os
from mathutils import Vector

W = r"C:\Users\Administrator\k2_scn01\v2_1"
BLEND = os.path.join(W, "K2_SCN01_assembled_v2_1_cam1.blend")
PNG = os.path.join(W, "K2_SCN01_ash_studio_grey_panorama_v2_1.png")
META = os.path.join(W, "logs", "camera_cam2.json")

TARGET = Vector((5.0, 7.0, 0.45))
H_DIST = 40.0
DEPRESS_DEG = 55.0
az_deg = -48.0
az = math.radians(az_deg)
depress = math.radians(DEPRESS_DEG)
CAM_LOC = TARGET + Vector((H_DIST * math.cos(az), H_DIST * math.sin(az), H_DIST * math.tan(depress)))
ORTHO_SCALE = 42.0

bpy.ops.wm.open_mainfile(filepath=BLEND)
scene = bpy.context.scene
try:
    scene.render.engine = 'BLENDER_EEVEE'
except Exception:
    try:
        scene.render.engine = 'BLENDER_EEVEE_NEXT'
    except Exception:
        pass
scene.render.resolution_x = 1920
scene.render.resolution_y = 1080
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = 'PNG'
scene.render.image_settings.color_mode = 'RGB'
scene.render.filepath = PNG

# Hide large ground filler only (not architecture/furniture); keep street tiles/trees
hidden = []
for ob in list(bpy.data.objects):
    if ob.name.startswith('GROUND') or ob.name == 'GROUND_BASE':
        ob.hide_render = True
        ob.hide_viewport = True
        hidden.append(ob.name)

# Darker world like ref1 void
if scene.world and scene.world.use_nodes:
    bg = scene.world.node_tree.nodes.get('Background')
    if bg:
        bg.inputs['Color'].default_value = (0.02, 0.02, 0.025, 1)
        bg.inputs['Strength'].default_value = 0.35

cam = scene.camera
if cam is None:
    for ob in bpy.data.objects:
        if ob.type == 'CAMERA':
            cam = ob
            scene.camera = ob
            break
if cam is None:
    raise RuntimeError('no camera')

cam.location = CAM_LOC
cam.data.type = 'ORTHO'
cam.data.ortho_scale = ORTHO_SCALE
cam.data.clip_start = 0.1
cam.data.clip_end = 500
cam.rotation_euler = (TARGET - cam.location).to_track_quat('-Z', 'Y').to_euler()

look = (TARGET - Vector(cam.location)).normalized()
horiz = Vector((look.x, look.y, 0.0))
actual_depress = 90.0 if horiz.length < 1e-6 else math.degrees(math.atan2(abs(look.z), horiz.length))

meta = {
    "camera_location": [round(float(v), 4) for v in cam.location],
    "camera_target": [float(v) for v in TARGET],
    "camera_type": "ORTHO",
    "ortho_scale": ORTHO_SCALE,
    "depression_deg_requested": DEPRESS_DEG,
    "depression_deg_actual": round(actual_depress, 2),
    "horizontal_distance_m": H_DIST,
    "azimuth_deg": az_deg,
    "hidden_for_framing": hidden,
    "previous_cam1_location": [13.5, -3.2, 12.8],
    "previous_cam1_lens": 40,
    "note": "architecture/furniture unchanged; hide GROUND_BASE only for ref1-like dark margin",
}
os.makedirs(os.path.join(W, "logs"), exist_ok=True)
with open(META, "w", encoding="utf-8") as f:
    json.dump(meta, f, ensure_ascii=False, indent=2)

scene["camera_location"] = meta["camera_location"]
scene["camera_ortho_scale"] = ORTHO_SCALE
scene["camera_target"] = meta["camera_target"]
scene["camera_depression_deg"] = actual_depress
scene["camera_version"] = "cam2_ortho"

bpy.ops.render.render(write_still=True)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(W, "K2_SCN01_assembled_v2_1.blend"))
print("CAM2_RENDER_DONE", json.dumps(meta, ensure_ascii=False))
print("PNG", PNG)
