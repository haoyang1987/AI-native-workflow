# BRIEF · K2_006A01 G1_FLAIL r14（隔离副本：仅改主墙迎球面Y并复核原门）
## 0 目标／授权／当前状态
浩洋亲自点击006选择卡，批准原话：「批准006仅在隔离副本把主墙迎球面Y从7.000000米改到6.789747米，背面7.500000米不动，墙厚增至0.710253米，并复核接触、碎块贴合和原有验收门。」这是对本项的明确授权，对应 r13 ASK id=006-G1_FLAIL-r13-01 选项1。不放宽门，不改母版/其它数值，不覆盖 r12/r13/缓存历史。r10/r11/r12/r13 ASK 保留，不得改口 PASS。
本轮只做 Jarvis 落笔接续准备，不启动 Codex/Blender/MCP，不占宿主，不修改工程，不改动 waiting_ask 锁。007 RG4 已于 2026-11-23 11:53:43 Asia/Shanghai 在同机 BJQJPC-0853 占用 9876，截止 13:23:43，父端已建 007-rg4 于 13:24 的单次核收；必须待 007 释放后再启动 006。本 BRIEF 写完后停在 approved_waiting_007，由父端在 007 核收结束后再恢复派单。准备岗不自行等待、不自启动、不建 routine、不轮询。
owner=Jarvis，hop=1，阶段 G1_FLAIL r14。拟新 W=`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r14`。新 session，禁 resume 任何旧会话，尤其 r13 `01a20628-2a1d-78d0-8be6-4922355980db`、r12 `01a1f218-2d73-7ba1-b3b0-a4b07f61e3b0`。档位 6.2 astra ultra/default，禁 priority；启动后须用目标机实际清单核 HEADER 的 slug/ultra，不猜标识、不静默降级。自 HEADER_OK 起约 90 分钟 / 约 150 调用，仅一个新会话；FAIL/ASK 不自动 r15。长活 runner 一次跑完再唤醒。父端按精确截止做一次核收。
只读本 BRIEF、AGENTS§6、K2、两 skill 全文，不读 TASK 全历史。规则`/workspace/tasks/_rules/AGENTS.md`=9b2e4b358d05dcc5c557595fc87ab5e7f5a840a25aba8cef3320b2b79e764db6；`K2.md`=6e0eb753a21f6647ee2fbc77847f207b21dfcc562028434f976cd2dfc40c6505。不改中央规则/repo/母版。停在本轮 9 秒手机 H.264 灰模 G5；不开 Seedance、不拼其它关卡、不上传发布。不动 007 副本或宿主。
## 1 启动前资源与锁（待父端派单时再现场核，本轮不预占）
r13 官方截止核收为 ASK（2026-11-23 11:48 Asia/Shanghai）。EXIT=1f5a1f65a83372a6eca8b468e53d063c3df67d4e9afb5085e6975565ceb6f0da；ASK=f904af5a050977c5dc9c17e3c92f0424806b6e44e37f112f51886547ab3f8664；validation=7170e8b1cba892678c6f253f9c73e966affcbfc5ef5129c1feb6c617ffd583c4；STATUS=c2ec3cb42db3606221ec83ae5447ef78310f9b03bb5bc21d18b7b1ee8ee47e11；runner_gate=e6327edf49470405cb4890c8d628deaaad624bfd61f946c0539d3a37bac834ca。核收副本`/workspace/tasks/K2_006A01/_review_r13_20261123_1138/`。
r13 锁仍为 waiting_ask：session=`01a20628-2a1d-78d0-8be6-4922355980db`，心跳 2026-11-23 10:18:18 Asia/Shanghai，SHA=e0a20dbbdbb45623e5c33eac8c732f9976faac441e8d2d7348d14f76e2a86c96。本轮禁止改写、删除或归档该锁；待父端真正派单且 007 已释放时，再按流程 rename-only 唯一名归档后写新 W 锁。
启动前必须现场确认：007 RG4 已结束并释放 127.0.0.1:9876；无 Blender；006 无活任务实例；新 W 不存在；输入 SHA 与模型清单仍成立。若 007 仍占宿主或归属不明，不得启动、不得抢端口、不得强杀他人任务，只报父端。006 与 007 不得双开单例 MCP。
## 2 输入锁与起点
输入锁：`W/ref/INPUT_LOCKS_r14.json`（主本见`/workspace/tasks/K2_006A01/_pc_stage_g1_flail_r14/INPUT_LOCKS_r14.json`，SHA 见准备记录）；启动前重核所有带 pc_path 项。
权威起点（PC，box 不是完整镜像）：`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r13\work\K2_006A01_greybox_g1_flail.blend`=86ac8612dd276e859da6eca91cb12b2e29bdb5de4408bec1645515c72a03b3cb。该字节与冻结 r12 工作副本相同，r13 未改工程。只读复制 r13 工作树及依赖到新 W，先核源/副本 SHA 再操作；禁止写入、覆盖、移动 r12/r13/r11/r10 及更早工程与缓存。
转换前备份与 r10 源仍为 16f6627be1a01c2941d1824fd63d0773867688a6db290d3351fa7f402900d6a8，只作历史冻结对照。r12 归档锁=c07eff0fd24485a30d5c105821d53ae3056d56b7a840a10360e3a42630f42fa8。
矩阵回归 pre 基准必须是原`world_matrices.npy`=9e157bfa02d7c6dca4af9aebebffabd415d46ffcaedb97c2ee22ef8bc75b7ea0 的原字节拷入新 W/qa/pre_keyframe_matrices/，禁重采样覆盖该 pre。post 必须对本轮修复版实际求值。
母版只读：assembled=9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297；modules=17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399。参考片=42b4b556de141650619f554216766f2009a2b0a81eb9759b12ba24e71797f671。
Blender 5.2.4 LTS：`C:\Users\Administrator\blender\blender-5.2.4-windows-x64\blender.exe`，exe SHA=ece17e3783653d1cccb809526fb52637d86b934ca0a31716e446fcf79787c436，官方包 SHA=bbd78f8931dc940444da4ff2983374930f9f5c092ae0e330588e9760bb9d967c。Codex 新 W 宿主 --background --factory-startup；ACCESS_VIOLATION/WinError10054 立即 FAIL 留日志，不重开，禁回退 5.2.1。
原胶囊检测只读源：r6_collision.py=3f7cf956ff03008ff4e001d887542241d52ce82b09d92c47feb24eb169596902。
r13 离线测算只读：qa/wall_cause.json=efec1ffc701f8ea5ac0bfd95e1b99bc38ad08d0e5cfc8ea18bb2867f3c681eb0；墙击实测 qa/wall_impact.json=fcdfa48627b7e92aa593a100deedf403336d6ac2d1db9bd4228b2285c4442016。测算本身未写入工程，不得把离线数组当作已改工程。
## 3 冻结项／禁改
只允许一项几何改动，且只写在新 W 隔离副本：对象 `WALL_BREACH_3M_INST_000` 主墙迎球面世界 Y，从 7.000000 m 改到 6.789747 m。背面世界 Y 保持 7.500000 m 不动，墙厚由 0.500000 m 增至 0.710253 m。落地以实现 r13 `qa/wall_cause.json` 中的测算源值为准：front_y_proposed_m=6.7897470239257816，rear_y_m=7.5，thickness_proposed_m=0.7102529760742184；不得另选近似值，不得改背面，不得改其它墙/碎块/角色/家具/相机/链球尺寸或轨迹。
Skeleton06 仍为 X=20.393 m（float32=20.39299964904785）、Y=6.599999904632568、Z=0。其它站位/布局/路线/链长/球尺寸/物理/margin/检测定义与精度阈值全冻结。不改母版、中央规则、repo。不以 is_outdated 作出片硬门，也不关磁盘缓存或重仿真/手 K 来凑门。
动线 S01[21.8,4.2]→[18.2,4.2]；S02→[16.5,8.2]；S03→[18.5,10.5]。相机斜俯视 PERSP 跟拍，禁 ORTHO。hand_attachment=true、grip_parent=GP_HeroRig/Wrist_R、shot_length_changed=false。
若发现除上述已批迎球面外还需要改任何冻结配置、关键数值或布局，立即停止写最小 ASK，说明前后值与影响，不能自己批，不得放宽原门。
## 4 当前一步与验收（保持原门）
4.1 只读复制 r13 工作树到新 W，核源 SHA=86ac8612dd276e859da6eca91cb12b2e29bdb5de4408bec1645515c72a03b3cb 及清单内冻结项未变；经本 W `_mcp/start_host.ps1` 自起 5.2.4 宿主。复制后、改墙前先留工作副本 SHA。
4.2 仅按 §3 改主墙迎球面并留改前/改后几何证据（迎球面 Y、背面 Y、墙厚，世界坐标）。背面必须仍为 7.500000 m。
4.3 轨迹转换回归：171 对象 × F1–270 世界矩阵本轮实际求值；pre 为原基准字节 9e157bfa…，post 新采样；上限仍为 3.814697265625e-06。已授权的迎球面顶点改动不是放宽矩阵门，不得改其他对象轨迹；若该授权改动以外出现超限、非有限或缺样，不得 PASS，应 ASK。keyframe_bake 须如实给覆盖与 provenance，resimulated/hand_keyed 不得为 true。
4.4 原胶囊回归：F1–270、11 角色，summary+270 行 CSV 每帧数字 hits=0，报最小净空/对象/帧；旧结果/null 不替代。hero 半径 0.14 m，命中 signed_clearance_m<-1e-6。主角对未碎授权墙相交帧=0。Skeleton06 坐标保持冻结。若因本轮已批墙面改动导致胶囊失门，停止 ASK，不缩代理、不加豁免、不改阈值。
4.5 墙击（本轮核心复核）：以既有检测定义核真实接触，禁止视觉猜测或只改释放开关。既有缺口（r12/r13 实测，工程未改前）：F105/3.4667s 球与完整主墙相隔 206.0914 mm、相交 0 对，碎块 0/30；F106/3.5s 主墙隐藏、30/30 碎块可见；F104 沿 Y 分离 211.1130 mm。本轮须达到：F104 仍无提前破碎且约有 +0.86 mm 量级间隙（离线测算 +0.8602 mm 只作对照，以本轮实测为准）；F105/3.4667s 真实相交且墙仍完整；F106/3.5s 才释放，禁定帧自动碎。写 wall_impact.json 与接触证据。
4.6 碎块贴合：授权墙仅 WALL_BREACH_3M_INST_000、WALL_BREACH_DEBRIS_INST_000、BREACH_FRAME_INST_000；砸前完整，接触后碎块与原墙位置衔接，无整墙瞬隐、无浮空/错位/缩小消失。需额外改碎块布局或其它冻结值则 ASK。
4.7 家具命中/释放基线不变：DESK_WORK.002 F23/24，DESK_WORK.001 F32/33，CHAIR_OFFICE.003 F47/48，DESK_EXEC.001 F67/68，CHAIR_OFFICE.004 F238/239。全片实证砸前完整/真实碎裂/落地；furniture_break.json 的 visual_verification_completed 与 all_fragments_landed_verified 须实证 true。
4.8 链球硬门不变：可见连续单链接手柄/单头球，链长固定不瞬移；原 Bullet 抡起/惯性滞后/弧线/拉直命中回弹，禁捅刺。无贴图灰阶，禁 ImageTexture。
4.9 只有当前新修复版通过 4.3–4.8 全部前置门才渲染；不续失败版下游，不以旧视频充新。出本轮`out/K2_006A01_g1_flail_L7.mp4`，F1–270，9.0s/270 帧/30fps/800×1000/H.264 High/无音轨（9 秒手机比例灰模），ffprobe 实测；俯视/并排/camera_vs_ref 与 greybox_review 仍按原口径，止于 G5。
4.10 G5 派生`run_live_playback.py`仅路径改到 r14、逆向字节一致，禁改计时门/-autoexit。可见静音 1.0x 全片，媒体钟 9.0s 且首截后约 9s 墙钟，end.png 真 PNG。
## 5 EXIT 机器门／软注／下一步
STATUS 简体中文 UTF-8，列事实/假设/待验证、门数值/failures、路径/全 SHA、当前一步/下一步软注。
EXIT_G1_FLAIL_r14.json 含 result/session/stage/base_sha_before/after/evidence[{check,path,sha256}]。runner 机器校验存在、SHA、mtime 晚于会话开始、与 STATUS 一致；未结 ASK 不得 PASS。ASK 另写 ASK_G1_FLAIL_r14.json，锁 state=waiting_ask 退出。
当前一步（准备阶段）：只落 BRIEF/输入锁/TASK 记录，等待 007 RG4 释放后再由父端派单。启动后当前一步：在 r14 隔离副本写入已批迎球面并复核接触后才碎、碎块贴合、原矩阵/胶囊及其它原门；通过才出 9 秒 H.264 灰模与 G5。下一步：本轮止于 G5；FAIL/ASK 由父端截止核收，不自动 r15。
软注：r13 官方 ASK 事实沿用。离线测算未写入工程，不能当作已经修好。工程起点仍为 86ac8612…。
