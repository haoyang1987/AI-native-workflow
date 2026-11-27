# BRIEF · KOA_18149U01 r3 布局（新母版重排轨②，先出布局给浩洋看）
- 日期：2026-11-13（北京时间）；hop=1；派活：素材制作（Grok）；执行：公司 PC BJQJPC-0853 Codex
- 档位：gpt-6-astra，reasoning effort=ultra，speed=default（priority 禁开）——走廊内 A/B 动线与镜头判断（AGENTS §6.1 第 3 条）
- 截止时间：自 HEADER_OK 起 90 分钟（Asia/Shanghai）。派活岗只建该时刻一次性兜底例程，禁止周期看守；到点无 EXIT 一对一报 Jarvis，例程自删、不续期。
- 工程目录 W=`C:\Users\Administrator\koa_18149u01\r3_layout`（新目录）。禁止写入 r2 / r2_1 / r2_2 / r2_3 / r2_3b 旧树，禁止回写母版。
- 流程 skill：`codex-dispatch`、`blender-greybox-delivery`。**本阶段只出布局示意图，每个分镜一张，不出灰模成片、不做 G5、不开 Seedance、不开 r3 灰模。**
- **本文件为草稿，未接到 Jarvis 启动指令不得开会话。** 启动条件：006 G2_PHYS 与 007 下一步（L4，以及若已开的后续）均已收口，且 MCP（127.0.0.1:9876）空闲；无第二份 Blender；无本任务 RUNNING.lock。排在 006 / 007 之后，不得与它们双开。不杀其他任务进程。

## 1. 目标一句话
浩洋 2026-11-13 16:43 批：「KOA_18149U01 按新母版重排轨②，先出布局图。」在新母版 assembled 9d32328b…（已含走廊 r1，只读复制件）上，为轨② r2.3b（成片 BC182F10…127A）重新设计走廊内的 A/B 动线和镜头动线。只出布局：每个分镜一张实机位静帧 + 一张俯视（站位、来怪/敌向、镜头动线）。对照口径沿用 r2.3b。浩洋看过布局后再开灰模（另写 BRIEF）。不改母版、不开 Seedance。

## 2. 输入锁（SHA256 全长，开工前重算，任一不对就停）
- 新母版 M=`C:\Users\Administrator\k2_scn01\v3e_r9_build`（只读，含走廊 r1，11-01 18:52 升版核过）：assembled 9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297；modules 17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399。拷入 `W\work\KOA_18149U01_r3_layout.blend` 后先核复制件 SHA=9d32328b…（或记录实际拷后 SHA，须与锁值一致）再改，只改复制件。
- 轨② r2.3b 成片（只读对照，不覆盖、不重渲）：`/workspace/tasks/KOA_18149U01/r2_3b/track2/greybox_spliced.mp4` = bc182f1060a3d81d69cc741b0f3a6d09ec2f232ffa80d4d9b39acdd37842127a（PC 同相对路径 `koa_18149u01\r2_3b\track2\greybox_spliced.mp4`）。注意：r2.3b 是在升走廊之前的旧 assembled `dd325ecd…` 上做的街景动线，本轮要在**新走廊**里重排，不得把旧路径原样贴进新母版。
- 轨① r2.3b 直搭对照保留（只读，主对照之一）：`r2_3b/track1/greybox_spliced.mp4` = 3273486095d303f7b050e7c23dcaf27a53cc63bba564b464c6c161f00278aad6
- 对照口径用的 r2.3b 测值（只读）：ref_shots_A = 305006df806e91319172b9ee4115372bdf70a3fd7cce716767916e82d36cc4e3；ref_shots_B = c4c19152e2c64c33889262a3ace417802df78476548752ff2651c2cb7587a845；framing_check = 6d7d909f83b72df6b1e8c3be41e9c7aae66e89ac35073c06d2edb586fbff1839；shot_params.md = c967873673094593d333005ebe3166860b646a8f31bc4635d71d722389b372d5；STATUS_r2_3b.md 见 `/workspace/tasks/KOA_18149U01/r2_3b/STATUS_r2_3b.md`
- 参考片 A：`/workspace/tasks/KOA_18149U01/KOA_18149U01.mp4` = cddf45789b64e1e1e1d12a586f496115d84e7c58d4f09695dba93c5540abdf24（39.17s / 1920×1080 / 30fps；本段只用前 10s，可见画面为 9:16 竖条，源片 x656–1263 的 608×1080）
- 参考片 B：`/workspace/tasks/KOA_18149U01/source/KOA_12933A05.mp4` = c48b6a6e1280edf6a1f8e58217f461dd6aa4d6e2be25e3aa7ca11fdfbcd1e59e（取 ≈12–24s，12s，对齐 B 段 10–22s；Jarvis 10-30 已定以 01:10 记录为准，15:06「12–18s」是转述笔误）
- 规则：AGENTS.md 0b557dc3de500a39318b863997141d89a509b2423734806f58363bfa5723acfc（只读 §6）；K2.md 6e0eb753a21f6647ee2fbc77847f207b21dfcc562028434f976cd2dfc40c6505

## 3. 对照口径（沿用 r2.3b，本轮用于布局静帧）
这些是 r2.3b 已生效、本轮布局必须对齐的口径，不是新造：
- 结构：A = 18149 前 10s（室外靠近 → 入室走廊清怪 → 搜箱 → 链门），B = 12933≈12–24s（12s，室内中庭/走廊战），接缝 @10.000s。成片规划仍是 22s / 660 帧 / 30fps，本轮不出成片，只按这七个分镜出静帧。
- 分镜：轨② A_sh01–A_sh05、B_sh01–B_sh02（与 r2.3b shot_params 七镜对应）。每个分镜一张实机位静帧 + 一张俯视图。
- 画幅：A 段按 9:16（608×1080）出实机位静帧（与参考可见竖条一致）；B 段按 16:9（1280×720）。俯视图可另用方形/横图，须标明比例。
- 动线：走门洞和走廊中线，不穿墙、不贴墙滑。A 段单向突围、无急折返，**首末直线 ≥8m**（按首末直线算，不是累计路程）。B 段首末直线也 ≥8m。r2.3b 轨②实测 A 15.38m、B 11.78m（B 有一处 90° 转弯，当时为软注）；本轮在新走廊重排，数字重测，不得把旧 15.38 / 11.78 写成已达到。
- 镜头：「镜头什么的尽可能还原参考视频」（浩洋 10-30 15:06）。每个镜头的英雄高度占比 = 英雄像素高 ÷ 可见画面高（A 只算竖条），落在 r2.3b 重测参考值的 ±30% 内；俯角、英雄画面中心也要对参考。r2.3b 参考占比约 A 0.104/0.119/0.131/0.124/0.106、俯角 50°；B 0.135/0.142、俯角 48°（以 ref_shots JSON 为准）。布局静帧先按这个估，写入 `qa\framing_plan.json`；灰模阶段再做硬门。
- 主对照：①参考直搭灰模（轨① r2.3b 保留）vs ②本轮新母版布局静帧；另外出与轨② r2.3b 旧街景动线的对照，用来看出走廊重排带来的变化。旧 r8 plate 不作主对照。
- 穿插：静帧时刻角色碰撞体 vs 墙/门/家具 hits=0。r2.3b 对 DOOR_JAMB 的 18/20 帧放宽**仅适用于当时那一版成片**，本轮布局不自动沿用；静帧必须 hits=0。灰模阶段是否再放宽，待 Jarvis 定（写「待补」）。
- 不准靠隐藏墙来解遮挡。r2.2/r2.3b 曾隐藏的隔墙名单不得在新母版上默认再藏；若复制件必须处理阻挡，逐项写入 `qa\corridor_edits.json`（对象名、原位置、处理方式），能走新走廊门洞就走门洞。
- 镜头还原与穿插冲突时，穿插=0 优先，冲突列出报 Jarvis。

## 4. 本阶段要做的（只在复制件上）
1. 先在新母版复制件里走通走廊 r1：标入口、主走廊、侧室开口、可搜箱、链门（升母版时已有的对象用真实对象名）。写 `qa\corridor_inventory.json`。
2. 按 §3 重设计轨② A/B 路径和镜头：A 用新走廊完成「入室→清怪/搜箱→链门」的单向突围；B 用走廊/中庭做接战，画面里要能看见室内空间（这是 r2 时轨②被判叙事丢失、r2.1 才补上的点，本轮不能再丢）。写出 `qa\path_plan.json`（每段起止坐标、首末直线、最大转角）和 `qa\camera_plan.json`（每分镜机位/俯角/焦段/占比估计）。
3. 按参考和 r2.3b 七镜出图（见 §5）。
4. 母版前后 SHA 必须仍是 9d32328b… / 17e24117…。

## 5. 交付（止于布局）
- 七镜实机位静帧：`out\A_sh01_cam.png` … `A_sh05_cam.png`（608×1080）、`out\B_sh01_cam.png`、`B_sh02_cam.png`（1280×720）。
- 七镜俯视图：`out\A_sh01_top.png` … 与 `out\B_sh0N_top.png`（站位、敌向、镜头动线、箱/链门，中文图例）。
- 并排：每镜「参考 | r2.3b 轨② | 本轮 L 静帧」`out\compare\A_sh0N_sidebyside.png`（B 同样）；总览 `out\KOA_18149U01_r3_overview.png`（含 A/B 俯视动线叠加）。
- `qa\collision_stills.json`（hits=0）；`qa\base_sha_before.json` / `after.json`；`qa\src_copy_sha_before.json`。
- STATUS.md 简体中文 UTF-8：事实 / 假设 / 待验证分开写；写清新走廊怎么用、与 r2.3b 旧动线的差异、首末直线实测、未沿用 JAMB 放宽。
- EXIT：`W\EXIT_R3_LAYOUT.json` = {result PASS|FAIL, session, stage:"R3_LAYOUT", base_sha_before, base_sha_after, evidence:[{check,path,sha256}]}，以上每个文件各一项。合法 JSON 一次写成（UTF-8 无 BOM）。runner 覆写前先备份；校验存在、SHA、mtime、母版前后 SHA=锁值、r2_3b 树未改、七镜 cam/top/sidebyside 齐全、A 静帧 608×1080、B 静帧 1280×720、collision hits=0、path_plan 记录的 A/B 首末直线各 ≥8m；任一不符写 FAIL。

## 6. 不要做
- 不出灰模成片，不重渲 r2.3b，不做 G5，不开 Seedance，不升/不改母版。
- 不改轨①；不把旧 r9（dd325ecd…）再当底座。
- 不把假设写成已验证；不向浩洋或 K2 群发中间过程。
- 不等本轮「顺便」开 006 / 007。

## 7. 浩洋最新原话（仍生效）
- 2026-11-13 16:43：「KOA_18149U01 按新母版重排轨②，先出布局图」
- 2026-11-01 17:58：「走廊 r1 过并升母版」
- 2026-10-31 09:28：主推轨② r2.3b（`BC182F1060A3D81D…127A`）；「可以考虑给母版加一个1那样的走廊室内场景」（走廊已升，本轮是在新母版上重排轨②）
- 2026-10-30 15:06：「镜头什么的尽可能还原参考视频」
- 2026-10-30 11:06：「角色的动线都不对啊，穿墙穿帮了啊。。。」
- 2026-10-30 00:34：「对比的是直接用参考给codex搭的灰模」

## 8. 收口
- 素材制作收 EXIT → 证据拷回 box `/workspace/tasks/KOA_18149U01/r3_layout/` → 报 Jarvis。Jarvis 核收后把布局图交浩洋看；他点头后再写灰模 BRIEF 并派。中间过程不向浩洋或 K2 群发。
