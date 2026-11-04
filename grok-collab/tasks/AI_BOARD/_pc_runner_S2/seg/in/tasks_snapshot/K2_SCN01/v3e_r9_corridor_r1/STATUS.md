# K2_SCN01 v3e_r9_corridor_r1 STATUS（G5 灰模空间模块，止于 G5，未开 Seedance）

- 生成：Grok（UTF-8）· 2026-11-01 09:05（北京时间）
- 会话名：`v3e_r9_corridor_r1`
- PC：`C:\Users\Administrator\k2_scn01\v3e_r9_corridor_r1\`
- box：`/workspace/tasks/K2_SCN01/v3e_r9_corridor_r1/`
- 阶段：C astra ultra 08:27–08:39；R 6.1 sol max 08:39–08:53。`koa_18149u01\_runner\run_codex_koa.ps1`，新会话，JSON lock，速度 default，未开 priority
- **SELFCHECK：OVERALL=PASS**（穿插 hits=0、tight=0；overlay 穿越=0；母版 SHA 未变；平面图+走通录屏齐）

## 1. 复制目录与母版证明（未回写）
| 项 | 路径 / SHA256 |
|---|---|
| 工作复制 assembled | `K2_SCN01_assembled_v3e_r9_corridor_r1.blend` → `CEAC41F026EFB6D2CDD2EF3BD3FA084414C757F14E844D5EC0DB32FDFC5EF801` |
| 工作复制 modules | `K2_SCN01_modules_v3e_r9_corridor_r1.blend` → `17E241179EF0CD9B2159E9E69E403F71504FA2DCD8AA0C8245082CE009A5D399`（与母版 modules 相同：本轮只改 assembled） |
| 母版 assembled（只读） | `v3e_r9_build/K2_SCN01_assembled_v3e_r9.blend` → `dd325ecd673f4404ac8d58695f8debdcdc03703e4fc4253fe68ceca817dfd13b`（before/after 均 unchanged） |
| 母版 modules（只读） | `v3e_r9_build/K2_SCN01_modules_v3e_r9.blend` → `17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399`（unchanged） |

证据：`qa/base_sha_before.json`、`qa/base_sha_after.json`、`qa/base_sha_after_copy.json`、`qa/source_integrity_final.json`。

## 2. 走廊改建（仓库室内壳）
- 选址：既有 **warehouse** 室内壳（bbox x24–38 / y6–18），未扩外轮廓、未动街道路线/进出点/波次。
- 主走廊：折线 (26.6,12) → (35.2,12)，净宽 **3.0m**，墙高 2.4m。
- 侧室开口 ≥2：北侧 (29.25,13.65)、南侧 (32.55,10.35) 门洞可走。
- 道具：可搜箱 `R1C_CHEST_01_*`（base/lid/lock）；链门 `R1C_CHAIN_DOOR_*`（门+框+链+锁）。新物件前缀 `R1C_`，共 23 个（见 `qa/r1c_object_list.json`）。
- 灰阶材质，无 ImageTexture。

## 3. 硬门 / 走通
| 项 | 结果 |
|---|---|
| 碰撞 hits / tight | **0 / 0**（300 帧，胶囊 r=0.35 h=1.7） |
| 最小净距 | 0.072m @ f300 → `R1C_CHAIN_DOOR_LOCK`（走到链门终点贴锁，未判 hit） |
| overlay 立体穿越 | **0** |
| 走通录屏 | `qa/walkthrough_eye.mp4` SHA `4E6FDAF42A266D4A386F089EE81AB0DE8A4B03A9E63061C0B4DA7FB89FDD51CC`，10.0s / 1280×720 / 30fps / 300 帧 |
| 俯视平面图 | `qa/corridor_plan_topdown.png` SHA `32AA63E419EA2484AEAE3EC87047D60EC47A7FE677B2AD48A3CD3BFF1B6D62CF` |
| 动线叠加 | `qa/path_overlay_walk.png` SHA `06042FA5C215A848FC539AC6AA4952EF2FC3DFA559572AD922D8BEBA6CB4A48B` |

## 4. 偏差
1. modules 复制未改内容（SHA 与母版相同）；走廊几何全在 assembled 复制里——符合「空间模块」范围，若以后要升母版需再定是否回灌 modules。
2. 终点最小净距 0.072m（相对锁），SELFCHECK 以 hits=0 为硬门已过；若 Jarvis 要求全程 ≥0.15m 余量，需微调终点停距。
3. 侧室开口对象名列了南北各一对墙段（N_W/N_E、S_W/S_E），开口计数按 layout=2。
4. 未改街道路线；未开 Seedance；未回写 `v3e_r9_build`。
5. STATUS 由 Grok UTF-8 手写；Codex 英文 SELFCHECK 原文保留。

## 5. 审查 / 待办
- 规格：BRIEF 范围（1 走廊 + ≥2 侧开口 + 箱≥1 + 链门≥1 + 穿插0 + 平面图 + ≤15s 走通 + 母版不回写）均有本轮证据路径。
- **待 Jarvis 核**：抽查母版 SHA、平面图/走通录屏、穿插摘要后，再决定是否升母版卡；**不直接发浩洋**。
