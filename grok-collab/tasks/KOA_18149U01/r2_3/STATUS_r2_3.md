# KOA_18149U01 r2.3 STATUS（G5 灰模，止于 G5，未开 Seedance，r9 未回写）

- 生成：Grok（UTF-8 手写）· 2026-10-30 21:00（北京时间）
- PC：`C:\Users\Administrator\koa_18149u01\r2_3\`；box：`/workspace/tasks/KOA_18149U01/r2_3/`；r2_2 只读
- 会话：phase C 镜头（gpt-6-astra / ultra，新会话，19:42–20:05）；phase R 渲染+自检（gpt-6.1-sol / max，新会话，20:17–20:45）。全程 `_runner\run_codex_koa.ps1` + JSON lock，速度 default，未开 priority
- **SELFCHECK：OVERALL=PASS**（10 项加 6b 全部 PASS，含新增的第 9 项景别门）

> ⚠ **结论：门槛过了，但画面不对。不建议拿 r2.3 交浩洋。** 见 §4。

## 1. 成片（22s，660 帧，1280×720，30fps）
| 轨 | 文件 | SHA256 | 字节 |
|---|---|---|---|
| 轨① | track1/greybox_spliced.mp4 | 419F5CE463011190BBACCC9AA93BB5AAB10C9A4751F1E320881C2DDE3193E348 | 1008576 |
| 轨② | track2/greybox_spliced.mp4 | 1C908DB233534EA6293F5EB48309037A516FBE6A198BD2729520D4A370C97B5A | 3517499 |

## 2. 硬门（动线和场景与 r2.2 一致，scene_unchanged_check 判 PASS，隐藏集合不变，没有新增隐藏）
- hits、tight、floor 四段全是 0。最小净距：轨① A 0.316m，轨① B 0.475m，轨② A 0.375m，轨② B 0.500m
- overlay 立体障碍穿越：0
- 首末直线：轨① A 11.61m，轨① B 21.00m，轨② A 15.38m（max_turn 53.7°），轨② B 11.78m
- 相机净距：四段每帧都 ≥0.30m；实际最小 57.9–152.4m，因为相机拉得很远
- 接缝：轨① 按画面空间判，高度比 1.003，中心偏差≈0，朝向差 0°，PASS；轨② 按世界坐标判，位置差 0m，朝向差 0°，PASS

## 3. 英雄高度占比（目标取 ref_shots json，门槛 ±30%）
| 镜头 | 参考（json） | 灰模中位数 | 灰模 min–max |
|---|---|---|---|
| A sh01 | 0.045 | 0.045（两轨） | 轨① 0.041–0.045 |
| A sh02 | 0.040 | 0.040 | 0.040–0.040 |
| A sh03 | 0.050 | 0.050 | 0.041–0.051 |
| A sh04 | 0.045 | 0.045 | 0.041–0.048 |
| A sh05 | 0.048 | 0.048 | 轨① 0.019–0.048（为了接缝，末尾拉远） |
| B sh01 | 0.018 | 0.018 | 0.015–0.021 |
| B sh02 | 0.020 | 0.020 | 0.016–0.020 |
14 个镜头的中位数都落在 json 目标的 ±1% 以内。

## 4. ⚠ 关键偏差：json 参考值本身偏小约 3–8 倍
- 参考审计 `qa/ref_fraction_audit.json` 对每个镜头抽 3 帧实测，英雄高度占比为 A s01 0.225、s02 0.227、s03 0.114、s04 0.105、s05 0.227，B s01 0.254、s02 0.224。这是启发式测量，框里含血条，偏大。
- 看对照图 `qa/shot_cmp_track1_A_sh03.png` 和 `qa/shot_cmp_track2_B_sh01.png`：参考里英雄约占画面高的 0.12–0.16（A 段的参考是竖屏 9:16 画面，嵌在 16:9 的模糊底里）。r2.3 灰模按 json 拉远后，整张地图成了一个小沙盘，英雄几乎看不见。
- 推断：ref_shots json 里的 hero_fraction 不是“占画面高的比例”（可能是面积占比，或者是按整张 16:9 画布、含模糊边算的），r2.2 的 0.11–0.17 反倒接近参考。r2.2 判的“大了 3–8 倍”是这个 json 口径造成的。
- 建议（未执行，等 Jarvis 定）：先人工或用 Codex 按“英雄像素高 ÷ 有效画面高”重新标定参考目标，有效画面高在 A 段按竖屏内容区算；再在 r2.2 镜头的基础上微调景别（r2.3b）。也可以直接拿 r2.2 交付。

## 5. camera_conflicts.json 实测（7 条，都标为调机位避不开；没有隐藏或修改任何物体）
| 轨/段/镜头 | 帧 | 遮挡帧（比例） | 遮挡物 |
|---|---|---|---|
| 轨① A sh03 | 91–180 | 42（46.7%） | A_ENEMY_2_head 41、A_ENEMY_1_head 9、A_ENEMY_2_body 1 |
| 轨① A sh04 | 181–270 | 47（52.2%） | A_ENEMY_2_head 47 |
| 轨① B sh01 | 1–180 | 56（31.1%） | B_CAGE 47、B_ENEMY_2_head 3 |
| 轨① B sh02 | 181–360 | 11（6.1%） | B_BOSS_PROXY 11 |
| 轨② A sh03 | 91–180 | 21（23.3%） | R22_A_SOUTH_DOOR_JAMB_E 21、R22_A_SOUTH_DOOR_LINTEL 12 |
| 轨② B sh01 | 1–180 | 53（29.4%） | R21_B_DOOR_LINTEL 44、R21_B_DOOR_JAMB_S 13、KOA_SPLICE_DOOR 4、R21_B_DOOR_JAMB_N 3 |
| 轨② B sh02 | 181–360 | 24（13.3%） | KOA_BOSS 15、KOA_ENEMY_2_head 9 |
说明：有 4 条是敌人或 Boss 的身体挡住英雄，属于战斗中正常的前后遮挡，不是墙；墙或门造成的遮挡有 3 条（B_CAGE、南门门框/过梁、B 门过梁）。phase C 共做了 109 帧机位修正。

## 6. 交付文件（box `r2_3/`）
- `track1/greybox_spliced.mp4`、`track2/greybox_spliced.mp4`
- qa：`shot_cmp_track{1,2}_A_sh01..05.png`、`shot_cmp_track{1,2}_B_sh01..02.png`（14 张）、`CMP_r2_2_vs_r2_3_track{1,2}.png`、`shot_params.csv/.md`（新增一列「hero_height_frac_ref/gb」）、`framing_check.json`、`ref_fraction_audit.json`、`camera_conflicts.json`、`camera_conflicts_precheck.json`、`path_overlay_track{1,2}_{A,B}.png`、`seam_track{1,2}_A0300_B0001.png`、`seam_check.json`、`r2_3_collision_summary.json`、`hidden_objects_track2.json`、`status_facts_r2_3.json`
- `SELFCHECK.txt/.json`、`SHA256SUMS.txt`（Codex 已核；box 端没有逐个核 SHA）

## 7. 其他偏差
1. 轨① A sh05 末尾为了让接缝过画面空间门，拉远到 0.019，镜头内 83% 的帧在 ±30% 带内；中位数达标。
2. B 段参考 B_s03（源片 24s 以后）超出窗口，没有复刻。
3. 新 runner 第一次跑 phase R 时，Codex 把自己 runner 的 RUNNING.lock 当成别的 runner，空跑退出，没有渲染，也没写结果。已在 `run_codex_koa.ps1` 新会话的头部注明“这把锁是本 runner 的”（新 SHA256 89AB1B6E589AB2D4C4005BAD23F7AA908E896C156A31CA18EA13062895F93E54），dry-run 通过后重跑了 phase R。
4. 轨② A 南门高 2.15m；轨② B 沿用 r2_1，路径里有一处 90° 转弯（与 r2.2 相同）。
