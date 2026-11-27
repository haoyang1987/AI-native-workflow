# K2_006A01 G1_FLAIL r16 · ASK

当前一步已在 BRIEF §3.1 的无接触停止条件收口。F1–270 对完整办公椅表面重算间隙和精确三角形相交，共 270 帧。最近是 F238，净间隙 +25.668304 mm，相交 0 对。F239 时原工程已显示 12/12 块，间隙回升至 +255.682271 mm。F239–270 中最近为 F239，间隙 +255.682271 mm。所有帧完整椅面的世界顶点与 F1 相同，隐藏后仍参与本次诊断。

## 交付范围与待决策

- 本轮工程、通道及缓存均无改动。r16 源/副本 SHA256 为 `d43e611edfe26617cb717e63e413328b7eb1314b901d76257b810c9e046c6ac7`。已逐项复核 26 个 PC 输入锁、280 个工作树文件及 270 份缓存。r15 归档锁 SHA256 为 `2dc05daa7deb5a0de344863fd37b36dc48eb1a6e4ddcf3fffca4cef3d61f0c8c`。r10–r15 官方 ASK 沿用。
- 实测未过 2 项，分别为实测接触后释放、可见家具碎块末帧落地。家具全片目检、链球动作目检、修复版出片和 G5 均未执行。9 秒灰模无本轮视频交付。
- 下一步由浩洋决定是否在新副本开放该椅及其未碎装配的位置，或于此收口。问题编号 `006-G1_FLAIL-r16-01`。家具松开时机与落地已有授权；更改椅位是额外范围，本轮未执行。
- 会话 `01a20d1f-077d-72a1-a48e-5fde64955a4b`，HEADER_OK 于 2026-11-24T18:35:20+08:00。HEADER 速度字段为 `not_in_header`，runner 记录为 default。宿主 Blender 5.2.4，PID 55104。锁由 runner 维护。

## 当轮复测

- 其余家具的首次接触/释放为 DESK_WORK.002 F23/24，DESK_WORK.001 F32/33，CHAIR_OFFICE.003 F47/48，DESK_EXEC.001 F67/68。
- F270 可见家具碎块 54 件，其中 4 件与全部地板的 XY 范围分离。下表记录本轮起点的末帧测量；没有改后落点。

| 碎块 | 底面 Z（m） | 末帧速率（m/s） |
|---|---:|---:|
| R6_Shard_DESK_WORK.001_201 | -157.301 | 51.231 |
| R6_Shard_DESK_EXEC.001_001 | -153.632 | 51.954 |
| R6_Shard_CHAIR_OFFICE.004_011 | 11.710 | 32.843 |
| R6_Shard_CHAIR_OFFICE.004_211 | 8.370 | 21.551 |

- 完整墙迎球面/背面为 6.78974723815918 / 7.5 m，主墙 30 块静止迎球面/背面为 6.79574728012085 / 7.49399995803833 m。接缝 6.000041962 mm，30 条射线在 F105/F106 均有对应表面。F104 间隙 +0.860214 mm，F105 相交 14 对，仍显示 0/30 碎块；F106 释放 30/30。
- 171 对象 × 270 帧。原 pre SHA256 为 `9e157bfa02d7c6dca4af9aebebffabd415d46ffcaedb97c2ee22ef8bc75b7ea0`，post SHA256 为 `fe42b2245eafb1b54e5fd447cb9579e9d2e956e0f4427c33553c939ff7bc02c3`。授权候选 15 个，其中完整椅仅限可见性；冻结 156 个的最大矩阵误差 5.364418029785156e-07，上限 3.814697265625e-06。此次起点全部对象另核最大误差 5.364418029785156e-07。沿用已转换的关键帧，没有重仿真或手工打帧。
- 11 个角色 × 270 帧；胶囊 hits=0，最小净空 0.000155296 m，F1，K2G1_Skeleton_06 对 DESK_WORK.002。主角与未碎授权墙重叠 0 帧。Skeleton06 坐标为 [20.39299964904785, 6.599999904632568, 0.0]。
- 手柄父级 GP_HeroRig/Wrist_R；全段相机 PERSP；链球组件隐藏帧数 0；含 ImageTexture 的材质或节点组数 0。

## 证据与 SHA256

- `qa/input_verification.json`　`dc8873d4548fba9b9998793409b9254bddeb6f05a290527a4082aad430a1fc8e`
- `qa/base_sha_before.json`　`1fe93370ecbe45660809e3585a49b35de8c489f2f30cfabe6b3c0eabed75c71f`
- `qa/base_sha_after.json`　`1fe93370ecbe45660809e3585a49b35de8c489f2f30cfabe6b3c0eabed75c71f`
- `qa/work_copy_verification.json`　`c3f4fcaead53486a2323281dbef6a5de4510c53e0b0d84a5742fd078e88be905`
- `qa/frozen_inputs_after.json`　`ef9fd089e9056aef191b0d3505ed25241155174fb983fd567b1d7aa822c2b15e`
- `qa/matrix_scope_r16.json`　`43fdcca558b93bfa0821cfebe6700be88d37f83a84a428090a3d92e7cbe6c724`
- `qa/pre_keyframe_matrices/world_matrices.npy`　`9e157bfa02d7c6dca4af9aebebffabd415d46ffcaedb97c2ee22ef8bc75b7ea0`
- `qa/pre_keyframe_matrices/sampling.json`　`2ebe25979676567efd361171fbe0b557024f9e4c54b3f6ae4803b61973e61d97`
- `qa/post_keyframe_matrices.npy`　`fe42b2245eafb1b54e5fd447cb9579e9d2e956e0f4427c33553c939ff7bc02c3`
- `qa/runner_matrix_validation.json`　`af9c879aa3c57e125fdef385caebf131ae6a15d92bacede2e8dce50e3dbc3c9f`
- `qa/keyframe_bake.json`　`ea34c8b522206611f21ed0118628e2c00319b194b5fe95237dc1064af824ec3d`
- `qa/host_owned_before_edit.json`　`05e83b81bcf628c8a51290f3588e61fcc1794d8e6fcd8f15d2ca37deeb70f04e`
- `qa/wall_contact_frames.json`　`c99d02f20501cfd0c1051468a61708914090b002ab7e5d8182fd5d9a7087a14a`
- `qa/wall_impact.json`　`3c2a538b23c1c96f559e67aabd56daca9cafadc8f6e567dfe4df91c4093bde8a`
- `qa/wall_fragment_fit.json`　`8e25fbbe045a440cf198d85e1c12d58f3c1ed73b9d1a309e3dbad2cbe8d16169`
- `qa/hero_wall_mesh_overlap.json`　`1a583fa259ea0e1ac6cfe632f7415b714131813f9885302dc9919a15e2d1ed93`
- `qa/skeleton06_offset.json`　`493f5f30bdb74262bb1b4b498fb04d02b2d78073ba96a50abe7560960bf97663`
- `qa/flail_setup.json`　`77b45fb1543a0d41b6ef16ce31cb9d87636637b6eeab3dbf8062660ccba0ffad`
- `qa/K2_006A01_g1_flail_collision_frames.csv`　`773437eb78ebaa97a1499fda4b0a0979922ed5a2acdfb609b76625948e69e5f9`
- `qa/K2_006A01_g1_flail_collision_summary.json`　`80d7861af1ecb48d58bfccfb5fa2107c47948b8698f973dd99ed4e1c48671548`
- `qa/chair_release_r16.json`　`4cba319755ae80331ed33e7eafad771c8c9770972306ae13a6f9f8f66ef20ea9`
- `qa/furniture_landing_r16.json`　`3c103c0aff4da765542b918c1168622582a87a1cecaab4cedbbef0a2f707ce4b`
- `qa/furniture_break.json`　`aed5a25fd8db3f0a25cc5abffa76d20765eabebddc7170b0f0f9aa76d4b7be20`
- `qa/prerequisite_verdict_r16.json`　`f9729fa3c65783b5b63c30e7047d7560f04eed63641e5c803f9cd81597760ac8`
- `work/K2_006A01_greybox_g1_flail.blend`　`d43e611edfe26617cb717e63e413328b7eb1314b901d76257b810c9e046c6ac7`
- `scripts/probe_r16.py`　`681484f36795728a256111eb1e2905f38cfee07265b37e46f9ed859854a0cb4b`
- `logs/scene_checks_reply_r16.json`　`394803bd1adc2c6cbd5bd29520404efd23edd9627fea9657bcaffaaa0ce491de`
- `ASK_G1_FLAIL_r16.json`　`2d1271dc923915e4f6c4faa791aea52dcbf404b20698c9e7f3e6ae77059d424c`
