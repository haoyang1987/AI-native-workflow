# K2_SCN01 v3e 街区灰模 STATUS

## 结论
failures=0 PASS

## 执行说明
- 已按要求交公司 PC Codex（gpt-6.1-sol / ultra / fast）。attempt 1 报 **Selected model is at capacity**。
- 按任务卡「如果实在用不了 Codex，退回在 PC 上直接跑 Blender」：停止满载重试循环，改用预置脚本 `run_direct_v3e.cmd` / PowerShell 直跑 Blender 5.2.1 `--background --factory-startup`。
- Codex 路径实际可用为 `OpenAI.Codex_26.1021.3705.0`（任务卡写的 26.1013.4894.0 不在本机）。

## 交付（box `/workspace/tasks/K2_SCN01/v3e_build/` 与 PC `C:\Users\Administrator\k2_scn01\v3e_build\`）
| 文件 | SHA256 |
|------|--------|
| K2_SCN01_modules_v3e.blend | ff9e3c711eb9e85a173daac825623671ce4d036dc89ffac393518206a683a022 |
| K2_SCN01_assembled_v3e.blend | 9c591b7cbfb4d37d921f7a1da54ce0e1d46506c9efc9a7f3a5125f10cc9271c9 |
| K2_SCN01_street_grey_panorama_v3e.png | b6baec55d00e03b72318302c503304b3d3f166ac3c2003d213f1ca7a84e41690 |
| CMP_layout_vs_panorama_v3e.png | 790e292a96ee4ec9778160c265d88994ce4ce34bf0e0a87b21d8822d1cb6af8c |
| module_checklist_v3e.json | 7d1035ddbe4694b38e273192a3140ccffd38dd6af57a6d7092a61ebaf4d58d39 |
| layout_metrics_v3e.json | 0804b2cbb098e0579451ba704eaf5d887fa3a231bc0ae748279a6b737e7dd13f |

## 参数
- 灰阶：墙 G1/G2=0.78/0.66，地 G3/G4=0.38/0.30（与 v2.3 一致）；全景 RGB 通道差≈0（无贴图/彩色）
- v2.3 主屋：原点偏移 (12,0)，几何冻结复用模块库
- 镜头：正交，俯角 55°，方位 -20°，target=(16,14,0.5)，ortho_scale=52
- 实例数：1020；物资箱 L×3 / M×7 / H×3（尺寸分档）
- 内景去顶：警局多房走廊、仓库货架+错位门、诊所三小间，形态不同
- 来怪路线：仅布局示意，未建模

## 自审（Read 全景 + CMP）
- [x] 无贴图/彩色
- [x] 主屋按 v2.3 冻结拼装
- [x] 三栋去顶，内景彼此不同可读
- [x] 三档箱子可分辨（尺寸）
- [x] 与 v3e 布局位置大体对应（CMP 左右对照）
- [x] 画面主体未切边

## 偏差（如实）
- 街道用沥青/人行道砖近似不规则轮廓，非完整样条马路网格
- 建筑外轮廓为折线墙段近似布局多边形，非精确贝塞尔
- soft-poly 圆角沿用模块 Bevel；新增街具同风格
- 布局图编号点未在 3D 中重建为标记物（对照靠 CMP 目视）

## 日志（PC）
- logs/blender_build_modules.log
- logs/blender_assemble_render.log
- logs/finalize.log
- logs/codex_attempt1.log（capacity）
