# KOA_18149U01 r2.3b STATUS（G5 灰模，止于 G5，未开 Seedance，r9 未回写）

- 生成：Grok（UTF-8）· 2026-10-31 01:35 初版；**01:32 按 Jarvis 本轮放宽改写 SELFCHECK/STATUS，未重渲、未改动线/场景/r9**；**09:28 浩洋定主推轨②，待 Jarvis 拆走廊室内 BRIEF，未开 Seedance**
- PC：`C:\Users\Administrator\koa_18149u01\r2_3b\`；box：`/workspace/tasks/KOA_18149U01/r2_3b/`；r2_2、r2_3 只读
- 会话：phase C astra ultra 20:57–23:57；phase R 6.1 sol max 23:57–01:11。`_runner\run_codex_koa.ps1` + JSON lock
- **SELFCHECK：OVERALL=PASS**（本轮放宽后；放宽前 FAIL 项：墙门 18 帧、轨①画面接缝 Δx）

## 0. 本轮放宽（仅 r2.3b，Jarvis 2026-10-31）
1. **墙门**：`DOOR_JAMB*` 且 precheck=unavoidable 的帧放行，合计上限 20 帧。本轮实测 18 帧（轨② A 南门框 `R22_A_SOUTH_DOOR_JAMB_E` 12 帧 + 轨② B 北门框 `R21_B_DOOR_JAMB_N` 6 帧）→ 该项 PASS。墙体/笼子/实心遮挡、hits/穿插仍硬门=0。B_BOSS 打斗遮挡继续可接受。
2. **接缝**：仅竖条→整幅切点，画面空间 Δx 不挡门；以世界坐标接缝为准（轨②已过）。轨①画面跳变（Δx=79.7px，门槛 20.3px）按参考 A_s05/B_s01 中心差接受，记入偏差。

严格口径下的旧结果保存在 `SELFCHECK_before_waiver.json` / `STATUS_r2_3b_before_waiver.md`。

## 1. 画幅（选项 2）
| 段 | 参考可见 | 灰模渲染 | 成片 |
|---|---|---|---|
| A | 9:16 竖条 608×1080（源片 x656–1263） | 608×1080 | ffmpeg→406×720 居中合 1280×720，两侧模糊填充 |
| B | 整幅 16:9 | 1280×720 | 整幅 |
| 成片 | 1280×720 / 660 帧 / 30fps；10.000s 竖条切整幅 | | |

## 2. 成片 SHA（未重渲，与放宽前相同）
| 轨 | 文件 | SHA256 | 字节 |
|---|---|---|---|
| 轨① | track1/greybox_spliced.mp4 | 3273486095D303F7B050E7C23DCAF27A53CC63BBA564B464C6C161F00278AAD6 | 2054984 |
| 轨② | track2/greybox_spliced.mp4 | BC182F1060A3D81D69CC741B0F3A6D09EC2F232FFA80D4D9B39ACDD37842127A | 2777900 |

## 3. 硬门（动线/场景未动 = r2.2）
- hits/tight/floor = 0；overlay 穿越 = 0；相机净距 ≥0.30m
- 首末直线：轨①A 11.61m、轨①B 21.00m、轨②A 15.38m、轨②B 11.78m
- **景别门 PASS**：14 镜占比 ±30%、俯角 ±5°、中心 0.08 内（见 shot_params / framing_check）
- **穿插 = 0**；隐藏集合与 r2.2 一致，无新增隐藏
- 墙门：严格=0 时 FAIL；本轮按放宽 PASS（仅 JAMB 18/20）
- 接缝：轨②世界 PASS；轨①画面 Δx 本轮不挡门

## 4. 景别摘要（参考 / 灰模）
A sh01–05 占比约 0.104/0.119/0.131/0.124/0.106，俯角 50°；B sh01–02 占比 0.135/0.142，俯角 48°。灰模与重测参考几乎逐位对齐。

## 5. 遮挡分类
- 可接受 ACTOR：轨① B sh02 f356–360，B_BOSS_PROXY（5）
- 本轮放行 DOOR_JAMB：轨② A sh03 f162–173（南门框 12）；轨② B sh01 f91–96（北门框 6）
- B_CAGE 等实心墙门本轮 0 帧

## 6. 偏差
1. 轨①接缝画面 Δx=79.7px（竖条→整幅切点），按参考 A_s05/B_s01 中心差接受；世界坐标未用作轨①硬门。
2. 18 帧 DOOR_JAMB 遮挡（≤20 上限）本轮放行；非 JAMB 实心遮挡仍为 0。
3. 轨② A 南门高 2.15m（建议 2.2m）。
4. 轨② B 路径一处 90° 转弯（沿用 r2_1/r2_2）。
5. B_s03（源片 24s 后）未复刻。
6. 灰模景别数字几乎贴死重测参考，建议 Jarvis 肉眼再扫对照图。
7. 未开 r2.3c、未重渲、未改动线/场景/r9。

## 7. 交付路径
box `/workspace/tasks/KOA_18149U01/r2_3b/` 与 PC 同相对路径：两轨 spliced、SELFCHECK.txt/.json、STATUS_r2_3b.md、qa 下 shot_cmp×14、CMP×2、shot_params、framing_check、ref_shots、camera_conflicts、path_overlay、seam 等。

## 8. 主推（浩洋 2026-10-31 09:28，Jarvis 转）
- **主推轨②**（r9 母版底座）spliced SHA `BC182F1060A3D81D69CC741B0F3A6D09EC2F232FFA80D4D9B39ACDD37842127A`
- 轨①直搭对照保留：`3273486095D303F7B050E7C23DCAF27A53CC63BBA564B464C6C161F00278AAD6`
- 补充方向（先记不派）：考虑给 r9 母版加一段轨①那种走廊室内场景；**等 Jarvis 拆 BRIEF 再派**；**不开 Seedance / 不开 r2.3c / 不回写 r9**
- 素材制作待命。
