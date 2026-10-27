# -*- coding: utf-8 -*-
import hashlib, json, os
from pathlib import Path
W = Path(r"C:\Users\Administrator\k2_scn01\v2_1")
files = [
    "K2_SCN01_modules_v2_1.blend",
    "K2_SCN01_assembled_v2_1.blend",
    "K2_SCN01_ash_studio_grey_panorama_v2_1.png",
    "CMP_ref1_vs_v2_1.jpg",
    "module_checklist_v2_1.json",
]
lines=[]
sha={}
for rel in files:
    p=W/rel
    h=hashlib.sha256(p.read_bytes()).hexdigest(); sha[rel]=h
    lines.append(f"{h}  {rel}")
    print(rel, h, p.stat().st_size)
cl=json.loads((W/"module_checklist_v2_1.json").read_text(encoding="utf-8"))
status = f"""# K2_SCN01 v2.1 状态

结论：**完成交付**（Jarvis 内审点：矮切墙 / 家具再放大填满 / 机位靠拢 ref1）。模块数 {cl.get('module_count',43)}/43；failures=0。未改 TASK.md；无贴图/视频/分镜/发布。

## 交付物
- 模块库：`K2_SCN01_modules_v2_1.blend` SHA `{sha['K2_SCN01_modules_v2_1.blend']}`
- 拼装：`K2_SCN01_assembled_v2_1.blend` SHA `{sha['K2_SCN01_assembled_v2_1.blend']}`
- 全景：`K2_SCN01_ash_studio_grey_panorama_v2_1.png` SHA `{sha['K2_SCN01_ash_studio_grey_panorama_v2_1.png']}`
- 对比：`CMP_ref1_vs_v2_1.jpg` SHA `{sha['CMP_ref1_vs_v2_1.jpg']}`（左 ref1 / 右 v2.1）

## 比例与布局
- 布局：与 v1/v2 相同（R1/R2/R1a、E1/E2/B1、街道）。
- 墙高 cutaway：**约 1.2m**；墙厚：**约 0.5m** + Bevel≈0.09m。门框/破墙框截断在切墙高度；窗为矮墙豁口+低窗扇。
- 门窗与家具相对 v2：**约 ×1.4**（块面/腿框同步加粗）。
- 密度：R1 前台（DESK_EXEC 复用作接待台）+ 多工位/文件柜；R1a 补桌椅；R2 双沙发+多书架/写字台/柜。**无新增模块类型**（new_module_types=[]），前台用现有 DESK_EXEC 组合实现。

## 机位
- location ≈ `(13.5, -3.2, 12.8)`；target ≈ `(5.0, 7.2, 0.45)`；lens=`40mm`；EEVEE 1920×1080。
- 相对 v2 `(24,-24,22)/48mm`：更近、俯角更大，两厅占画面主体，外景压缩。

## 渲染/日志
- Blender 5.2.1 后台 `--background --factory-startup`
- logs/blender_build_modules.log、logs/blender_render_panorama.log

## failures
- 0

## 与 ref1 仍有的差距（如实）
- 仍为纯灰阶块面，无 ref1 的材质色、灯牌发光、血迹/脚印贴花、霓虹字。
- 家具造型为几何占位，细节（显示器屏内容、沙发软垫褶皱、书架书本）未做到 ref1 精细度。
- 破墙口与门头装饰仍偏简化；街道侧仍有少量外景模块（已被机位裁切）。
- 光照为三盏 Area 灯近似，不如 ref1 的体积光与氛围对比。
"""
(W/"STATUS_v2_1.md").write_text(status, encoding="utf-8")
h_status=hashlib.sha256((W/"STATUS_v2_1.md").read_bytes()).hexdigest()
lines.append(f"{h_status}  STATUS_v2_1.md")
(W/"SHA256SUMS.txt").write_text("\n".join(lines)+"\n", encoding="utf-8")
print("STATUS_WRITTEN", h_status)
print("SHA256SUMS_WRITTEN")
