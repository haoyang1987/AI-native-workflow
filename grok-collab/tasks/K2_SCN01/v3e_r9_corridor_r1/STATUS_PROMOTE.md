# K2_SCN01 v3e_r9_corridor_r1 升母版 STATUS（2026-11-01）

- 生成：Grok（UTF-8）· 2026-11-01 18:55（北京时间）
- 依据：浩洋定走廊 r1 过并升母版；BRIEF_r9_corridor.md
- 执行：PC BJQJPC-0853；promote_C astra ultra 18:01–18:16；promote_R 6.1 sol max 18:16–18:46。runner JSON lock，禁 priority，未开 Seedance
- **SELFCHECK_PROMOTE：OVERALL=PASS**

## 1. 升版步骤
1. 核母版 before：assembled `dd325ecd…d13b`，modules `17e24117…d399`
2. 备份旧 assembled →  
   - `v3e_r9_build/_backup_pre_corridor/K2_SCN01_assembled_v3e_r9_pre_corridor.blend`  
   - `v3e_r9_corridor_r1/backup/K2_SCN01_assembled_v3e_r9_pre_corridor.blend`  
   两份 SHA 均为 `dd325ecd673f4404ac8d58695f8debdcdc03703e4fc4253fe68ceca817dfd13b`
3. 终点停距：走通终点由 (35.20,12,0.18) 缩短 **0.20m** 至 (35.00,12,0.18)；相机终点同步；未动街道路线/围墙
4. 将修正后的 promote 复制覆盖母版 `v3e_r9_build/K2_SCN01_assembled_v3e_r9.blend`
5. **modules 未改**：走廊几何只在 assembled；理由记入 SELFCHECK（modules SHA 仍为 `17e24117…`）

## 2. SHA before / after
| 文件 | before | after |
|---|---|---|
| assembled 母版 | `dd325ecd673f4404ac8d58695f8debdcdc03703e4fc4253fe68ceca817dfd13b` | **`9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297`** |
| modules 母版 | `17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399` | 同左（未变） |
| 备份 assembled | — | `dd325ecd…`（与 before 一致） |

## 3. 硬门
- 母版 assembled 上 300 帧胶囊审计：**hits=0，tight=0**
- **终点净距实测 min_clearance_m = 0.260m**（对象 `R1C_CHAIN_DOOR_LOCK`，f300；门槛 ≥0.15m）
- 冻结路线检查 PASS（21 项 tracked）
- 母版含 R1C_* 共 23 个对象

## 4. 偏差
1. 本轮未重渲走通 mp4（SELFCHECK 以母版碰撞审计为准；可选 walkthrough_eye_promote 未出）
2. modules 刻意不回灌；若以后要把走廊拆成可复用模块再另开一轮
3. 未改 KOA 轨②成片；未开 Seedance

## 5. 待办
- **待 Jarvis 核**：新母版 assembled SHA、备份可还原、终点净距 0.26m、穿插=0。不直接发浩洋。
