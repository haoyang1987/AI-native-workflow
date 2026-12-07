# 006 工作流 v2 技术说明冻结登记（当前：v1.2 + v1.3 + v1.4 + v1.5 增补 + v1.5 新坐标表）

登记时间：2026-11-30 19:05（Asia/Shanghai）
登记人：Jarvis（浩洋于 18:14 原话要求：场景靠近视频的布局而不是上一版；操作只需单摇杆移动，铁球靠移动惯性甩起。18:20 已登记 v1.5 增补。2026-11-30 19:05 父端核收正式包后，把实现交回的新坐标表收入冻结。**不改写** v1.2 正文、v1.3 / v1.4 / v1.5 增补、创意方案、效果目标与已冻 CONFIG 快照的字节。）

上一版登记（v1.5 增补已登记、新坐标尚未冻结）保留在 `FREEZE_TECH_PLAN.md.bak_v1.5`（SHA256 `573f620538c3f3c2e7a5eebd3c30de3f6f74cf5f63fbe45fb86c389838f7125a`，6064 字节）。更早的 `FREEZE_TECH_PLAN.md.bak_v1.4` 仍为 `0a6ecf11347b47f58814760e21db9888ebfe5c2bba123f4380a094c7e1d5ff40`（8372 字节）。**v1.2 技术说明正文、v1.3 增补、v1.4 增补、v1.5 增补字节未改**，本轮只新增已核收的新坐标表。实现须同时认本文件里的当前路径与 SHA256。

本轮依据：浩洋 2026-11-30 18:14 拍板 `layout_inertia_v1_5/DECISIONS_v1_5.md`，以及 19:05 核收的 `COORDINATES_IMPLEMENT_v1_5.md`。创意方案第九章建议改值仍不得写入实现契约。

## 当前冻结对象

不得改下列文件字节。实现会话只认这里的路径与 SHA256。被 v1.5 解冻或覆盖的项以 v1.5 增补与本表新坐标为准；v1.5 未列出的战斗数值、双门、半径、质量、链长和升棚/升球花费，仍认 v1.4 / v1.2 / v1.3。v1.2 第 3 节坐标与独立 swing 输入对本版不再作为不可改准绳，旧正文字节仍不改写。

| 文件 | 盒上路径 | SHA256 |
| --- | --- | --- |
| 技术说明 v1.2（正文未改；第 3 节坐标与独立甩球输入已被 v1.5 覆盖） | `/workspace/tasks/WEB_GAME_AI_RESKIN/workflow_v2_006_trial/TECH_PLAN.md` | `c4b227eefd02d6edbedea0f1ce759f104f90d4aa326e464c39e06d1ac8e0cb49`（34285 字节） |
| 技术说明增补 v1.3（正文未改） | `/workspace/tasks/WEB_GAME_AI_RESKIN/workflow_v2_006_trial/TECH_PLAN_v1_3.md` | `4743f1c87c51a93178c316c3ce5b1e979da99671e8bdd01fc72b5952a342d4fa`（8201 字节） |
| 技术说明增补 v1.4（拓展战斗；正文未改） | `/workspace/tasks/WEB_GAME_AI_RESKIN/workflow_v2_006_trial/expand_combat_v1_4/TECH_PLAN_v1_4.md` | `3181138b0826c65d7285e591491f32584b971b95636d7e067e6b36f5f9d3f555`（5866 字节） |
| v1.4 已批数值增补（正文未改） | `/workspace/tasks/WEB_GAME_AI_RESKIN/workflow_v2_006_trial/expand_combat_v1_4/CONFIG_V1_4_ADDENDUM.json` | `2bbcbb0228fe169ea2101705b1431ed5828916d9a430deffa72e889c12d6aab5`（2938 字节） |
| v1.4 行动表与空间表（正文未改；布局对标与操作被 v1.5 覆盖） | `/workspace/tasks/WEB_GAME_AI_RESKIN/workflow_v2_006_trial/expand_combat_v1_4/LEVEL_PLAN.md` | `fc92ae043801fedf319ff4a99bec68e2d6deae3e1ac476195a49b151c477f11e`（8036 字节） |
| v1.4 拍板记录（正文未改） | `/workspace/tasks/WEB_GAME_AI_RESKIN/workflow_v2_006_trial/expand_combat_v1_4/DECISIONS_v1_4.md` | `daf889e5ab228bb7846c6bfc336f86f139ec0d49ddab9fb143c0ed25fa31355d`（1659 字节） |
| v1.4 用词锁定（正文未改） | `/workspace/tasks/WEB_GAME_AI_RESKIN/workflow_v2_006_trial/expand_combat_v1_4/WORDING.md` | `6738499bc619e3f2147094da0c6c6a5abcdd12265bc78944c10e37aeb1f3f8b8`（379 字节） |
| 技术说明增补 v1.5（原片布局与惯性甩球） | `/workspace/tasks/WEB_GAME_AI_RESKIN/workflow_v2_006_trial/layout_inertia_v1_5/TECH_PLAN_v1_5.md` | `c5dbcff4fae1b74fcfa508f553e7e2d6adff3c08f5bb31b0f6b71476840b4f51`（4019 字节） |
| v1.5 已批契约增补 | `/workspace/tasks/WEB_GAME_AI_RESKIN/workflow_v2_006_trial/layout_inertia_v1_5/CONFIG_V1_5_ADDENDUM.json` | `ece794e6efa2d9dd16f1d7de1c4243c65a9d549eb49a1c3b42f74a4ff670080a`（2075 字节） |
| v1.5 行动表与空间表补表 | `/workspace/tasks/WEB_GAME_AI_RESKIN/workflow_v2_006_trial/layout_inertia_v1_5/LEVEL_PLAN_v1_5.md` | `325e23329ea0bd7e75216a98cce176b5a637a514e5b021b6718a0c1274b5e38f`（1908 字节） |
| v1.5 拍板记录 | `/workspace/tasks/WEB_GAME_AI_RESKIN/workflow_v2_006_trial/layout_inertia_v1_5/DECISIONS_v1_5.md` | `4630e12e26109a96eb236144f378f3d18d8e31eaa71a9fbbd54381c4a279b96e`（1598 字节） |
| v1.5 用词锁定 | `/workspace/tasks/WEB_GAME_AI_RESKIN/workflow_v2_006_trial/layout_inertia_v1_5/WORDING.md` | `6738499bc619e3f2147094da0c6c6a5abcdd12265bc78944c10e37aeb1f3f8b8`（379 字节） |
| v1.5 实现交回并已冻结的新坐标表 | `/workspace/tasks/WEB_GAME_AI_RESKIN/workflow_v2_006_trial/layout_inertia_v1_5/COORDINATES_IMPLEMENT_v1_5.md` | `5eb316bdb6bfaed503e6563bb5723fc1828538c0b9ac189186b52538158cc56b`（4658 字节） |
| v1.3 资产实盘 | `/workspace/tasks/WEB_GAME_AI_RESKIN/workflow_v2_006_trial/K2_ASSETS_RAW_INVENTORY_v1_3.md` | `9d7199aa53e141bf6a2a09bc05529b96beed60f0f73ae2a870ed62fbedd316bf`（2192 字节） |
| 效果目标 v1.3 | `/workspace/tasks/WEB_GAME_AI_RESKIN/workflow_v2_006_trial/EFFECT_GOALS_v1_3.md` | `248ebff00c7a10c21a321661983550609eb8454a44ef2e1f004e6e300b2901d7`（14960 字节） |
| 三项拍板 | `/workspace/tasks/WEB_GAME_AI_RESKIN/workflow_v2_006_trial/EFFECT_GOALS_v1_3_DECISIONS.md` | `0ccf6fd5ec3105e2736a828d624127498d6aee2d424abe0d0603fc59039f3c14`（1775 字节） |
| 创意方案 v1（效果目标；第九章两项仍只作观察） | `/workspace/tasks/WEB_GAME_AI_RESKIN/workflow_v2_006_trial/CREATIVE_PLAN.md` | `931f0ae9557ff55f69cece32a6c522283f6137ab98b784dda690af881f055a6f`（22496 字节） |
| 已冻 CONFIG 快照（字节未改，v1.4 / v1.5 数值另见增补，不覆盖本文件） | `/workspace/tasks/WEB_GAME_AI_RESKIN/workflow_v2_006_trial/inputs/CONFIG_APPROVED_SNAPSHOT.json` | `90f61c67fe504c87a9a97a12175599a48a90c1f75df4ec43c38de57ec270862e`（2476 字节） |

## 本轮覆盖关系（实现必须遵守）

- 布局坐标：按 006 原片重摆，不对标上一版（EFFECT_3）。第 3 节旧坐标与 v1.4 Boss 脚点不再作为准绳。实现交回的新坐标表已于 2026-11-30 19:05 收口后冻结，见上表 `COORDINATES_IMPLEMENT_v1_5.md`。C-boss 脚点为 (1.40, −19.18)，面朝 +Z；左侧长凳为 `base-bench-left` (−4.28, 9.55)。
- 输入：只保留移动意图；独立甩球输入和按住驱动握把已解冻移除。
- 战斗与经济数值、半径、质量、链长、双门、升棚升球花费仍认 v1.4 增补与旧稿，不得默改。
- 转圈验收原话不变：身体跟着动，不能只有铁链在甩。须在只用单摇杆走位时成立。「握把发力甩开」不再作为单独操作门，改看惯性能否把球甩开并仍有份量。转圈不得挤进左侧长凳。
