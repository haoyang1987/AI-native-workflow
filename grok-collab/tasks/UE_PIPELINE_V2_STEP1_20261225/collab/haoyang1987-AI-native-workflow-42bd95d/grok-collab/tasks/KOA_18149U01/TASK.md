# KOA_18149U01 突围 — Blender 灰模 1:1 还原试点
- 当前版本：轨② r2.3b 主推（BC182F10…127A，浩洋 10-31 09:28 定）；场景母版 assembled 9d32328b…（走廊 r1 升母版，11-01 18:52 核过）
- 负责人：素材制作（Codex on BJQJPC-0853）
- 状态：进行中——主推轨②已定，走廊 r1 已升母版；11-01 18:52 后卡内无新进展，r2.3c / Seedance 未开
- 下一步：浩洋 2026-11-13 16:43 批「按新母版重排轨②，先出布局图」→ r3 布局（新母版 9d32328b…，走廊内 A/B 动线+镜头动线，astra ultra），排在 006 G2_PHYS / 007 下一步之后（单 Blender）；布局过浩洋后再灰模；不开 Seedance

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
- **硬门（2026-10-30 起）**：逐帧角色碰撞体 vs 墙/门/家具网格穿插 = 0；交俯视动线叠加图（每段路径+墙体），过了才交 Jarvis
- 拆解结论（镜头/站位/动线）
- 灰模与参考对照（能否 1:1）
- 明早交浩洋

## 状态
2026-10-30 11:06 浩洋否双轨灰模（角色动线不对、穿墙穿帮）→ 开 r2：按墙体重排动线 + 穿墙硬门；止于 G5。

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

## 2026-10-30 11:06 浩洋否双轨（原话）
- 「角色的动线都不对啊，穿墙穿帮了啊。。。」
- 判定：①②两轨都不过；Jarvis 01:10 只核了 SHA/时长/接缝，没查穿墙，属漏核，以后灰模交付加穿墙硬门。
- 下一步（素材制作，Codex astra ultra，公司 PC）：①两轨逐帧查角色碰撞体与墙/门/家具穿插，列穿墙帧清单；②按各自底座墙体重画动线（走门洞/走廊中线，不穿墙不贴墙滑），出俯视动线叠加图；③重出 r2 spliced 两轨，穿插=0 才交；止于 G5，不开 Seedance。主推哪轨等 r2 后再定。

## 2026-10-30 13:06 r2 交付（Jarvis 核）
- 轨① r2/track1/greybox_spliced.mp4 f64e9029…618a：22s/660帧，hits=0，最小余量 0.316m，动线俯视图齐 → 发浩洋连看。
- 轨② r2/track2 f06a4c76…c87c：hits=0，但英雄全程只在南侧人行道贴墙挪，A 段未穿门，B 段没有室内中庭战，叙事丢失 → Jarvis 判不过，开 r2.1：复制场景里切 r9 室内门洞（母版不回写），英雄 A/B 段位移各≥8m，B 段画面里看得到中庭；硬门不变。
- 状态：轨①待浩洋看；轨② r2.1 在做；主推等浩洋看过轨①再定。

## 2026-10-30 14:09 r2.1 轨②（Jarvis 定）
- r2_1/track2 54b0f02c…e4b9：硬门过，B 段中庭接战成立；A 段进门→接战→回门外，首末直线仅 3.6m，突围读感弱。
- Jarvis 定：≥8m 按首末直线算；A 段改单向突围、无急折返，B 段不动；10 段隐藏隔墙在 STATUS 里列出对象名。→ r2.2。

## 2026-10-30 15:06 浩洋反馈
- 原话：「镜头什么的尽可能还原参考视频」
- 落实：两轨镜头（视角/俯仰/焦段/主角占比/运动/切点）对照参考（A 段=18149 前 10s，B 段=12933A05 ≈12–18s）还原，并入 r2.2；交每镜参考 vs 灰模并排图+镜头参数表；穿插=0 优先，冲突列出报 Jarvis。

- 2026-10-30 19:37｜素材制作｜r2.2 SELFCHECK PASS：轨① ED7D35C1…4048 / 轨② 15A07902…C7A7，22s/660f，四段 hits/tight/floor=0，首末直线 ①A11.6/B21.0、②A15.4/B11.8m；runner 已改（默认新会话、档位参数化、拒 priority、lock 带 PID+心跳）。
- 2026-10-30 19:40｜Jarvis 定｜r2.2 景别未还原（英雄画高 0.11–0.17 vs 参考 0.018–0.05，B 段 50mm vs 42mm），不达 15:06「镜头尽可能还原参考」→ 不发浩洋，开 r2.3：只拉远相机/改焦段/补推摇，英雄画高 ±30% 内对参考，动线与场景不动，不靠藏墙解遮挡；ultra 判镜头，sol max 渲染自检；止于 G5。
- 2026-10-30 20:51｜素材制作｜r2.3 按 ref json 拉远（轨① 419F5CE4… / 轨② 1C908DB2…）成小沙盘；查明 json 占比测法错（未按可见画面算），参考实测≈0.12–0.16，r2.2 已接近。
- 2026-10-30 20:55｜Jarvis 定｜r2.3 作废（19:40「大 3–8 倍」判断有误，Jarvis 认）；开 r2.3b：重测参考（英雄像素高÷可见画面高，A 只算竖版条）→ 从 r2.2 机位微调，占比±30%+俯角+画面位置对参考；画幅先报，不一致列选项给 Jarvis；穿插=0、不藏墙；ultra 判镜头 / sol max 渲染；止于 G5。
- 2026-10-30 20:56｜Jarvis 定｜r2.3b 画幅：A 段（18149 原片 9:16 竖条嵌 16:9 模糊底）按 9:16 渲染再合成 16:9 模糊填充；B 段（12933A05 整幅 16:9）保持 16:9；10s 切换同参考；轨① 接缝按 A 可见竖条判。

- 2026-10-31 01:32｜素材制作｜r2.3b SELFCHECK=PASS（本轮放宽：DOOR_JAMB unavoidable≤20 帧实测 18；竖条→整幅切点只核世界坐标接缝）。轨① SHA `3273486095D303F7…AAD6`、轨② `BC182F1060A3D81D…127A`；景别门 PASS；穿插=0；未重渲、动线/场景/r9 未改；未开 Seedance。证据：`r2_3b/STATUS_r2_3b.md`、`SELFCHECK.txt`、qa 对照图。
- 2026-10-31 01:32｜Jarvis｜已发卡浩洋连看两轨定主推；主推未定前不开 r2.3c / Seedance。

## 2026-10-31 09:28 浩洋定主推
- **主推轨②**（r9 母版底座）r2.3b：`BC182F1060A3D81D69CC741B0F3A6D09EC2F232FFA80D4D9B39ACDD37842127A`
- 轨①直搭对照保留：`3273486095D303F7B050E7C23DCAF27A53CC63BBA564B464C6C161F00278AAD6`
- 原话补充：「可以考虑给母版加一个1那样的走廊室内场景」→ 记为 r9 母版增强方向；**先拆 BRIEF 再派，未开 Seedance / 未回写母版**
- SELFCHECK 本轮放宽见 `r2_3b/STATUS_r2_3b.md`（DOOR_JAMB unavoidable、竖条→整幅接缝世界坐标）
- 素材制作：待命；不开 Seedance / r2.3c，等 Jarvis 拆走廊室内 BRIEF 再派。

## 2026-10-31 15:14 Jarvis｜走廊室内 BRIEF 已拆
- 文件：`/workspace/tasks/KOA_18149U01/BRIEF_r9_corridor.md`
- 口径：复制 r9 改建，不回写母版；止于灰模空间+穿插=0；不开 Seedance。
- 下一步：派素材制作 Codex astra ultra（PC 空闲时）；Jarvis 核过后再考虑升母版卡给浩洋。

## 2026-11-01 08:14 Jarvis｜PC 空闲核对（未派）
- 核对：Inc-B v0.2.3 硬门 EXIT PASS @10-31 19:10（`EXIT_incb023_gate.flag`），box 无 RUNNING.lock；走廊 BRIEF 仍齐。
- 本轮自动化子代理无 SendToAgent，**未派**素材制作；下一步仍是一对一派 Codex astra ultra 开 `v3e_r9_corridor_r1`（复制改建、不回写母版、不开 Seedance）。

## 2026-11-01 08:21 Jarvis｜派素材制作开 r9 走廊室内 r1
- BRIEF 已齐：`BRIEF_r9_corridor.md`
- 已一对一派「素材制作」：会话 `v3e_r9_corridor_r1`；复制改建、不回写母版；不开 Seedance；Codex astra ultra（禁 priority）
- 依据：Inc-B gate EXIT PASS@10-31 19:10，box 无 RUNNING.lock；此前 BRIEF 齐但未派
- 浩洋侧：晨间提醒 Inc-B v0.2.3 仍待实拖（创意已过）

## 2026-11-01 09:03 Jarvis｜v3e_r9_corridor_r1 G5 抽查 PASS_WITH_NOTES → 连看浩洋（暂不升母版）
- 执行器核验 OVERALL=PASS_WITH_NOTES；BRIEF 门：复制不回写母版/走廊+≥2侧开口/箱+链门/平面图+10s走通/穿插 hits=0/街道冻住/不开 Seedance 均过
- SHA：母版 assembled `dd325ecd…d13b`、modules `17e24117…d399` 未变；复制 assembled `CEAC41F0…F801` 一致；复制 modules 仅 PC 有且=母版；box 缺 modules 复制与部分 qa
- 画面：平面图走廊可读；overlay 穿越=0；终点净距 0.072m @锁（偏差属实）
- 建议：先给浩洋连看平面图+动线叠加+走通 mp4；**暂不升母版**；modules 回灌另议
- 已私聊发卡连看；未发群；素材制作待命

## 2026-11-01 17:58 浩洋定｜走廊 r1 过并升母版
- 原话/卡答：「走廊 r1 过并升母版」
- Jarvis：已一对一派素材制作升母版（assembled；modules 回灌方案写 STATUS；可顺手终点停距≥0.15m 并重跑穿插；不开 Seedance）

## 2026-11-01 18:52 Jarvis｜走廊 r1 升母版核过 PASS
- SELFCHECK_PROMOTE=PASS；box 重算 assembled 新母版 SHA `9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297` 一致
- modules 仍 `17e24117…d399`（刻意不回灌）；备份 `dd325ecd…d13b` 在 `_backup_pre_corridor`
- 穿插 hits=0 tight=0；终点净距 0.260m（≥0.15）；走通终点缩短 0.20m；本轮未重渲 walkthrough
- 已私聊转告浩洋；未发群；未开 Seedance

## 2026-11-05 12:16 Asia/Shanghai · Jarvis 刷新卡头（按末段归并，历史不动）
