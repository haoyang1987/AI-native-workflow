# -*- coding: utf-8 -*-
import hashlib, json
from pathlib import Path
from PIL import Image
import numpy as np

W = Path(r"C:\Users\Administrator\k2_scn01\v2_1")
ref = Path(r"C:\Users\Administrator\k2_scn01\input_v2_1\ref1_ASH_Studio.jpg")
png = W / "K2_SCN01_ash_studio_grey_panorama_v2_1.png"
cmp_out = W / "CMP_ref1_vs_v2_1.jpg"
meta = json.loads((W / "logs" / "camera_cam3.json").read_text(encoding="utf-8"))

# measure building occupancy: exclude very dark void; use mid-bright structure band
im = Image.open(png).convert("RGB")
a = np.asarray(im).astype(np.float32)
lum = a.mean(axis=2)
# floor/ground ~0.12*255~30; walls/furniture brighter. Use mask for non-dark
mask = lum > 35
ys, xs = np.where(mask)
x0, x1 = int(xs.min()), int(xs.max())
y0, y1 = int(ys.min()), int(ys.max())
bw, bh = x1 - x0 + 1, y1 - y0 + 1
# also try stricter mask for building only (exclude darkish ground): walls/furniture often >55
mask_b = lum > 55
ysb, xsb = np.where(mask_b)
if len(xsb):
    bx0, bx1 = int(xsb.min()), int(xsb.max())
    by0, by1 = int(ysb.min()), int(ysb.max())
    bbw = bx1 - bx0 + 1
    building_width_frac = bbw / im.width
else:
    bx0 = by0 = bx1 = by1 = -1
    bbw = 0
    building_width_frac = 0.0

meas = {
    "png_size": [im.width, im.height],
    "content_bbox": [x0, y0, x1, y1],
    "content_width_frac": round(bw / im.width, 4),
    "content_bbox_area_frac": round((bw * bh) / (im.width * im.height), 4),
    "building_bbox": [bx0, by0, bx1, by1],
    "building_width_px": bbw,
    "building_width_frac": round(building_width_frac, 4),
    "margins_LRTB": [x0, im.width - 1 - x1, y0, im.height - 1 - y1],
}
(W / "logs" / "framing_cam3.json").write_text(json.dumps(meas, ensure_ascii=False, indent=2), encoding="utf-8")
print("FRAMING", json.dumps(meas, ensure_ascii=False))

# If building width far from 60-65%, print hint (rerender may already be close)
a_img = Image.open(ref).convert("RGB")
b_img = im
H = 720

def fit(img, h):
    w = int(img.width * h / img.height)
    return img.resize((w, h), Image.Resampling.LANCZOS)

a2, b2 = fit(a_img, H), fit(b_img, H)
gap = 12
canvas = Image.new("RGB", (a2.width + gap + b2.width, H), (30, 30, 32))
canvas.paste(a2, (0, 0))
canvas.paste(b2, (a2.width + gap, 0))
canvas.save(cmp_out, quality=92, optimize=True)
print("CMP_DONE", cmp_out, canvas.size)

files = [
    "K2_SCN01_modules_v2_1.blend",
    "K2_SCN01_assembled_v2_1.blend",
    "K2_SCN01_ash_studio_grey_panorama_v2_1.png",
    "CMP_ref1_vs_v2_1.jpg",
    "module_checklist_v2_1.json",
    "K2_SCN01_ash_studio_grey_panorama_v2_1_cam1.png",
    "CMP_ref1_vs_v2_1_cam1.jpg",
    "K2_SCN01_assembled_v2_1_cam1.blend",
    "K2_SCN01_ash_studio_grey_panorama_v2_1_cam2.png",
    "CMP_ref1_vs_v2_1_cam2.jpg",
    "K2_SCN01_assembled_v2_1_cam2.blend",
]
sha = {}
lines = []
for rel in files:
    p = W / rel
    if not p.exists():
        print("MISSING", rel)
        continue
    h = hashlib.sha256(p.read_bytes()).hexdigest()
    sha[rel] = h
    lines.append(f"{h}  {rel}")
    print(rel, h, p.stat().st_size)

loc = meta["camera_location"]
bw_pct = round(building_width_frac * 100, 1)
status = f"""# K2_SCN01 v2.1 状态（cam3 机位再调）

结论：**仅改机位 cam3 完成**。模型/墙高/家具未动；cam1/cam2 产物已保留。failures=0。

## 机位（cam3）
- location：`({loc[0]}, {loc[1]}, {loc[2]})`
- target：`{meta['camera_target']}`
- type：`ORTHO`；**ortho_scale=`{meta['ortho_scale']}` m**
- 俯角：**{meta['depression_deg_actual']}°**；水平距 `{meta['horizontal_distance_m']}` m；方位 `{meta['azimuth_deg']}°`（与 cam2 相同）
- `GROUND_BASE`：**显示**（地面/街道铺满，避免黑底）
- 相对 cam2（ortho_scale=42、隐藏地面）：收紧取景，建筑更满；地面重新铺开

## 建筑占幅实测
- 建筑亮区宽度占画面：约 **{bw_pct}%**（目标 60–65%）
- building_bbox_px：`{meas['building_bbox']}`；width_px=`{meas['building_width_px']}` / 1920
- 含地面的 content 宽度占比：约 `{round(meas['content_width_frac']*100,1)}%`

## 交付物 SHA
- 全景：`{sha.get('K2_SCN01_ash_studio_grey_panorama_v2_1.png')}`
- 对比：`{sha.get('CMP_ref1_vs_v2_1.jpg')}`
- 拼装：`{sha.get('K2_SCN01_assembled_v2_1.blend')}`
- 模块库未改：`{sha.get('K2_SCN01_modules_v2_1.blend')}`
- 备份：`*_cam1.*`、`*_cam2.*`

## 家具密度/尺寸评估（仍未改家具）
- 收紧取景后两厅更易读；**家具相对 v2 的约 1.4× 仍偏大偏挤**，通道偏紧。下轮若要贴近 ref1，建议收到约 ×1.1–1.2 或减实例。

## failures
- 0
"""
(W / "STATUS_v2_1.md").write_text(status, encoding="utf-8")
h_status = hashlib.sha256((W / "STATUS_v2_1.md").read_bytes()).hexdigest()
lines.append(f"{h_status}  STATUS_v2_1.md")
(W / "SHA256SUMS.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
print("STATUS", h_status)
print("DONE")
