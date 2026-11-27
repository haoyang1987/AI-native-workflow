# K2_006A01 · G1_FLAIL r19 · ASK

五块获批碎片均在主室地板停稳。54 块碎片均通过既有地板 XY 和底面范围检查。实际落地门有 1 项未通过，冻结桌片 `R6_Shard_DESK_WORK.002_010` 停在两段完整墙的墙顶。已保存修复工程和抽帧证据，未进入 9 秒 H.264 渲染与 G5。

## 五块修复结果

按原 Bullet 转换后的逐帧位置和四元数，在 F265 原采样后对已有运动减速，将最近的向下面转到地板支撑面，F269 起保持同一姿态。实际仅改 F266–270 的 35 条位置和旋转通道。其中 F1–265 世界矩阵与 r18 post 逐元素相等。表中对象名省略共同前缀 `R6_Shard_`。

| 对象 | 改前末速（m/s） | 改前末帧最大顶点位移（cm） | 改后 F270 中心 XYZ（m） | 改后底面 Z（m） | 改后末速（m/s） |
|---|---:|---:|---|---:|---:|
| CHAIR_OFFICE.003_000 | 3.086 | 17.94 | 15.865, 8.749, 0.235 | 0.102000 | 0.000 |
| CHAIR_OFFICE.004_010 | 0.355 | 2.18 | 18.907, 11.110, 0.211 | 0.102000 | 0.000 |
| CHAIR_OFFICE.004_110 | 1.190 | 7.06 | 16.315, 10.500, 0.236 | 0.102000 | 0.000 |
| CHAIR_OFFICE.004_210 | 0.218 | 2.99 | 21.499, 9.591, 0.243 | 0.102000 | 0.000 |
| DESK_EXEC.001_011 | 0.212 | 3.23 | 16.963, 12.787, 0.311 | 0.102000 | 0.000 |

## 未通过的落地门

桌片属于从未授权组，索引 125，270 帧矩阵相对 r18 post 的最大差为 0。F270 中心为 (22.222914, 5.998226, 1.284254) m，底面 Z 为 1.180515 m，重叠地板 `GP_PhysicsFloor` 顶面 Z 为 0.101000 m。末速 0.000114441 m/s，末帧最大顶点位移 0.003837 mm。F24–270 全部 247 个释放后采样中，最低底面为 0.213560 m（F24），高于场内所有地板的最高顶面 0.102000 m。F270 该片已出原机位画框，按原检测口径仍处于渲染可见状态，计入 54 块。对相邻墙面与桌片实际三角形作截面可见桌片停在完整墙帽上。另一块高于地板的椅片 CHAIR_OFFICE.003_110 叠在已落地的桌片 DESK_WORK.002_111 上，已分别记录。

按 §4.7 保留独立的实际落地条件。墙顶桌片的范围与近静止检查通过，实际落到地面未获证实。没有增加统一底面高度或速度阈值。建议仅开放这一块在 F55–270 必需的位置和旋转。F54 仍在下落，F55 底面到达约 1.205 m，随后沿墙顶运动。建议的轨迹尚未经制作和验证，现有工程中该桌片保持原样。

## 原门与冻结项

- 矩阵实测 171 对象 × 270 帧，共 46,170 矩阵。154 个从未授权对象相对原 pre 最大差 5.36441802978516e-07，上限 3.814697265625e-06。12 个 r17/r18 冻结对象相对 r18 post 最大差为 0，五块获批对象至 F264 最大差为 0。五块在批准窗口的最大矩阵元素差为 0.52125268057。原 pre、r17/r18 post 按原字节复制为只读对照。
- 逐帧烘焙沿用已有缓存，场内原 171 个转换对象均已脱离模拟。没有重仿真或手工打帧。重开原始备份与修复文件后审计 530 个对象、476 份网格和 6 台相机，只有获批的五块出现通道差异。原始通道的坐标、控制柄、插值及其它冻结通道已核。
- 完整椅的平移为 25.670307 mm。F238 间隙 -0.002344 mm，三角形相交 0 对，碎块 0/12。F239 释放 12/12。其余四件家具接触/释放仍为 F23/24、F32/33、F47/48、F67/68。r17 四块与 r18 七块的落点、末速和矩阵均保持，111 的中心 Y 为 3.416046 m。
- 墙击 F104 间隙 +0.860214 mm、相交 0 对。F105 相交 14 对且碎块 0/30，F106 释放 30/30。完整墙前后面 6.78974723815918 / 7.5 m，主墙 30 块的静止前后面 6.79574728012085 / 7.49399995803833 m，接缝 6.000041962 mm。
- 11 个角色 × 270 帧，逐帧 hits 均为 0。最小净空 0.155296 mm，F1，K2G1_Skeleton_06 对 DESK_WORK.002。主角对未碎墙体网格相交 0 帧。Skeleton06 XYZ 为 [20.39299964904785, 6.599999904632568, 0.0] m。主角胶囊半径 0.14 m。
- 相机为斜俯视透视跟拍，主角、相机和链球逐帧与改前副本一致。手柄连至 GP_HeroRig/Wrist_R，12 节链和单头球整段启用渲染。原机位 25 张实际灰模抽帧已目检，包含五件家具接触/释放、墙击、链球弧线与末态。材质及节点与副本一致，ImageTexture 节点为 0。整片动作观感、正式视频规格及 G5 尚未验收。`is_outdated` 仅作记录。
- 开工及收尾两次复核 67 项锁定输入。原工作树 280 文件含 270 个缓存，仅新目录内的工作 blend 发生变化。r16、r17、r18 归档锁已核 SHA，历史 r10–r18 官方 ASK 保留。

## 收口

当前为 `006-G1_FLAIL-r19-01`，等待对单个冻结桌片的决定。本轮止于前置门，不启动 007 RG6、Seedance 或外部评审。几何测量、落点与逐帧状态是本地实测。拟议后续轨迹是建议。完整视频、G5 与父端核收仍待验证。

会话 `01a20e9e-e25e-71f1-bc61-202d5774e3b1`，HEADER_OK 2026-11-25T01:34:43+08:00，gpt-6.2-astra / ultra。HEADER 的速度字段为 not_in_header，runner 启动配置和锁记录为 default。Blender 5.2.4 LTS，本 W 宿主 PID 54492。工作副本改前 SHA256 `b9f11bd39e8cea36daf0ac28137187694a279129295c8de86282fdcee2323f99`，修复版 SHA256 `b832776b44a5c6ca31f9335a2b2e6afffac448ce3eeee0a9ae75a08ed7c55a27`。

## 证据路径与 SHA256

- `qa/base_sha_after.json`　`c0329a68c61b601f869af22b79e4d7dfbc0a40bc8a51cc8c0374fca942e61ff1`
- `qa/base_sha_before.json`　`c0329a68c61b601f869af22b79e4d7dfbc0a40bc8a51cc8c0374fca942e61ff1`
- `qa/blender_version.json`　`a4ee100156a7f32de773133e35d1b915873521c80881cefa57ea71f3b5e42382`
- `qa/camera_framing_r19.json`　`09ab9bb8717af56f8d12445c34ab139d6bfd80b681073e96b28420cb46f34f83`
- `qa/chair_release_r19.json`　`0902310aefd72d72848660f1bc483feef73a2bb95d0e02095f34fcb5493e5e27`
- `qa/collision_r6_raw_output.json`　`a06d5ff87675f49a2be2dd388bd38f823d9654554f5b92961bbcb019c467173e`
- `qa/edit_manifest_r19.json`　`fd4cdee20c070b262fd87e51a92c217ba048836704913457b6e570c0c1e6530b`
- `qa/elevated_support_r19.json`　`39fc655cb580c7e1206c5d8613f2ee08f2b489d2fe65f8cef9891b4a7105bb1d`
- `qa/elevated_support_section_r19.png`　`629fc53b8670de790d06c7ebcc6849a1319e92116cb53d3d851a7bbddc844246`
- `qa/flail_bake.json`　`3fe461c862c524640820d2034a79d12e6ede2b8f12efc362af127a2a770c6833`
- `qa/flail_setup.json`　`d520f23f3df9649fa8ad98ac1861852b098220afbc12861cbe2ea26f318b6c09`
- `qa/frozen_inputs_after.json`　`5a4357d6fa7ad0e633d7a2f788b42a41edb3a05674299d46b01ceb4fb362430d`
- `qa/frozen_scene_r19.json`　`11298cbe8e3e964763384e93730877e724ca73879060ceb3dd5c0081d0183d95`
- `qa/furniture_break.json`　`352ee78267cddd808de462ec248f1b02f1819507b007e904d6e710033b48f665`
- `qa/furniture_landing_r19.json`　`6e85583bc166c68bc99dadba63f10cbad2d361bb263a733997642ba689930686`
- `qa/hero_wall_mesh_overlap.json`　`80fd4cd652986c952debf398addae05e5e2631169a2b80a6cd5c0439a1a4f56a`
- `qa/host_owned_before_edit.json`　`6f521c7043b85b3cf4d539d9756dea1ad1cb75a3081180c3edf9f68865b63805`
- `qa/input_verification.json`　`5a7c3bd71fcfb10e32429a9a603037138a8d120f66a4f75487d0e2aca48d3c34`
- `qa/K2_006A01_g1_flail_collision_frames.csv`　`172c6644837bc44e9a32ed1d677b9c223142bcf678b676339a15f58f098d58f1`
- `qa/K2_006A01_g1_flail_collision_summary.json`　`88c1da0a1bc6d4658aeaeec1409794e55308ee9c1b9b2ab4af7cfcc7a9eeac15`
- `qa/keyframe_bake.json`　`eb2d71c6ecdc0a1c1d3fd1e35a16c6a8ae901ec134bc35403c4cb394bd093dc9`
- `qa/matrix_scope_r19.json`　`a1135198036aae03aec76be1a42ee3d5e5d59b674682386a791260e9a5899084`
- `qa/mcp_listen_check.json`　`d537d9517b3f1c20d5341ce54b0c9cfb79bd8ec491bb860080ba5a06b1acc2e6`
- `qa/post_keyframe_matrices.npy`　`074c7cc143a0389b8dfcd4f9bf5695d7cfe80ea69c154f30093d23f2a413ee25`
- `qa/pre_edit_scene_r19.json`　`ccaef1ce2444bccbfcefc86aae93d35661ec840ad241cfabeba5e6f1dea91323`
- `qa/prerequisite_contact_sheet_r19.jpg`　`8f39c588d9886c3d565564dc4cf65f8a0899ddce18e88e5db6ba6107845b090e`
- `qa/prerequisite_frame_index.json`　`b7c8bcacd5fb421c13c6d387aeabf9b6fede2da9f4f85fb80e7b94177bbe71df`
- `qa/prerequisite_verdict_r19.json`　`716c0fedc74c48cc43ed13cff4c805646f03025e8957ae0b7fb226f22bc22877`
- `qa/r17_post_keyframe_matrices.npy`　`e2fcfa4a47a9d41951c5562851854e775e2197de6dec401ce70e9d4557a09f17`
- `qa/r18_post_keyframe_matrices.npy`　`b00c96dde6b2ca73fcaf7487b184706397e94a816fd56303919d72d157ac8724`
- `qa/raised_fragment_tracks_r19.json`　`a263b37ade14f45e874b9232612ed5a97bc8f982a927b0d5caec2f45c92d807b`
- `qa/runner_matrix_validation.json`　`3f3271b4dcf67154319a38009ba6854168d8cfa232f69f64d7e4e8e1b2c87843`
- `qa/saved_channel_audit_r19.json`　`bd6cf3796631261e9c5286be8d5d0b71fe5026ce5f3004da14cfc2925cc2ea70`
- `qa/skeleton06_offset.json`　`4610d05c71b039e34b4480be52ba16a21ae03c34f07c318568aa2a18163e4e82`
- `qa/wall_contact_frames.json`　`4ef1bf7e78c5fccc2e89e918fc1216b6a79f7ac4adf0fa1a4ca5edbfe0d2caeb`
- `qa/wall_fit_before_edit.json`　`19d52546420fadb2735de6c5710e1c4a5b9393afaee109aea1f15c234e3310be`
- `qa/wall_fragment_fit.json`　`19d52546420fadb2735de6c5710e1c4a5b9393afaee109aea1f15c234e3310be`
- `qa/wall_impact.json`　`406b2c60f9cb17a72173b35c9560af40e78421f507ffb44d43876ee86e42eb3f`
- `qa/work_copy_verification.json`　`761a4e614f67d2292062ec9144f93d9a7b5df8e36d6ec7f2a427550b93a9389e`
- `qa/pre_keyframe_matrices/world_matrices.npy`　`9e157bfa02d7c6dca4af9aebebffabd415d46ffcaedb97c2ee22ef8bc75b7ea0`
- `qa/pre_keyframe_matrices/sampling.json`　`2ebe25979676567efd361171fbe0b557024f9e4c54b3f6ae4803b61973e61d97`
- `logs/HEADER_G1_FLAIL_r19.txt`　`99299b23bef7860944b5ac9a54b5a365906b0f018ed61804610ebc4d85ad44e0`
- `logs/measure_batch_reply.json`　`6ac2bfdb041f568f2dc71443523de72da923192fd73db381d5560d8510702f0a`
- `logs/visual_samples_reply.json`　`62cbfde9d16da22602de9919e4b9e64c8b84c84e2af24999e5388c6863f51c68`
- `qa/prerequisite_frames/F001.png`　`8bd398d044c8dbc115ddf31c273167e2ab07351fa284004dc83b3e18ef9f7eb4`
- `qa/prerequisite_frames/F018.png`　`2d5a43d37e3698d2de61dd205629bd80167279accf7f262466c649d9143ccc1f`
- `qa/prerequisite_frames/F023.png`　`d2240475009a1a974452f2f34355a7caa41cf5a93fb9887ba0edeada31696421`
- `qa/prerequisite_frames/F024.png`　`aefda00309f346233a1601959e144e7112bfe151dac610b0555a8751be380264`
- `qa/prerequisite_frames/F032.png`　`d473dd3795d850b0d0987e4146b20610ad81fddef7603c4f70933e05554d7177`
- `qa/prerequisite_frames/F033.png`　`813fb139289d33f9ecbee2b29ba7179640a34a95da2bb21c89c26a4523051735`
- `qa/prerequisite_frames/F047.png`　`5e3a95be70a421fc2d738af919bb4e01421a48687e2a5b86d3c7930473029fc6`
- `qa/prerequisite_frames/F048.png`　`22c43be420beea4522d152b512ff0275269c969ba92d4f59eadc7e8f040afcf9`
- `qa/prerequisite_frames/F067.png`　`3a6895110736ec959c304fa5ed64c019e828c0369e6ed13371e63b0fc45b731f`
- `qa/prerequisite_frames/F068.png`　`f89bc301dfa1b1934dce12031cabcba9c9e6301afcebbd95149684464c92231c`
- `qa/prerequisite_frames/F085.png`　`ab3728c10b23943d157dd47d9044db9e4e52a7038d9d63d9ec8a483ca44b4208`
- `qa/prerequisite_frames/F104.png`　`7db2777f9a2015e643b9801bfa1ef8119056665ecc3b5bdbac9d890a53a9ded1`
- `qa/prerequisite_frames/F105.png`　`3555f7dbb02d8d0badfe149d01b54ae77799adb07f87e098a1b1a5b3d23ffe76`
- `qa/prerequisite_frames/F106.png`　`6c2ff37b20fdaaab8ae1da067dcd29b87da8e9be0621d1da1ca3b385b489460c`
- `qa/prerequisite_frames/F118.png`　`dec8cbd213a65ec8883db4918acdf105a9fae42b90b30ed8f869ebba3ded009f`
- `qa/prerequisite_frames/F150.png`　`a094fc367d9c5f436b903dc60fbaec1e932521e3831c0ef2c84026dab209479b`
- `qa/prerequisite_frames/F184.png`　`b1ed8ed6b176558c6a71875e9027bfbebb5977a0933c11422660c2f8f5017fbc`
- `qa/prerequisite_frames/F211.png`　`a322657027b83366c535a150964bd80174bf09bcd79cc782f45c446e372c5f0e`
- `qa/prerequisite_frames/F237.png`　`6b7437512da250a89eaa86108894fba3f7909f640ddf88e49dcb603af70f66f0`
- `qa/prerequisite_frames/F238.png`　`80451378386431c3d1174b1dee723225debe045917664e8dc80948a6e666eb1f`
- `qa/prerequisite_frames/F239.png`　`91837a71f7f17b706dcaa608e63daad07b9b3aecde024d0bfd7dc3ae2d85cb5b`
- `qa/prerequisite_frames/F247.png`　`72eb2b70f54bd7a61abb53a5a2790c15193f7bf00b62ae269d93d211ae971f79`
- `qa/prerequisite_frames/F264.png`　`1d2227e5afb217efe645b132678bd0a33f30cf6165260134b1af6d45bc8e3fb4`
- `qa/prerequisite_frames/F269.png`　`747525246ec7865777e8ecd5a061e487b6ad01e30c358eeb34cf4caba198c912`
- `qa/prerequisite_frames/F270.png`　`4cfe8e030bc9354900a69942770f7e0e066c218f87add07dac99da6afdef8573`
- `work/K2_006A01_greybox_g1_flail.blend`　`b832776b44a5c6ca31f9335a2b2e6afffac448ce3eeee0a9ae75a08ed7c55a27`
- `ASK_G1_FLAIL_r19.json`　`7bbd61d05c405feda8eb5cec46cfbeba5f235e403f0b8d42e8f701189f1645ff`
