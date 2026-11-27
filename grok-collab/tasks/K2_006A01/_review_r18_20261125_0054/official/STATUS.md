# K2_006A01 · G1_FLAIL r18 · ASK

已保存并重开 r18 修复版。七块批准碎片在 F264 接触主室地板，F269 停稳，F270 底面 Z 均为 0.102 m，末速均为 0 m/s。54 块可见家具碎片均在原地板范围内。实测未过 1 项：另五块冻结碎片到 F270 仍在移动或转动，§4.7 的全体碎片收尾静止条件未过。已停在视频渲染和 G5 前。

## 五块冻结碎片

下表对象名省略共同前缀 `R6_Shard_`。位置与旋转取自本轮重开的工程，五块 270 帧矩阵与 r17 post 逐元素相等。叠图采用相同网格顶点，逐块叠加 F264、F269、F270。此判定没有新增速度门槛。其余 49 块的原始测量也列于 `qa/end_motion_r18.json`。

| 对象 | 末速（m/s） | 末帧旋转（°） | 末帧最大顶点位移（cm） | F264 至 F270 最大顶点位移（cm） |
|---|---:|---:|---:|---:|
| CHAIR_OFFICE.003_000 | 3.086 | 13.33 | 17.94 | 54.44 |
| CHAIR_OFFICE.004_110 | 1.190 | 3.53 | 7.06 | 53.46 |
| CHAIR_OFFICE.004_010 | 0.355 | 1.39 | 2.18 | 28.50 |
| CHAIR_OFFICE.004_210 | 0.218 | 3.78 | 2.99 | 13.71 |
| DESK_EXEC.001_011 | 0.212 | 1.93 | 3.23 | 24.43 |

## 本轮获批的七块

下表都是 CHAIR_OFFICE.004 的碎块。修复沿用已有 Bullet 采样，以 F240 之前及 F240 本身的原运动为起点，限制末段水平行程并将几何支撑面落在主室地板。没有重新仿真或手工打帧。改前、改后位置和末速、首次触地与停稳帧均有逐块记录。

| 后缀 | 改前底面高出地板（m） | 改前末速（m/s） | 改后 F270 中心 XYZ（m） | 改后底面 Z（m） | 改后末速（m/s） |
|---|---:|---:|---|---:|---:|
| 000 | 0.969 | 5.423 | 15.119, 13.416, 0.186 | 0.102000 | 0.000 |
| 001 | 1.134 | 9.239 | 17.029, 13.645, 0.142 | 0.102000 | 0.000 |
| 100 | 1.963 | 10.648 | 12.676, 12.415, 0.628 | 0.102000 | 0.000 |
| 101 | 3.876 | 6.971 | 19.865, 13.681, 0.225 | 0.102000 | 0.000 |
| 111 | 11.284 | 10.028 | 15.181, 3.416, 0.464 | 0.102000 | 0.000 |
| 200 | 2.544 | 6.542 | 14.566, 12.151, 0.566 | 0.102000 | 0.000 |
| 201 | 6.542 | 5.742 | 18.413, 13.620, 0.142 | 0.102000 | 0.000 |

## 冻结项与回归

- 复制前后核对 53 个冻结输入、280 个工作文件及其中 270 个缓存文件。完整椅仍平移 25.670307 mm，r17 的四个落点与末速保持原值。r10 至 r17 的官方 ASK 保留。
- F238 按原定义测得间隙 -0.002344 mm，零容差三角形相交 0 对，碎块可见 0/12。F239 释放 12/12。其余四件家具接触/释放为 F23/24、F32/33、F47/48、F67/68。
- 171 对象 × 270 帧，共 46,170 份矩阵。159 个从未授权对象相对原 pre 最大差 5.36441802979e-07，原上限为 3.814697265625e-06。5 个 r17 冻结对象对 r17 post 最大差为 0，7 个授权对象对 r17 post 至 F240 的最大差为 0。对照原字节和三组索引见证据表。
- 重开后审计 530 个对象、476 份网格。仅七块的 49 条位置或四元数曲线有差异。F239 及之前的授权曲线坐标、控制柄与插值一致，释放通道、网格和相机参数一致。
- F104 墙间隙 +0.860214 mm。F105 相交 14 对且碎块 0/30，F106 释放 30/30。完整墙迎球面/背面为 6.78974723815918 / 7.5 m；主墙 30 块静止迎球面/背面为 6.79574728012085 / 7.49399995803833 m。F105 接缝 6.000041962 mm。
- 原胶囊检测逐帧覆盖 11 个角色 × 270 帧，所有行 hits=0。最小净空 0.155296 mm，F1，K2G1_Skeleton_06 对 DESK_WORK.002。主角对未碎墙相交 0 帧。Skeleton06 XYZ 为 [20.39299964904785, 6.599999904632568, 0.0]。
- 透视相机和灰阶材质冻结，ImageTexture 节点 0。手柄连接 GP_HeroRig/Wrist_R，12 节链、手柄与单头球 270 帧均可见，链球矩阵相对原 pre 最大差 4.76837158203e-07。未进行整片动作观感验收。is_outdated 仅记录。

## 待决策与交付范围

问题编号 `006-G1_FLAIL-r18-01`。建议仅开放上述五块在 F265–270 的位置和旋转以使其停稳。未经追加授权，本轮未改五块、未生成 9 秒 H.264 或 G5。所属房间落点为本轮授权内的技术选值。该五块以外的后续画面与 G5 仍待验证。本轮不自动转下一阶段。

新会话 `01a20e23-4bfe-7cb3-9197-77438456913e`，HEADER_OK 2026-11-24T23:19:43+08:00，gpt-6.2-astra / ultra。HEADER 速度字段为 not_in_header，runner 启动与锁记录为 default。Blender 5.2.4 LTS，PID 57980。工作副本改前 SHA256 `9e2391245935758d68f8e1358a8b073db6a9709b62578b946df0ce85d26d9f20`，交付副本 SHA256 `b9f11bd39e8cea36daf0ac28137187694a279129295c8de86282fdcee2323f99`。r17 归档锁 SHA256 `82a6a3faa7d923b65d4d758e0e818cbcc632bc4138c8005b0d5bc1ef4bf62197`，r16 归档锁 SHA256 `a9934cc9ec1a145b8cbb0699c1028fbd81d43e03adfe8cfb4fb8b607924da2df`。

## 证据路径和 SHA256

- `qa/base_sha_after.json`　`1fe93370ecbe45660809e3585a49b35de8c489f2f30cfabe6b3c0eabed75c71f`
- `qa/base_sha_before.json`　`1fe93370ecbe45660809e3585a49b35de8c489f2f30cfabe6b3c0eabed75c71f`
- `qa/blender_version.json`　`c843bffa9010d5d76e6ed11cd4e08d31335bb4ccc42db828cf9978411de067f0`
- `qa/chair_release_r18.json`　`bb74d0f054b5e307395a45f686fc1262f71a838ba04a13b131e3efea46b0b68c`
- `qa/collision_r6_raw_output.json`　`c70bb4948e5ce8fe28f0af79df14a87eae82cb93f2d8a03e09c8c47f3617d8d0`
- `qa/edit_manifest_r18.json`　`0cd7c6352b1a102bee4620f0175805d3313caee598ba9cc7ff251dac1e163972`
- `qa/end_motion_r18.json`　`003a2dc8fb4d76176d15db2ece9f2391a30cc48359e99e19c8a59a60026a72fb`
- `qa/end_support_r18.json`　`d6a3cefd8da935d67c973306b3ba0038c569bc4036a2084e53d3f53f4c442488`
- `qa/endpoint_geometry_r18.json`　`51f416140e5e0fcc565d1699c81f3f6f3a4bc342340e8a80f8b72b668d6b1a25`
- `qa/endpoint_motion_r18.png`　`9ddf8ca5b6c8497bd936b44b84deff9c55ee43271a154b5f7b6112cd1d256293`
- `qa/flail_bake.json`　`466a4041f5331cbd76d97c3679568358e31f0f81a64f84f689c12d0f94206998`
- `qa/flail_setup.json`　`652ffe5eede6a6dcf6e39f73db1bfe95c6c43c3ad0e76a6377d0b83582c8ee65`
- `qa/frozen_inputs_after.json`　`b23621d6d3414ec47b505c4d12564dbd221c32c6d39dd0e469b5c7013b889449`
- `qa/frozen_scene_r18.json`　`9585c95f99d8563478fcaa8afc8a9c32786a9c5331620473c506f0b3db6b5154`
- `qa/furniture_break.json`　`90385faa4141276fd716f03921647ed036577e2ec240c9f2cb580c8aaa100547`
- `qa/furniture_landing_r18.json`　`e8e0dd33953377c5357ac657854c3fdcc9988b6f4af053141d8db1edf34e626d`
- `qa/hero_wall_mesh_overlap.json`　`6857afcb7b3002e516c64744099b22aba5a329cb8c4f192245b9035ff89ce104`
- `qa/host_owned_before_edit.json`　`6b22ba371d58f522d27f1820356c22361fc7ef184ae941828122f397634e80fd`
- `qa/input_verification.json`　`e407fad3ffb542433381d421f890c1c88427d9fa424cd6fa72eb8c3ef7995046`
- `qa/K2_006A01_g1_flail_collision_frames.csv`　`172c6644837bc44e9a32ed1d677b9c223142bcf678b676339a15f58f098d58f1`
- `qa/K2_006A01_g1_flail_collision_summary.json`　`0ab97eeb9e43020463570ede4528fe135fa2eafaeaca10955adbc373676f8070`
- `qa/keyframe_bake.json`　`b3730b68577b0bf5d0ac2b6f296ac5a0c9c9ce057f89e22295ec578bde1ba756`
- `qa/matrix_scope_r18.json`　`b364cb9700e331a4caf32d83910a35e1f310d4bb301208fbc0139777dca6be46`
- `qa/mcp_listen_check.json`　`d0cd8f2dbd6947b87058c758cfcf85c94a79c652c6bd66d459bc44503a49a4fd`
- `qa/post_keyframe_matrices.npy`　`b00c96dde6b2ca73fcaf7487b184706397e94a816fd56303919d72d157ac8724`
- `qa/pre_edit_scene_r18.json`　`318d479037f53a73a9450e9e210a5a72571dd779bd8e421150c09f25ab89e671`
- `qa/prerequisite_verdict_r18.json`　`e1ba0a3c7fbf4cc5b6d8cab1a00089c42bfc8c93e511d1666f01b716eb87b04b`
- `qa/r17_post_keyframe_matrices.npy`　`e2fcfa4a47a9d41951c5562851854e775e2197de6dec401ce70e9d4557a09f17`
- `qa/runner_matrix_validation.json`　`2ec3f968c826fcd248e4f6179a4abad221e10ce27eff71eed9f559a3d08c224b`
- `qa/saved_channel_audit_r18.json`　`d2426c00a7b9a79fe721c1a7af4fbf89a693798d4aef6519c392fd2f82e4511a`
- `qa/skeleton06_offset.json`　`6d1823c7154ecae8a3c565fe0f9b9004c725d8bae2da73271c47f6e15cbb0c4f`
- `qa/wall_contact_frames.json`　`c99d02f20501cfd0c1051468a61708914090b002ab7e5d8182fd5d9a7087a14a`
- `qa/wall_fit_before_edit.json`　`ed96ab6294a0788062b6d5deaebb0542669ad9dbf7ea77836586cf9489d4e266`
- `qa/wall_fragment_fit.json`　`ed96ab6294a0788062b6d5deaebb0542669ad9dbf7ea77836586cf9489d4e266`
- `qa/wall_impact.json`　`af4bd693495c45377c80d2e02aa2e9bcecb0062d8d525447ae55eb338db70577`
- `qa/work_copy_verification.json`　`da95105dd5d4df5ae371206d30ca22af23489ddbe04d0ed7f532b68dba6ff5a1`
- `qa/pre_keyframe_matrices/world_matrices.npy`　`9e157bfa02d7c6dca4af9aebebffabd415d46ffcaedb97c2ee22ef8bc75b7ea0`
- `qa/pre_keyframe_matrices/sampling.json`　`2ebe25979676567efd361171fbe0b557024f9e4c54b3f6ae4803b61973e61d97`
- `logs/HEADER_G1_FLAIL_r18.txt`　`ddb4443981006a6752341430a3f1977809cb88e2629d299d28100ea724e77d7c`
- `logs/validate_scene_r18_reply.json`　`bf5734b457a9f3ef1a49ba1eacbaed830f68b8e6b6929e0dae1ecfc380f1c0b0`
- `logs/reopen_audit_reply.json`　`7046300f93bdb99d2ef7067fbbb93d982afbafe5154c86a90ac39a65dc02c533`
- `logs/repair_r18_reply.json`　`051f11d2d1e23e65b66feed68b1786978efc4433c3ab454726b31f4fdf9be45d`
- `logs/baseline_r18_reply.json`　`a0d16c628796ad0d87912c1db4e40f89755a8c89179f6c920d12f826daa7365f`
- `work/K2_006A01_greybox_g1_flail.blend`　`b9f11bd39e8cea36daf0ac28137187694a279129295c8de86282fdcee2323f99`
- `ASK_G1_FLAIL_r18.json`　`06107192e1af3c219e0e094b852343d96c059d7d4e4a130377e18ff0785c8020`
