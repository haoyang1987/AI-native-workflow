# -*- coding: utf-8 -*-
"""v2.3: keep ortho=25.5 / az=-20 / dep=55; only translate target(+cam) south if bottom edge clips front wall/street."""
import json, math, os, subprocess, sys
from pathlib import Path

from PIL import Image
import numpy as np

W=Path(r'C:\Users\Administrator\k2_scn01\v2_3')
BLEND=W/'K2_SCN01_assembled_v2_3.blend'
PNG=W/'K2_SCN01_ash_studio_grey_panorama_v2_3.png'
META=W/'logs'/'camera_v2_3.json'
METRICS=W/'layout_metrics_v2_3.json'
BLENDER=r'C:\Program Files\Blender Foundation\Blender 5.2\blender.exe'
APPLY=W/'scripts'/'_apply_cam_v2_3.py'

AZ=-20.0; DEPRESS=55.0; H_DIST=40.0; ORTHO=25.5

def measure(path):
    im=Image.open(path).convert('RGB'); arr=np.asarray(im).astype(np.float32)
    lum=arr.mean(2); mask=lum>180
    ys,xs=np.where(mask)
    if len(xs)==0: return 0.0, im.size, None, None
    x0,x1=int(xs.min()),int(xs.max()); y0,y1=int(ys.min()),int(ys.max())
    # bottom margin: fraction of image below bright bbox (street should occupy this)
    bottom_margin=(im.height-1-y1)/im.height
    return (x1-x0+1)/im.width, im.size, [x0,y0,x1,y1], bottom_margin

frac,size,bbox,bm=measure(PNG)
print('INITIAL frac', round(frac,4), 'bbox', bbox, 'bottom_margin', None if bm is None else round(bm,4))

# load current target from metrics
m=json.loads(METRICS.read_text(encoding='utf-8'))
tgt=list(m['camera']['target'])
# ensure ortho frozen
ortho=ORTHO

need=False
# If bright content reaches near bottom (<2% margin) front is clipped → shift target south (decrease Y)
# Also if bottom_margin is tiny but we want ~8-15% street band visible
if bm is not None and bm < 0.06:
    need=True
    # shift target further south; each 1.0 Y ≈ noticeable framing move
    dy = max(0.8, (0.10 - bm)*12.0)  # aim ~10% bottom margin
    tgt[1] = float(tgt[1]) - dy
    print('NUDGE_TARGET_SOUTH dy', round(dy,3), 'new_tgt', tgt)

az=math.radians(AZ); dep=math.radians(DEPRESS)
cam_loc=[tgt[0]+H_DIST*math.cos(az), tgt[1]+H_DIST*math.sin(az), tgt[2]+H_DIST*math.tan(dep)]

if need:
    apply=f'''# -*- coding: utf-8 -*-
import bpy
from mathutils import Vector
BLEND=r"{BLEND}"
PNG=r"{PNG}"
bpy.ops.wm.open_mainfile(filepath=BLEND)
scene=bpy.context.scene; cam=scene.camera
tgt=Vector({tgt})
cam.location=Vector({cam_loc})
cam.data.ortho_scale={ORTHO}
cam.rotation_euler=(tgt-cam.location).to_track_quat('-Z','Y').to_euler()
scene.render.filepath=PNG
bpy.ops.render.render(write_still=True)
bpy.ops.wm.save_as_mainfile(filepath=BLEND)
print('APPLIED tgt', {tgt}, 'ortho', {ORTHO})
'''
    APPLY.write_text(apply, encoding='utf-8')
    r=subprocess.run([BLENDER,'--background','--factory-startup','--python',str(APPLY)], capture_output=True, text=True)
    print((r.stdout or '')[-600:])
    print((r.stderr or '')[-300:])
    if r.returncode!=0:
        print('BLENDER_FAIL', r.returncode); sys.exit(r.returncode)
    frac,size,bbox,bm=measure(PNG)
    print('AFTER frac', round(frac,4), 'bbox', bbox, 'bottom_margin', round(bm,4) if bm is not None else None)
else:
    print('NO_TARGET_NUDGE needed')
    cam_loc=m['camera']['location']

meta={
  'camera_location':[round(float(v),4) for v in cam_loc],
  'camera_target':[round(float(v),4) for v in tgt],
  'camera_type':'ORTHO',
  'ortho_scale':float(ORTHO),
  'depression_deg_actual':DEPRESS,
  'azimuth_deg':AZ,
  'building_width_frac':round(frac,4),
  'building_bbox':bbox,
  'bottom_margin':None if bm is None else round(bm,4),
  'adjusted':need,
  'ortho_locked':True,
}
META.parent.mkdir(parents=True, exist_ok=True)
META.write_text(json.dumps(meta,ensure_ascii=False,indent=2), encoding='utf-8')
# refresh metrics camera block
m['camera']={
  'location':meta['camera_location'],
  'target':meta['camera_target'],
  'type':'ORTHO',
  'ortho_scale':ORTHO,
  'depression_deg':DEPRESS,
  'azimuth_deg':AZ,
}
METRICS.write_text(json.dumps(m,ensure_ascii=False,indent=2), encoding='utf-8')
print('CAM_META', json.dumps(meta,ensure_ascii=False))
