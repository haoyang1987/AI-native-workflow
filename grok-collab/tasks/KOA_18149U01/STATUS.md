更新时间：2026-10-30 00:33 Asia/Shanghai（底座改 r9 母版）

# KOA_18149U01 STATUS（试点灰模 G5）

更新时间：2026-10-29 23:58 Asia/Shanghai

## 范围（浩洋口径）
- **Greybox A**：KOA_18149U01 **0–10s**（室外雾夜→入室清怪→搜箱→链门）
- **Greybox B**：KOA_12933A05 **≈12–24/28s**（中庭/走廊→Boss前）；14286 本轮不做
- **拼接**：A 链门 @10s → B 下一室内战区；`greybox_spliced.mp4`
- **止于 G5**，不开 Seedance

## 片源核验
| 文件 | SHA256 | bytes |
|------|--------|------:|
| KOA_18149U01.mp4 | CDDF45789B64E1E1E1D12A586F496115D84E7C58D4F09695DBA93C5540ABDF24 | 15277131 |
| KOA_12933A05.mp4 | C48B6A6E1280EDF6A1F8E58217F461DD6AA4D6E2BE25E3AA7CA11FDFBCD1E59E | 85714171 |
| r8 assembled (旧底座对照) | 448C369DD9610D8950F968DB2C6C6D7A745BC1B7AE3CC7D2D352EDEBB7022C0B | 649428 |
| **r9 assembled（本轮母版底座）** | DD325ECD673F4404AC8D58695F8DEBDCDC03703E4FC4253FE68CECA817DFD13B | — |

## 阶段
| Gate | 状态 |
|------|------|
| G0 project_contract | 已写 |
| G1 source_manifest + proxy_10s + keyframes | 已写（A）；B 抽帧已做 |
| G2 breakdown/notes O/I/H | A 已写；B 摘要已写 |
| G3 shot_list + 布局示意图 | A/B PNG 已出 |
| G4 scene_contract | A/B 已写 |
| G5 greybox plate | **改用 r9 母版重跑**（浩洋 00:33）；主对照=参考直搭灰模 vs r9 母版；旧 r8 plate 不作主对照；A/B 排队 |

## 能否 1:1
待 A/B plate + CMP 出后定稿。预期：**拓扑/时序/机位可达结构级 1:1 意图**；角色皮/UI/特效不做像素级死拷（soft-poly 灰模门禁）。

## 可调性（目标）
拼接后应能在 Blender 调节奏关键帧与相机 ortho/跟拍路径，不焊死模块。
