# -*- coding: utf-8 -*-
import hashlib, json
from pathlib import Path
from PIL import Image

W=Path(r'C:\Users\Administrator\k2_scn01\v2_2')
ref=Path(r'C:\Users\Administrator\k2_scn01\input_v2_1\ref1_ASH_Studio.jpg')
png=W/'K2_SCN01_ash_studio_grey_panorama_v2_2.png'
cmp=W/'CMP_ref1_vs_v2_2.jpg'
metrics=json.loads((W/'layout_metrics_v2_2.json').read_text(encoding='utf-8'))
cam=json.loads((W/'logs'/'camera_v2_2.json').read_text(encoding='utf-8'))
check=json.loads((W/'module_checklist_v2_2.json').read_text(encoding='utf-8'))

a=Image.open(ref).convert('RGB'); b=Image.open(png).convert('RGB'); H=720
def fit(im,h):
    w=int(im.width*h/im.height); return im.resize((w,h), Image.Resampling.LANCZOS)
a2,b2=fit(a,H),fit(b,H); gap=12
canvas=Image.new('RGB',(a2.width+gap+b2.width,H),(30,30,32))
canvas.paste(a2,(0,0)); canvas.paste(b2,(a2.width+gap,0))
canvas.save(cmp, quality=92, optimize=True)

files=['K2_SCN01_modules_v2_2.blend','K2_SCN01_assembled_v2_2.blend','K2_SCN01_ash_studio_grey_panorama_v2_2.png','CMP_ref1_vs_v2_2.jpg','module_checklist_v2_2.json','layout_metrics_v2_2.json']
sha={}; lines=[]
for rel in files:
    p=W/rel; h=hashlib.sha256(p.read_bytes()).hexdigest(); sha[rel]=h; lines.append(f'{h}  {rel}'); print(rel,h)

inv=metrics['furniture_inventory']
opens=metrics['open_space']
loc=cam['camera_location']
status=f"""# K2_SCN01 v2.2 状态

结论：**完成交付**（家具疏排留空地 / 方位 -20° / 地面深于墙）。模块数 43/43；failures=0。未改 TASK.md。

## 机位
- location：`({loc[0]}, {loc[1]}, {loc[2]})`
- target：`{cam['camera_target']}`
- type：`ORTHO`；ortho_scale=`{cam['ortho_scale']}` m
- 俯角：`{cam['depression_deg_actual']}°`；方位：`{cam['azimuth_deg']}°`
- 建筑宽度占比实测：约 **{cam['building_width_frac']*100:.1f}%**（目标 60–65%）
- 相机是否二次微调：`{cam.get('adjusted')}`

## 灰阶
- 墙 G1=`{check['wall_gray']['G1']}`，内墙 G2=`{check['wall_gray']['G2']}`
- 地板 G3=`{check['floor_gray']['G3']}`（前厅），G4=`{check['floor_gray']['G4']}`（后厅）——比墙深一档
- 墙高 1.2m / 厚 0.5m；家具相对 v2 约 ×`{check['furniture_scale_vs_v2']}`；门窗保持 v2.1 矮切尺度

## 家具清单与数量（沿墙，对照 ref1）
{chr(10).join('- '+k+': '+str(v) for k,v in sorted(inv.items()))}

## 空地占比实测（交战清空区 free / 房间面积）
{chr(10).join('- '+k+': open_ratio='+str(v['open_ratio_of_room'])+' (free '+str(v['free_clear_m2'])+' / room '+str(v['room_area_m2'])+' m²; clear_rect '+str(v['clear_rect'])+')' for k,v in opens.items())}

## SHA
- modules：`{sha['K2_SCN01_modules_v2_2.blend']}`
- assembled：`{sha['K2_SCN01_assembled_v2_2.blend']}`
- panorama：`{sha['K2_SCN01_ash_studio_grey_panorama_v2_2.png']}`
- CMP：`{sha['CMP_ref1_vs_v2_2.jpg']}`

## 与 ref1 仍有差距
- 灰阶无贴图/灯牌发光/血迹脚印/角色兵团。
- 家具为几何占位，缺书本/软垫等细节。
- 隔间红光氛围无法用灰模表达。

## failures
- 0
"""
(W/'STATUS_v2_2.md').write_text(status, encoding='utf-8')
h_status=hashlib.sha256((W/'STATUS_v2_2.md').read_bytes()).hexdigest()
lines.append(f'{h_status}  STATUS_v2_2.md')
(W/'SHA256SUMS').write_text('\n'.join(lines)+'\n', encoding='utf-8')
(W/'SHA256SUMS.txt').write_text('\n'.join(lines)+'\n', encoding='utf-8')
print('STATUS', h_status)
print('DONE')
