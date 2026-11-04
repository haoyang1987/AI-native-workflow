# K2_SCN01 v3e r9 规划状态

## 本轮完成

- 只读核对 r8 全景、v3e 布局/动线/模块表、r8 室内与外轮廓验证 JSON，以及 ref5 参考图。
- 生成 `CMP_r8_vs_r9plan.png`：左侧保留 r8 全景原图；右侧复用同一张 r8 全景并叠加 r9 规划编号、路线/波次、四栋“内景不动”框；底部放 ref5 六块局部裁切、人物/建筑比例表、灰棕白盒色板和冻结项。
- 规划新增元素：民房、咖啡馆遮阳伞、围栏公园、车辆、路灯、人物尺度占位、灰棕白盒配色；本轮替换项为“无”。
- 生成 `PLAN_r9.md`，写明位置锚点、数量、尺度、对动线无影响的理由、冻结项和后续建模顺序。
- 生成辅助脚本 `make_cmp_r9plan.py` 与 `ref5_crops/` 下六张裁切图。
- 返修并重新生成对照图：左右栏位使用同一 `fit` 变换和同尺寸图像，右栏不再向右平移；②/③标签改为空白处引线标注；新增 `validate_cmp_r9plan.py` 做几何 bbox 自检，并生成 1800/1600 宽预览。

## 源文件与 SHA256

以下哈希在本轮读取时实测；源目录均未写入。

| 源文件 | SHA256 |
|---|---|
| `v3e_build/K2_SCN01_street_grey_panorama_v3e.png` | `89947fb4d95fc3915fdf6dcfbe79899dd2925c967bf1ed8d8f6ecd70ea6d9523` |
| `v3e_build/CMP_layout_vs_panorama_v3e.png` | `690cf4fc9b565236f0260acf2b421b24a627aa897daf98641f48a60aebda399c` |
| `v3e_build/K2_SCN01_assembled_v3e.blend` | `448c369dd9610d8950f968db2c6c6d7a745bc1b7ae3cc7d2d352edebb7022c0b` |
| `v3e_build/K2_SCN01_modules_v3e.blend` | `a5101cad55a0b3f8e3fdf672c7d80d56f3c462bb4e97f58d20d4eb340df7175d` |
| `v3e_build/layout_metrics_v3e.json` | `5fb9a35033ef32de07e4810edf3f99ad80493b1ec378c34587bc7deff89c8e2d` |
| `v3e_build/r8_verification.json` | `68101cbd3b7b4e4d6456b20b3dee290eed2456e3cee0cef4aeaa39e2c767c22a` |
| `v3e_build/STATUS.md` | `3c352cb1780574bfcd3b5349d6b170e2f71b33732bb667ad38f4446a09d2a47c` |
| `input_v3e/LAYOUT_street_v3e.png` | `97026150efcb553791410756aded63c067794d42e6cbcfbabedae158807051a2` |
| `input_v3e/FLOW_v3e.png` | `0f2b587c54e10b27cb34059b43cf54331054a32c9683e1e85121a373eaa466b3` |
| `input_v3e/MODULES_street_v3e.csv` | `56e76c7f9abdc17ef9cd34892e3fa9a47fd6d0b9dcca7934162dabf2c90a23e9` |
| `input_v3e/MODULES_street_v3e.md` | `ffa820d74b63bb4f43bd0be9bd803a63a15955c2fab701594ac1c893ef8cf4a8` |
| `ref/ref5_suburban_street_greybox.png` | `736662a85e6d57bceecb02e7bb37c0ac062a4ef77fe81ebf47fe465baec23c90` |

> 注：上表 `LAYOUT_street_v3e.png` 的 SHA 将在最终 `SHA256SUMS` 中以实测值为准。

## Blender / 写入边界

- 本轮**未运行 Blender**，因此没有 Blender 命令和日志；不需要读取 blend 内对象坐标，规划锚点来自 `layout_metrics_v3e.json`、`r8_verification.json` 和只读脚本审计结果。
- 没有保存、覆盖或写入 `v3e_build` 的任何文件；没有安装软件或 Python 包；没有触碰 `D:\K2_AssetLib\_src`、`_UE原始`、`D:\k2_unpack`、`k2_005a01`、`playable_k2` 或其他任务进程。

## 返修自检证据

### r9 plan 排版返修 2（20:44）

- 保持 r8 右栏底图和六格真实裁切内容不变，只放大右栏地图标注并重排标签。
- 内景框、进出点、A/B/C/D 标签和①–⑦元素标签统一使用 `34–44px` 字号，并增加深色半透明底衬；②/③继续用引线避开图标和长椅。

- 执行命令：`python make_cmp_r9plan.py`；`python validate_cmp_r9plan.py`。
- 自检结果：`CMP=(3600,2280)`；左右底图尺寸均为 `1513×1220`；右栏底图 bbox `(1766,145)–(3279,1365)` 完全位于右栏 `(1700,145)–(3345,1365)`；47 个右栏标注几何 bbox 均在画布内；7 个新增对象 bbox 均不与四栋内景框相交。
- 已打开 `logs/CMP_r9plan_1600w.png`（`1600×1013`）复核：右栏外围墙完整可见，无左侧大面积空黑；底部编号标签与说明分开；正文和新增/替换单行可读。
- `validate_cmp_r9plan.py` 额外检查六个裁切格尺寸 `320×190` 且黑像素占比均为 `0.0`（阈值 `<5%`），并确认 47 个右栏标注 bbox 均在所属栏内。
- 文字自检：右栏所有标题、内景、进出点、波次和元素标签字体大小均 `≥34px`；文字 bbox 两两不相交。
- ref5 裁切已调整：①民房避开金币 HUD；④为蓝色面包车+轿车；⑤为路灯+人物同框；⑥为 HELP 小兵+路灯/围栏同框。

## 自审结论

- 对照图尺寸为 `3600×2280`，左/右均以 r8 全景为底；右图只增加规划线框、编号和占位图标。
- 右图路线层明确保留 v3e 的安全线/高危线与 A/B/C/D 虚线波次，并标出⑩进场、⑪西巷撤离、⑫东撤离。
- 警局、仓库、诊所、主屋均以绿色框标注“内景不动”，新元素规划在街边、空地、院子、路缘，不进入四栋室内 slab。
- ref5 裁切覆盖民房、咖啡伞、围栏公园、车辆、路灯、人物；比例表明确 ref5 是视觉观测，r9 采用值以 r8 门洞/人物基准回标。
- 已修正草稿中内景框实色遮挡和右上标签贴边问题；新增/替换说明固定为“新增：…；替换：无”。
- 以 `v3e_build/SHA256SUMS` 对照复核 18 个基线文件，`bad=[]`；其中 `K2_SCN01_assembled_v3e.blend` 仍为 `448c369dd9610d8950f968db2c6c6d7a745bc1b7ae3cc7d2d352edebb7022c0b`。

## 偏差与待办

- 规划阶段没有把新增物写入 Blender，因此世界坐标仍是可审阅锚点，不是最终对象坐标；下一环需要在独立工作目录建模并重新做净距/门洞/路线验证。
- ref5 没有真实世界单位，表中比例属于视觉观测与 r8 体系换算建议，不宣称已完成几何验证。
- 若 `YARD_NORTH` 的实际可用宽度不足，先缩小公园/民房占地或减少车辆，不能移动冻结路线、进出点和四栋内景。
