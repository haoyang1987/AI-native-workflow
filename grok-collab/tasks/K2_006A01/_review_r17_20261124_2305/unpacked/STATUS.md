# K2_006A01 · G1_FLAIL r17 · ASK

已保存 r17 修复版。F238 完整办公椅首次接触，F239 释放 12/12。四块批准修正的碎块均在主室地板停稳。已证实未过 1 项，即全部家具实际落地。F270 另七块办公椅碎片仍在空中。已停止出片和 G5。

## 事实与待决策

F270 可见家具碎块共 54 块，54 块均通过原地板范围门。下表七块的全名以前缀 `R6_Shard_CHAIR_OFFICE.004_` 加末尾编号组成。它们在 r16 已位于地板 XY 范围内，本轮释放帧没有变化。末帧位置、底面和速度的对照以及分组矩阵均见本轮测量。

| 编号 | 底面高出重叠地板顶面（m） | 末帧速度（m/s） | 到其它可渲染网格的保守最小间距（m） |
|---|---:|---:|---:|
| 000 | 0.969 | 5.423 | 0.469 |
| 001 | 1.134 | 9.239 | 1.055 |
| 100 | 1.963 | 10.648 | 1.225 |
| 101 | 3.876 | 6.971 | 2.966 |
| 111 | 11.284 | 10.028 | 9.813 |
| 200 | 2.544 | 6.542 | 1.347 |
| 201 | 6.542 | 5.742 | 2.953 |

已核对 218 个可渲染求值几何实例。上表间距使用碎块包围盒与其它对象三角形包围盒的最小距离下界，足以排除家具堆叠、墙面等接触。另有静止的 CHAIR_OFFICE.003_110 距相邻碎块包围盒约 2 mm，原两块 Bullet 碰撞边距各约 1 mm，未归入上述仍在运动的七块。该诊断未改地板范围门。

下一步由浩洋决定是否仅开放这七块的释放后落地轨迹。问题编号 `006-G1_FLAIL-r17-01`。r10 至 r16 的官方 ASK 全部保留。本轮完整影片目检、H.264、G5 均未执行。此处不对成片观感作推断。

## 修复与回归

- 完整椅由单一网格构成。沿最近点方向平移 25.670307 mm，世界 XYZ 位移为 0.000000, -24.529150, 7.568716 mm。F238 原间隙 +25.668304 mm，本轮为 -0.002344 mm。球心到原家具表面距离减 0.52 m 已满足 ≤0，零容差三角形相交为 0 对。F238 碎块 0/12，F239 碎块 12/12，原释放通道即满足首次接触后下一帧。其余四件仍为 F23/24、F32/33、F47/48、F67/68。
- 失门的四块沿用已烘焙的释放后轨迹，限制到主室内的水平行程，用现有旋转与几何计算触地姿态，必要时减小竖直初速。未手工打帧或重跑仿真。

| 已修复碎块 | 停稳帧 | F270 中心 XYZ（m） | 底面 Z（m） | 末速（m/s） |
|---|---:|---|---:|---:|
| R6_Shard_DESK_WORK.001_201 | 93 | 21.362, 0.638, 0.305 | 0.102000 | 0.000 |
| R6_Shard_DESK_EXEC.001_001 | 126 | 12.766, 0.766, 0.415 | 0.102000 | 0.000 |
| R6_Shard_CHAIR_OFFICE.004_011 | 269 | 12.494, 13.506, 0.452 | 0.102000 | 0.000 |
| R6_Shard_CHAIR_OFFICE.004_211 | 268 | 13.258, 0.498, 0.452 | 0.102000 | 0.000 |

- 171 对象 × 270 帧，共 46,170 份矩阵。5 个实际改动对象，166 个冻结对象。冻结组最大误差 5.364418029785156e-07，原上限 3.814697265625e-06，超限元素 0。pre 原字节 SHA256 `9e157bfa02d7c6dca4af9aebebffabd415d46ffcaedb97c2ee22ef8bc75b7ea0`，本轮重新打开修复版实采 post SHA256 `e2fcfa4a47a9d41951c5562851854e775e2197de6dec401ce70e9d4557a09f17`。修复四块在释放前也单独复核。重新打开前后两份工程，对照 530 个场景对象及 476 份网格；变化通道仅为完整椅平移及四块家具的位置和旋转。
- 墙击 F104 净间隙 +0.860214 mm，F105 相交 14 对且碎块仍为 0/30，F106 释放 30/30。完整墙前／后表面 6.78974723815918／7.5 m，主墙 30 块静止前／后表面 6.79574728012085／7.49399995803833 m，接缝 6.000041962 mm。
- 原胶囊规则实际复测 11 个角色 × 270 帧，每帧 hits=0。最小净空 0.000155296 m，F1，K2G1_Skeleton_06 对 DESK_WORK.002。主角对未碎墙相交 0 帧，Skeleton06 为 [20.39299964904785, 6.599999904632568, 0.0]。
- 透视相机，手柄父级 GP_HeroRig/Wrist_R，逐帧 12 节链、手柄、单头球均可见。相对原基准，整套链球最大矩阵差 4.76837158203125e-07。ImageTexture 节点命中 0。原烘焙的 is_outdated 仅作记录。
- 输入复核 37 项，工作树 280 个文件、270 个缓存逐字节核对。源 SHA256 `d43e611edfe26617cb717e63e413328b7eb1314b901d76257b810c9e046c6ac7`。修复版 SHA256 `9e2391245935758d68f8e1358a8b073db6a9709b62578b946df0ce85d26d9f20`。归档 r16 锁 SHA256 `a9934cc9ec1a145b8cbb0699c1028fbd81d43e03adfe8cfb4fb8b607924da2df`。
- 新会话 `01a20dbb-60c0-76a1-bc94-b785b648408c`，HEADER_OK 2026-11-24T21:26:13+08:00，gpt-6.2-astra / ultra，HEADER 速度字段 not_in_header，runner 记录 default。宿主 PID 5320，Blender 5.2.4 LTS。EXIT 和 ASK 先落盘，再凭本 W state、真实进程路径和端口归属释放宿主。运行锁由 runner 维护。

## 证据与 SHA256

- `qa/base_sha_after.json`　`1fe93370ecbe45660809e3585a49b35de8c489f2f30cfabe6b3c0eabed75c71f`
- `qa/base_sha_before.json`　`1fe93370ecbe45660809e3585a49b35de8c489f2f30cfabe6b3c0eabed75c71f`
- `qa/blender_version.json`　`27a5a9772ba5cb5a46bc334d57b732c1c3b79c73c23f53275bf07f93bd8be292`
- `qa/chair_pose_r17.json`　`e83c49b55356756bdd10e0388e3111f7865d4ecbdc6725bd9400d17a3dd8db2a`
- `qa/chair_release_r17.json`　`4bc19453bc4e10164a1267962291ee0d8a69e48d24b8054c835d7898209304f4`
- `qa/collision_r6_raw_output.json`　`25e0ddec779d6c42f10987cb014983265c56cf31a2eff03c9731364c5c1c10a7`
- `qa/edit_manifest_r17.json`　`ce74b3e8594fd25acf2299fcacf1a5f77028bdcd404ed103d3943d1044dc2a61`
- `qa/end_support_r17.json`　`898d9cf3b7a2bed0ef198cc7435da7fe8995178ba9d35c5b92a9ce47e4d73c60`
- `qa/flail_bake.json`　`496712ecc0d5cbf4e24621fdda5964f7f5d50f8a3e8dce99e9b478568a16d77d`
- `qa/flail_setup.json`　`653e2283203dc60e10850b39a9509383464c3fe7ff8418439c1d49e795dd0e26`
- `qa/frozen_inputs_after.json`　`53225e4b708d9c3cb9e7f5724f61928cade6d8f5071208387df474249f6a05e3`
- `qa/furniture_break.json`　`18a6dd7bca9f803a5376b52632e672d1ebcbeb45d50770ba87bb1a4057213348`
- `qa/furniture_landing_r17.json`　`9a87653eded59ec023ca3152984e2738cc29e4c5c23cece856251ffd77c800ba`
- `qa/hero_wall_mesh_overlap.json`　`8f056b5ce2af03721a43de02c189b3e14f2602f55d913a687b1d819350e1c8da`
- `qa/host_owned_before_edit.json`　`b3df702db58bf4af62acd503fed45154c960838bbc19f2b82b6b338d80cdca18`
- `qa/input_verification.json`　`078ab2860bb302e24469dff97ad0fc4f03b6d8d823a105488ac4a97e967744a2`
- `qa/K2_006A01_g1_flail_collision_frames.csv`　`172c6644837bc44e9a32ed1d677b9c223142bcf678b676339a15f58f098d58f1`
- `qa/K2_006A01_g1_flail_collision_summary.json`　`ee0bcf6b360c66fc9d75709776724d6ac54027fdb431be437995d170cc30a95c`
- `qa/keyframe_bake.json`　`8f422a0eae6fa374057e9e7e77547414eeee8d0d9c1c671db15468136cc187d2`
- `qa/matrix_scope_r17.json`　`f413e827e1edc9ee3e4d31db319435826e020add926551e7293e0a4c5a32305c`
- `qa/mcp_listen_check.json`　`3fc6d83eaee89e0b96e5f0940ec4813f3227bcb12252920dcdae77b663bb5336`
- `qa/post_keyframe_matrices.npy`　`e2fcfa4a47a9d41951c5562851854e775e2197de6dec401ce70e9d4557a09f17`
- `qa/prerequisite_verdict_r17.json`　`6d112f670bae0c1d961c7bf8afc3930f4b3536a1c3e507f5e5293c5d931fd7e9`
- `qa/runner_matrix_validation.json`　`9364dc809bdefe60b0f301187586e6c28a3f187de18340ebe32a9c2124883bd3`
- `qa/saved_channel_audit_r17.json`　`5247e72dd779b9fb26fca6eccc721ad41a81f117d94efd87f93f5e75dedef153`
- `qa/skeleton06_offset.json`　`6d1823c7154ecae8a3c565fe0f9b9004c725d8bae2da73271c47f6e15cbb0c4f`
- `qa/wall_contact_frames.json`　`c99d02f20501cfd0c1051468a61708914090b002ab7e5d8182fd5d9a7087a14a`
- `qa/wall_fit_before_edit.json`　`154f4fe34393beec53866f746b4aef0d6356849536ef548c18a449c679444c5c`
- `qa/wall_fragment_fit.json`　`154f4fe34393beec53866f746b4aef0d6356849536ef548c18a449c679444c5c`
- `qa/wall_impact.json`　`07f4dfe9e9761ffee9e04993041c9786c5a6f02e221a4be7c4cc2b5bfb2f5058`
- `qa/work_copy_verification.json`　`946a2bcf5d45a77237fcf86d43e479c6690aab423696a64e1121d8bf99f9af04`
- `qa/pre_keyframe_matrices/world_matrices.npy`　`9e157bfa02d7c6dca4af9aebebffabd415d46ffcaedb97c2ee22ef8bc75b7ea0`
- `qa/pre_keyframe_matrices/sampling.json`　`2ebe25979676567efd361171fbe0b557024f9e4c54b3f6ae4803b61973e61d97`
- `logs/regression_r17_reply.json`　`1fcf3214bc1dc14cedbe56b6dd1d5b6743fc3173803b1ff4795c5b7d14dbecb8`
- `logs/reopen_audit_reply.json`　`29e886ae00968c35a607fbe4596132f680d0c957a88a0da6184fb49f1aaf544c`
- `logs/repair_r17_reply.json`　`8f2b636af554176fdd29734796fb9a64116a6e7c0a2770597f8ecd23c33de5e9`
- `logs/supplement_reply.json`　`eb5c880523a1a06e7489ec3d6d736af7b20832161e07a63edc6f0aa815619faf`
- `work/K2_006A01_greybox_g1_flail.blend`　`9e2391245935758d68f8e1358a8b073db6a9709b62578b946df0ce85d26d9f20`
- `ASK_G1_FLAIL_r17.json`　`10e9648dd94a1e722cd34aba8666298b2fbeb7dddde2c9f14d60cb6231975629`
