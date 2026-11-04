# KOA_18149U01 r2.1 状态（仅轨②；轨①沿用 r2 不动）

- 主体会话：`01a18ad3-e225-7761-9463-78d9b6f2aa44`（resume，13:09–13:46 UTC+8；上下文满退出前已完成场景、硬门、渲染、编码、CMP、抽帧）
- 收尾会话：`01a18b58-07a4-7bc3-a744-0a396c6d77e4`（runner 因上下文满自动新开；我方随即终止其重建动作，改为 resume 该会话只做核对/清理/清单，13:47–13:55）
- 工作根：`C:\Users\Administrator\koa_18149u01`；`r2\`、`base\` 只读未写；r9 母版不回写；止于 G5，未开 Seedance。
- 注：收尾会话写出的 STATUS 中文全部变成 `?`（编码丢失，原件存 `r2_1/logs/STATUS_r2_1.garbled_by_codex.md`），本文件由执行代理依据 qa JSON 与会话输出用 UTF-8 重写，数值未改。

## 改动

- 场景副本：`r2_1/scene/r2_1_track2_A.blend`、`r2_1/scene/r2_1_track2_B.blend`（由 r2 轨②副本复制）。
- 门洞：在 r9 南侧外墙/路缘处开 2.0m 宽门洞（world x≈11.75, y 0–2.0）。做法：隐藏 `WALL_STR_2M_INST_006`、`CURB_SOUTH_R`、`CURB_MID_R`（hide_render+hide_viewport），新增门框代理 `R21_A/B_DOOR_JAMB_S/N`、`R21_A/B_DOOR_LINTEL`。净宽 2.0m ≥ 2r+2×0.15m（r=0.43m A / 0.40m B）。
- 中庭：选 `INDOOR_FLOOR_SLAB_main` 为中庭；隐藏 10 段室内隔墙（`WALL_STR_2M_INST_018…`）保证中庭视线；B 段把 `KOA_BOSS` 阈值代理物移入主中庭。
- A 段：街面出发 → 穿门洞入室 → 室内接战/清场/搜箱 → 回到门外 `KOA_CHAIN_DOOR`，10.000s 接 B。
- B 段：`KOA_SPLICE_DOOR` → 门洞入 `INDOOR_FLOOR_SLAB_main` 中庭 → 中庭接战/清场 → 推进到 `KOA_BOSS` 阈值。
- 路径：`r2_1/qa/paths.json`，A* + 膨胀（clearance = r+0.15m），逐帧校核。B 段相机调整为可见中庭的斜俯视。

## 硬门

| 段 | 帧 | hits | tight | floor | 真实 BVH 最小余量 | actor → obstacle | 结果 |
|---|---:|---:|---:|---:|---:|---|---|
| A | 300 | 0 | 0 | 0 | 0.500000m | `KOA_HERO → WALL_STR_2M_INST_000`（f0090） | PASS |
| B | 360 | 0 | 0 | 0 | 0.500000m | `KOA_HERO → WALL_STR_2M_INST_000`（f0076） | PASS |

证据：`r2_1/qa/r2_1_collision_check_track2.csv`、`r2_1_collision_summary.json`、`collision_frame_report.csv`；审计脚本 `r2_1/scripts/collision_audit.py`（r2 修正版：包围盒仅裁剪，余量取 `BVHTree.find_nearest`）。

## 英雄位移

| 段 | 累计水平路径 | 首末直线距离 | 首 → 末 | ≥8m |
|---|---:|---:|---|---|
| A | 27.723353m | 3.605551m | (7.4,-1.8) → (11.0,-1.6) | PASS |
| B | 13.652249m | 11.779643m | (11.0,-1.6) → (20.0,6.0) | PASS |

日志：`r2_1/logs/hero_displacement.log`。

## 俯视图核查

- `r2_1/qa/path_overlay_track2_A.png`、`path_overlay_track2_B.png`（地面浅色底；橙框仅审计障碍；绿色标出 2.0m 门洞）。
- evaluated mesh 三角面 XY 投影 + 胶囊 z 区间 [0.1,1.9]m，步长 ≤0.025m：`solid_obstacle_crossings=0`，`ground_only_crossings=true`。见 `r2_1/qa/overlay_crossing_check.json`。

## B 段中庭抽帧

- `r2_1/qa/B_atrium_evidence_f0030.png`（1.0s，接战前：门框、中庭 slab、室内墙与柱；敌人尚未入镜）
- `r2_1/qa/B_atrium_evidence_f0150.png`（5.0s，接战中：中庭 slab、门洞与外墙、4 根柱、中庭内 3 个敌人）
- `r2_1/qa/B_atrium_evidence_f0240.png`（8.0s，清场后：敌人已隐藏，中庭 slab、柱、墙与 `KOA_BOSS` 阈值代理物）
- 说明：`r2_1/qa/B_atrium_evidence.json`

## 视频探针

| 文件 | 时长 | 帧 | 尺寸 | fps |
|---|---:|---:|---|---|
| `r2_1/track2/greybox_A.mp4` | 10.000s | 300 | 1280×720 | 30 |
| `r2_1/track2/greybox_B.mp4` | 12.000s | 360 | 1280×720 | 30 |
| `r2_1/track2/greybox_spliced.mp4` | 22.000s | 660 | 1280×720 | 30 |

接缝 10.000s；H.264 yuv420p。见 `r2_1/qa/video_probe.json`。CMP：`r2_1/qa/CMP_r2_vs_r2_1_track2.png`。

## base SHA（前/后）

- `base/K2_SCN01_assembled_v3e_r9.blend`：`DD325ECD673F4404AC8D58695F8DEBDCDC03703E4FC4253FE68CECA817DFD13B` / 同 → PASS
- `base/K2_SCN01_modules_v3e_r9.blend`：`17E241179EF0CD9B2159E9E69E403F71504FA2DCD8AA0C8245082CE009A5D399` / 同 → PASS

## 偏差

- 门洞净高（门楣下）2.15m，低于建议 2.2m（胶囊顶 1.9m，余量 0.25m，审计 0 命中）；`paths.json` 中 “2.0m×2.4m” 为代理标签，以 `scene_edits_track2.json` 的 2.15m 为准。
- 门洞做法为隐藏墙/路缘实例 + 新增门框代理，而非 boolean 切墙。
- A、B 共用同一门洞：A 进门、室内接战后回到门外链门；B 再从同一门入中庭。A 首末直线距离仅 3.6m（路径 27.7m），“突围”读感依赖室内段，是否够需评审确认。
- 会话：主体 resume 01a18ad3 因上下文满退出；runner 自动新开 01a18b58 后，我方终止其从头重建，仅 resume 01a18b58 收尾。全程同一时间只一个 runner；未动 PC 上其他进程。
- 轨①未改，沿用 r2（spliced `F64E90290B5E688835513589819A789633E3C3687D7A75710AAFFC6CBAB0618A`）。
