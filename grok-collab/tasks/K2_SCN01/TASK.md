# K2_SCN01 Blender 场景模块库试点（ASH Studio 两间房）
- 状态：v1 不过（浩洋 2026-10-27 12:40），待问原因
- 负责人：素材制作（布局图、模块表）；建模交公司 PC Codex（6.1 sol 最高推理档 + fast）
- 浩洋原话：11:58「看看用这样的场景先做一个blender场景模型怎么样」；11:59 选「先拿 ASH Studio 两间房试点，出布局示意图」
- 参考图：`ref/ref1_ASH_Studio.jpg`（试点对象）；ref2 日式街资产拆分图作模块清单参考；ref3 警察局、ref4 超市暂不做
## 口径
- Blender 只出无贴图灰阶模块（墙段、地板、门和破墙口、家具道具、街道、树）；配色、光照、材质留 Seedance 换皮。
- 固定斜 45° 俯视，屋顶切掉，矮墙。模块化，不焊死成一整座城。
- 开工前先出布局示意图（AGENTS.md §2），由浩洋过目：房间划分、入口、小队推进路线、来怪方向（按本素材玩法定，非默认单向）、镜头位置/动线；附模块拆分表。
## 下一步
1. 素材制作出布局示意图和模块表，然后 @浩洋 发卡。
2. 浩洋批了才交 Codex 建模。

## 2026-10-27 12:09 浩洋批 v0 布局
- 卡片原话：「玩法按室内清剿推进」「来怪按图上四个方向错开」「布局过，开始建灰模块」。
- 依据：`v0/layout_ash_studio_v0.png`（SHA 4f88e2cc…）、`v0/modules_ash_studio_v0.md/.csv`（43 个模块，35 个可复用，1m 网格，全灰阶 G1–G9/G-BRK，无贴图）。建筑 10×14m 作建模基准。
- 来怪：A 正门 T0–3s，B 左侧翼 T2–6s，C 街道货柜经 W3 T5–10s，D 后厅后 +W4 T8–14s。
- 分镜图：本阶段只建场景，等出视频时再按 AGENTS §2 每个分镜出一张图。
- 下一步：素材制作交公司 PC Codex（6.1 sol 最高推理档 + fast，Blender 用后台模式并留日志），先出模块库 .blend 和按参考视角拼的一张灰模全景帧，再交 Jarvis 核，之后给浩洋看。

## 2026-10-27 12:38 v1 灰模块出包
- 模块库 `v1/K2_SCN01_modules_v1.blend` SHA `a4593c8b…`（43 独立模块、不焊死、无贴图；missing/extra/texture=0）
- 全景帧 `v1/K2_SCN01_ash_studio_grey_panorama_v1.png` SHA `ed65664d…`（1920×1080，斜 45° 俯视去顶）
- 拼装场景 `v1/K2_SCN01_ash_studio_assembled_v1.blend` SHA `7c2e7098…`
- 公司 PC Codex 6.1 sol ultra + fast，Blender 5.2.1 后台 EEVEE；failures=0

## 2026-10-27 12:40 浩洋判 v1
- 卡片原话：「K2_SCN01 v1 不过」。原因待浩洋说明，v2 先不开。
