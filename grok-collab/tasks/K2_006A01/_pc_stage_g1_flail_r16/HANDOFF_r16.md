# K2_006A01 G1_FLAIL r16 接续说明（准备完成，未启动）
写于 2026-11-24 14:30 Asia/Shanghai。本文件供公司 PC 上线后由父端在已授权范围内接续。现在未启动，没有 HEADER、没有截止时刻、没有 running 状态。不要把本说明当成已开工。不要改 TASK.md 与中央规则（父端负责）。不要发用户/岗位消息、不上传、不建立例程。

## 1 批准与范围
浩洋 t1292s5760（2026-11-24 14:24 Asia/Shanghai）原话：「继续改：只在新副本里调整办公椅松开时机，并让家具碎块落在地面范围内」。仅这两项，只在新隔离副本。范围内可挑合理最小技术值，不必再批；其它冻结项仍须 ASK。r15 及更早官方 ASK 不改口 PASS，工程缓存不覆盖。

## 2 准备文件
| 文件 | sha256 |
|---|---|
| `/workspace/tasks/K2_006A01/BRIEF_G1_FLAIL_r16.md` | fd253ade077cfeedde72690d7309965e5bb6d01024e920beda91cdd5ab1527ad |
| `/workspace/tasks/K2_006A01/_pc_stage_g1_flail_r16/BRIEF.md` | fd253ade077cfeedde72690d7309965e5bb6d01024e920beda91cdd5ab1527ad |
| `/workspace/tasks/K2_006A01/_pc_stage_g1_flail_r16/INPUT_LOCKS_r16.json` | 5e0966e8acc9b1c821fef2d3bf06302656bfb2a36ca54827721a72eee1e60bbb |
| `/workspace/tasks/K2_006A01/_pc_stage_g1_flail_r16/prompt_r16.txt` | 8ea17961af5dcd515b8f648d1bd49af95445e013f92cbc45c7c180f9af7fbfdc |
| 本说明 `/workspace/tasks/K2_006A01/_pc_stage_g1_flail_r16/HANDOFF_r16.md` | 见同目录 PREPARED_NOT_STARTED.json 与 SHA256SUMS.txt |

未写 install/launch 脚本，避免未授权误启动。上线后可复用 r15 派发包结构（`/workspace/tasks/K2_006A01/_pc_stage_g1_flail_r15/`），按路径/阶段改为 r16，并给矩阵门增加「已授权对象 / 未授权对象」分组；原 cap 3.814697265625e-06 与 pre SHA 9e157bfa02d7c6dca4af9aebebffabd415d46ffcaedb97c2ee22ef8bc75b7ea0 不改。G5 脚本仅把 r15 路径换成 r16，逆向替换须回到 r15 脚本字节 1ada70ced4cebb06a67fc28a71cd4939eff7db1b64e7b646b469144ff9469d78。

## 3 当前阻塞（写稿时已核）
- 全部桌面离线：BJQJPC-0853、HaoyangMacBook Pro、WIN-20261115RFX、Haoyang 均为 connected=false。无法做 preflight、无法核 PC 现场 SHA、无法启动。
- 007 RG5 官方结果未取回：2026-11-23 22:38 截止时 PC 离线，未见 EXIT_RG5。box 镜像锁仍为 running（SHA=4ce523284ecbf70a8f5c56f678531bcb0d74cc1dbdce227c94c8d98d1b5882b9，心跳停在 21:01:49）。006 上线后必须先核 007，不抢 9876/Blender。
- r15 waiting_ask 锁仍在，SHA=2dc05daa7deb5a0de344863fd37b36dc48eb1a6e4ddcf3fffca4cef3d61f0c8c，心跳 2026-11-23 18:08:23 Asia/Shanghai。本准备轮未碰该锁（box 与核收副本均未改）。
- r15 工作副本 .blend 未整包在 box，起点 SHA 以 r15 EXIT 为准：d43e611edfe26617cb717e63e413328b7eb1314b901d76257b810c9e046c6ac7，须上线在 PC 重核。
- 办公椅风险：r15 在 F1–270 未测到 CHAIR_OFFICE.004 真实接触（F238 仍差 25.668 mm，随后球离开）。若上线复测仍无接触，仅改松开时机不能过门，应 ASK，不得自行移椅或移球。

## 4 上线后最小操作（父端授权范围内，单一执行链）
1. ListMachines 确认 BJQJPC-0853 在线。不要轮询等待；不在线就停。
2. 只读核 007 RG5：`C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg5` 的 EXIT_RG5.json / ASK / STATUS、9876 监听、Blender、006/007 命令行活进程。若仍占用或归属不明，停止并报告，不抢端口、不杀未知进程。
3. 只读核 r15 活锁仍为 waiting_ask 且 SHA=2dc05daa7deb5a0de344863fd37b36dc48eb1a6e4ddcf3fffca4cef3d61f0c8c，起点 blend SHA=d43e611e…，新 W 不存在，模型 gpt-6.2-astra / ultra、service_tier default。重核 INPUT_LOCKS 全部 pc_path。
4. 通过后才 rename-only 归档 r15 waiting_ask 锁（PC 与 box 同一后缀，字节不得改写），展开新隔离 W `C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r16`，按本 BRIEF 启动新 Codex 会话（astra ultra / default，禁 priority，hop=1，不 resume 01a207cd…）。派活方不自跑 Blender。
5. 只等 HEADER_OK，立即把真实 session / PID / HEADER 时间 / 90 分钟截止（HEADER_OK+90 分钟，Asia/Shanghai）和 EXIT 路径回给父端。由父端建唯一一次性截止例程；派活岗不轮询 EXIT、不自建例程、不发用户/岗位消息。
6. 若 HEADER 后发现还需改其它冻结项，Codex 停写 ASK，不以本授权越权。

## 5 明确未做
未启动 runner，未写新 RUNNING.lock，未归档 r15 锁，未改 TASK.md，未改中央规则，未创建例程，未上传，未发消息，未执行 Blender。
