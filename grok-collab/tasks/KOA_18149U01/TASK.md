# KOA_18149U01 突围 — Blender 灰模 1:1 还原试点

## 目标（浩洋 2026-10-29 23:32）
用我们研究的复刻方法拆这条参考片，并在已搭的 Blender 场景里完整还原灰模。能还原得一模一样 = 第一阶段目标达成。

## 参考片
- 内网 URL：funpub-material…/b6032062ff49f54880b630b0f7327803.mp4（KOA_18149U01_169_EN_YWF_20261019_FP_突围）
- 须在公司 PC（BJQJPC-0853）内网下载/打开
- 本地目标：C:\\Users\\Public\\K2_ref_videos\\KOA_18149U01.mp4

## 流程
按 GitHub haoyang1987/AI-native-workflow → playable_ad_video_understanding_blender_seedance_workflow_v1.md：参考理解 → Blender 灰模。场景底座用 **已冻母版** `K2_SCN01/v3e_r9_build/K2_SCN01_assembled_v3e_r9.blend`（assembled dd325ecd…；modules 17e24117…）。走 Codex astra ultra。

## 负责人
素材制作（Codex on BJQJPC-0853）

## 验收
- 拆解结论（镜头/站位/动线）
- 灰模与参考对照（能否 1:1）
- 明早交浩洋

## 状态
2026-10-30 01:10 双轨 G5 已出（failures=0）；Jarvis 已核，明早发卡浩洋连看。

## 2026-10-29 23:33
- PC 已下载：C:\\Users\\Public\\K2_ref_videos\\KOA_18149U01.mp4（7790592B）
- box 副本：/workspace/tasks/KOA_18149U01/KOA_18149U01.mp4

## 2026-10-29 23:35 浩洋收窄目标
- 不必整条 1:1。方案：18149 前 10 秒灰模还原 + 另一条结构接近的 K2 参考后半段灰模还原，在 Blender 里顺畅拼接。
- 目的：还原后能自由调节奏、镜头动线。
- 后半段：从浩洋此前发过的 K2 参考里挑；Jarvis 筛选中。

## 2026-10-29 23:42 后半段拼接候选（Jarvis）

- 报告：`/workspace/tasks/KOA_18149U01/SPLICE_CANDIDATES.md`
- 18149 片源已稳定：PC `C:\Users\Public\K2_ref_videos\KOA_18149U01.mp4` = **15277131 B**，SHA256 `CDDF45789B64E1E1E1D12A586F496115D84E7C58D4F09695DBA93C5540ABDF24`；39.17s / 1920×1080 / 30fps；box 同 SHA 副本已齐；前 10s 帧在 `frames_10s/`。
- **主推后半段：KOA_12933A05**（`…/k2_dsp_raw/KOA_12933A05.mp4`）— 接在 18149 ≈10s（搜刮→链门），取 12933 ≈12–18s 起室内中庭/走廊战；同为等距室内突围结构。
- **次选：KOA_14286A06** — 若必须贴 K2_SCN01 民房户外底座，接 14286 ≈15–25s 路口来怪（需破门出户外跳切）。
- 前 10s 结构摘要：室外靠近建筑 → 入室走廊清锥帽怪/狗 → 搜绿箱 → 链门锁门（自然拼接点）。

## 2026-10-29 23:42 Jarvis 定后半段
- 主推 KOA_12933A05（接 18149@≈10s → 12933@≈12–18s 室内战）。次选 14286A06（须户外底座时）。
- 已派素材制作两条灰模还原+拼接。

## 2026-10-30 00:33 浩洋：用 r9 母版试做本条
- 原话：「用这个模板也尝试下做刚才那条K2素材，看看效果」（接 r9 冻成母版）。
- Jarvis：底座从核对用的 r8 assembled 改为 **r9 母版** `…/v3e_r9_build/K2_SCN01_assembled_v3e_r9.blend`（SHA dd325ecd…）。范围仍是 A=18149 0–10s + B=12933≈12–36s 拼接，止于 G5，不开 Seedance。
- 已在跑的 r8 底座 plate 可留作对照；本轮主交付以 r9 底座灰模+拼接对照为准。已派素材制作。

## 2026-10-30 00:34 浩洋澄清对照口径
- 原话：「对比的是直接用参考给codex搭的灰模」
- Jarvis：主对照 = **参考直搭灰模**（不套 SCN01 母版） vs **r9 母版底座灰模**；旧 r8 plate 不作主对照。两条都交同镜头/同段，再看效果。已改派素材制作。

## 2026-10-30 01:10 Jarvis 核双轨灰模 → 明早发卡
- failures=0；主对照①直搭 `track1/greybox_spliced.mp4` SHA `1ed22f49…` vs ②r9 `track2/greybox_spliced.mp4` SHA `50911c74…`（各 22s，接缝@10s）；底座 r9 `DD325ECD…` 未回写母版。
- CMP：`qa/CMP_track1_vs_track2.png`（A）`20760aed…`；`track2/qa/CMP_track1_vs_track2_B.png` `0f719f97…`。
- Jarvis：像素 1:1 否；结构/拼接两轨均可；①更贴参考室内走廊，②落在 r9 街景（差异即要看的点）；可调节奏/镜头。B 取 12933≈12–24s（12s）。止于 G5。
- 浩洋已睡；材料留私聊，明早连看再定。
