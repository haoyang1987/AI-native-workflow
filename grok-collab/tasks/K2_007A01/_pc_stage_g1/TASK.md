# K2_007A01 任务卡（Blender 母版 + MCP 复刻）
- 当前版本：v0（L2 PASS；浩洋 2026-11-12 09:24 定：按现版 L2 开灰模；本阶段 G1 0–16s / S01–S04）
- 组：K2　taskboard：—
- 飞书 message_id: om_x100b606464bf4ca8ce7a374613d09a0
- 参考原片：/workspace/tasks/K2_REPLICA_INBOX/1614_20260917-150825.mp4（sha256 2bcd92ac3923ec8585099c152d9ae6d2967934519b8fdefaa20bcc72b65fa79f）
- 创意拆解：/workspace/tasks/K2_REPLICA_INBOX/creative/CREATIVE_breakdown_v0.md（sha256 34b5ee98…）
- 内容：小队后撤射击，过加人门/武器叠兵，Boss 回血变异，团灭挂 CTA；原片直线桥面，母版只能街道段平铺，尸潮需批量实例化，贴合度低。
- 母版：K2_SCN01 assembled 9d32328b…（只在复制件上做，不改母版）
- 冻结 CONFIG：无（灰模阶段仍不锁 CONFIG）
- 执行：公司 PC BJQJPC-0853 Codex（Blender MCP 只在此机跑通），所有 Blender 交 Codex

## 浩洋原话
- 2026-11-11 15:45（K2 群）：「尝试用blender我们搭的场景母版和MCP复刻这两条素材」
- 2026-11-11 16:14 飞书私聊发来原片
- 2026-11-11 23:49（私聊）：「那两个片子的布局我没什么太大问题，先继续推进吧，我先睡觉了」

## 验收口径
- 门禁①：布局示意图（站位、来怪方向、镜头动线）浩洋看过才复刻（AGENTS.md §2）
- 完成只认 EXIT 机器门（证据路径+SHA）

## 负责人 / 下一步
- 创意策划：拆解已交；素材制作：按 BRIEF_G1.md 开灰模 G1；Jarvis：已记录拍板并派活
- 下一步：收 G1 EXIT（0–16s / S01–S04）。通过后再开 G2（16–26s 连续后撤接续）。不开 Seedance。

## 进度
- 2026-11-11 16:18 创意定编号，Jarvis 建卡

- 2026-11-11 19:12 布局图 layout_r1 EXIT_L PASS（runner 18:49 rc=0），Jarvis 在 box 重算 SHA 全部对上，母版 assembled 仍是 9d32328b…，RUNNING.lock 已清。已发浩洋看图，他看过之前不开复刻。

- 2026-11-11 23:25 浩洋在 K2 群说看不到布局图，要求把图片+决策做成飞书卡片发他。Jarvis 已向飞书私聊发交互任务卡（进度、006 总览、007 可行性图、两边待拍板按钮）。看过并点头之前仍不开复刻。

- 2026-11-11 23:51 浩洋私聊定布局按现版过。layout_r1 可行性为「需补模块」（ROAD_NORTH 有效直线约 33.5 米，假设需求约 40 米）。Jarvis 拍板（不改 CONFIG、不改母版）：L2 在复制件上允许平铺第二段 ROAD_NORTH（约补 6.5 米），加人门/武器/尸潮/Boss/CTA 用占位标出。BRIEF_L2.md 已备好，等 006 灰模 G1 结束再启动，避免抢同一个 MCP 宿主。

- 2026-11-12 01:00 Jarvis 核收 006 G1 PASS，MCP 已空闲，允开本卡 L2。启动条件已满足，按既有 BRIEF_L2.md 执行：档位 gpt-6-astra ultra，priority 不开；只改复制件；出 EXIT 后拷回 /workspace/tasks/K2_007A01/layout_l2/ 报 Jarvis。中间过程不向浩洋或 K2 群发。

- 2026-11-12 01:55 Jarvis 核收分镜布局 L2 EXIT PASS。素材制作报公司 PC runner 01:21:49 写出 RUNNER_L2_DONE.flag（rc=0）；box 上 16 项 EXIT 证据 SHA 全部对齐。EXIT_L2.json 磁盘 sha256=b026889f2bac39544f774d9908b33a67d98de4a944d16271d922d9ea194960c5（CRLF，session 写成 unknown，实际启动会话 01a1cb93-9fd6-75d0-9596-01dbdb84eb23）；STATUS sha256=cf00dc9d7c76d99aaab0382b4aba70602677057be6a57afd1a1212d54d33b186（无「?」）；总览 536fbcd824ca705320efe36334b2f1d080f9192bd114f870f1b52f77af671359。11 张 PNG 均为 1800×1200。S01–S06 覆盖 0–26s 直线后撤，S07–S10 覆盖 26–50.83s Boss 段。复制件新增 ROAD_NORTH_TILE_02（6.500m×14.094m，几何接合 x=36.484；逻辑接缝按批准主段记 x=35.5）；加人门/武器/尸潮/Boss/CTA 均为占位。母版 assembled 仍为 9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297，modules 17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399；base_sha 前后文件相同且与锁值一致。未渲灰模成片、未开 Seedance。RUNNING.lock 已不在。软注：RUNNER_L2_DONE.flag 与 EXIT_L2.validation.json 未拷回 box，16 项 EXIT 证据已齐；总览/分镜右侧标签略挤但仍可读；约 40m / 第二 tile 约 6.5m / 尸潮 200–380、以及 x=14/x=26 与「镜头是否出台阶」仍为假设或待验证。今晚不转浩洋。已令素材制作在确认 MCP 空闲后立刻开 006 G2。

- 2026-11-12 08:10 Asia/Shanghai Jarvis 已把 L2 总览并入飞书早间拍板卡 `om_x100b606464bf4ca8ce7a374613d09a0`（与 006 三段成片同一张卡），并在 Grok 选择卡里问是否按现版 L2 开灰模。未点之前不开 007 灰模。

- 2026-11-12 09:24 Asia/Shanghai 浩洋在 Grok 选择卡拍板：按现版 L2 开灰模。已清「等拍板自」。已落笔 BRIEF_G1.md sha256=ed557e7f035a44ba42e3eb009c2b9d3d9e75cb5b8ac45c6f00ae9f0ba0b57a65：档位 gpt-6-astra ultra，priority 不开；新工程 `C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1`，从 L2 复制件接续；片段 16.0s / 480 帧 / 30fps / 720×900；16s 是会话分段点不是跳切；EXIT 拷回 `/workspace/tasks/K2_007A01/greybox_g1/`。已派素材制作在 MCP 空闲后立刻启动。中间过程不向浩洋或 K2 群发。
