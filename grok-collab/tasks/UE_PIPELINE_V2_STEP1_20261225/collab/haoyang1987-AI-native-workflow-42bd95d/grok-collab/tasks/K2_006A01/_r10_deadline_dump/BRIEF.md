# BRIEF · K2_006A01 G1_FLAIL r10
## 0 目标／浩洋最新原话
2026-11-17 11:10（Asia/Shanghai）Grok选择卡：「只读接入已核 r6 检测脚本」。仅补读取范围，不解冻场景/物理/检测参数；r9仍ASK。先原胶囊270帧实测和缓存重开诊断，均过才继续原已批4.3/9秒片/G5。
owner素材制作；公司PC BJQJPC-0853 Codex，astra ultra/default，禁priority；新session，禁续01a1e482-a9be-7673-9cde-66997152ab18或其他旧会话。hop=1，转派递增，>3停。
W=`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r10`，新建不覆盖。只读AGENTS§6、K2、本BRIEF、codex-dispatch、blender-greybox-delivery，不读TASK历史。Jarvis已落笔授权，按本BRIEF执行。
截止HEADER_OK+1.5h（Asia/Shanghai）；HEADER后回报精确截止，Jarvis仅设一次性截止，到期自删、不续不轮询。runner退出/超时先留EXIT。不自动r11/下游/Seedance/G2-G3甩击/007 L4/KOA r3/SCN01 MCP r2/再拼。
## 1 锁（素材制作启动前）
r9 waiting_ask不按90min残留接管。Jarvis已授权收口；重新核原runner/Codex/wrapper/Blender/MCP均死、9876空闲、同任务无活实例，才将box及PC该锁rename-only为RUNNING.lock.g1_flail_r9_collected.bak（重名另取唯一名）。仅豁免锁改名，不等90min，不杀无关进程。r10锁用state/session/PID/心跳/hop/执行机。
## 2 输入锁（SHA256全长）
母版M=`C:\Users\Administrator\k2_scn01\v3e_r9_build`只读：assembled=9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297；modules=17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399。
起点=`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r9\work\K2_006A01_greybox_g1_flail.blend`=517e044d0979af35621e41b8b4980dc3ba70675a0924c631b1654d4ee50b6c10；连缓存只读复制至W同名work，源/副本SHA一致后操作。
r9证据box `/workspace/tasks/K2_006A01/greybox_g1_flail_r9/`：EXIT=baf6953d5b727ff729482ee56aadad9baa50e86a80ec04084c6de4c3553dd579；validation=165ea9dbf986938a197e213bda43bbb3091c35d1647be9ead90fa9a09e7db935；ASK=30e642dd014900385269692363200625e72fc071b11ec0b8894b0cb44613ed4a。
参考W/ref/1614_3588154883786494088.mp4=42b4b556de141650619f554216766f2009a2b0a81eb9759b12ba24e71797f671。
box正本复制W/_rules核SHA：AGENTS.md=d2b1993858b8baf4b8aa4027d0868ae471ca7c3ef298b973931657bbc3aeca96；K2.md=6e0eb753a21f6647ee2fbc77847f207b21dfcc562028434f976cd2dfc40c6505。正本变化报Jarvis重核。
## 3 只读接入（Codex先静态清点）
原脚本=`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r6\_mcp\r6_collision.py`=3f7cf956ff03008ff4e001d887542241d52ce82b09d92c47feb24eb169596902。
旁证（相对box任务根）greybox_g1_flail_r8/qa/capsule_definition_provenance.json=06d17114bca64474e2d5146339e869fbf86a4b060f6a98ebfd979adace3aa986。
先只读清点imports/引用/副作用与必要依赖，按既有SHA逐项核验后原字节复制W/ref/collision_validator，保持只读；清单列源/目标/用途/既有期望及源副本SHA。无既有SHA先列待核项报Jarvis，缺失/冲突ASK，不现场散列自封冻结；不得将缺依赖视作新增冻结值，不猜检测参数。
禁直接exec/import旧脚本顶层，不运行旧工程/旧回放。在W建最薄检测入口，隔离旧路径/副作用，只接已核算法/依赖，路径适配与算法等价留证；不改ref源码，无法隔离ASK，输出仅W/qa。
英雄显式collision_radius_m=0.14，命中signed_clearance_m < -1e-6；其他半径/轴端点/坐标空间/障碍排除规则从已核源码恢复，不另推替代。十一角色齐（英雄+六骷髅+四幸存者），不漏帧/角色、不新造缩代理、不改阈值/加豁免。旧结果不当本轮实测。
输出qa/collision_validator_manifest.json、capsule_definition_provenance.json、入口及等价证据；来源不齐/需改定义则ASK退出。
## 4 宿主／冻结禁改
官方`C:\Users\Administrator\blender\blender-5.2.4-windows-x64\blender.exe`，包SHA=bbd78f8931dc940444da4ff2983374930f9f5c092ae0e330588e9760bb9d967c。CLI/bpy均5.2.4，qa/blender_version.json留证；全新MCP 127.0.0.1:9876，宿主--background --factory-startup，日志W/logs。不符FAIL；禁5.2.1/换版/关磁盘缓存或持久化检查；ACCESS_VIOLATION/WinError10054立即FAIL留日志。
母版、G1/G1_PHYS/G2_PHYS/G3_PHYS/r1–r9全树只读（仅§1锁改名例外），旧EXIT/mp4不覆盖，母版前后核SHA。Skeleton06 X保持20.393m（float32约20.39299964904785），Y/Z不动，禁再退7mm。不改其他站位/布局、路线/链长/墙位/球尺寸/物理值/margin/检测值。
动线S01[21.8,4.2]→[18.2,4.2]；S02→[16.5,8.2]；S03→[18.5,10.5]。相机r2/G1_PHYS斜俯视PERSP跟拍，禁ORTHO。hand_attachment=true，grip_parent=GP_HeroRig/Wrist_R，shot_length_changed=false，ball_location_keyframes=false；手柄运动学+Bullet链节/球，禁球位置关键帧替物理。灰阶无ImageTexture，禁上传发布。
## 5 当前一步：胶囊／缓存（Codex、runner）
本会话收口：ASK；session=01a1e788-b72c-7c91-8e29-47e7a2971d48。最终保存重开后 5.1 已实测 270 帧、每帧 11 角色、hits=0、最小净空 +0.00015546302353344754 m（F1，Skeleton06→DESK_WORK.002）。5.2 已完成路径、空目录重新烘焙、保存与同宿主重开诊断；即时 is_outdated 仍 true，持久化门 false；270 帧×171 刚体矩阵重开前后一致。证据 qa/flail_bake.json 与 qa/K2_006A01_g1_flail_collision_summary.json。
5.1 在W实测F1–270原胶囊，summary+270行CSV须hits=0、revalidation_completed=true、无空帧；报最小净空/角色→障碍/帧。null/试算/网格零相交不能替代。已碎家具退出静态固体，动态碎块/链球不进胶囊BVH，守原规则；仍命中ASK，不改站位/阈值。
5.2 查重开is_outdated=true。r9保存重开true、持久化false，8帧矩阵一致不算通过。仅W诊断路径/烘焙/保存/重开，留完整缓存清单及状态/矩阵证据，不删门/强置标志。最终改动后重烘焙保存重开，qa/flail_bake.json的persistent_disk_cache_verification_completed、saved_work_reopen_verified须实证均true；仍outdated或需改冻结值则ASK。
5.3 复验真实撞墙：基线F104+0.86mm；F105/3.4667s相交6对约-0.51mm且墙完整；F106/3.5s释放。由真实命中推导释放，禁固定F106自动碎。qa/wall_impact.json、hero_wall_mesh_overlap.json（主角对未碎授权墙0帧相交）、skeleton06_offset.json（坐标保持）；最终改动后重查墙/胶囊/缓存。
## 6 下一步：上门全过才继续原4.3
当前禁止进入 5.3／原4.3／成片／G5。提交选择卡：补充只读官方 5.2.4 缓存保存与加载实现的范围，核清原生 F2 转 false 的原因后再决定是否调整缓存重开判定；或维持现有授权与硬门停止。未获批准不调整判定、不解冻场景物理、不自动开 r11。
家具命中/释放基线：DESK_WORK.002 F23/24、DESK_WORK.001 F32/33、CHAIR_OFFICE.003 F47/48、DESK_EXEC.001 F67/68、CHAIR_OFFICE.004 F238/239。全片核砸前完整/真实碎裂/刚体落地；修浮空、飞出支撑、桌体裁切，不改冻结物理/扩布局，无法修ASK。不隐藏缩小消失，不砸角色/未授权墙。qa/furniture_break.json的visual_verification_completed、all_fragments_landed_verified须实证true。
out/K2_006A01_g1_flail_L7.mp4：9.0s/270帧/30fps/800×1000，H.264 High无音轨；链球硬门同r2。ffprobe；top_S01/S02/S03、top_overview；S0n_sidebyside两侧斜俯视、qa/camera_vs_ref.json；qa/greybox_review.json静音/小屏/关键帧联系表，止于G5。
G5源box `_pc_stage_g1_flail_r9/run_live_playback.py`=ac49dc6f8e6fa50dccde1c8b9dd589f86b8cd06866d14c17a01d23563419b489；草案`_drafts/run_live_playback_r10.py`=80383522af79042d8f4c1fec4b000f80b01ed9ae7038df4bef2f982c88211fd3。仅W路径字节r9→r10，反向比对其余一致；拷W/ref/run_live_playback.py前后核本轮SHA，禁改计时阈值。禁-autoexit；end.png真PNG；媒体钟9.0s且首截后约9s墙钟。qa/g5_playback.json留performed/墙钟/argv/command/自身SHA，只播本轮冻结SHA成片。
## 7 收口／软注
本轮仅把缓存名称 K2_G1_FLAIL_r7 改为 K2_G1_FLAIL_r10，并在 r10 内保存／重烘焙；原输入缓存已保留 qa/cache_input_preserved。新烘焙与输入缓存有 21401 个对象帧矩阵不同，原因待核，不能沿用旧墙击／家具结论；新烘焙与保存重开结果的 738720 个矩阵元素逐项完全相同，仍不豁免即时 outdated 硬门。缺失两份流程 skill，未读取 TASK 或旧会话；本阶段按本 BRIEF 和用户明确指令执行。
只写W，证据回box `/workspace/tasks/K2_006A01/greybox_g1_flail_r10/`。STATUS简体中文UTF-8回读，列事实/假设/待验证、数值、路径/全SHA；仅更新BRIEF当前/下一步/软注。EXIT_G1_FLAIL_r10.json含result/session/stage/base_sha_before/after及evidence[{check,path,sha256}]。runner核证据存在/SHA/本轮新鲜度/STATUS一致及母版/碰撞/缓存/G5；未全过不得PASS。需决策写ASK_G1_FLAIL_r10.json、waiting_ask退出。runner校验后通知一次（webhook未验通不硬依赖）；素材制作抽1项SHA、回读中文，一次报Jarvis；ASK锁保留waiting_ask。UTF-8无BOM/CR，覆写先备份；旧片不充数，不渲9秒后。
