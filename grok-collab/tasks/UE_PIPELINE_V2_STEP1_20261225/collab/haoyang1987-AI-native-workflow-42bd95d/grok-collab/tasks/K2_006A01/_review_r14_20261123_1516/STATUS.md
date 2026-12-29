# K2_006A01 · G1_FLAIL r14 · ASK

本轮停在碎块贴合门。实测失败 1 项，待验项目单列。未渲染 9 秒视频，未运行 G5。会话 `01a206e8-6d91-7af3-acb5-dcfc974486e0`，工作目录 `C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r14`。

## 实测

- 已在隔离工程仅改主墙 4 个迎球面顶点。批准输入 Y 为 6.7897470239257816 米，厚度为 0.7102529760742184 米。保存重开后世界 Y 为 6.78974723815918 米，背面为 7.5 米，厚度为 0.7102527618408203 米。476 个网格除获批顶点外的坐标和面顶点索引校验一致，182 个带动画对象的动作曲线采样、控制柄和插值校验一致。
- F104 主墙完整，球沿 Y 尚余 0.860214 毫米，零对三角面相交。F105（3.4667 秒）完整主墙与球有 14 对三角面相交，碎块可见数为 0/30。F106（3.5000 秒）主墙隐藏，碎块可见数为 30/30。
- F105 主墙 30 块碎块的静止迎球面均在 7.00600004196167 米，背面均在 7.49399995803833 米。原接缝约 6.000 毫米，修复后相差 **216.253 毫米**，其中本轮新增墙厚占 **210.253 毫米**。F106 主墙碎块最前端仍在 6.919030666351318 米。两个帧在同一组 X/Z 位置对三组授权墙体和碎块取最近可见面，30/30 条射线都命中，表面后移 138.095 至 520.419 毫米。此跨帧数值包含碎块释放运动。贴合失门的依据是 F105 同帧静止几何缺失厚度。
- 原始 pre SHA 为 `9e157bfa02d7c6dca4af9aebebffabd415d46ffcaedb97c2ee22ef8bc75b7ea0`。post 为保存重开后新采，171 个对象、270 帧、46,170 个矩阵。最大元素误差 5.364418029785156e-07，上限 3.814697265625e-06，超限 0，最大平移误差为 0。沿用既有缓存转换轨迹。
- 原胶囊门采用 signed_clearance_m < -1e-6，主角半径 0.14 米。CSV 270 行均含 11 个角色、每行 hits=0。最小净空 0.155296 毫米（F1，K2G1_Skeleton_06 → DESK_WORK.002）。主角与未碎授权墙网格相交 0 帧。Skeleton06 坐标保持 (20.39299964904785, 6.599999904632568, 0)。
- 五件家具分别在 F24、F33、F48、F68、F239 由完整体切换为碎块。原指定接触帧的球与家具三角面对数依次为 0、0、12、0、0。球、手柄和 12 个链节在 270 帧的渲染可见性均开启，手柄挂在 GP_HeroRig/Wrist_R，镜头均为 PERSP，材质与节点组中的 Image Texture 数均为 0。
- 收尾复核了带路径的 18 项输入、r13 工作树全部 280 个文件、r14 中除主工程之外的 279 个工作树文件，以及 r13 改名归档锁。270 个缓存文件逐个核对。r10/r11/r12/r13 的 ASK 保持原判。

## 结论与待验证

接触时序已在本片实测。墙体和碎块仍使用既有的恒值可见性关键帧，未证实取消接触会阻止释放。碎块迎球面沿用旧厚度；修正这 30 块的几何超出本轮授权。家具的全片视觉破碎、落地，以及链球连续挥动的视觉门均未签过。当前一步为 ASK，拟议只补主墙碎块迎球面并保留原接缝，尚未实施。无后续自动任务。

已核对本 W、命令行、进程创建时间和端口归属，宿主 PID 26276 已按 STOP 退出。核验时 9876 监听数为 0。

## 证据路径及 SHA-256

- 审批问题 · `C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r14\ASK_G1_FLAIL_r14.json` · `7e057e6c38bb278f413bf5aac079d09616aff737c018db6050a6d2f65d9d00b0`
- 工作复制件 · `C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r14\work\K2_006A01_greybox_g1_flail.blend` · `2ca173ffe1cb24d26491506b4c0a71f3f46f1140547fbd8991d300c5ba0c01dc`
- 输入锁现场复核 · `C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r14\qa\input_verification.json` · `7a589a89c6ce74e159e348d73362b805177a67991a964d2650fa614c52d471ff`
- 隔离工作树及缓存 · `C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r14\qa\work_copy_verification.json` · `d1619f5a335fd19652eb982f97c20fae79ed42e87707d088c19479d145c4ec53`
- 母文件开工前 SHA · `C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r14\qa\base_sha_before.json` · `1fe93370ecbe45660809e3585a49b35de8c489f2f30cfabe6b3c0eabed75c71f`
- 母文件收尾后 SHA · `C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r14\qa\base_sha_after.json` · `1fe93370ecbe45660809e3585a49b35de8c489f2f30cfabe6b3c0eabed75c71f`
- 历史文件收尾复核 · `C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r14\qa\frozen_inputs_after.json` · `54ac6069413042d155aac9ba7c521a70bd16f29b847d3c0a0073207c6eec9ab2`
- 宿主归属 · `C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r14\qa\host_owned_before_edit.json` · `0f55da326f37ffd8595a3d09df37480c97f00204ecf2b55403426c301c13f56d`
- Blender 版本 · `C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r14\qa\blender_version.json` · `5d8073ea5a9d96db2a4ebe025c493a33e4c9f879c4a51b1904af27fd69d2272c`
- 迎球面保存重开实测 · `C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r14\qa\wall_geometry_r14.json` · `7452e25143c766cb85232baa3b6fa2bbea2a458709b1d4304732bcc373951a83`
- 原矩阵来源 · `C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r14\qa\pre_input_reuse.json` · `1a75c87d3773c72d5691eb00273fb8de7ecf663cbbc1dfd09b98bf2d52bc303d`
- 原矩阵字节 · `C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r14\qa\pre_keyframe_matrices\world_matrices.npy` · `9e157bfa02d7c6dca4af9aebebffabd415d46ffcaedb97c2ee22ef8bc75b7ea0`
- 修复版矩阵 · `C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r14\qa\post_keyframe_matrices.npy` · `fe42b2245eafb1b54e5fd447cb9579e9d2e956e0f4427c33553c939ff7bc02c3`
- 矩阵数值验证 · `C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r14\qa\runner_matrix_validation.json` · `b5a6911fbbbecef77e8423b3a0a11d33e29a17bbc0421c60fdc5b3257d2a5036`
- keyframe_bake · `C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r14\qa\keyframe_bake.json` · `31e6211f6efe341c7bc8a52afded05c78eb37c44fd4946c8d333ffb9348ee5c0`
- wall_impact · `C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r14\qa\wall_impact.json` · `fb272e6261a6b50c1a94a364c3614fb2602e7b6f28a49efa792d618a1a610e29`
- 逐帧墙击 · `C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r14\qa\wall_contact_frames.json` · `ea3d5a2311a5d9ef9eb4338dd8eab516e7c4e8d8f955307ce65a7aa21d246bc9`
- 碎块贴合 · `C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r14\qa\wall_fragment_fit.json` · `14c87e5b5d16657894567c14c55da8c6abfac473a390e4a91d8db78a697dd67d`
- 原可见性通道 · `C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r14\qa\wall_visibility_channels.json` · `b09dadc93c29c5f4afe77529647b99b4ab5839da9b66bae389fc5f73ba49d81f`
- 穿插摘要 · `C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r14\qa\K2_006A01_g1_flail_collision_summary.json` · `16220bbeecbdd067f7d901b0cd3512134894715d39a5bcee56afef5f71d4628f`
- 穿插逐帧 · `C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r14\qa\K2_006A01_g1_flail_collision_frames.csv` · `773437eb78ebaa97a1499fda4b0a0979922ed5a2acdfb609b76625948e69e5f9`
- hero_wall_mesh_overlap · `C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r14\qa\hero_wall_mesh_overlap.json` · `b3e335bcb21489303205906470cb772dbfd210e16538f7845395aeed916afa95`
- skeleton06_offset · `C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r14\qa\skeleton06_offset.json` · `a09e3633e9f0fb72ae24ada335f9e07de7e8038fcd6da4da764224317d603577`
- collision_validator_manifest · `C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r14\qa\collision_validator_manifest.json` · `5e25d2d1b820007b11472c43aee51dcafd05a637f24cfbce17a4981c29dc07ab`
- capsule_definition_provenance · `C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r14\qa\capsule_definition_provenance.json` · `ad69096323597f58f9b63c0ab1cd64321ef5677029a7eead969ca6ff2cf1fe2f`
- 胶囊算法等价性 · `C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r14\qa\collision_algorithm_equivalence.json` · `5e85f56bd1ddd3c1eb95bf2a2584ff1bf4a84a6766ca0f0d7b3b37d216da9795`
- 测量脚本来源 · `C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r14\qa\measurement_scripts_r14.json` · `c1021d4397b85d4df60bcdcb01593ed7a95972e524ddf1b076c9c5352de63142`
- flail_setup · `C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r14\qa\flail_setup.json` · `6a3ac74a6c1f4642a875fb1dd5897e03c9cd459ebfe56d45e0d5e92d32fcdcb9`
- flail_bake · `C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r14\qa\flail_bake.json` · `328ca75950472fed8c5efcb6f33d4745b27d9792b9e5125184d85fb302fd5c5d`
- 链球逐帧采样 · `C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r14\qa\flail_motion_samples.json` · `cfb5e2925f114d284dd52f82f5ced1054d43d8438f51829dea4de501ae93e0ab`
- furniture_break · `C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r14\qa\furniture_break.json` · `ffbed0e159c7d299df4b5e0c180d33ae8286aec034b251c4b722174eb3b0b76d`
- 家具接触采样 · `C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r14\qa\furniture_contact_samples.json` · `2024a389df70543bbd62ec73acdc38fa10acfd5cc78b8c6db5aac0fe89d5e94d`
- 前置门结论 · `C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r14\qa\prerequisite_verdict_r14.json` · `7dcf9ce487e30cb96983ff589dec2c3e3d3e4da100fc3fe0ddb7ba8f61a930a8`
- 宿主停止请求 · `C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r14\qa\host_stop_request_r14.json` · `f9d7cd8cc71653db24299457b7f13f95acd0bd6b18b4374d22b2f4052cebe09e`
- 宿主退出 · `C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r14\_mcp\state\host_exit.json` · `04098ae56c751c249a3edbf9d0a9defbdaacd5abc8faa372788189639520e929`
- 退出及端口实测 · `C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r14\qa\host_cleanup_r14.json` · `a4834c7ba93ee89ee605b51f2e91deef7fc9ae5f92315952037b30e669113f8b`
