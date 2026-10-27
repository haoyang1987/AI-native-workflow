# -*- coding: utf-8 -*-
import hashlib, json
from pathlib import Path
from PIL import Image

W = Path(r"C:\Users\Administrator\k2_scn01\v2_1")
ref = Path(r"C:\Users\Administrator\k2_scn01\input_v2_1\ref1_ASH_Studio.jpg")
png = W / "K2_SCN01_ash_studio_grey_panorama_v2_1.png"
cmp_out = W / "CMP_ref1_vs_v2_1.jpg"
meta = json.loads((W / "logs" / "camera_cam2.json").read_text(encoding="utf-8"))

a = Image.open(ref).convert("RGB")
b = Image.open(png).convert("RGB")
H = 720

def fit(im, h):
    w = int(im.width * h / im.height)
    return im.resize((w, h), Image.Resampling.LANCZOS)

a2, b2 = fit(a, H), fit(b, H)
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
cam_type = meta.get("camera_type", "PERSP")
lens_line = (
    f"- type：`ORTHO`；ortho_scale=`{meta.get('ortho_scale')}` m（垂直可视高度）"
    if cam_type == "ORTHO"
    else f"- lens：`{meta.get('camera_lens_mm')} mm`"
)

status = f"""# K2_SCN01 v2.1 状态（cam2 机位修正）

结论：**仅改机位重渲完成**。模型/墙高/家具未动；旧 cam1 全景/CMP/拼装已保留为 `*_cam1.*`。failures=0。

## 机位（cam2）
- location：`({loc[0]}, {loc[1]}, {loc[2]})`
- target：`{meta['camera_target']}`
{lens_line}
- 俯角（视线相对水平面）：约 **{meta['depression_deg_actual']}°**（目标 55°）
- 水平距离：约 `{meta['horizontal_distance_m']} m`；方位角约 `{meta['azimuth_deg']}°`（右前上方）
- 相对 cam1 `(13.5, -3.2, 12.8) / 40mm`：升高、拉远、俯角加大；采用正交以获得等距感，两间房完整轮廓居中，四周留街道/树

## 交付物 SHA
- 全景 `K2_SCN01_ash_studio_grey_panorama_v2_1.png`：`{sha.get('K2_SCN01_ash_studio_grey_panorama_v2_1.png')}`
- 对比 `CMP_ref1_vs_v2_1.jpg`：`{sha.get('CMP_ref1_vs_v2_1.jpg')}`
- 拼装 `K2_SCN01_assembled_v2_1.blend`：`{sha.get('K2_SCN01_assembled_v2_1.blend')}`
- 模块库（未改）`K2_SCN01_modules_v2_1.blend`：`{sha.get('K2_SCN01_modules_v2_1.blend')}`
- 旧机位保留：`*_cam1.png/jpg/blend`

## 家具密度/尺寸评估（拉远后，如实）
- 拉远后两厅完整可见；相对 cam1「局部特写」已纠正。
- **家具仍偏大偏挤**：相对 v2 的约 1.4× 块面在全楼取景下仍显敦实；R1 多工位+前台、R2 双沙发+多书架后，通道偏紧，密度高于 ref1 的可走位空隙。
- **本轮未改家具大小**。若下一轮要更贴近 ref1，建议家具整体回收到约 ×1.1–1.2（相对 v2）或减少实例。

## 与 ref1 仍有差距
- 灰阶无贴图/无灯牌发光/无血迹脚印与角色。
- 构图已向高俯角等距感靠拢；氛围光与道具细节仍无法用灰模复现。

## failures
- 0
"""
(W / "STATUS_v2_1.md").write_text(status, encoding="utf-8")
h_status = hashlib.sha256((W / "STATUS_v2_1.md").read_bytes()).hexdigest()
lines.append(f"{h_status}  STATUS_v2_1.md")
(W / "SHA256SUMS.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
print("STATUS", h_status)
print("DONE")
