# K2_SCN01 v3e r4 STATUS

## 结论
failures=0

## Codex
- 2026-10-27 18:38 Asia/Shanghai r4 try=1 probe capacity=0
- 构建未交 Codex 改脚本；按既定脚本在 BJQJPC-0853 用 Blender 5.2.1 `--background --factory-startup` 跑 assemble+finalize（logs/blender_assemble_r4b.log）

## 交付 SHA（完整）
| K2_SCN01_modules_v3e.blend | a5101cad55a0b3f8e3fdf672c7d80d56f3c462bb4e97f58d20d4eb340df7175d |
| K2_SCN01_assembled_v3e.blend | 288f2e0f52bcf9e927a81f4bd9eaf93f2dcef8bb35af18cc60a895fe069bf66b |
| K2_SCN01_street_grey_panorama_v3e.png | 4042cb5da5f1f18f667c46a6835695beb8c8d82d44a8e53ee010b35eb8d51336 |
| CMP_layout_vs_panorama_v3e.png | 7a129619fe5f2542391ef46885c63120bf7cf1e9096388dfc9de68ce663df995 |
| K2_SCN01_closeup_police_v3e.png | fbfef620831244aaed2734e9de0283bcf0b4699f9623a8fffa6332e585a2077b |
| K2_SCN01_closeup_warehouse_v3e.png | 632044fc75a1c820fcc6e35c7f1a9afd93c01a2292e21faf0e3e2990b2f719b1 |
| K2_SCN01_closeup_clinic_v3e.png | e7e72ab5c3db786bc20e532d04834a5965327c3359eff5b8feb3c0131546a21f |
| module_checklist_v3e.json | 1e0b0c59281aa0f9789ff8b90108871ecd14eeb2599e48f17204f0890a09598e |
| layout_metrics_v3e.json | dc817f2384837643c685a8f7db0dc28ccb67abd686ce25d0682846047af0cf04 |

## 路径
- PC: `C:\Users\Administrator\k2_scn01\v3e_build\`
- Box: `/workspace/tasks/K2_SCN01/v3e_build/`
- r3 备份: `v3e_build/_r3/`

## 镜头
### 全景
- 55° / -20°
- target=[17.0, 15.0, 0.5] ortho_scale=56.0 H_DIST=54.0
- resolution=1600×1290（贴合外接框，比竖屏 1080×1920 留黑更少；fill≈49% vs r3≈31%）

### 近景（各 1080×1080）
- 警局: target=[9.0,23.0,0.6] ortho=25.5 55°/-20°
- 仓库: target=[31.0,12.0,0.6] ortho=25.5 55°/-20°
- 诊所: target=[5.0,7.0,0.6] ortho=25.5 55°/-20°

## 材质分层
- 室内地板冻结 G3/G4 = 0.38/0.30；墙 1.2×0.5 @0.78/0.66
- 人行道 0.52（挖建筑洞）；院子 0.46；车行道 ≈0.16
- 仓库南侧旧弯道下探已去掉（BEND 改走北侧）

## 像素自审
- 边距 L91 R96 T66 B87 均≥40；outer40 wall=0
- 全灰；三近景家具语言不同（办公桌柜 / 货架箱垛 / 沙发候诊）

## 偏差 / 剩余
- 折线弯道、路缘弯折处略厚（本次不改）
- 近景/全景里仍可能有少量短车道虚线观感
- 布尔挖洞边缘偶发不齐
