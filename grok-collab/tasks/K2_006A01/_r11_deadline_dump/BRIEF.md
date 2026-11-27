# BRIEF · K2_006A01 G1_FLAIL r11
## 0 目标／浩洋最新原话
2026-11-17 21:15（Asia/Shanghai）私聊：「用大家常用的额做法来做吧，优先保证任务的正常推进」。即把 r10 已有刚体结果烤成关键帧锁住运动，不再以重开即时 is_outdated=false 作出片硬门；复验后继续原已批 4.3／9 秒片／G5。r10 仍为 ASK，不得改口 PASS。核因仍为诊断 PASS，有限观测 r1 仍为 ASK。本轮不再追查内部根因或隔离方案，诊断不作制作 PASS。
owner素材制作；公司PC BJQJPC-0853 Codex，astra ultra/default，禁priority；新session，禁续01a1e8e5-aa44-7650-b61f-6355d81e7619、01a1e82c-9a4d-7b83-ab48-1720486e7567、01a1e788-b72c-7c91-8e29-47e7a2971d48及其他旧会话。hop=1，>3停。
W=`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r11`，新建不覆盖。只读AGENTS§6、K2、本BRIEF、codex-dispatch、blender-greybox-delivery，不读TASK历史。Jarvis已落笔授权，按本BRIEF执行。
截止HEADER_OK+1.5h（Asia/Shanghai）；HEADER后回报精确截止，Jarvis仅设一次性截止，到期自删、不续不轮询。runner退出/超时先留EXIT。不自动r12/下游/Seedance/G2-G3甩击/007 L4/KOA r3/SCN01 MCP r2/再拼。
## 1 锁（素材制作启动前）
CACHE_DYNAMIC_r1 waiting_ask不按90min残留接管。Jarvis已因本次拍板授权收口；重新核原runner/Codex/wrapper/Blender/MCP均死、9876空闲、同任务无活实例，才将box及PC该锁rename-only为RUNNING.lock.g1_flail_cache_dynamic_r1_collected.bak（重名另取唯一名）。仅豁免锁改名，不等90min，不杀无关进程。r11锁用state/session/PID/心跳/hop/执行机。
## 2 输入锁（SHA256全长）
母版M=`C:\Users\Administrator\k2_scn01\v3e_r9_build`只读：assembled=9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297；modules=17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399。
起点=`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r10\work\K2_006A01_greybox_g1_flail.blend`=16f6627be1a01c2941d1824fd63d0773867688a6db290d3351fa7f402900d6a8；连缓存只读复制至W同名work，源/副本SHA一致后操作。禁用诊断W或r9作起点。
r10证据box `/workspace/tasks/K2_006A01/greybox_g1_flail_r10/`：EXIT=d075157b1ce2c9858fd943f3405bfb5cb4774c834a87fb9eb463bd18fefd271a；validation=1fa47b8390ef448a4cbb9be3557d38c010ce65c126b60998f228f8c9efd86304；ASK=39c15693d193fe27896bb6ed1e6d2ab6c29782c8bd6189b45894872d4f28a1ea。
已核检测脚本=`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r10\ref\collision_validator\r6_collision.py`=3f7cf956ff03008ff4e001d887542241d52ce82b09d92c47feb24eb169596902。只读复制W/ref/collision_validator并核SHA，不跑旧回放、不改算法；入口隔离同r10，输出仅W/qa。
参考W/ref/1614_3588154883786494088.mp4=42b4b556de141650619f554216766f2009a2b0a81eb9759b12ba24e71797f671。
box正本复制W/_rules核SHA：AGENTS.md=d2b1993858b8baf4b8aa4027d0868ae471ca7c3ef298b973931657bbc3aeca96；K2.md=6e0eb753a21f6647ee2fbc77847f207b21dfcc562028434f976cd2dfc40c6505。两skill完整正文一并交接。正本变化报Jarvis重核。
G5草案`_drafts/run_live_playback_r11.py`=2470b1a53a23bb3140c9770aaa5c158c0f7d89510dce818b7bd3f2eef21eb1c1；源r10脚本=80383522af79042d8f4c1fec4b000f80b01ed9ae7038df4bef2f982c88211fd3，仅W路径r10→r11，其余字节反向比对须一致。
## 3 宿主／冻结禁改
官方`C:\Users\Administrator\blender\blender-5.2.4-windows-x64\blender.exe`，包SHA=bbd78f8931dc940444da4ff2983374930f9f5c092ae0e330588e9760bb9d967c。CLI/bpy均5.2.4，qa/blender_version.json留证；全新MCP 127.0.0.1:9876，宿主--background --factory-startup，日志W/logs。不符FAIL；禁5.2.1/换版；ACCESS_VIOLATION/WinError10054立即FAIL留日志。
母版、G1/G1_PHYS/G2_PHYS/G3_PHYS/r1–r10及诊断树只读（仅§1锁改名例外），旧EXIT/mp4不覆盖，母版前后核SHA。Skeleton06 X保持20.393m（float32约20.39299964904785），Y/Z不动，禁再退7mm。不改其他站位/布局、路线/链长/墙位/球尺寸/物理值/margin/检测值。
动线S01[21.8,4.2]→[18.2,4.2]；S02→[16.5,8.2]；S03→[18.5,10.5]。相机r2/G1_PHYS斜俯视PERSP跟拍，禁ORTHO。hand_attachment=true，grip_parent=GP_HeroRig/Wrist_R，shot_length_changed=false。本轮允许且必须用 Bake to Keyframes 把既有刚体结果写成位置/旋转关键帧；转换后运动以关键帧为准，对象退出刚体世界。禁止手K或另算/重仿真一套新轨迹替代r10结果。旧禁令 ball_location_keyframes=false 仅禁止手K代替物理，不禁止本轮由既有烘焙生成关键帧。灰阶无ImageTexture，禁上传发布。
## 4 当前一步：烤关键帧并复验（Codex、runner）
当前状态为 ASK / waiting_ask。本轮 session `01a1e9ba-ed8e-7c61-bb5c-7ab9152f0d58` 已完成 r10 源与副本、270缓存文件核SHA，采样全部171对象F1–270并转换退出仿真。4.3矩阵比对失败，最大差0.0049558281898498535，F116 `R6_Shard_CHAIR_OFFICE.003_011`。位置逐帧一致，旋转差超数值噪声；详见 `qa/keyframe_bake.json`、`qa/keyframe_mismatch.json`。本轮截止为2026-11-17 23:09:24 Asia/Shanghai。
4.1 复制后先在W采样既有烘焙的F1–270世界矩阵（必要时只求值到F2以便读取已有缓存）。禁止 Delete Bake / Free Bake / Bake / Bake All Dynamics / 重仿真。矩阵与对象清单留 qa/pre_keyframe_matrices。
4.2 对全部相关刚体对象（链节、铁球、授权可碎墙与家具及其碎块、以及其他已在刚体世界中的对象，不得漏选）在F1–270执行 Bake to Keyframes，从既有缓存/烘焙生成关键帧并移出仿真。不改站位/物理值。
4.3 转换后用同样对象再采F1–270矩阵，须与4.1一致（仅允许证明为数值噪声的极小容差）；墙击基线须保持：F104约+0.86mm正间隙；F105/3.4667s与授权墙相交且墙仍完整；F106/3.5s才释放。由真实命中推导释放，禁固定F106自动碎。qa/wall_impact.json、hero_wall_mesh_overlap.json（主角对未碎授权墙0帧相交）、skeleton06_offset.json（坐标保持）、qa/keyframe_bake.json（对象清单、帧范围、转换前后矩阵比对）。
4.4 用已核胶囊入口实测F1–270、11个角色，CSV 270行 hits须全部为数字0，报最小净空/角色→障碍/帧。null/试算/旧结果不能替代。已碎家具退出静态固体，动态碎块/链球不进胶囊BVH，守原规则；仍命中ASK，不改站位/阈值。
转换失败、漏选、轨迹与r10基线不符、或必须重仿真才能继续→ASK退出，不自行重烤蒙混。可记录转换前后is_outdated，但本轮不以该标志为PASS/FAIL硬门，不得为过门强置标志、关闭磁盘缓存或改安装。
## 5 下一步：4.1–4.4通过才继续原4.3
当前下一步由 `ASK_G1_FLAIL_r11.json` 决策。建议批准后在r11新会话调整同一缓存的旋转关键帧表示并重新复验171对象；当前4.3、4.4、家具视觉、9秒成片和G5均待完成。
家具命中/释放基线：DESK_WORK.002 F23/24、DESK_WORK.001 F32/33、CHAIR_OFFICE.003 F47/48、DESK_EXEC.001 F67/68、CHAIR_OFFICE.004 F238/239。全片核砸前完整/真实碎裂/刚体落地；修浮空、飞出支撑、桌体裁切，不改冻结物理/扩布局，无法修ASK。不隐藏缩小消失，不砸角色/未授权墙。qa/furniture_break.json的visual_verification_completed、all_fragments_landed_verified须实证true。
out/K2_006A01_g1_flail_L7.mp4：9.0s/270帧/30fps/800×1000，H.264 High无音轨；链球硬门同r2。ffprobe；top_S01/S02/S03、top_overview；S0n_sidebyside两侧斜俯视、qa/camera_vs_ref.json；qa/greybox_review.json静音/小屏/关键帧联系表，止于G5。
将草案拷为W/ref/run_live_playback.py，前后核本轮SHA 2470b1a53a23bb3140c9770aaa5c158c0f7d89510dce818b7bd3f2eef21eb1c1，禁改计时阈值。禁-autoexit；end.png真PNG；媒体钟9.0s且首截后约9s墙钟。qa/g5_playback.json留performed/墙钟/argv/command/自身SHA，只播本轮冻结SHA成片。
## 6 收口／软注
本轮软注中，Euler近奇异姿态放大分解重建误差属于推断，四元数方案待验证。严格版缓存转换扩展PASSIVE覆盖并保留逐帧键与非LocRot曲线，原始备份和完整前后矩阵均在W。官方validator第247行仍核stage=G1_FLAIL_r10，493–494行家具视觉字段读自flail_setup；记录为后续校验兼容问题，脚本按原样执行ASK分支。r10官方结果继续为ASK。
只写W，证据回box `/workspace/tasks/K2_006A01/greybox_g1_flail_r11/`。STATUS简体中文UTF-8回读，列事实/假设/待验证、数值、路径/全SHA；仅更新BRIEF当前/下一步/软注。EXIT_G1_FLAIL_r11.json含result/session/stage/base_sha_before/after及evidence[{check,path,sha256}]。runner核证据存在/SHA/本轮新鲜度/STATUS一致及母版/关键帧比对/碰撞/墙击/家具/G5；未全过不得PASS。需决策写ASK_G1_FLAIL_r11.json、waiting_ask退出。runner校验后通知一次（webhook未验通不硬依赖）；素材制作抽1项SHA、回读中文，一次报Jarvis；ASK锁保留waiting_ask。UTF-8无BOM/CR，覆写先备份；旧片不充数，不渲9秒后。
