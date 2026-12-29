# K2_006A01 任务卡（Blender 母版 + MCP 复刻）
- 当前版本：v0（灰模 G1 PASS：L7 0–9s / S01–S03；G2 r2 PASS：L10 9–24s / S04–S06；G3 已允开：L11 24–40s / S07–S09）
- 参考原片：/workspace/tasks/K2_REPLICA_INBOX/1614_3588154883786494088.mp4（sha256 42b4b556de141650619f554216766f2009a2b0a81eb9759b12ba24e71797f671）
- 创意拆解：/workspace/tasks/K2_REPLICA_INBOX/creative/CREATIVE_breakdown_v0.md（sha256 34b5ee98…）
- 内容：甩铁球拆墙越狱，三关，单链球升级双头球拆光墙；母版贴合高。【假设】K2 包装：英雄抡链球砸穿骷髅占据的街区屋子救幸存者，骷髅打飞散架，上军用皮卡撤离，结尾补 CTA。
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
- 创意策划：拆解已交；素材制作：按 BRIEF_G3.md 在公司 PC 开 G3；Jarvis：等 EXIT_G3
- 下一步：立刻按 BRIEF_G3.md（sha256=69e2333bee18cde758f700e446515956f4a5cb43eda69ee0707f0d2a53f5da1c）做 L11 24–40s / S07–S09。从 G2 工作复制件 cc1dc675… 拷到新目录，不覆盖 G1/G2，不改母版、不改已批动线，不拼 0–40s。007 灰模仍不开。今晚不叫醒浩洋。

## 进度
- 2026-11-11 16:18 创意定编号，Jarvis 建卡

- 2026-11-11 19:12 布局图 layout_r1 EXIT_L PASS（runner 18:49 rc=0），Jarvis 在 box 重算 SHA 全部对上，母版 assembled 仍是 9d32328b…，RUNNING.lock 已清。已发浩洋看图，他看过之前不开复刻。

- 2026-11-11 23:25 浩洋在 K2 群说看不到布局图，要求把图片+决策做成飞书卡片发他。Jarvis 已向飞书私聊发交互任务卡（进度、006 总览、007 可行性图、两边待拍板按钮）。看过并点头之前仍不开复刻。

- 2026-11-11 23:51 浩洋私聊定布局按现版过，开复刻。Jarvis 落笔 BRIEF.md（阶段 G1，先做 L7 0–9s / S01–S03），旧布局 BRIEF 存为 BRIEF_layout_r1.md。不改母版、不改已批动线。已派素材制作启动。K2_007A01 分镜 L2 等本段结束、MCP 空闲再开。

- 2026-11-12 01:00 Jarvis 核收灰模 G1 EXIT PASS。公司 PC runner 00:50:17 写出 RUNNER_DONE rc=0，VALIDATE PASS。box 重算证据 14/14 SHA 与 EXIT 一致；EXIT 磁盘 sha256=cc7ec20af0d001b8f249311b5587e25ec63b73624e51454174b8d5df5ba78399（session 写成 unknown，实际启动会话 01a1cb54-4890-7a72-b3e1-698ac72d1c00）；STATUS sha256=36cd67497a2ed5dc3bf1d3c669223cabf024528710e2f559f9478ee9b52bdea7；成片 `greybox_g1/K2_006A01_g1_L7.mp4` sha256=045c162b59936ea0d7e3dc4c4cc1b2c68d22147675232b0bca62fd68ac0df7c7，ffprobe 为 H.264、9.0s、270 帧、30fps、800×1000、无音轨；工作复制件 sha256=c3f165efa71221a7d5f5846c23b965216292531010b311a44a6003e344b6d2e3；母版 assembled 仍为 9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297，modules 17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399；碰撞 hits=0，最小净空 0.060001 m；G5 review failures_count=0，未调用 Seedance。父端抽查俯视/对照图与成片关键帧：英雄从右下经 S02 破墙进入内间，与总览动线一致。软注：总览/俯视图例有「?」字，不重开 G1；STATUS 所列部分 qa 文件未拷回 box，14 项 EXIT 证据已齐。今晚不转浩洋。已令素材制作立刻开 007 L2；006 G2 等 L2 结束、MCP 空闲后再开。

- 2026-11-12 01:55 Jarvis 核收 007 L2 PASS，MCP 已报空闲，允开本卡 G2。已落笔 BRIEF_G2.md sha256=8ece0c093c8be5e0d05b125d3b9725b57f9b924a94980cc5b5a2774b95fe9b14：档位 gpt-6-astra ultra，priority 不开；新工程 `C:\Users\Administrator\k2_replica\K2_006A01_greybox_g2`，从 G1 复制件接续；片段 15.0s / 450 帧 / 30fps / 800×1000；9s 按 shotlist 作 L7→L10 切镜，不得新造连接动线；EXIT 拷回 `/workspace/tasks/K2_006A01/greybox_g2/`。中间过程不向浩洋或 K2 群发。

- 2026-11-12 02:52 Jarvis 核：G2 不能宣称完成。runner 02:37:16 收口 rc=0 exit=FAIL，唯一原因 EXIT not valid JSON；校验脚本覆写 EXIT 且无备份，原文已不在；Codex 自称 PASS（sha 311183d0…）不作数；证据 SHA / mp4 / 碰撞门未跑到；box greybox_g2/ 仍空。母版 assembled 仍为 9d32328b…、modules 17e24117…，G1 复制件仍为 c3f165ef…（岗位报告，待 r2 回传后复核）。不开 Fin-only，不改口 PASS，不开 G3。已落笔 BRIEF_G2_r2.md sha256=660277cde16d1157179a2167f9fd5c9ee7c810cc47b2d859b5551eb886dfa85a，令素材制作立刻开 r2。今晚不转浩洋。

- 2026-11-12 03:40 Jarvis 核收灰模 G2 r2 EXIT PASS。公司 PC runner 03:07:19 写出 RUNNER_G2_r2_DONE rc=0，VALIDATE PASS。box 重算证据 14/14 SHA 与 EXIT 一致；EXIT 磁盘 sha256=169591213c57f3169b11e9df77e3efd7a5ef3eeab4b265c0034cf3abf552c767（session=01a1cbf9-033a-7b60-ba51-a89dd125bbfc，orig_session=01a1cbc3-a448-7071-89bc-248609622149）；STATUS sha256=97ced326b71d02783968974812cb5737daa646d3a4a9db344a051f70cc1c19b3；成片 `greybox_g2/out/K2_006A01_g2_L10.mp4` sha256=1b8ad5b70aad47d21e104c292d07461db89392d15869214ab0391c46a27323cb，ffprobe 为 H.264 High、15.0s、450 帧、30fps、800×1000、无音轨；工作复制件 sha256=cc1dc6758047debbaf0f1a4b5b0bf5784d3a7cadb140ea357e223518eb8e0991；母版 assembled 仍为 9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297，modules 17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399；G1 blend/EXIT/mp4 未变；碰撞 hits=0，最小净空 0.358 m；未调用 Seedance，未拼 0–24s。父端抽查俯视/对照图：S04–S06 动线与 shotlist 起止一致，经本镜允许砸墙走向皮卡点。软注：STATUS 正文仍写 orig 会话号（以 EXIT 为准）；mcp_calls.jsonl 未拷回 box；俯视例中皮卡黄点不够显。今晚不转浩洋。已落笔 BRIEF_G3.md sha256=69e2333bee18cde758f700e446515956f4a5cb43eda69ee0707f0d2a53f5da1c，令素材制作立刻开 G3。007 灰模仍不开。
