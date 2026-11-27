# K2_006A01 · G1_FLAIL r15 · ASK

墙体碎块修复已保存并重新打开。家具门 §4.7 有两项实测失败，故停在出片前。当前修复版没有生成视频或启动 G5。

## 本轮验收

| 项目 | 事实与测量 |
|---|---|
| 起点与授权改动 | r14 原件及新副本开工 SHA-256 为 `2ca173ffe1cb24d26491506b4c0a71f3f46f1140547fbd8991d300c5ba0c01dc`。仅 30 块主墙碎块的 120 个迎球顶点发生改动。输入源值 6.7957470658874515 m，重开实测 6.79574728012085 m，背面 7.49399995803833 m。 |
| 静止接缝与释放位姿 | F105 接缝 6.000041962 mm，与原测值相等。完整墙前后表面为 6.78974723815918 / 7.5 m。F105、F106 三组墙体的原件与碎块位姿逐项对照 r14。F106 的 30 条射线均命中可见表面，首个可见表面相对 F105 的 Y 差范围为 -72.745 至 520.419 mm，包含原碎块在释放帧的运动。 |
| 变更范围 | 重开后 F105 全部 530 个对象矩阵、动画通道签名和其余 446 个网格的顶点与拓扑签名均与修改前一致。DEBRIS、FRAME 碎块在两关键帧的包围盒逐块一致。 |
| 矩阵与缓存 | 原 pre 字节重核通过。本轮新采 171 对象 × 270 帧，共 46,170 组。最大元素差 5.364418029785156e-07，上限 3.814697265625e-06，平移差 0.0 m，超限 0。无重仿真或手工打帧。旧缓存状态仅记录。 |
| 胶囊与角色 | 11 角色，每帧 CSV 数字 hits=0，共 270 行。最小净空 0.155296306 mm，F1，K2G1_Skeleton_06 对 DESK_WORK.002。原判据小于 −0.000001 m，主角半径 0.14 m，主角与未碎墙网格相交 0 帧。Skeleton06 实测 XYZ 为 20.39299964904785 / 6.599999904632568 / 0 m。 |
| 墙击 | F104 尚余 0.860214 mm，0 对相交。F105 可见整墙与球相交 14 对三角形，0/30 碎块可见。F106 整墙隐藏，30/30 可见。`contact_then_break_verified=true`。工程沿用现有恒值可见性关键帧，证据覆盖这段动画内的实际时序，运行时触发因果待验证。 |
| 家具接触与释放 | 五件家具均按原帧号切换显示。按原球心到家具表面距离减 0.52 m、间隙 ≤0 的定义，四件分别在 F23、32、47、67 接触并下一帧释放。CHAIR_OFFICE.004 在 F238 残留 +25.668304 mm，实际三角形相交 0 对，F239 已释放 12/12。F1 固定树与 F238 实际网格复测同值。 |
| 家具落地 | 逐帧测量所有已释放碎块，F270 共 54 块。两块桌子碎块已掉出地板，底面 Z 分别为 −157.301、−153.632 m，垂直速度分别为 −51.211、−51.314 m/s。两块椅子碎块也在全部地板平面范围外，底面 Z 为 11.710、8.370 m。54 块末帧包围盒均与冻结 r14 相同。全片目视与全部落地两标志均为 false。 |
| 链球、材质与镜头 | 手柄父级 GP_HeroRig/Wrist_R，手柄、12 链节、单球的渲染可见开关在 270 帧均开启。相机为 PERSP，镜头时长保持 270 帧 / 30 fps，材质和节点组中 ImageTexture 计数为 0。已记录所有帧的链节和球心坐标，手机画面内的连续性与运动观感尚未验收。 |

## 当前状态

事实：原门 §4.7 有两项失败。修改家具几何、释放配置或碎块轨迹均超出仅改主墙碎块迎球面的授权。r10–r14 的官方 ASK 继续按各自原件记录。已复核 r14 工作树 280 项文件和本轮 279 项未编辑依赖（含 270 份缓存）的哈希。

假设：现有证据能定位未过门的对象、帧和空间位置，尚未确定满足原接触、落地、矩阵和胶囊门的具体改值。

待验证：本轮未进行全片目视、H.264 成片验收或 G5。另有一个下游校验器哈希冲突。r15 回放脚本 SHA 为 `1ada70ced4cebb06a67fc28a71cd4939eff7db1b64e7b646b469144ff9469d78`，逆向替换路径后与 r14 逐字节相同；legacy 校验器仍预期 r14 脚本 SHA `cfcacae108e0ad4aab64a8960fb6f549007a6e142f2515624da14b902d4029d8`。两份脚本及阈值保持派活时的字节。

当前一步：保留本轮修复文件和原始数据，已落本轮 ASK。下一步由父端按 ASK 决定家具问题是否另案处理。本轮不进入后续制作。

会话 `01a207cd-450c-7503-a83e-2d44f98ba8f9`。HEADER 实测模型 gpt-6.2-astra、ultra，速度字段为 not_in_header；default 取自本轮 runner 和锁。

## 证据文件及 SHA-256

- 母文件收尾后 SHA　`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r15\qa\base_sha_after.json`　`1fe93370ecbe45660809e3585a49b35de8c489f2f30cfabe6b3c0eabed75c71f`
- 母文件开工前 SHA　`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r15\qa\base_sha_before.json`　`1fe93370ecbe45660809e3585a49b35de8c489f2f30cfabe6b3c0eabed75c71f`
- blender_version　`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r15\qa\blender_version.json`　`84a42da745bcfb0a47f955a352212a2aa1448c090552c50138d6d2aa67b793fe`
- capsule_definition_provenance　`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r15\qa\capsule_definition_provenance.json`　`29dc97040e000a18c4bbb8f3002fba64f3572977bde916f14bbe1d78f8d2c82f`
- chair_contact_witness_r15　`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r15\qa\chair_contact_witness_r15.json`　`f8b3d2b350cf1e2448d25fed4f6f58dfff9e6d84f85e4d51cb93a43ac28b021b`
- collision_algorithm_equivalence　`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r15\qa\collision_algorithm_equivalence.json`　`8f200d758ff0b786463b9c295e2bafbf373f60f0f2241050e4db22c487a8003a`
- collision_r6_raw_output　`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r15\qa\collision_r6_raw_output.json`　`d1b6c620419ecccacf4427853ffaef0da6b681f1e79523d1e36e79ab4dbf467a`
- collision_validator_manifest　`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r15\qa\collision_validator_manifest.json`　`3a9ea73abfd3d895c4bd5346cbc95eccbc94ac679d33d25fcdd051767d317849`
- flail_bake　`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r15\qa\flail_bake.json`　`93870d23779254989641af6f69709dda8870434617b3b18d071ae3e1e5049705`
- flail_motion_samples　`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r15\qa\flail_motion_samples.json`　`cd0b08a80c125f7f9a3d13d95e02f137d4a1c1126225b479bc9aa1b544f7be94`
- flail_setup　`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r15\qa\flail_setup.json`　`219edc51c350889d32fd879c8a79b2e5303ceeabe5a8fa13ef71413f3a4df86f`
- frozen_inputs_after　`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r15\qa\frozen_inputs_after.json`　`d6ccd6b8f67d8adc5590c685faa13f52cfc05bb41e3f5a9479349dda9c5ece44`
- furniture_break　`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r15\qa\furniture_break.json`　`e760a0d45769834264ce5682be3b0549fcf120b484989be2f3962c13b0ad7c35`
- furniture_contact_samples　`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r15\qa\furniture_contact_samples.json`　`d6adba26df7acaf64efa3c251699a2706dddfccd179c87ed977bd4e0ba253b0c`
- furniture_landing_frames_r15　`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r15\qa\furniture_landing_frames_r15.json`　`82dfe217feafafd0f6b7514d03675b54f6524abb2807273a81e142591376090a`
- furniture_triangle_observations_r15　`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r15\qa\furniture_triangle_observations_r15.json`　`ed5bf6cd79264a9fac7e9d1e8dac7aa0c005603731c1a113cc96f6da51a127a4`
- hero_wall_mesh_overlap　`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r15\qa\hero_wall_mesh_overlap.json`　`f1c395c60e59def07b770932466b9ffab437bb572b6c3ddc48c6ee29cfd290ca`
- host_owned_before_edit　`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r15\qa\host_owned_before_edit.json`　`7c252ba93609a63c7a54411eea6a94fe81685f69accb33bfb3937a4eb87966cf`
- input_verification　`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r15\qa\input_verification.json`　`fb9467aa6b1de1bcb279ce2508e3e657e4ac55fe6e635b72021d72427570c943`
- 穿插逐帧　`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r15\qa\K2_006A01_g1_flail_collision_frames.csv`　`773437eb78ebaa97a1499fda4b0a0979922ed5a2acdfb609b76625948e69e5f9`
- 穿插摘要　`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r15\qa\K2_006A01_g1_flail_collision_summary.json`　`37538d289e9d94b2886614493330eb05fd83cfa8a1d781838f10a99a373e47cc`
- keyframe_bake　`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r15\qa\keyframe_bake.json`　`d32f65643f08c534cc3004ceed4114783ad9da983d0a904565457960f7723429`
- mcp_listen_check　`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r15\qa\mcp_listen_check.json`　`2dfccc6ba764f508ba4d3de9557e7741026ec05904fac7fbe17ad17a385f1883`
- measurement_scripts_r15　`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r15\qa\measurement_scripts_r15.json`　`db7ec2cbe0fa3b3cb2fe4a4029a0bf06926a1552651f6b9ead90a7d0d61e3717`
- post_keyframe_matrices　`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r15\qa\post_keyframe_matrices.npy`　`fe42b2245eafb1b54e5fd447cb9579e9d2e956e0f4427c33553c939ff7bc02c3`
- pre_input_reuse　`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r15\qa\pre_input_reuse.json`　`09e5223fec9fce74e6302769c5e25e88a10358e818e63597e5e2be641d93c899`
- prerequisite_verdict_r15　`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r15\qa\prerequisite_verdict_r15.json`　`24c3960ab1a4336491db9c3491a4d67b0f27423f8876f2d12d253d237574d197`
- runner_matrix_validation　`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r15\qa\runner_matrix_validation.json`　`b5a6911fbbbecef77e8423b3a0a11d33e29a17bbc0421c60fdc5b3257d2a5036`
- skeleton06_offset　`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r15\qa\skeleton06_offset.json`　`a09e3633e9f0fb72ae24ada335f9e07de7e8038fcd6da4da764224317d603577`
- wall_contact_frames　`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r15\qa\wall_contact_frames.json`　`ea3d5a2311a5d9ef9eb4338dd8eab516e7c4e8d8f955307ce65a7aa21d246bc9`
- 碎块贴合　`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r15\qa\wall_fragment_fit.json`　`11f934f66d1c051a58b23d83c1b18a861ca5cfbf0b1706ad7de69a928c379000`
- wall_impact　`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r15\qa\wall_impact.json`　`b9d597864391ed35c812e2d2e03fc0afa078141c3034877b4bc73b6f5724dd22`
- wall_shard_front_before_r15　`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r15\qa\wall_shard_front_before_r15.json`　`571ad23d60aeb1ab43db0b88b6f29ff539fdd97a5055e2a08ef11a9569aa3af2`
- 碎块修复与重开　`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r15\qa\wall_shard_front_r15.json`　`65c95d4e3631dd668345a1dc61195b8d4ebaf2f562f224fa70a8e053437edf80`
- wall_visibility_channels　`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r15\qa\wall_visibility_channels.json`　`da92ed94f5fdad0062edc95e1b12475f787990ac7f3949abdac79e8e2995e770`
- work_copy_verification　`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r15\qa\work_copy_verification.json`　`b4f19a0a0c32567052071a27f7d5ce89b6e5444f74669b0de88279713b2957ae`
- 矩阵原始字节基准　`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r15\qa\pre_keyframe_matrices\world_matrices.npy`　`9e157bfa02d7c6dca4af9aebebffabd415d46ffcaedb97c2ee22ef8bc75b7ea0`
- 工作复制件　`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r15\work\K2_006A01_greybox_g1_flail.blend`　`d43e611edfe26617cb717e63e413328b7eb1314b901d76257b810c9e046c6ac7`
- 本轮 ASK　`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r15\ASK_G1_FLAIL_r15.json`　`84d0617cd0868e23170906f0a6edd5a56e8134d0228d485152d44f0eec3a0270`

## 宿主收尾

EXIT 与 ASK 落盘后，按本 W 的 state、进程创建时间、命令行和监听端口核实 PID 54104，通过 STOP 标记正常退出。收尾时该 PID 已退出，9876 监听数为 0。

- 宿主停止请求　`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r15\qa\host_stop_request_r15.json`　`47bb2a393252929f2d683184817d829eaa7e2de212cb876ef4cd78b6b1c0d106`
- 宿主退出核验　`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r15\qa\host_cleanup_r15.json`　`db559a9b36ea1171c0925cf2632ab9ef71b34d764198b3939eaecb9657b0791f`
