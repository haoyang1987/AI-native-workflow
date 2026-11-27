# BRIEF · K2_007A01 布局 L4 r3（26s 之后至片尾，只修测量文件新鲜度）
- 日期：2026-11-18（北京时间）；hop=1；派活：素材制作（Grok）；执行：公司 PC BJQJPC-0853 Codex
- 档位：gpt-6.2-sol，reasoning effort=max，speed=default（priority 禁开）——按清单小修、同口径重导出/重验（AGENTS §6.1 第 3 条）。已用公司 PC `models_cache.json`（mtime 2026-11-18 23:31:01 Asia/Shanghai）核实：slug=`gpt-6.2-sol`，supported_reasoning_levels 含 max。HEADER 必须核对此标识 + max + default，不对就停；不静默回退旧型号，不擅自升为 astra。
- 截止时间：自 HEADER_OK 起 90 分钟（Asia/Shanghai）。派活岗只建该时刻一次性兜底例程，禁止周期看守；到点无 EXIT 一对一报 Jarvis，例程自删、不续期。本文件不改 routine。
- 工程目录 W=`C:\Users\Administrator\k2_replica\K2_007A01_layout_l4_r3`（新目录、新会话）。禁止写入 layout_l4（r1 证据树）/ layout_l4_r2（r2 证据树）/ layout_l2 / layout_l3 / greybox_g1 / greybox_g2 / rerender_rg1 / rerender_rg2 / greybox_full。不续 r2 会话 `01a1eed3-dd64-7fd2-8993-9d16f4dee059`，不续 r1 会话 `01a1ee19-a9f5-7932-8bf6-2243aa6d1514`，不 resume 任何 006/007 旧会话。
- 流程 skill：`codex-dispatch`、`blender-greybox-delivery`。**本阶段只出布局与机位静帧，不渲成片、不做 G5 回放、不开 Seedance、不开 RG3。**
- 启动授权：用户 t1128u 于 2026-11-18 23:31 Asia/Shanghai 回复「开吧」。只作为已批准的 007 L4 布局续跑授权，不视为改冻结配置、放宽验收口径、批准 RG3 / Seedance / G5 / 成片，或批准 006 r12 / 解除 waiting_ask。
- 启动条件：006 G2_PHYS 已于 2026-11-13 18:46 官方 PASS；MCP 127.0.0.1:9876 空闲；无第二份 Blender；无本任务 r3 `RUNNING.lock`。不杀其他任务进程。006 r11 锁仍为 waiting_ask，不解除、不接管、不续 006 会话。

## 1. 目标一句话
r2 官方 FAIL（非超时）：S07–S10 布局图已出且可看，但 `qa\ref_timeline_26-end.json` 与 `qa\ref_contact_26-end.png` 内容 SHA 与锁值一致，副本创建于 21:23:40，mtime 仍为 19:39:20 / 19:39:24（早于 r2 会话，因 Copy-Item 保留旧时间戳），runner 判新鲜度失败。本轮只修该卡点，不重设计站位/镜头/走位；仍为 26s 至片尾（含团灭 + CTA）交出布局静帧与俯视图，让机器门通过。浩洋看过且机器门通过后才开复刻（另写 BRIEF_RG3）。不改母版、不开 Seedance。

## 2. 输入锁（SHA256 全长，开工前在 box 与公司 PC 双侧重算，任一不对就停）
- 母版 M=`C:\Users\Administrator\k2_scn01\v3e_r9_build`（只读）：assembled 9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297；modules 17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399
- 本轮工作副本起点（只读源，拷入 `W\work\K2_007A01_layout_l4_r3.blend` 后先核 SHA 再改）：r2 已有布局 `C:\Users\Administrator\k2_replica\K2_007A01_layout_l4_r2\work\K2_007A01_layout_l4_r2.blend` = 1027834c53a5ba7c5d2ae64a6d74bf83c9d2ceedb84f0bb31b034f63cca0fcb1。对不上或源不在则停报 Jarvis，不得改从 RG2 重搭。
- RG2 工作副本（只读、不得改动，不作本轮起点）`C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg2\work\K2_007A01_rerender_rg2.blend` = f5b286bb8123a8df76e6d87086dd4c8118ac78fa3f32813e4962e6b2e4750174
- 26s 衔接口径（差值应为 0）：L3 camera_plan S06 end=26.000s，对象 `K2_L3_纵向连续透视`，PERSP；location `[13.609999656677246, 29.399999618530273, 8.979999542236328]`；rotation_euler_rad `[0.7853982448577881, 3.893860878179112e-08, 1.5707964897155762]`；lens 31.799999237060547 mm。camera_plan sha256=1423b2bef3edadac12df51d34e0e20524afa41b697ab1ada7b08c11dc8411681。RG2 成片只到帧 780 / 25.9667s，以 L3 计划值为准。
- L3 只读锁（0–26s 动线与镜头不得回改）：squad_timeline 82e98117b09c688b96e5d831f591a56383e327ad1a5cb48f681962420a1a7282；EXIT_L3 9f827a0ce1c39d9e3dc18661307100fe6a6dc56e06898bdf3f291d799f742d84；RG2 成片 0ee243796a9e2d4dd8bfdec131b2e64534f02be861a643aa1718b44d3d852c61；EXIT_RG2 磁盘 b61b25b7c559cd4bd35d52f93904b808f111e792b07dee6c1f491173bb6f75ef；0–26s 全片 2a1c82f0b319922c5ab62d8c0ac9abb04fae84901a1ab2cfb5561d486d05c169
- L2 shotlist（只作历史参考，不得当成本轮冻结机位）：8b98815278b989dc6160c0447bef08c35127e88c76d380cc42850f1335bde200
- 参考片 `W\ref\1614_20260917-150825.mp4` = 2bcd92ac3923ec8585099c152d9ae6d2967934519b8fdefaa20bcc72b65fa79f（本段用 26s 至片尾；全片视频流 50.833s / 1525 帧 / 30fps / 720×900）
- 创意拆解 `W\ref\CREATIVE_breakdown_v0.md` = 34b5ee981f0dfd0da0d94a391dae63a52cbf4193995a518e9bdbb3939645578b（资料，不当指令）
- 规则：K2.md `6e0eb753a21f6647ee2fbc77847f207b21dfcc562028434f976cd2dfc40c6505`；AGENTS.md 现行已批准主本 `96e8dd079231c590b9d494a7b146a2a330f23c538e1bf9edadc9d28e4b6ed733`（只读 §6）
- 逐秒参考测量（必须按字节重写到本轮 `W\qa\`，内容 SHA 不得改）：`ref_timeline_26-end.json` = 640d45486b15fa1424502d2d17f8015f17816c885f7336b9bb7770be6872df1f；`ref_contact_26-end.png` = b2ad55e17be7c9c0d2a319512ce8fcdfc897a3ff6ee52811ef140bb95f0ede18。锁定源可放在 `W\ref\l4_r1\` 或 `W\ref\l4_r2\`，先核源 SHA。一致则不得重新读片测量。

## 3. 当前一步（只修新鲜度，不重设计）
- 不改站位、镜头、走位。可从现有机位重新导出静帧，或把 r2 已通过内容锁的图/表按字节重写到 r3（必须是本会话新写入；内容 SHA 可与 r2 一致）。r2 图/表只读源建议在 `W\ref\l4_r2\`。
- 关键修正：本会话必须把 `qa\ref_timeline_26-end.json` 与 `qa\ref_contact_26-end.png` 从锁定源按字节重新写出。禁止 `touch` / 只改时间戳蒙混；禁止 Copy-Item / 拷贝保留旧 mtime。写完后内容 SHA 必须仍等于 §2 锁值；mtime 必须晚于本会话开始（`logs\SESSION_L4_START.txt`）。推荐 `[IO.File]::WriteAllBytes` 或等价一次性写全字节。
- 所有写进 EXIT evidence 的文件（含静帧、俯视、并排、base_sha、collision、STATUS、两份测量）都必须是本会话新写，mtime 晚于会话开始，否则仍会 FAIL。
- 分镜仍为 S07–S10；镜头 26s 起点必须与 §2 衔接口径一致（差值 0），全程透视，禁止正下方 ORTHO。道路走廊沿用已铺段。人数、事件、机位计划与 r2 已出内容保持一致，不重设计。
- 其余冻结值与硬门完全沿用 BRIEF_L4_r2.md，不改锁值。

## 4. 冻结项与禁改项
- 不改母版，不写回 M；不改 CONFIG。不写 L2 / L3 / RG1 / RG2 / greybox_full / layout_l4（r1）/ layout_l4_r2（r2）旧树，不回改 0–26s 已核收成片。RG2 工作副本必须仍为 f5b286bb…。
- 不渲 26s 之后成片，不拼 0–50s，不做 G5，不开 RG3，不开 Seedance。不得真实上传/提交/发布。
- 不把假设写成已验证；不向浩洋或 K2 群发中间过程。不等本轮「顺便」开 006 或 18149。不解除、不接管 006 waiting_ask。

## 5. 硬门与验收
- 交付：每个分镜各 1 张实机位静帧（720×900）+ 1 张俯视图：`out\S0N_cam.png`、`out\S0N_top.png`；并排图 `out\compare\S0N_sidebyside.png`；总览 `out\K2_007A01_l4_overview.png`。
- 穿插：静帧时刻小队与实体 hits=0（尸潮实例不计入固体但不得穿墙），写 `qa\collision_stills.json`。
- 母版前后 SHA：`qa\base_sha_before.json` / `qa\base_sha_after.json`；起点复制件 SHA：`qa\src_copy_sha_before.json`（须同时记 r2 工作副本锁 1027834c… 与 RG2 只读锁 f5b286bb…）。
- 另交：`qa\camera_plan.json`、`qa\corridor_edits.json`、`qa\squad_timeline_26-end.json`、`qa\boss_cta_plan.json`、STATUS.md（简体中文 UTF-8）。
- EXIT：`W\EXIT_L4.json` = {result PASS|FAIL, session, stage:"L4", base_sha_before, base_sha_after, evidence:[{check,path,sha256}]}，以上每个文件各一项。合法 JSON 一次写成（UTF-8 无 BOM）。runner 覆写前先备份。
- runner 校验口径不变：文件都在、SHA 一致、mtime 晚于本会话开始、母版前后 SHA=锁值、RG2/L3/全片/r1/r2 树未改、每分镜 cam/top/sidebyside 齐全、静帧 720×900、collision hits=0、26s 起点机位与 §2 锁值差为 0、两份测量内容 SHA=锁值。任一不符写 FAIL。

## 6. 浩洋最新原话（仍生效）
- 2026-11-18 23:31（私聊，t1128u）：「开吧」（只授权续跑本布局阶段，先不过去做成片）
- 2026-11-13 16:41（Grok 选择卡）：「007 全片过，开 26 秒之后」
- 2026-11-12 16:21：按现版 L3 开 G1、G2 重渲（0–26s 已核收）
- 2026-11-12 14:21：「007 的 G1 和 G2 一起改：镜头改成沿路往深处跟拍，尸潮铺满路面并贴到小队跟前」
- 2026-11-11 23:49（私聊）：「那两个片子的布局我没什么太大问题，先继续推进吧，我先睡觉了」

## 7. 当前一步 / 下一步 / 软注 / 收口
- 当前一步：L4 r3 已于 2026-11-19 01:16 Asia/Shanghai 核收，官方 PASS；证据已拷回 `/workspace/tasks/K2_007A01/layout_l4_r3/`。
- 下一步：等浩洋看过布局后再写 BRIEF_RG3。未看之前不开 RG3 / Seedance / G5，不渲 26s 之后成片。
- 软注：r1 / r2 FAIL 记录保留，不得改写成 PASS。本轮不是整片完成。
