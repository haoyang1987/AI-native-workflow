# KOA_18149U01 STATUS — 双轨灰模对照（G5 收口）

更新：2026-10-30 01:08 Asia/Shanghai  
**failures=0**

## 对照口径（浩洋澄清 · 已执行）
主对照 = **轨①直搭** vs **轨② r9 母版底座**，**不是**旧 r8 plate。

| 轨 | 含义 | 判定依据 |
|----|------|----------|
| **① 直搭** | 按参考片拓扑 `factory-startup` 新建 soft-poly | `scene/build_greybox_AB.py` **无** open/link r8/r9 assembled |
| **② r9 底座** | open 核过 SHA 的 r9 assembled，overlay 胶囊/事件 | `scene/build_track2_r9.py` 强制 base SHA=`DD325ECD…`；日志已记 `opened …/base/K2_SCN01_assembled_v3e_r9.blend` |

旧 r8 plate **不作主对照**（只读核过 SHA，文件保留不删）。

## 范围
- A = KOA_18149U01 **0–10s**
- B = KOA_12933A05 **≈12–24s**（本地 12s；STATUS 已定，未延到 36s）
- 拼接：A@链门 **10.000s** → B；两轨均为 10+12=**22s**
- 止于 **G5**；**不开 Seedance**
- G0–G4 拆解沿用，不重做

## 底座 / 片源 SHA（PC=box 已核）
| 文件 | SHA256 | bytes |
|------|--------|------:|
| KOA_18149U01.mp4 | `CDDF45789B64E1E1E1D12A586F496115D84E7C58D4F09695DBA93C5540ABDF24` | 15277131 |
| KOA_12933A05.mp4 | `C48B6A6E1280EDF6A1F8E58217F461DD6AA4D6E2BE25E3AA7CA11FDFBCD1E59E` | 85714171 |
| **r9 assembled（轨②底座）** | `DD325ECD673F4404AC8D58695F8DEBDCDC03703E4FC4253FE68CECA817DFD13B` | 685956 |
| **r9 modules** | `17E241179EF0CD9B2159E9E69E403F71504FA2DCD8AA0C8245082CE009A5D399` | 545738 |
| r8 assembled（非主对照） | `448C369DD9610D8950F968DB2C6C6D7A745BC1B7AE3CC7D2D352EDEBB7022C0B` | 649428 |

PC：`C:\Users\Administrator\koa_18149u01\base\`（CopyFromBox 后 `OK=True`）  
box：`/workspace/tasks/KOA_18149U01/base/`

## 轨① 直搭 — 完整 SHA
| 产物 | box 路径 | SHA256 | 规格 |
|------|----------|--------|------|
| A | `track1/greybox_A/plate_main.mp4`（= `greybox/plate_main.mp4`） | `2D0939DCF85262C80756DF4BC9869B230A6FAA03DA1A05AB25ED00BAC165EC88` | 10s 1920×1080 |
| B | `track1/greybox_B/plate_main.mp4`（= `greybox_b/plate_main.mp4`） | `81F6D51A6D8463B38989E04417125487294EB0F421F59C7D02F7EBB6DA82E905` | 12s 1280×720 |
| spliced | `track1/greybox_spliced.mp4`（= `greybox/greybox_spliced.mp4`） | `1ED22F49287729124BDEC146D6166B5B52CE6B9D0F9CC788E00CA8487C8AE181` | **22s** 接缝@10.0s |
| CMP ref | `track1/qa/CMP_ref_vs_track1_A.png` / `_B.png` | — | — |

## 轨② r9 底座 — 完整 SHA
| 产物 | box 路径 | SHA256 | 规格 |
|------|----------|--------|------|
| A | `track2/greybox_A/plate_main.mp4` | `C7226613276B923B9B6422A2AFC818D3FA02FC4A265D626FEFECAD9EF17489D3` | 10s 1280×720 |
| B | `track2/greybox_B/plate_main.mp4` | `34B0BC6A6BDB2B264C9A6DB8715C0BC9E1DF59A18DDF3AFDE20E463B90D2744D` | 12s 1280×720 |
| spliced | `track2/greybox_spliced.mp4` | `50911C7441F8B9D94A83085B735AE37F295846B519F602973354498B0F42F805` | **22s** 接缝@10.0s |
| blend | `track2/scene/track2_A_r9.blend` / `track2_B_r9.blend`（PC） | — | 自 base 另存，未回写 base |

## 主对照图 ①vs②（同段时长）
| CMP | 路径 |
|-----|------|
| A 0–10s | `track2/qa/CMP_track1_vs_track2_A.png`（alias `qa/CMP_track1_vs_track2.png`） |
| B 12s | `track2/qa/CMP_track1_vs_track2_B.png` |
| JSON | `qa/dual_track_review.json` |

## 结论
1. **像素级 1:1**：**否**（soft-poly 灰模门禁；不追皮/UI）。
2. **结构级**：轨①更贴参考室内走廊拓扑；轨②在 r9 街景母版上承载同段节拍（南街靠近→交战/搜刮代理→东侧链门拼接→仓库向 Boss 门槛），**底座差异正是双轨要对照的点**。
3. **拼接顺畅**：两轨均可 A@10s→B，时长对齐 22s。
4. **可调节奏/镜头动线**：**是**（关键帧路径 + ortho 跟拍 + 模块不焊死 + 同胶囊人）；轨②还可复用 r9 街道路线/进出点冻结语义。
5. **failures=0**（本试点渲染/编码/SHA 核验均通过）。

## PC 镜像
`C:\Users\Administrator\koa_18149u01\` 下 `track1\` / `track2\` / `base\` / `greybox\` / `greybox_b\` 与 box 对应；逐文件 CopyToBox/CopyFromBox，无 zip。
