# KOA_18149U01 r2.2 STATUS（G5 灰模，止于 G5，未开 Seedance）

- 生成：Grok（UTF-8 手写）· 2026-10-30 19:40（北京时间）
- PC 工作目录：`C:\Users\Administrator\koa_18149u01\r2_2\`；box 回传：`/workspace/tasks/KOA_18149U01/r2_2/`
- 自检：**SELFCHECK OVERALL=PASS**（生成于 2026-10-30 19:29:53，北京时间；gpt-6.1-sol / max，只读）→ `SELFCHECK.txt` / `SELFCHECK.json`；SHA 清单 `SHA256SUMS.txt` 共 118 行，0 缺失 0 不符，已剔除 RUNNING.lock / *.flag / SELFCHECK.*

## 1. 成片（22s，660 帧，1280×720，30fps，h264 yuv420p；接缝 10.000s）
| 轨 | 文件 | SHA256 | 字节 |
|---|---|---|---|
| 轨①（直搭） | track1/greybox_spliced.mp4 | ED7D35C128BE8A67823C6EEC668E14FF200524019B65054E8D5D2CF5BB0B4048 | 4221227 |
| 轨②（r9 母版） | track2/greybox_spliced.mp4 | 15A07902D0FD010BA57AE4DA8B6B73321F676DF252B6A74CC3DFFAF585BCC7A7 | 7290543 |

对照窗口：A 段 = KOA_18149U01 0–10s；B 段 = KOA_12933A05 12–24s（12s，对应成片 10–22s）。SELFCHECK 6b 判 PASS。

## 2. 英雄首末直线位移（硬门 ≥8m，四段全过）
| 段 | 直线 | 备注 |
|---|---|---|
| 轨① A | 11.611 m | |
| 轨① B | 21.001 m | |
| 轨② A | 15.384 m | 路径 21.100 m，max_turn 53.75°，单向突围无急折返，从南门出 |
| 轨② B | 11.780 m | 沿用 r2_1 B 段（路径中有一处 90° 转弯） |

## 3. 碰撞硬门（BVH find_nearest 测真实最近表面距离）
| 段 | hits | tight | floor | min_clearance |
|---|---|---|---|---|
| 轨① A | 0 | 0 | 0 | 0.316 m（A_ENEMY_2→A_CHEST，f1） |
| 轨① B | 0 | 0 | 0 | 0.475 m（B_HERO→B_CAGE，f68） |
| 轨② A | 0 | 0 | 0 | 0.375 m（KOA_HERO→R22_A_SOUTH_DOOR_JAMB_E，f155） |
| 轨② B | 0 | 0 | 0 | 0.500 m（KOA_HERO→WALL_STR_2M_INST_000，f76） |

overlay 立体障碍穿越：四段都是 0。相机净距：四段每帧都 ≥0.30m（最小值：轨① A 14.76m，轨① B 15.51m（F1 后），轨② A 6.50m，轨② B 7.83m）。

## 4. 接缝
- 轨②：世界坐标判据。英雄位置差 0m，朝向差 0°，速度方向差 26.57°（门槛 ≤30°），PASS。A f300 = B f1 = (11.0, -1.6, 0.1)。相机在接缝处按参考硬切。
- 轨①：改用**画面空间判据**。理由：轨① 的 A、B 是两个独立直搭的场景，世界原点和终点都不同，世界坐标差 14.20m 没有可比性。门槛：英雄中心偏差 ≤5% 画面宽，高度比 0.8–1.25，画面朝向差 ≤30°，相机画面运动方向不反转（>90° 算反转）。
  - F1 修复前判为 DISCONTINUOUS：画面朝向差 97.14°，相机运动方向差 97.14°，原因是 B 段相机偏移 (-5,7,18) 与 A 段 (5,7,18) 镜像。
  - F1 修复：只把轨① B 段相机偏移改成 (5,7,18)，英雄路径和几何都没动。改完重渲轨① B，并重新拼接轨①。
  - 修复后：dx 0.0000001，dy 0.00033，高度比 0.885，朝向差 0.00001°，相机运动方向差 0.00001°，PASS。
  - 证据：`qa/seam_track1_A0300_B0001.png`、`qa/seam_track1_screen_check.json`（只在 PC 上）、`qa/seam_track2_A0300_B0001.png`

## 5. 镜头还原
- 参数表：`qa/shot_params.csv` / `qa/shot_params.md`（14 个镜头，参考值与灰模值并列）
- 对照图（参考与灰模在同一时间点并排）：`qa/shot_cmp_track1_A_sh01..05.png`、`track1_B_sh01..02`、`track2_A_sh01..05`、`track2_B_sh01..02`，共 14 张
- 剪辑点（A 段 0/1.5/3/6/9s，B 段 0/6s）、俯仰（A 50°，B 48°）、方位（45°）均按参考对齐。

## 6. 镜头冲突清单（qa/camera_conflicts.json；不因镜头隐藏任何墙或前景）
| 轨/段/镜头 | 帧 | 遮挡物 | 遮挡帧 |
|---|---|---|---|
| 轨① B sh01 | 1–180 | B_CAGE | 36 帧（F1 改相机后的预检为 45 帧 / 12.5%，json 未刷新） |
| 轨② A sh03 | 91–180 | R22_A_SOUTH_DOOR_JAMB_E | 12 帧 |
| 轨② B sh01 | 1–180 | R21_B_DOOR_JAMB_N | 6 帧 |

## 7. 轨② 隐藏对象（qa/hidden_objects_track2.json）
- 门洞净空（A、B 都隐藏）：CURB_SOUTH_R、CURB_MID_R、WALL_STR_2M_INST_006
- 只在 A 段隐藏：WALL_DOOR_2M_INST_001（南门，换成新建的 R22_A_SOUTH_DOOR_JAMB_W/E 和过梁）
- 中庭视线隔墙（A、B 都隐藏，共 12 个）：WALL_STR_2M_INST_018、019、020、021、022、023、024，WALL_STR_1M_INST_000、001、002，WALL_BREACH_3M_INST_000，WALL_BREACH_DEBRIS_INST_000
- 中庭不是空场的抽帧证据：`qa/atrium_check_A_f0060.png`、`qa/atrium_check_A_f0120.png`、`qa/atrium_check_B_f0030.png`、`qa/atrium_check_B_f0150.png`、`qa/atrium_check_B_f0240.png`，明细在 `qa/atrium_check.json`（画面里能看到柱子、长椅、掩体和墙体）

## 8. 动线图
`qa/path_overlay_track1_A.png`、`track1_B`、`track2_A`、`track2_B`

## 9. 母版
r9 母版未回写：assembled DD325ECD673F4404AC8D58695F8DEBDCDC03703E4FC4253FE68CECA817DFD13B，modules 17E241179EF0CD9B2159E9E69E403F71504FA2DCD8AA0C8245082CE009A5D399（SELFCHECK 8 判 PASS）。

## 10. 偏差
1. **英雄在画面中的大小与参考差得多**：参考的英雄高度约占画面 0.018–0.05，灰模是 0.11–0.17（大 3–8 倍）。B 段焦距参考 42mm，灰模 50mm。灰模镜头运动统一用 follow 加 marker 切，参考里的推、摇只在时间点上对齐。
2. 轨① 接缝改用画面空间门槛（理由见 §4），并为此改了轨① B 相机、重渲了轨① B。
3. F1 之后，`camera_conflicts.json`、`camera_clearance_summary.json` 和 SELFCHECK 第 4 项里轨① B 的 LOS 遮挡仍是旧值 36 帧 / 0.1；F1 预检的实际值是 45 帧 / 0.125，最小净距 15.51m（`qa/f1_preverify_B/camera_clearance_summary.json`）。相机净距门槛不受影响。
4. 参考 B 段的 B_s03 镜头（源片 24s 以后）超出窗口，只记录，没有复刻。
5. 轨② A 南门高 2.15m（建议值 2.2m）。轨② A 是从南门出、向西再向北的缓弧接入 B，整体朝向累计变化约 150°，但单步最大转角 53.7°，不算急折返。
6. 轨② B 沿用 r2_1，路径里有一处 90° 转弯。
7. 早期汇报的“10 段隔墙”少算了，实际是 12 个对象，以 §7 为准。
8. 档位：用户指定的 astra `xmax` 档 API 不支持，F1 改用 astra ultra（与此前镜头阶段相同）。F2 和自检用 6.1 sol max。多次 capacity 满载，都按 10 分钟间隔自动重试，没有降档。
