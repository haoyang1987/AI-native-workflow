# -*- coding: utf-8 -*-
"""System-Python camera adjust: measure PNG width, optionally re-render via Blender."""
import json, math, os, subprocess, sys
from pathlib import Path

try:
    from PIL import Image
    import numpy as np
except ImportError:
    print('NEED_PIL'); sys.exit(2)

W=Path(r'C:\Users\Administrator\k2_scn01\v2_2')
BLEND=W/'K2_SCN01_assembled_v2_2.blend'
PNG=W/'K2_SCN01_ash_studio_grey_panorama_v2_2.png'
META=W/'logs'/'camera_v2_2.json'
BLENDER=r'C:\Program Files\Blender Foundation\Blender 5.2\blender.exe'
APPLY=W/'scripts'/'_apply_cam_v2_2.py'

def measure(path):
    im=Image.open(path).convert('RGB'); arr=np.asarray(im).astype(np.float32)
    lum=arr.mean(2); mask=lum>180
    ys,xs=np.where(mask)
    if len(xs)==0: return 0.0, im.size, None
    x0,x1=int(xs.min()),int(xs.max()); y0,y1=int(ys.min()),int(ys.max())
    return (x1-x0+1)/im.width, im.size, [x0,y0,x1,y1]

frac,size,bbox=measure(PNG)
print('INITIAL_BUILDING_WIDTH_FRAC', round(frac,4), 'bbox', bbox)
target=0.625
# default from assemble
cur_ortho=29.0
AZ=-20.0; DEPRESS=55.0; H_DIST=40.0
tgt=[5.0,7.0,0.45]
need=False
new_ortho=cur_ortho
off=0.0
if bbox:
    mid=(bbox[0]+bbox[2])/2.0
    off=(mid-size[0]/2)/size[0]
    print('CENTER_OFF', round(off,4))
    if abs(off)>0.04:
        need=True
        tgt=[5.0-off*5.0, 7.0-off*1.5, 0.45]
if frac<0.58 or frac>0.67:
    need=True
    if frac>0.05:
        new_ortho=max(22.0, min(38.0, cur_ortho*frac/target))

az=math.radians(AZ); dep=math.radians(DEPRESS)
cam_loc=[tgt[0]+H_DIST*math.cos(az), tgt[1]+H_DIST*math.sin(az), tgt[2]+H_DIST*math.tan(dep)]

if need:
    apply=f'''# -*- coding: utf-8 -*-
import bpy, math
from mathutils import Vector
BLEND=r"{BLEND}"
PNG=r"{PNG}"
bpy.ops.wm.open_mainfile(filepath=BLEND)
scene=bpy.context.scene; cam=scene.camera
tgt=Vector({tgt})
cam.location=Vector({cam_loc})
cam.data.ortho_scale={new_ortho}
cam.rotation_euler=(tgt-cam.location).to_track_quat('-Z','Y').to_euler()
scene.render.filepath=PNG
bpy.ops.render.render(write_still=True)
bpy.ops.wm.save_as_mainfile(filepath=BLEND)
print('APPLIED ortho', {new_ortho}, 'tgt', {tgt})
'''
    APPLY.write_text(apply, encoding='utf-8')
    r=subprocess.run([BLENDER,'--background','--factory-startup','--python',str(APPLY)], capture_output=True, text=True)
    print(r.stdout[-800:] if r.stdout else '')
    print(r.stderr[-400:] if r.stderr else '')
    if r.returncode!=0:
        print('BLENDER_FAIL', r.returncode); sys.exit(r.returncode)
    frac2,size2,bbox2=measure(PNG)
    print('ADJUSTED_ORTHO', cur_ortho, '->', new_ortho, 'frac', round(frac,4), '->', round(frac2,4), 'bbox', bbox2)
    frac,bbox=frac2,bbox2
    # recompute cam_loc if we used new tgt
else:
    print('NO_SCALE_ADJUST needed')
    # still need cam meta from assemble layout_metrics
    try:
        m=json.loads((W/'layout_metrics_v2_2.json').read_text(encoding='utf-8'))
        cam_loc=m['camera']['location']
        new_ortho=m['camera']['ortho_scale']
        tgt=m['camera']['target']
    except Exception as e:
        print('metrics fallback', e)

meta={
  'camera_location':[round(float(v),4) for v in cam_loc],
  'camera_target':[round(float(v),4) for v in tgt],
  'camera_type':'ORTHO',
  'ortho_scale':float(new_ortho),
  'depression_deg_actual':DEPRESS,
  'azimuth_deg':AZ,
  'building_width_frac':round(frac,4),
  'building_bbox':bbox,
  'adjusted':need,
  'initial_ortho_scale':cur_ortho,
  'center_off':round(off,4),
}
META.parent.mkdir(parents=True, exist_ok=True)
META.write_text(json.dumps(meta,ensure_ascii=False,indent=2), encoding='utf-8')
print('CAM_META', json.dumps(meta,ensure_ascii=False))
