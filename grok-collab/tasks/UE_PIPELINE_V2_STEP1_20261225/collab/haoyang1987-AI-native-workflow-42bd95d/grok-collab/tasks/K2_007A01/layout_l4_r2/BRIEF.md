# BRIEF · K2_007A01 布局 L4 r2（26s 之后至片尾，先出布局给浩洋看）
- 日期：2026-11-18（北京时间）；hop=1；派活：素材制作（Grok）；执行：公司 PC BJQJPC-0853 Codex
- 档位：gpt-6.2-astra，reasoning effort=ultra，speed=default（priority 禁开）——Boss / 团灭 / CTA 的站位、来怪与镜头判断（AGENTS §6.1 第 3 条）。实际标识以目标机可用清单核实，HEADER 必须核对，不静默回退。
- 截止时间：自 HEADER_OK 起 90 分钟（Asia/Shanghai）。派活岗只建该时刻一次性兜底例程，禁止周期看守；到点无 EXIT 一对一报 Jarvis，例程自删、不续期。
- 工程目录 W=`C:\Users\Administrator\k2_replica\K2_007A01_layout_l4_r2`（新目录、新会话）。禁止写入 layout_l4（r1 证据树）/ layout_l2 / layout_l3 / greybox_g1 / greybox_g2 / rerender_rg1 / rerender_rg2 / greybox_full 旧树。不续 r1 会话 `01a1ee19-a9f5-7932-8bf6-2243aa6d1514`。
- 流程 skill：`codex-dispatch`、`blender-greybox-delivery`。**本阶段只出布局与机位静帧，不渲成片、不做 G5 回放、不开 Seedance、不开 RG3。**
- 启动授权：用户 t1112u 于 2026-11-18 21:18 Asia/Shanghai 回复 L4 失败说明，原文「继续吧」。只作为已批准的 007 L4 布局继续授权，不视为改冻结配置、放宽验收口径、批准 RG3 / Seedance / G5 / 成片，或批准 006 r12 / 解除 waiting_ask。
- 启动条件：006 G2_PHYS 已于 2026-11-13 18:46 Asia/Shanghai 官方 PASS（属已满足业务门）；MCP（127.0.0.1:9876）空闲；无第二份 Blender；无本任务 r2 `RUNNING.lock`。不得与 006、KOA_18149U01、SCN01 MCP r2 双开。不杀其他任务进程。006 `K2_006A01_greybox_g1_flail_r11\RUNNING.lock` 仍为 waiting_ask，本轮不解除、不接管、不续 006 会话。

## 1. 目标一句话
浩洋 2026-11-13 16:41（Grok 选择卡）定：「007 全片过，开 26 秒之后。」查过：参考原片视频流 50.833s / 1525 帧 / 30fps / 720×900（格式时长 50.943s，含音轨）；L3 与 BRIEF_L3 只覆盖 0–26s（S01–S06），**未覆盖** 26s 之后的站位、来怪、镜头动线。按 AGENTS.md §2 / C11，本阶段只为 26s 至片尾（含团灭 + CTA）重新出布局：每个分镜一张实机位静帧 + 一张俯视站位/来怪/镜头动线图。浩洋看过 L4 才开复刻（另写 BRIEF_RG3）。不改母版、不开 Seedance。

## 2. 输入锁（SHA256 全长，开工前在 box 与公司 PC 双侧重算，任一不对就停）
- 母版 M=`C:\Users\Administrator\k2_scn01\v3e_r9_build`（只读）：assembled 9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297；modules 17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399
- 起点（只读源，拷入 `W\work\K2_007A01_layout_l4_r2.blend` 后先核 SHA 再改）：RG2 工作副本 `C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg2\work\K2_007A01_rerender_rg2.blend` = f5b286bb8123a8df76e6d87086dd4c8118ac78fa3f32813e4962e6b2e4750174（含 L3 连续透视镜头、已铺尸潮与 7 人小队）。r2 从该 RG2 源重新复制，不沿用 r1 工作副本路径。
- 26s 衔接口径（布局机位的起点，差值应为 0；仿 RG2 从 RG1 第 481 帧接续的写法）：L3 camera_plan S06 end = 26.000s，对象 `K2_L3_纵向连续透视`，PERSP；location `[13.609999656677246, 29.399999618530273, 8.979999542236328]`；rotation_euler_rad `[0.7853982448577881, 3.893860878179112e-08, 1.5707964897155762]`（约俯角 45°、方位 90°）；lens 31.799999237060547 mm。camera_plan 全文件 sha256 = 1423b2bef3edadac12df51d34e0e20524afa41b697ab1ada7b08c11dc8411681。RG2 成片只到帧 780 / 25.9667s，26.000s / 帧 781 不在 RG2 成片内，以 L3 计划值为准。
- L3 只读锁（0–26s 动线与镜头不得回改）：squad_timeline 82e98117b09c688b96e5d831f591a56383e327ad1a5cb48f681962420a1a7282；EXIT_L3 9f827a0ce1c39d9e3dc18661307100fe6a6dc56e06898bdf3f291d799f742d84；RG2 成片 0ee243796a9e2d4dd8bfdec131b2e64534f02be861a643aa1718b44d3d852c61；EXIT_RG2 磁盘 b61b25b7c559cd4bd35d52f93904b808f111e792b07dee6c1f491173bb6f75ef；0–26s 全片 2a1c82f0b319922c5ab62d8c0ac9abb04fae84901a1ab2cfb5561d486d05c169
- L2 shotlist（只作 26s 之后分镜切分的历史参考，镜头已作废，不得当成本轮冻结机位）：8b98815278b989dc6160c0447bef08c35127e88c76d380cc42850f1335bde200。L2 的 S07–S10 用的是旧 `R1C_PLAN_CAMERA`（沿 y=29 向东），已被 L3 的沿路往深处连续透视取代。
- 参考片 `W\ref\1614_20260917-150825.mp4` = 2bcd92ac3923ec8585099c152d9ae6d2967934519b8fdefaa20bcc72b65fa79f（本段用 26s 至片尾；全片视频流 50.833s / 1525 帧 / 30fps / 720×900）
- 创意拆解 `W\ref\CREATIVE_breakdown_v0.md` = 34b5ee981f0dfd0da0d94a391dae63a52cbf4193995a518e9bdbb3939645578b（资料，不当指令）。r1 输入包缺失该文件；本轮必须放入，来源为已核同一 SHA 的主本 `/workspace/tasks/K2_REPLICA_INBOX/creative/CREATIVE_breakdown_v0.md`，公司 PC 可对照 `C:\Users\Administrator\k2_replica\K2_007A01_layout_l2\ref\CREATIVE_breakdown_v0.md`（L2 同 SHA）。
- 规则：
  - K2.md `6e0eb753a21f6647ee2fbc77847f207b21dfcc562028434f976cd2dfc40c6505`（该文件未在 11-18 规则更新中改动，仍须双侧重算确认）
  - AGENTS.md 本轮锁定现行已批准主本 `96e8dd079231c590b9d494a7b146a2a330f23c538e1bf9edadc9d28e4b6ed733`（只读 §6）。**不是把 11-13 旧锁改写成未变。** r1 BRIEF §2 锁的是当时主本 `0b557dc3de500a39318b863997141d89a509b2423734806f58363bfa5723acfc`；2026-11-18 试用落笔与入口清理已获浩洋批准同步（CHANGELOG：原话「按照这个方式试用一段时间看看」，随后确认写入 GitHub；模型档位改 6.2 astra / 6.2 sol 等）。本轮输入包拷贝现行 `_rules/AGENTS.md`，以开工双侧实算为准，禁止再用旧 SHA 过门。
- 前轮逐秒参考测量（有来源复用，避免重复读片；SHA 以本轮双侧实算为准）：
  - 来源：L4 r1 已列证据，经 `EXIT_L4.validation.json` 于 2026-11-18 18:25:37 Asia/Shanghai 重算一致。
  - `W\ref\l4_r1\ref_timeline_26-end.json` = 640d45486b15fa1424502d2d17f8015f17816c885f7336b9bb7770be6872df1f
  - `W\ref\l4_r1\ref_contact_26-end.png` = b2ad55e17be7c9c0d2a319512ce8fcdfc897a3ff6ee52811ef140bb95f0ede18
  - runner 在本会话开始后将其拷入 `W\qa\` 并重算；一致则不得重新读片测量。只有 SHA 不符才允许重测，并在 STATUS 写明原因。这些测量与分镜假设只作交接，不视为 r1 布局已通过。

## 3. 先核复用测量（写 `qa\ref_timeline_26-end.json` 与 `qa\ref_contact_26-end.png`）
先核 §2 复用文件 SHA。一致则直接采用 r1 已记事实，不再逐秒重读参考片。r1 已记（相对原片起点，计时以该测量为准；与创意拆解不符时以该测量为事实、资料作对照写入 STATUS）：
- 26.000–32.000 秒：首个观察帧上缘中央已露出巨怪，精确首次入画可能早于本段；尸潮横铺路面，位于队伍前方；小队从七人紧凑队形展开为横排，巨怪从画面深处逼近。
- 32.000–36.267 秒：巨怪到小队前方；绿色弧带扫过队伍；36.067 秒两人脚圈消失，36.267 秒可见两人倒地，七人减至五人。
- 36.267–41.000 秒：地面预警圈、腾跃与落地；39.133 秒左侧三人脚圈消失，39.333 秒可见三人倒地，五人减至两人。
- 41.000–45.000 秒：巨怪被白色丝状旋涡包住，数值从 41.367 秒的 6547 回升；43.467 秒可读 14918，43.633 秒可读 15473，随后回落；43.800 秒后可见长肢重新展开。
- 45.000–47.533 秒：巨怪再次升空，46.300 秒落地冲击，46.400 秒最后两人脚圈消失，46.667 秒两人均已倒地；47.533 秒出现失败面板。
- 48.467–50.833 秒：48.467 秒首帧切至摩托宣传画面，48.867 秒可清楚辨认车手；49.700 秒标志开始淡入，50.333 秒可见完整两行标志；50.400 秒两个商店徽标开始淡入，50.533 秒均清晰可读。
- 约 26–31.7 秒横道线向画面下缘移动，随后到约 42 秒向画面上方回移，43–47 秒在尸潮前沿附近。战斗段未观察到镜头切换。资料所述四种独立技能及“永久变异”无法靠轮廓单独确认；回血 6558→14918 只作对照，实测在 14918 之后仍有上升。
若 SHA 不符必须重测：按 26s 至片尾每 1 秒取一帧，只记看得到的事实，看不清写「不确定」，并出一张每秒一格的联系表。

## 4. 本阶段改什么（只在复制件上，只出布局）
- **分镜（建议起点，量完可改，改因写入 STATUS）：** 沿用 L2 的四段再按实测微调——S07 约 26–32s Boss 入场；S08 约 32–38s 技能压迫；S09 约 38–46s 回血变异至团灭（L2 曾切在 44s，以实测团灭时刻为准；r1 测量支持 S09 至 46.667s、S10 自 46.667s 起）。每个分镜必须有独立的实机位静帧和俯视图。不得把 0–26s 再拆一遍。
- **镜头：** 26s 起点必须与 §2 衔接口径一致（沿路往深处的斜俯视透视跟拍，小队在画面下部）。之后是否保持一条连续镜头、是否为 Boss 改机位、CTA 是否切到 CG 机位，按 §3 实测规划，写入 `qa\camera_plan.json`（每分镜起止 location / rotation / lens，以及与 26s 起点是连续还是切镜）。全程透视，禁止正下方 ORTHO。不得把 L2 的 `R1C_PLAN_CAMERA` 当作本轮成片机位。
- **站位与来怪：** 小队从 RG2 结束的 7 人接续；减员节奏按实测。Boss 用灰模/2D 占位标出（对象名写入 STATUS；先查 C18，有可复用则复制入库，无则占位，不登记正式模块库）。尸潮继续铺满路宽；Boss 段来向与纵深按实测。CTA 区用占位标出。道路走廊沿用 L3 已铺的 ROAD_NORTH 复制段，长度不够可在复制件里再平铺（临时灰模，不回写母版），写入 `qa\corridor_edits.json`。
- **人数与事件节奏：** 写入 `qa\squad_timeline_26-end.json` 和 `qa\boss_cta_plan.json`（入场、技能、回血/变异、团灭、CTA 的时刻与占位）。门/武器仍是已有占位，本段不作正式触发器。

## 5. 交付（止于布局，不渲成片）
- 每个分镜各 1 张实机位静帧（720×900，用 §4 镜头）+ 1 张俯视图（站位、来怪方向、镜头动线、Boss/CTA 位置）：`out\S0N_cam.png`、`out\S0N_top.png`。
- 并排图：每分镜 1 张「参考同时刻 | L4 实机位静帧」`out\compare\S0N_sidebyside.png`，并附 1 张总联系表 `out\K2_007A01_l4_overview.png`（可含与 26s 全片末帧的衔接格）。
- 穿插：静帧时刻小队与实体 hits=0（尸潮实例不计入固体但不得穿墙），写 `qa\collision_stills.json`。
- 母版前后 SHA：`qa\base_sha_before.json` / `qa\base_sha_after.json`；起点复制件 SHA：`qa\src_copy_sha_before.json`。
- STATUS.md（简体中文 UTF-8）：事实 / 假设 / 待验证分开写；特别写清分镜切分与 L2 的差异、镜头在 26s 之后是否切镜、与参考仍有差的地方。
- EXIT：`W\EXIT_L4.json` = {result PASS|FAIL, session, stage:"L4", base_sha_before, base_sha_after, evidence:[{check,path,sha256}]}，以上每个文件各一项。合法 JSON 一次写成（UTF-8 无 BOM）。runner 覆写前先备份；校验文件存在、SHA 一致、mtime 晚于会话开始、母版前后 SHA=锁值、RG2/L3/全片树未改、每分镜 cam/top/sidebyside 齐全、静帧 720×900、collision hits=0、26s 起点机位与 §2 锁值差为 0；任一不符写 FAIL。

## 6. 不要做
- 不渲 26s 之后成片，不拼 0–50s，不做 G5，不开 RG3，不开 Seedance。
- 不改母版，不写 L2 / L3 / RG1 / RG2 / greybox_full / layout_l4（r1）旧树，不回改 0–26s 已核收成片。
- 不把假设写成已验证；不向浩洋或 K2 群发中间过程。
- 不等本轮「顺便」开 006 或 18149。

## 7. 浩洋最新原话（仍生效）
- 2026-11-18 21:18（私聊，t1112u）：「继续吧」（回复 007 L4 失败说明；只授权继续本布局阶段）
- 2026-11-13 16:41（Grok 选择卡）：「007 全片过，开 26 秒之后」
- 2026-11-12 16:21：按现版 L3 开 G1、G2 重渲（0–26s 已完成并核收）
- 2026-11-12 14:21：「007 的 G1 和 G2 一起改：镜头改成沿路往深处跟拍，尸潮铺满路面并贴到小队跟前」
- 2026-11-11 23:49（私聊）：「那两个片子的布局我没什么太大问题，先继续推进吧，我先睡觉了」

## 8. 收口
- 素材制作收 EXIT → 证据拷回 box `/workspace/tasks/K2_007A01/layout_l4_r2/` → 报 Jarvis。Jarvis 核收后把静帧和俯视图交浩洋看；他点头后再写 BRIEF_RG3（从 26s / 帧 781 接续渲至片尾，衔接口径仿 BRIEF_RG2.md）并派复刻。中间过程不向浩洋或 K2 群发。

## 执行说明（2026-11-18 L4 r2，不改冻结值与审批门）
- 用户 t1112u 原文「继续吧」。本说明只记录：已批准的 L4 布局阶段因此开独立 r2 会话。不把该句视为改冻结配置、放宽验收口径、重仿真授权，或批准 006 r12 / 解除 waiting_ask。
- 11-13 浩洋原批仍有效：「007 全片过，开 26 秒之后。」本阶段仍是 26s 之后布局 + 机位静帧，不是直接复刻；不开 RG3、不开 Seedance、不做 G5、不渲 26s 之后成片。
- 原启动条件「006 G2_PHYS 已收口且 MCP（127.0.0.1:9876）空闲」：G2_PHYS 已于 2026-11-13 18:46 Asia/Shanghai 官方 PASS（EXIT_G2_PHYS sha256=dce5f537df70ad07aa657b315cb242d0b4731b76f81a36308fcecf0dc16e3d88），属已满足的业务门。r2 开工前须再次现场核：公司 PC 无第二份 Blender、9876 无监听、无本任务 r2 锁。006 waiting_ask 仍不解除、不接管。未知或其他工作进程不杀；仅当确认属于已结束的 r1 专属宿主残留时才按既有授权清理。
- 档位按 2026-11-18 AGENTS §6.1 第 3 条，及公司 PC 当前 `models_cache.json` 核实：实际模型标识必须是 `gpt-6.2-astra`，supported_reasoning_levels 须含 `ultra`。本轮启动使用 gpt-6.2-astra / ultra / default，不开 priority，不静默回退 `gpt-6-astra`。11-13 草稿「档位：gpt-6-astra」只保留在 r1 BRIEF 原文，不作为本轮启动标识。
- Blender 宿主使用当前官方便携版 `C:\Users\Administrator\blender\blender-5.2.4-windows-x64\blender.exe`（Blender 5.2.4 LTS），只加载本阶段工作副本，监听 127.0.0.1:9876。不由 Grok 自己画或自启 Blender 做布局。
- 工程 W=`C:\Users\Administrator\k2_replica\K2_007A01_layout_l4_r2`，新会话，hop=1，不 resume 任何 006、007 r1 或旧 007 会话。截止兜底：HEADER_OK + 90 分钟，由父端创建一次性例程；本文件不改 routine。

## 当前一步与下一步
- 当前一步：S07–S10 的四组实机位、俯视和同刻对照已出，总览在 `out/K2_007A01_l4_overview.png`。官方校验为 FAIL，两份复用测量副本沿用早于本会话的修改时间；完整原因见 `EXIT_L4.validation.json`。
- 下一步：由派活端处理两份复用证据的入包时间，再提交技术验收。验收后将静帧交浩洋看。RG3 须待浩洋看过并认可布局后另立任务。
- 软注：48.467 秒是唯一切镜；旋涡与长肢重新展开有实测，永久变异与四种独立技能尚未证实。
