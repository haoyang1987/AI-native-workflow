# BRIEF · K2_006A01 G1_FLAIL r12（四元数保存既有缓存）
## 0 目标／授权／当前状态
浩洋2026-11-19 11:21 Asia/Shanghai本Grok私聊t1130u：「006继续」。Jarvis按已展示方案①落实：四元数保存同一缓存旋转，复验171对象F1–270后继续原门；禁重仿真/松矩阵门，r10/r11仍ASK。
state=closed_frozen；2026-11-19 14:18 Asia/Shanghai（北京时间），浩洋在本Grok私聊选择卡明确选：「006保留工程和证据，冻结当前缓存，结束本阶段」。r12官方ASK，r10/r11 ASK保留；非PASS/非整项制作完成。无待拍板或自动后继，不新诊断/续session/启动Codex或Blender/r13/推进其它阶段。以下执行规格只存档，不构成重新启动授权。原HEADER_OK=12:38:08、截止14:08:08（Asia/Shanghai），session=01a1f218-2d73-7ba1-b3b0-a4b07f61e3b0已结束；PC启动快照不回写。
owner素材制作/Jarvis收口；BJQJPC-0853，6.2 astra ultra/default；现场模型清单+HEADER核slug/ultra，禁priority/回退/改配置。
新W=`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r12`；新session禁resume，尤其01a1e9ba-ed8e-7c61-bb5c-7ab9152f0d58。hop=1，>3停。
预算HEADER_OK+90分钟（Asia/Shanghai）/约150调用，仅一个新会话；FAIL/ASK不自动r13/换方案。父端收HEADER后一次截止核收；不改routine/轮询/续期。
只读本BRIEF、AGENTS§6、K2、两skill全文，不读TASK历史。规则`/workspace/tasks/_rules/AGENTS.md`=96e8dd079231c590b9d494a7b146a2a330f23c538e1bf9edadc9d28e4b6ed733；`K2.md`=6e0eb753a21f6647ee2fbc77847f207b21dfcc562028434f976cd2dfc40c6505；skill路径/SHA见清单，不改规则。
## 1 启动前资源与锁
父端核收007后，现场核007已结束、127.0.0.1:9876空闲、006无活实例；按命令行/创建时间/W核runner、Codex、wrapper、Blender/MCP归属，禁按旧PID杀。外来owner/归属不明停报父端，不抢端口/双开宿主。
box/PC r11 waiting_ask锁现留原样，须上述条件全满足且即将启动才rename-only唯一名归档；禁直接清锁/90分钟接管/批量动r10或诊断锁。新锁带state/session/PID/心跳/hop/执行机；有活实例不开第二份。
## 2 输入锁与起点
输入锁：`W/ref/INPUT_LOCKS_r12.json`=f554a2e7e30f838b2d79d35ddc2b86b65858122b5a8e0f5fcbab8b3529c6b51f；PC启动前重核。
源：`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r10\work\K2_006A01_greybox_g1_flail.blend`=16f6627be1a01c2941d1824fd63d0773867688a6db290d3351fa7f402900d6a8；r11转换前备份`backups\20261117_214548\work\K2_006A01_greybox_g1_flail.blend`同SHA。只读复制r10 work连同原270缓存及依赖到新W，逐文件SHA对照清单内r10 `qa/cache_reopened.json`库存；先核源/副本再操作，禁止重烘焙补缺缓存。
禁以r11损旋转结果重采样作基准；源/备份/缓存缺失或SHA冲突ASK，不换工程/重算。
r11可复用只读基准：`qa\pre_keyframe_matrices\world_matrices.npy`=输入清单锁；配套四文件按清单核。171对象×270帧（118ACTIVE+53PASSIVE），来自r10既有缓存。
母版M=`C:\Users\Administrator\k2_scn01\v3e_r9_build`只读：assembled=9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297；modules=17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399。参考1614_3588154883786494088.mp4=42b4b556de141650619f554216766f2009a2b0a81eb9759b12ba24e71797f671。
Blender5.2.4 LTS：`C:\Users\Administrator\blender\blender-5.2.4-windows-x64\blender.exe`，包SHA=bbd78f8931dc940444da4ff2983374930f9f5c092ae0e330588e9760bb9d967c；CLI/bpy留证，Codex新W宿主--background --factory-startup；ACCESS_VIOLATION/WinError10054立即FAIL留日志，不重开。
## 3 冻结项／禁改
Skeleton06 X=20.393m（float32=20.39299964904785）、Y=6.599999904632568、Z=0，禁再退7mm；其他站位/布局/墙位/路线/链长/球尺寸/物理/margin/检测全冻结，CONFIG无不等于可改值。
动线S01[21.8,4.2]→[18.2,4.2]；S02→[16.5,8.2]；S03→[18.5,10.5]。相机G1_PHYS/r2斜俯视PERSP跟拍，禁ORTHO。hand_attachment=true、grip_parent=GP_HeroRig/Wrist_R、shot_length_changed=false。
仅改旋转存储表示，禁Free/Delete Bake、Bake/All Dynamics、重仿真/手K新轨迹、关磁盘缓存/强置is_outdated；标志只留证，禁重新用持久化/outdated卡制作。
允许既有物理结果自动转关键帧并退出刚体世界；旧ball_location_keyframes=false只禁手K替物理。报告generated_from_existing_cache=true、resimulated=false、hand_keyed=false，不谎报未生成位置键。
只写新W，旧树/母版/他任务只读（§1例外）。禁Seedance/上色/上传/发布/外发/拼片/渲9秒后或自动下游。
## 4 当前一步与验收（保持原门）
4.1 从r10源及已核pre基准生成位置/四元数旋转键，保留非LocRot曲线及父级（含Wrist_R局部通道），全部171对象F1–270退出仿真；转后世界矩阵本轮实际求值新采样，不仅修20对象。
4.2 全部pre/post矩阵逐元素比较，上限3.814697265625e-06不变；不平均/漏样/改空间/舍入掩误差。报最大差/位置差/对象/帧/元素/超限数；任何超限、非有限或缺样ASK停，不换方案。
复用pre须按字节新写W/qa并核原SHA，标明旧输入非重测；post/差值/报告真实新生成。evidence须晚于SESSION，禁touch/只改mtime或保留旧mtime冒充。
4.3 矩阵过才墙击复验：F104约+0.86mm，F105/3.4667s真实相交且墙完整，F106/3.5s才释放，禁定帧自动碎。wall_impact.json、hero_wall_mesh_overlap.json（主角对未碎授权墙相交帧=0）、skeleton06_offset.json。
4.4 原胶囊F1–270、11角色（英雄+6骷髅+4幸存者），summary+270行CSV每帧数字hits=0，报最小净空/对象/帧，旧结果/null不替代。原r6检测器只读源r10/ref/collision_validator/r6_collision.py=3f7cf956ff03008ff4e001d887542241d52ce82b09d92c47feb24eb169596902；hero半径0.14m，命中signed_clearance_m<-1e-6，余定义不变，薄入口隔离旧顶层并留manifest/等价证据。已碎家具退出静态固体，动态碎块/链球不入胶囊BVH；命中/缺定义ASK，不缩代理/加豁免。
4.5 家具命中/释放基线：DESK_WORK.002 F23/24，DESK_WORK.001 F32/33，CHAIR_OFFICE.003 F47/48，DESK_EXEC.001 F67/68，CHAIR_OFFICE.004 F238/239。全片实证砸前完整/真实碎裂/落地，无浮空/出支撑/裁切/隐藏缩小消失；需改冻结轨迹/物理则ASK。furniture_break.json的visual_verification_completed与all_fragments_landed_verified须实证true。
4.6 链球硬门：可见连续单链接手柄/单头球、球可认/链长固定/不瞬移；原Bullet抡起/惯性滞后/弧线/拉直命中回弹，禁捅刺，开场球挂链不搁家具。授权墙仅WALL_BREACH_3M_INST_000、WALL_BREACH_DEBRIS_INST_000、BREACH_FRAME_INST_000，不砸角色/未授权墙。flail_setup/bake写真实来源及固定值，无贴图灰阶禁ImageTexture。
4.7 出本轮`out/K2_006A01_g1_flail_L7.mp4`，F1–270，9.0s/270帧/30fps/800×1000/H.264 High/无音轨，ffprobe实测；top_S01/S02/S03+overview，S0n_sidebyside两侧斜俯视、camera_vs_ref.json；greybox_review.json静音/小屏/关键帧联系表，止于G5。
4.8 G5派生`run_live_playback.py`=输入清单锁，仅路径r11→r12、逆向字节一致，禁改计时门/-autoexit。可见静音1.0x全片不跳播，媒体钟9.0s且首截后约9s墙钟，end.png真PNG；g5_playback.json留performed/墙钟/命令/脚本及片SHA。环境拒绝FAIL，禁解码/连帧冒充。
## 5 EXIT机器门／软注／下一步
STATUS简体UTF-8回读，列事实/假设/待验证、门数值/failures、路径/全SHA；证据含母版前后/源复制/缓存清单、pre/post/矩阵比对、§4所有JSON/CSV/图/片/G5和工作副本。
EXIT_G1_FLAIL_r12.json含result/session/stage/base_sha_before/after/evidence[{check,path,sha256}]；runner核存在/SHA/mtime晚于SESSION/STATUS一致、输入前后与§4全部门；失败不得PASS。ASK另写ASK_G1_FLAIL_r12.json、锁waiting_ask退出；超时/退出先留EXIT，覆写先备份。
新W派生validator须修r10 stage硬编码→r12、家具字段flail_setup误读→furniture_break，补矩阵门并留diff/SHA，禁改阈值。旧pre/post/launch不能直接运行（会指旧W/错宿主）。
当前一步：按14:18用户选择冻结当前已有缓存并结束本阶段，仅状态/记录更新；两侧本轮waiting_ask锁已核归属并rename-only唯一归档，前后SHA一致。旧锁/原证据/启动快照不动。下一步：无，无待拍板/自动后继；禁止新诊断/续session/r13/下游/外发。收口证据与归档全路径/SHA见TASK末节及`_close_r12_frozen_20261119_1418/CLOSE_R12.md`。
软注：沿用14:16核收：矩阵最大差5.364418029785156e-07，原胶囊hits=0，墙击未过，r12官方ASK，无本轮成片/G5。工作工程86ac8612dd276e859da6eca91cb12b2e29bdb5de4408bec1645515c72a03b3cb及270缓存/证据均保留不改字节；PC369文件、box52文件SHA前后一致。冻结只结束本阶段，不豁免验收门。
