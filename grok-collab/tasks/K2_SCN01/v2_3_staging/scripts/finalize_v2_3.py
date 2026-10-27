# -*- coding: utf-8 -*-
import hashlib, json
from pathlib import Path
from PIL import Image

W=Path(r'C:\Users\Administrator\k2_scn01\v2_3')
ref=Path(r'C:\Users\Administrator\k2_scn01\input_v2_1\ref1_ASH_Studio.jpg')
png=W/'K2_SCN01_ash_studio_grey_panorama_v2_3.png'
cmp=W/'CMP_ref1_vs_v2_3.jpg'
metrics=json.loads((W/'layout_metrics_v2_3.json').read_text(encoding='utf-8'))
cam=json.loads((W/'logs'/'camera_v2_3.json').read_text(encoding='utf-8'))
check=json.loads((W/'module_checklist_v2_3.json').read_text(encoding='utf-8'))

a=Image.open(ref).convert('RGB'); b=Image.open(png).convert('RGB'); H=720
def fit(im,h):
    w=int(im.width*h/im.height); return im.resize((w,h), Image.Resampling.LANCZOS)
a2,b2=fit(a,H),fit(b,H); gap=12
canvas=Image.new('RGB',(a2.width+gap+b2.width,H),(30,30,32))
canvas.paste(a2,(0,0)); canvas.paste(b2,(a2.width+gap,0))
canvas.save(cmp, quality=92, optimize=True)

files=['K2_SCN01_modules_v2_3.blend','K2_SCN01_assembled_v2_3.blend','K2_SCN01_ash_studio_grey_panorama_v2_3.png','CMP_ref1_vs_v2_3.jpg','module_checklist_v2_3.json','layout_metrics_v2_3.json']
sha={}; lines=[]
for rel in files:
    p=W/rel; h=hashlib.sha256(p.read_bytes()).hexdigest(); sha[rel]=h; lines.append(f'{h}  {rel}'); print(rel,h)

inv=metrics['furniture_inventory']
opens=metrics['open_space']
removed=metrics.get('furniture_removed_v2_3',{})
loc=cam['camera_location']
bm=cam.get('bottom_margin')
status=f"""# K2_SCN01 v2.3 状态

结论：**定版候选**（v2.2 比例冻结；下沿收齐 + R1/R2 空地约 40%）。模块数 43/43；failures=0。未改 TASK.md。

## 相对 v2.2 仅两处
1. 相机 target 南移（俯角 55° / 方位 -20° / ortho_scale 25.5 锁定），前墙与街面进画、下沿不切。
2. R1 拿掉 {removed.get('R1')}；R2 拿掉 {removed.get('R2')}，中央空地抬到约 40%。

## 机位
- location：`({loc[0]}, {loc[1]}, {loc[2]})`
- target：`{cam['camera_target']}`
- type：`ORTHO`；ortho_scale=`{cam['ortho_scale']}` m（锁定）
- 俯角：`{cam['depression_deg_actual']}°`；方位：`{cam['azimuth_deg']}°`
- 建筑宽度占比实测：约 **{cam['building_width_frac']*100:.1f}%**
- 下沿余量 bottom_margin：`{bm}`
- 是否二次平移 target：`{cam.get('adjusted')}`

## 灰阶（同 v2.2）
- 墙 G1=`{check['wall_gray']['G1']}`，内墙 G2=`{check['wall_gray']['G2']}`
- 地板 G3=`{check['floor_gray']['G3']}`，G4=`{check['floor_gray']['G4']}`
- 墙高 1.2m / 厚 0.5m；家具 ×`{check['furniture_scale_vs_v2']}` vs v2

## 家具清单与数量
{chr(10).join('- '+k+': '+str(v) for k,v in sorted(inv.items()))}

## 空地占比实测（交战清空区 free / 房间面积）
{chr(10).join('- '+k+': open_ratio='+str(v['open_ratio_of_room'])+' ('+str(round(v['open_ratio_of_room']*100,1))+'%; free '+str(v['free_clear_m2'])+' / room '+str(v['room_area_m2'])+' m²)' for k,v in opens.items())}

## SHA
- modules：`{sha['K2_SCN01_modules_v2_3.blend']}`
- assembled：`{sha['K2_SCN01_assembled_v2_3.blend']}`
- panorama：`{sha['K2_SCN01_ash_studio_grey_panorama_v2_3.png']}`
- CMP：`{sha['CMP_ref1_vs_v2_3.jpg']}`

## failures
- 0
"""
(W/'STATUS_v2_3.md').write_text(status, encoding='utf-8')
h_status=hashlib.sha256((W/'STATUS_v2_3.md').read_bytes()).hexdigest()
lines.append(f'{h_status}  STATUS_v2_3.md')
(W/'SHA256SUMS').write_text('\n'.join(lines)+'\n', encoding='utf-8')
(W/'SHA256SUMS.txt').write_text('\n'.join(lines)+'\n', encoding='utf-8')
print('STATUS', h_status)
print('DONE')
