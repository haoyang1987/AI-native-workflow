# BRIEF · K2_006A01 G1_FLAIL r15（隔离副本：仅改主墙30块碎块静止迎球面Y并复核原门）
## 0 目标／授权／当前状态
浩洋 t1260u（2026-11-23 17:35 Asia/Shanghai，批准原话：「可以，按你的建议走吧」）明确批准按减少转派重复确认、把已授权事项推进到底建议走，立即接续此前 15:41 已批 r15，不再停在准备。15:41 已批范围原话：「仅在新隔离副本把主墙30块碎块的静止迎球面Y从7.006000米改到6.795747米，背面7.494000米不动，保留原接缝和轨迹，并复核原有验收门。」细精度拟 6.7957470658874515 / 7.49399995803833。对应 r14 官方 ASK id=006-G1_FLAIL-r14-01 选项1。r14 官方 ASK 不改口 PASS。不放宽门，不改母版/其它数值，不覆盖 r14/r13/r12/缓存历史。r10/r11/r12/r13/r14 ASK 保留。
本 BRIEF 为真实启动稿，不是只准备。Codex 执行全部 Blender；派活方不自跑 Blender。档位 6.2 astra ultra/default，禁 priority。新隔离副本，hop=1。
owner=Jarvis，阶段 G1_FLAIL r15。新 W=`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r15`。新 session，禁 resume 任何旧会话，尤其 r14 `01a206e8-6d91-7af3-acb5-dcfc974486e0`、r13 `01a20628-2a1d-78d0-8be6-4922355980db`、r12 `01a1f218-2d73-7ba1-b3b0-a4b07f61e3b0`。启动后须用目标机实际清单核 HEADER 的 slug/ultra，不猜标识、不静默降级。HEADER speed 字段若仍为 not_in_header，以 runner -Speed default、lock/service_tier 为准，不得声称 HEADER 自身显示了 default。自 HEADER_OK 起约 90 分钟 / 约 150 调用，仅一个新会话。长活 runner 一次跑完；派活方不轮询等 EXIT，由父端建唯一截止例程核收。
只读本 BRIEF、AGENTS§6、K2、两 skill 全文，不读 TASK 全历史。规则`/workspace/tasks/_rules/AGENTS.md`=62a20e2fb0109303223de45dca7b905c019bdee96cb6f3757e47e9ca1a3e3acd（相对 r14 快照 9b2e4b358d05dcc5c557595fc87ab5e7f5a840a25aba8cef3320b2b79e764db6 仅增补 t1260u「已授权事项接续」条款；只更新期望快照 SHA，不改精度阈值）；`K2.md`=6e0eb753a21f6647ee2fbc77847f207b21dfcc562028434f976cd2dfc40c6505。不改中央规则/repo/母版。停在本轮 9 秒手机 H.264 灰模 G5；不开 Seedance、不拼其它关卡、不上传发布。不动 007 副本或宿主。
## 1 启动前资源与锁
r14 官方截止核收为 ASK（2026-11-23 15:18 Asia/Shanghai 收集）。EXIT=e031c8dcd57661bf719f82c9db38b26e0d87bda81dd118ec7b5cb3efe5619d40；ASK=7e057e6c38bb278f413bf5aac079d09616aff737c018db6050a6d2f65d9d00b0；validation=a2e5ab1d8d0fb9a2706a8ea86b8eee80213cecec9de0c366a95e886c677c0e7c；STATUS=7489f1d35c3d4f614ee07314245db34c6fed72fedc1b58377c1002a32e88eb53；runner_gate=5c0b4c3e9b21ad09677e4bd8d7936528904d90c8340dc52c4327da9b5fdec04b。核收副本`/workspace/tasks/K2_006A01/_review_r14_20261123_1516/`。r14 已核实接触后才碎（F105 真实接触、F106 释放），碎块静止迎球面未在 r14 授权内故官方结果保持 ASK，不得改口 PASS。
r14 锁在启动前应为 waiting_ask：session=`01a206e8-6d91-7af3-acb5-dcfc974486e0`，SHA=cdb5b10d8b77a305c1542882e0971095216241d9db3c967ad8eccc04b178598f。启动时按批准 rename-only 唯一名归档（禁止改写字节或删除后再造）。runner 新 W 锁是本会话。
启动前必须现场确认：BJQJPC-0853 在线；127.0.0.1:9876 空闲；无 Blender；006/007 无活任务实例；新 W 不存在；r14 锁仍为上述 SHA/state/session；起点工作副本 SHA=2ca173ffe1cb24d26491506b4c0a71f3f46f1140547fbd8991d300c5ba0c01dc；模型 gpt-6.2-astra / ultra、service_tier default。若 9876 仍被占用或宿主归属不明，不得启动、不得抢端口、不得强杀未知活进程，只报父端。006 与 007 不得双开单例 MCP。
## 2 输入锁与起点
输入锁：`W/ref/INPUT_LOCKS_r15.json`（主本见`/workspace/tasks/K2_006A01/_pc_stage_g1_flail_r15/INPUT_LOCKS_r15.json`）；启动前重核所有带 pc_path 项。
权威起点（PC，box 不是完整镜像）：`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r14\work\K2_006A01_greybox_g1_flail.blend`=2ca173ffe1cb24d26491506b4c0a71f3f46f1140547fbd8991d300c5ba0c01dc。只读复制 r14 工作树及依赖到新 W，先核源/副本 SHA 再操作；禁止写入、覆盖、移动 r14/r13/r12/r11/r10 及更早工程与缓存。
r13/r12 工作副本仍冻结为 86ac8612dd276e859da6eca91cb12b2e29bdb5de4408bec1645515c72a03b3cb。转换前备份与 r10 源仍为 16f6627be1a01c2941d1824fd63d0773867688a6db290d3351fa7f402900d6a8，只作历史冻结对照。r12 归档锁=c07eff0fd24485a30d5c105821d53ae3056d56b7a840a10360e3a42630f42fa8。r13 归档锁=e0a20dbbdbb45623e5c33eac8c732f9976faac441e8d2d7348d14f76e2a86c96。
矩阵回归 pre 基准必须是原`world_matrices.npy`=9e157bfa02d7c6dca4af9aebebffabd415d46ffcaedb97c2ee22ef8bc75b7ea0 的原字节拷入新 W/qa/pre_keyframe_matrices/，禁重采样覆盖该 pre。post 必须对本轮修复版实际求值。
母版只读：assembled=9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297；modules=17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399。参考片=42b4b556de141650619f554216766f2009a2b0a81eb9759b12ba24e71797f671。
Blender 5.2.4 LTS：`C:\Users\Administrator\blender\blender-5.2.4-windows-x64\blender.exe`，exe SHA=ece17e3783653d1cccb809526fb52637d86b934ca0a31716e446fcf79787c436，官方包 SHA=bbd78f8931dc940444da4ff2983374930f9f5c092ae0e330588e9760bb9d967c。Codex 新 W 宿主 --background --factory-startup；ACCESS_VIOLATION/WinError10054 立即 FAIL 留日志，不重开，禁回退 5.2.1。
原胶囊检测只读源：r6_collision.py=3f7cf956ff03008ff4e001d887542241d52ce82b09d92c47feb24eb169596902。
r14 贴合/墙几何只读：qa/wall_fragment_fit.json=14c87e5b5d16657894567c14c55da8c6abfac473a390e4a91d8db78a697dd67d；qa/wall_geometry_r14.json=7452e25143c766cb85232baa3b6fa2bbea2a458709b1d4304732bcc373951a83。完整墙已在 r14 落地：迎球面世界 Y=6.78974723815918（源值 6.7897470239257816），背面 7.5，墙厚 0.7102527618408203。本轮不得再改完整墙。
## 3 冻结项／禁改
只允许一项几何改动，且只写在新 W 隔离副本：主墙 30 块碎块（且仅这 30 个对象，与 r14 wall_fragment_fit.json 在 F105 的 WALL_BREACH_3M_INST_000.shards 一致）的静止迎球面世界 Y，从 7.006000 m（实测 7.00600004196167）改到 6.795747 m。背面世界 Y 保持 7.494000 m（实测 7.49399995803833）不动。落地源值：front=6.7957470658874515，rear=7.49399995803833。不得另选近似值，不得改背面，不得改完整墙 `WALL_BREACH_3M_INST_000`，不得改 `WALL_BREACH_DEBRIS_INST_000` / `BREACH_FRAME_INST_000` 及其碎块，不得改角色/家具/相机/链球尺寸或其它对象。
30 个对象名：GP_Shard_WALL_BREACH_3M_INST_000_00_00 至 _00_09、_01_00 至 _01_09、_02_00 至 _02_09。
改法：只改这 30 块在静止姿态下的网格迎球顶点世界 Y；不要改 object matrix_world，不要重写动画/action 曲线，以保留原轨迹。原静止接缝约 6.000 mm（r14 测 old_rest_front_seam_m=0.006000041961669922）；改后静止迎球面相对完整墙迎球面 6.78974723815918 仍应保持约 6.000 mm 接缝（6.7957470658874515-6.78974723815918≈0.0059998277282715）。F105 时 30 块变换仍应处于静止贴合位；F106 及之后沿用原轨迹，不得重仿真或手 K 凑门。
Skeleton06 仍为 X=20.393 m（float32=20.39299964904785）、Y=6.599999904632568、Z=0。其它站位/布局/路线/链长/球尺寸/物理/margin/检测定义与精度阈值全冻结。不改母版、中央规则、repo。不以 is_outdated 作出片硬门，也不关磁盘缓存或重仿真/手 K 来凑门。
动线 S01[21.8,4.2]→[18.2,4.2]；S02→[16.5,8.2]；S03→[18.5,10.5]。相机斜俯视 PERSP 跟拍，禁 ORTHO。hand_attachment=true、grip_parent=GP_HeroRig/Wrist_R、shot_length_changed=false。
若发现除上述已批碎块静止迎球面外还需要改任何冻结配置、关键数值或布局，立即停止写最小 ASK，说明前后值与影响，不能自己批，不得放宽原门，不以本轮新授权越权。
## 4 当前一步与验收（保持原门）
4.1 只读复制 r14 工作树到新 W，核源 SHA=2ca173ffe1cb24d26491506b4c0a71f3f46f1140547fbd8991d300c5ba0c01dc 及清单内冻结项未变；经本 W `_mcp/start_host.ps1` 自起 5.2.4 宿主。复制后、改碎块前先留工作副本 SHA，并核完整墙仍为 r14 已落地值（迎球面 6.78974723815918，背面 7.5）。
4.2 仅按 §3 改 30 块碎块静止迎球面并留改前/改后几何证据（每块静止迎球面 Y、背面 Y、接缝、对象矩阵未改、action 通道未改）。背面必须仍为 7.49399995803833。写 qa/wall_shard_front_r15.json。
4.3 轨迹转换回归：171 对象 × F1–270 世界矩阵本轮实际求值；pre 为原基准字节 9e157bfa…，post 新采样；上限仍为 3.814697265625e-06。已授权的碎块网格顶点改动不是放宽矩阵门，不得改其他对象轨迹，也不得改这 30 块的对象级轨迹；若该授权改动以外出现超限、非有限或缺样，不得 PASS，应 ASK。keyframe_bake 须如实给覆盖与 provenance，resimulated/hand_keyed 不得为 true。
4.4 原胶囊回归：F1–270、11 角色，summary+270 行 CSV 每帧数字 hits=0，报最小净空/对象/帧；旧结果/null 不替代。hero 半径 0.14 m，命中 signed_clearance_m<-1e-6。主角对未碎授权墙相交帧=0。Skeleton06 坐标保持冻结。若因本轮已批碎块改动导致胶囊失门，停止 ASK，不缩代理、不加豁免、不改阈值。
4.5 墙击（必须保持 r14 已核的接触后才碎，不得回退）：以既有检测定义核真实接触，禁止视觉猜测或只改释放开关。r14 已实测：F104 间隙 0.860214 mm、0 对相交、碎块 0/30；F105/3.4667s 14 对三角形相交、墙仍完整、碎块 0/30 可见；F106/3.5s 主墙隐藏、30/30 碎块可见。本轮须达到同等或符合既有定义的真实接触后才碎：F104 仍无提前破碎且约有 +0.86 mm 量级间隙；F105 真实相交且墙仍完整；F106 才释放，禁定帧自动碎。写 wall_impact.json 与接触证据。contact_then_break_verified 须为 true。
4.6 碎块贴合：授权墙仅 WALL_BREACH_3M_INST_000、WALL_BREACH_DEBRIS_INST_000、BREACH_FRAME_INST_000；砸前完整，接触后碎块与原墙位置衔接，无整墙瞬隐、无浮空/错位/缩小消失。本轮核心是把主墙 30 块静止迎球面补齐到已批位置并保留约 6 mm 原接缝与原轨迹。DEBRIS/FRAME 碎块与完整墙本身不得改。需额外改其它冻结值则 ASK。写 wall_fragment_fit.json。
4.7 家具命中/释放基线不变：DESK_WORK.002 F23/24，DESK_WORK.001 F32/33，CHAIR_OFFICE.003 F47/48，DESK_EXEC.001 F67/68，CHAIR_OFFICE.004 F238/239。全片实证砸前完整/真实碎裂/落地；furniture_break.json 的 visual_verification_completed 与 all_fragments_landed_verified 须实证 true。
4.8 链球硬门不变：可见连续单链接手柄/单头球，链长固定不瞬移；原 Bullet 抡起/惯性滞后/弧线/拉直命中回弹，禁捅刺。无贴图灰阶，禁 ImageTexture。
4.9 只有当前新修复版通过 4.3–4.8 全部前置门才渲染；不续失败版下游，不以旧视频充新，r14 因碎块贴合未过门故无官方 mp4 可沿用。出本轮`out/K2_006A01_g1_flail_L7.mp4`，F1–270，9.0s/270 帧/30fps/800×1000/H.264 High/无音轨（9 秒手机比例灰模），ffprobe 实测；俯视/并排/camera_vs_ref 与 greybox_review 仍按原口径，止于 G5。
4.10 G5 派生`run_live_playback.py`仅路径改到 r15、逆向替换后须与 r14 脚本字节一致，禁改计时门/-autoexit。可见静音 1.0x 全片，媒体钟 9.0s 且首截后约 9s 墙钟，end.png 真 PNG。
## 5 EXIT 机器门／软注／下一步
STATUS 简体中文 UTF-8，列事实/假设/待验证、门数值/failures、路径/全 SHA、当前一步/下一步软注。
EXIT_G1_FLAIL_r15.json 含 result/session/stage/base_sha_before/after/evidence[{check,path,sha256}]。runner 机器校验存在、SHA、mtime 晚于会话开始、与 STATUS 一致；未结 ASK 不得 PASS。ASK 另写 ASK_G1_FLAIL_r15.json，锁 state=waiting_ask 退出。
当前一步：在 r15 隔离副本把主墙 30 块碎块的静止迎球面写入已批源值，保留背面、原接缝和轨迹，并复核接触后才碎、碎块贴合、原矩阵/胶囊及其它原门；全部通过才出 9 秒 H.264 灰模与 G5。下一步：本轮止于 G5；FAIL/ASK 由父端截止核收，不自动下一轮，不改口历史 ASK。
软注：r14 官方 ASK 事实沿用，不得改口 PASS。完整墙迎球面已在 r14 落地，本轮不得再改。工程起点 2ca173ff…。
