# BRIEF · K2_006A01 G1_FLAIL r13（最小修复：球接触墙→破碎因果）
## 0 目标／授权／当前状态
浩洋2026-11-23 10:01 Asia/Shanghai本Grok私聊t1233u原话：「这两个继续吧」。对象为006与007。该原话授权恢复006此前于2026-11-19 14:18冻结的执行；不授权覆盖冻结原始工程/缓存，不授权改门阈值/母版/任意数值。历史r10/r11/r12 ASK保留，不能改口PASS。
owner=Jarvis，hop=1，阶段G1_FLAIL r13最小修复。范围只修现有「球接触墙→破碎」因果；基于r12隔离新副本，保留所有历史。BJQJPC-0853，6.2 astra ultra/default；须用目标机实际清单核HEADER的slug/ultra，禁priority/猜标识/静默降级或改配置。
新W=`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r13`；新session，禁resume任何旧会话，尤其r12 `01a1f218-2d73-7ba1-b3b0-a4b07f61e3b0`、r11 `01a1e9ba-ed8e-7c61-bb5c-7ab9152f0d58`。hop=1，>3停。
预算自HEADER_OK起约90分钟（Asia/Shanghai）/约150调用，仅一个新会话；FAIL/ASK不自动r14/换方案。长活由runner一次跑完再唤醒，不在会话里wait/sleep/poll。派活岗不建routine；父端按精确截止做一次核收，不轮询、不续期。
只读本BRIEF、AGENTS§6、K2、两skill全文，不读TASK全历史。规则`/workspace/tasks/_rules/AGENTS.md`=9b2e4b358d05dcc5c557595fc87ab5e7f5a840a25aba8cef3320b2b79e764db6（现行主本；r12快照96e8dd07…已过期，不得当成本轮规则）；`K2.md`=6e0eb753a21f6647ee2fbc77847f207b21dfcc562028434f976cd2dfc40c6505；skill路径/SHA见清单，不改规则/repo/母版/中央规则。
停在本轮灰模G5；不开Seedance、不拼其它关卡、不上传发布。不重复启动同任务。不动007副本或宿主。因007同时准备，006优先占原单例Blender/MCP；若发现宿主共享风险，只在本机工位STATUS写清，不强杀他人任务。
## 1 启动前资源与锁
现场只核一次（2026-11-23 10:03:04 Asia/Shanghai，BJQJPC-0853，HOST=WIN-GBFB1H6D049，ListMachines connected=true，不以旧offline提醒断言离线）：006/007无活任务实例；Blender=0；127.0.0.1:9876无监听。系统级Codex app-server/exec-server/sandbox（如PID 9556/46316，分别始于11-19 19:09与11-20 11:24）不是006/007任务会话，不杀、不接管。名为RUNNING.lock的唯一残留在`C:\Users\Administrator\k2_replica\_r8_deadline_dump\RUNNING.lock`（state=waiting_ask，心跳2026-11-16 19:43:46，SHA=29f0d0b8d8fe74cb26aba4d55e2a6b1c9dd1d917d9698568994071ec89ccf7d8），属历史dump，不改、不归档、不当作活锁。r12当前锁已于14:18 rename-only归档，禁止再动其字节。
开工前再做一次preflight：核输入SHA、新W不存在、仍无006/007活实例/Blender、9876仍空闲、模型清单仍含gpt-6.2-astra/ultra且service_tier=default。新锁写在新W，必须含state/session/PID/heartbeat/hop/执行机；有活实例不开第二份。不90分钟接管旧dump，不批量动r10/r11/r12/诊断旧锁。
## 2 输入锁与起点
输入锁：`W/ref/INPUT_LOCKS_r13.json`（SHA见启动清单）；PC启动前重核所有带pc_path项。
权威起点（PC，box不是完整镜像）：`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r12\work\K2_006A01_greybox_g1_flail.blend`=86ac8612dd276e859da6eca91cb12b2e29bdb5de4408bec1645515c72a03b3cb（r12转换后工作副本，现场10:03已重算一致）。只读复制r12工作树及依赖到新W，先核源/副本SHA再操作；禁止写入、覆盖、移动或改ACL冻结的r12/r11/r10及更早工程与缓存。
转换前备份与r10源仍为16f6627be1a01c2941d1824fd63d0773867688a6db290d3351fa7f402900d6a8，只作历史冻结对照，不是本轮覆盖或重仿真源。r12归档锁`RUNNING.lock.r12_closed_frozen_20261119_142011926.bak`=c07eff0fd24485a30d5c105821d53ae3056d56b7a840a10360e3a42630f42fa8。r12官方ASK证据（box已复核，PC同树禁止改字节）：EXIT=4565b1cce5651807f40ed9e42aaf3ca7bf705f9b3cf61814d39e7e47c7a150ea；validation=eba6db8da35c25f6b3ac8c89b705d92c4f2b9bf8fd3b4146f6a9231f283062f8；ASK=82f2cb0b3f2c175420103a8ac74db89c218fe9bf0e43c191971d8742317efd05；STATUS=c40d061a22dffd1b5b6ecc88ca2aa1707079a8cb02a4cc1402c9ba227327fc9f。
矩阵回归pre基准必须是原`world_matrices.npy`=9e157bfa02d7c6dca4af9aebebffabd415d46ffcaedb97c2ee22ef8bc75b7ea0的原字节拷入新W/qa/pre_keyframe_matrices/，禁重采样覆盖该pre。配套objects/sampling/obstacle/bone文件按清单核。post必须本轮对新修复版实际求值。
母版M=`C:\Users\Administrator\k2_scn01\v3e_r9_build`只读：assembled=9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297；modules=17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399。参考1614_3588154883786494088.mp4=42b4b556de141650619f554216766f2009a2b0a81eb9759b12ba24e71797f671。
Blender5.2.4 LTS：`C:\Users\Administrator\blender\blender-5.2.4-windows-x64\blender.exe`，现场exe SHA=ece17e3783653d1cccb809526fb52637d86b934ca0a31716e446fcf79787c436，官方包SHA=bbd78f8931dc940444da4ff2983374930f9f5c092ae0e330588e9760bb9d967c；CLI/bpy留证，Codex新W宿主--background --factory-startup；ACCESS_VIOLATION/WinError10054立即FAIL留日志，不重开。禁回退5.2.1。
原胶囊检测只读源：r10/ref/collision_validator/r6_collision.py=3f7cf956ff03008ff4e001d887542241d52ce82b09d92c47feb24eb169596902。
## 3 冻结项／禁改
不覆盖冻结原始工程/缓存。Skeleton06 X=20.393m（float32=20.39299964904785）、Y=6.599999904632568、Z=0，禁再退7mm；其他站位/布局/墙位/路线/链长/球尺寸/物理/margin/检测定义与精度阈值全冻结，CONFIG无不等于可改值。不改母版、中央规则、repo代码。
动线S01[21.8,4.2]→[18.2,4.2]；S02→[16.5,8.2]；S03→[18.5,10.5]。相机G1_PHYS/r2斜俯视PERSP跟拍，禁ORTHO。hand_attachment=true、grip_parent=GP_HeroRig/Wrist_R、shot_length_changed=false。
不以旧is_outdated作出片硬门，也不强置is_outdated或关磁盘缓存来凑门。禁止Free/Delete Bake、Bake/All Dynamics、重仿真、手K新轨迹来绕过既有门。r12已完成的四元数转关键帧与胶囊通过事实保留，但不能把旧结果直接当作本轮新版回归。
只写新W。旧树/母版/007/他任务只读。禁Seedance/上色/上传/发布/外发/拼其它关卡/自动下游。派活方不跑Blender。
## 4 当前一步与验收（保持原门，不扩大范围）
4.1 只读复制r12工作树到新W，核源SHA=86ac8612dd276e859da6eca91cb12b2e29bdb5de4408bec1645515c72a03b3cb及清单内冻结项未变；然后经本W `_mcp/start_host.ps1`自起5.2.4宿主。复制后、修复前先留工作副本SHA。
4.2 轨迹转换回归：171对象×F1–270（118ACTIVE+53PASSIVE）世界矩阵本轮实际求值；pre为原基准字节9e157bfa02d7c6dca4af9aebebffabd415d46ffcaedb97c2ee22ef8bc75b7ea0，post新采样。上限仍为3.814697265625e-06，不平均/漏样/改空间/舍入掩误差。报最大差/位置差/对象/帧/元素/超限数；任何超限、非有限或缺样不得PASS。keyframe_bake须如实给object_count/frame_start/frame_end/generated_from_existing_cache/resimulated/hand_keyed/all_objects_removed_from_simulation及matrices_match；resimulated/hand_keyed不得为true。
4.3 原胶囊回归：F1–270、11角色（英雄+6骷髅+4幸存者），summary+270行CSV每帧数字hits=0，报最小净空/对象/帧，旧结果/null不替代。hero半径0.14m，命中signed_clearance_m<-1e-6，余定义不变；已碎家具退出静态固体，动态碎块/链球不入胶囊BVH；命中/缺定义ASK，不缩代理/加豁免。hero_wall_mesh_overlap.json：主角对未碎授权墙相交帧=0。skeleton06_offset.json保持冻结坐标。
4.4 墙击（本轮最小修复目标）：以既有检测定义核真实接触，禁止视觉猜测。既有缺口（r12核收，转换前缓存已有，不得改口）：F105/3.4667s球与完整主墙相隔206.0914mm、相交0对；F106/3.5s主墙隐藏、30/30碎块可见；转换前同帧已相隔206.0916mm；F104沿Y分离下界211.1130mm，要求约+0.86mm。本轮须达到：F104约+0.86mm，F105/3.4667s真实相交且墙仍完整，F106/3.5s才释放，禁定帧自动碎。写wall_impact.json与接触证据。
4.5 若发现必须改冻结配置、关键数值或布局才能形成真实接触，立即停止，写最小改动ASK（ASK_G1_FLAIL_r13.json），说明前后值与影响，不能自己批；不得改门阈值凑过。能在非冻结项内修好并守既有门，才继续后续门。
4.6 家具命中/释放基线不变：DESK_WORK.002 F23/24，DESK_WORK.001 F32/33，CHAIR_OFFICE.003 F47/48，DESK_EXEC.001 F67/68，CHAIR_OFFICE.004 F238/239。全片实证砸前完整/真实碎裂/落地，无浮空/出支撑/裁切/隐藏缩小消失；需改冻结轨迹/物理则ASK。furniture_break.json的visual_verification_completed与all_fragments_landed_verified须实证true。
4.7 链球硬门不变：可见连续单链接手柄/单头球、球可认/链长固定/不瞬移；原Bullet抡起/惯性滞后/弧线/拉直命中回弹，禁捅刺，开场球挂链不搁家具。授权墙仅WALL_BREACH_3M_INST_000、WALL_BREACH_DEBRIS_INST_000、BREACH_FRAME_INST_000，不砸角色/未授权墙。flail_setup/bake写真实来源及固定值，无贴图灰阶禁ImageTexture。
4.8 只有当前新修复版通过4.2–4.7全部前置门才渲染；不续失败版下游，不以旧视频充新。出本轮`out/K2_006A01_g1_flail_L7.mp4`，F1–270，9.0s/270帧/30fps/800×1000/H.264 High/无音轨，ffprobe实测；top_S01/S02/S03+overview，S0n_sidebyside两侧斜俯视、camera_vs_ref.json；greybox_review.json静音/小屏/关键帧联系表，止于G5。
4.9 G5派生`run_live_playback.py`仅路径r12→r13、逆向字节一致，禁改计时门/-autoexit。可见静音1.0x全片不跳播，媒体钟9.0s且首截后约9s墙钟，end.png真PNG；g5_playback.json留performed/墙钟/命令/脚本及片SHA。环境拒绝FAIL，禁解码/连帧冒充。
## 5 EXIT机器门／软注／下一步
STATUS简体中文UTF-8回读，列事实/假设/待验证、门数值/failures、路径/全SHA、当前一步/下一步软注；本机若有宿主共享风险也写清。证据含母版前后/源复制/冻结项未变、pre/post/矩阵比对、§4所有JSON/CSV/图/片/G5和工作副本。
EXIT_G1_FLAIL_r13.json含result/session/stage/base_sha_before/after/evidence[{check,path,sha256}]；本阶段每个PASS门都要有一项。runner机器校验：文件存在、SHA重算一致、mtime晚于本会话开始、与STATUS一致；未结ASK不得PASS。ASK另写ASK_G1_FLAIL_r13.json、锁state=waiting_ask退出；超时/退出先留EXIT，覆写先备份。
新W派生validator只改新W/stage/现行AGENTS SHA/本轮G5脚本SHA，并增加对r12冻结工程与ASK证据的只读核验；禁改精度阈值或既有门值。旧pre/post/launch不能直接对着旧W运行。
当前一步：在隔离的r13副本上最小修复球接触墙→破碎因果，并回归轨迹转换与原胶囊，守既有门后才出9秒灰模片与G5。下一步：本轮止于G5；FAIL/ASK由父端截止核收，不自动r14/Seedance/拼片。
软注：r12官方ASK事实沿用：171对象F1–270矩阵已过（最大差5.364418029785156e-07），原胶囊hits=0；墙击未过（F105无接触、F106墙碎）。r10/r11/r12不得改口PASS。工程以PC为权威。
