# KOA_18149U01 r2.3b STATUS（G5 灰模，止于 G5，未开 Seedance，r9 未回写）

- 生成：Grok（UTF-8 手写）· 2026-10-31 01:35（北京时间）
- PC：`C:\Users\Administrator\koa_18149u01\r2_3b\`；box：`/workspace/tasks/KOA_18149U01/r2_3b/`；r2_2、r2_3 只读
- 会话：phase C（gpt-6-astra / ultra，新会话，20:57–23:57，多次 capacity 重试）；phase R（gpt-6.1-sol / max，23:57–01:11）。`_runner\run_codex_koa.ps1` + JSON lock，速度 default，未开 priority
- **SELFCHECK：OVERALL=FAIL**（两项不过：10 墙门遮挡帧=0；seam_gate）

## 1. 画幅（Jarvis 选项 2）
| 段 | 参考可见画面 | 灰模渲染 | 成片合成 |
|---|---|---|---|
| A | 9:16 竖条，源片 1920×1080 中 x656–1263 = **608×1080** | 608×1080 | ffmpeg 缩到 406×720，居中合到 1280×720（x=437），两侧放大模糊填充 |
| B | 整幅 **1920×1080 / 16:9**（proxy 1280×720 同比例） | 1280×720 | 整幅 |
| 成片 | 1280×720，660 帧，30fps；10.000s 处从竖条切到整幅 | | |

## 2. 成片 SHA
| 轨 | 文件 | SHA256 | 字节 |
|---|---|---|---|
| 轨① | track1/greybox_spliced.mp4 | 3273486095D303F7B050E7C23DCAF27A53CC63BBA564B464C6C161F00278AAD6 | 2054984 |
| 轨② | track2/greybox_spliced.mp4 | BC182F1060A3D81D69CC741B0F3A6D09EC2F232FFA80D4D9B39ACDD37842127A | 2777900 |

## 3. 硬门（动线/场景与 r2.2 一致，scene_unchanged_check PASS，隐藏集合不变）
- hits / tight / floor：四段 0；最小净距轨①A 0.316m、轨①B 0.475m、轨②A≈0.375m、轨②B≈0.5m
- overlay 立体障碍穿越：0
- 首末直线：轨①A 11.61m、轨①B 21.00m、轨②A 15.38m（max_turn 53.7°）、轨②B 11.78m（与 r2.2 相同）
- 相机净距：四段每帧 ≥0.30m
- 景别门（第 9 项）：**PASS**（14 镜中位数占比 ±30%、俯角 ±5°、中心 0.08 内）
- 墙门遮挡帧=0（第 10 项）：**FAIL**（18 帧）
- 接缝：**FAIL**（轨①画面空间不过；轨②世界坐标过）

## 4. 每个镜头：参考 vs 灰模（占比 / 俯角° / 中心 xy）
| 镜头 | 占比 ref/gb | 俯角 ref/gb | 中心 ref/gb |
|---|---|---|---|
| A sh01（两轨同） | 0.104 / 0.104 | 50 / 50 | (0.589,0.518)/(0.589,0.518) |
| A sh02 | 0.119 / 0.119 | 50 / 50 | (0.589,0.528)/(0.589,0.528) |
| A sh03 | 0.131 / 0.131 | 50 / 50 | (0.654,0.517)/(0.654,0.517) |
| A sh04 | 0.124 / 0.124 | 50 / 50 | (0.616,0.497)/(0.616,0.497) |
| A sh05 | 0.106 / 0.110（轨①）· 0.106（轨②） | 50 / 50 | (0.608,0.503)/(0.608,0.503) |
| B sh01 | 0.135 / 0.135 | 48 / 48 | (0.472,0.520)/(0.472,0.520) |
| B sh02 | 0.142 / 0.142 | 48 / 48 | (0.475,0.494)/(0.475,0.494) |

重测参考值相对旧 r2.2/r2.3 json（0.018–0.05）大约高了 2–7 倍，与可见画面占比口径一致。旧文件存为 `qa/ref_shots_*.json.bak_r2_3`。

## 5. 遮挡分类（camera_conflicts.json 实测）
### 可接受：敌人/Boss 经过
| 轨/段/镜头 | 帧 | 遮挡物 |
|---|---|---|
| 轨① B sh02 | 356–360（5 帧） | B_BOSS_PROXY |

### 墙门（必须消掉；本轮 FAIL）
| 轨/段/镜头 | 帧 | 遮挡物 | 备注 |
|---|---|---|---|
| 轨② A sh03 | 162–173（12 帧） | R22_A_SOUTH_DOOR_JAMB_E | precheck 标 unavoidable；yaw±20° 扫过仍剩 |
| 轨② B sh01 | 91–96（6 帧） | R21_B_DOOR_JAMB_N | precheck 里曾有 R21_B_DOOR_LINTEL，渲后实测是门框北 |
| 合计 | **18 帧** | | SELFCHECK 第 10 项 FAIL |

B_CAGE 本轮 WALL_DOOR 帧为 0（未再挡）。

### 接缝 FAIL（轨①画面空间）
- 换算到 1280×720 画布：A f300 英雄中心≈(683.7,395.0)，B f1≈(604.0,416.1)
- Δx=79.7px（门槛 ≤20.3 = 0.05×406）、Δy=21.1px（门槛 ≤36，过）、高度比 1.227（门槛 0.8–1.25，卡边过）、朝向差 0°
- precheck 说明：参考 A_s05 与 B_s01 的中心本身差就大，在各自 ±0.08 景别门内无法同时满足接缝 Δx。轨②世界坐标接缝 PASS（位置 0m、朝向 0°、速度方向 26.6°）

## 6. 交付文件（box `r2_3b/`）
- 两轨 spliced；SELFCHECK.txt/.json；SHA256SUMS.txt
- qa：shot_cmp_×14、CMP_r2_2_vs_r2_3b_track{1,2}.png、shot_params.csv/.md、framing_check.json、ref_shots_A/B.json（+bak）、camera_conflicts.json、camera_conflicts_precheck.json、path_overlay×4、seam_track*.png、seam_check.json、r2_3b_collision_summary.json、hidden_objects_track2.json、status_facts_r2_3b.json

## 7. 偏差
1. **OVERALL=FAIL**：墙门 18 帧未消；轨①接缝 Δx 超标。未自行再开修程，等 Jarvis 定（例如放宽接缝、优先消墙门、或允许 A_s05/B_s01 景别门软化）。
2. 灰模占比/俯角/中心与重测参考几乎逐位对齐（多数比值≈1.000），对照图需肉眼再核是否“过拟合数字、画面仍不对”。
3. 轨① A sh05 灰模占比 0.110 vs 参考 0.106（仍在 ±30% 内）；为接缝做了有限调整仍不够。
4. capacity 多次满载（astra ultra / 6.1 sol），按 10 分钟重试未降档；phase C 约 3 小时，phase R 约 1.2 小时。
5. 沿用：轨② A 南门 2.15m；轨② B 路径一处 90° 转弯；B_s03（源片 24s 后）未复刻。
