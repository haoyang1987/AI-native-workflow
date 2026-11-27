# K2_006A01 · G1_FLAIL r13

**ASK，墙击因果未通过。** 本轮在隔离工程上完成了实测。形成指定接触需要改冻结几何，已停在 BRIEF §4.5。可审阅的工程为本轮隔离副本，工程字节与 r12 源相同。修改后的工程、9 秒片和 G5 均未生成。

## 实测

- F104 的球体最大 Y 为 6.788887024 m，完整主墙前表面 Y 为 7.000000 m。沿 Y 分离 211.1130 mm，三角面相交 0 对。该帧球的支撑点投影落在墙侧边界之外，所以该数值是几何间距的下界。
- F105（3.4667 s）主墙完整，碎块可见 0/30。球的支撑点正投影落在主墙表面，真实间距 206.0914 mm，相交 0 对。F106（3.5000 s）主墙隐藏，30/30 碎块可见。三个授权墙件在可见期间均无球面相交帧。主墙和 30 块碎片的可见性通道已有 F106 常量关键帧。只改释放开关无法补出 F105 的真实接触。
- 矩阵为 118 ACTIVE 与 53 PASSIVE，共 171 对象 × 270 帧、46,170 个世界矩阵、738,720 个元素。本轮在 5.2.4 宿主逐帧重新求值 post。最大矩阵差 5.364418029785156e-07，出现在 F112 的 R6_Shard_CHAIR_OFFICE.003_201，行 2 列 2（从 0 起）。最大平移分量差 0 m。冻结上限 3.814697265625e-06，非有限、缺样、超限均为 0。原 pre 字节和新 post 的完整 SHA 见下表。
- 原胶囊检测覆盖 11 个角色 × 270 帧。270 行 CSV 每帧 hits=0。最小净空 +0.1552963 mm，F1，K2G1_Skeleton_06 对 DESK_WORK.002。英雄半径 0.14 m，命中条件 signed_clearance_m < -1e-6。主角与完整授权墙相交帧 0。Skeleton06 坐标 (20.39299964904785, 6.599999904632568, 0) m。
- 家具采样仅记录目标帧及相邻帧。按目标帧顺序 F23、32、47、67、238 的网格表面相交对数为 0、0、12、0、0。家具全片释放、视觉表现和落地门未验收。链球动作、相机并排、出片和可见播放未进入验收。
- 已测制作门失败 1 项，即球接触后破碎。轨迹和胶囊结论仅适用于本轮隔离输入。冻结输入、母版、参考片、工作树及缓存核验差异为 0。运行中未修改场景、未重仿真、未手工改轨迹。

## 当前一步、下一步与软注

- 当前一步已停在 ASK。唯一待批数值为 WALL_BREACH_3M_INST_000 的迎球面世界 Y，从 7.000000 m 到 6.789747 m。后表面 Y 保持 7.500000 m，墙厚由 0.500000 m 增至 0.710253 m。
- 离线坐标数组的测算覆盖 F1–105。F104 仍无重叠，Y 向间隙 +0.8602 mm；F105 首次相交，共 14 对三角面。这个测算没有写入 Blender 工程，未证明 F104 的三维最短距离、碎块贴合、接触驱动释放以及改后胶囊净空。
- 如批准，仅按新 BRIEF 在隔离副本试改该面。需复核真实净距和接触驱动、碎块衔接与全部既有前置门。如保持冻结，本轮维持 ASK。未自动启动后续版本。
- 本次单例宿主 PID 由本 W 的 host_ready、监听记录和命令行核对。ASK 和 EXIT 已先落盘。核验 PID 37436 及唯一客户端的 runner 祖先进程后，宿主于 10:16:23 经本 W 的 STOP 正常退出，9876 监听数为 0。关闭凭据见 qa/host_cleanup_r13.json。工位锁由 runner 管理。

## 证据

下列路径相对于本 W，哈希均为 SHA-256。

- 冻结源、脚本与派活输入 · `qa/input_verification.json` · `07e5c9b2dbb41a6502e5c322d5086802674f53511f87ea7e84563ff90149c091`
- 源与副本逐文件校验 · `qa/work_copy_verification.json` · `ffffe7713b0dd328856a1eebf91e35bca043464efb04868ffd1c5ba24068f7ef`
- 母版与参考片开工前 · `qa/base_sha_before.json` · `1fe93370ecbe45660809e3585a49b35de8c489f2f30cfabe6b3c0eabed75c71f`
- 母版与参考片收口后 · `qa/base_sha_after.json` · `1fe93370ecbe45660809e3585a49b35de8c489f2f30cfabe6b3c0eabed75c71f`
- 冻结输入与缓存收口 · `qa/frozen_inputs_after.json` · `6873ffe8908ae7d5e3ff5a5dc4fc5892fb3f72e6058f390e97abecc31548e10c`
- Blender CLI 与 bpy · `qa/blender_version.json` · `5f301aadf8f5538298dd500ff2e946aef5526e2cdfde508f4d59a9bbdf51bf4b`
- 回环监听归属 · `qa/mcp_listen_check.json` · `7cd3ac1b03f22b84470758b3398e7e01cde1d56bde0085732b303876e3b8316c`
- 转换前原字节来源 · `qa/pre_input_reuse.json` · `0e9c0adb7bdaf45b1d73e1ccbcb02630247b7445a9cf80aaff68594db5d33a19`
- pre 原始矩阵 · `qa/pre_keyframe_matrices/world_matrices.npy` · `9e157bfa02d7c6dca4af9aebebffabd415d46ffcaedb97c2ee22ef8bc75b7ea0`
- 本轮 post 实采 · `qa/post_keyframe_matrices.npy` · `fe42b2245eafb1b54e5fd447cb9579e9d2e956e0f4427c33553c939ff7bc02c3`
- 逐元素原门 · `qa/runner_matrix_validation.json` · `b5a6911fbbbecef77e8423b3a0a11d33e29a17bbc0421c60fdc5b3257d2a5036`
- 轨迹及覆盖 · `qa/keyframe_bake.json` · `2b69f2bf168dce84f52207416eab0035e0f9589bf90592a5843141e7d283601f`
- 胶囊原算法等价性 · `qa/collision_algorithm_equivalence.json` · `ce4c2463819882ce7353229e74b75e597fed13bdce7046ccd7696af975a11f69`
- 胶囊定义 · `qa/capsule_definition_provenance.json` · `f1044479cc87cb49de4fb2bcd181ba0606f7fec83f8ad196edbb69cd3203489e`
- 原胶囊摘要 · `qa/K2_006A01_g1_flail_collision_summary.json` · `bc28eda6463ddd4446e21b9ea37f6a8fb97152109026c3f440446fa1e7388684`
- 原胶囊逐帧 · `qa/K2_006A01_g1_flail_collision_frames.csv` · `e7b8d386dd0b3511a37d5528a6580925e3a1305d702c02030256e43eb7d2a8bf`
- 英雄与完整墙网格 · `qa/hero_wall_mesh_overlap.json` · `dc3227a26bd9badf117bb770f0de44212424d097e418106fe63a4f2fe929e8a8`
- 骷髅06坐标 · `qa/skeleton06_offset.json` · `a09e3633e9f0fb72ae24ada335f9e07de7e8038fcd6da4da764224317d603577`
- 墙击门 · `qa/wall_impact.json` · `fcdfa48627b7e92aa593a100deedf403336d6ac2d1db9bd4228b2285c4442016`
- 球墙逐帧检测 · `qa/wall_contact_frames.json` · `a29e78636c9f7655390d28eb43ce781e865fa845fd4d68e5a6f7fa32042e45e5`
- 固定释放与离线单面测算 · `qa/wall_cause.json` · `efec1ffc701f8ea5ac0bfd95e1b99bc38ad08d0e5cfc8ea18bb2867f3c681eb0`
- 家具相邻帧采样 · `qa/furniture_contact_samples.json` · `328cb58a4f8c18521d8613f3091225b5e467cad4f1eb7c4b1573cbd19b8f755b`
- 隔离工程 · `work/K2_006A01_greybox_g1_flail.blend` · `86ac8612dd276e859da6eca91cb12b2e29bdb5de4408bec1645515c72a03b3cb`
- 单次测量批次 · `logs/measurement_r13.json` · `1f574a3a82fe8bc4c98b4b7a8ac6db6307c7d81036f2333b5589eaa8b720d352`
- 待批改动 · `ASK_G1_FLAIL_r13.json` · `f904af5a050977c5dc9c17e3c92f0424806b6e44e37f112f51886547ab3f8664`
- 宿主身份与客户端归属 · qa\host_stop_request_r13.json · b62e91603627c69bc7741e250772ace7fe124fc50c3d06f1a48eb4b29f29b17d
- 宿主正常退出与端口核对 · qa\host_cleanup_r13.json · a0a18833f9bbb0205e464ae779be6a7f8dbbf2ddc03522a6c45156a05b917375
- 本轮交接三栏 · BRIEF.md · d6ce7c9151b29e7491b5a2847ee9cb0608a9d17806e07ca65148188a4f40b992
