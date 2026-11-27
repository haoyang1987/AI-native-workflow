# K2_006A01 · G1_FLAIL r12 · ASK

会话 `01a1f218-2d73-7ba1-b3b0-a4b07f61e3b0`，执行机 BJQJPC-0853。当前停在 §4.3 墙击门。生产硬门阻塞 1 项，已完成的独立矩阵与原胶囊检测均通过。

## 实测事实

r10 work 共 280 个文件，逐文件源/副本 SHA 一致，其中 270 个物理缓存逐项符合锁定库存。r11 转换前矩阵及四份配套文件按原字节新写，仅作输入。

Blender 5.2.4 LTS 在本 W 后台宿主生成 118 ACTIVE 与 53 PASSIVE 对象的全部 F1–270 位置/四元数键，原有非 LocRot 曲线和父级保留。Wrist_R 使用已锁定的本地通道。全部对象退出仿真，未重仿真或手 K。首次准备在内存中的单位缩放假设不适用于六个链节，写盘前从同一已核工作副本重新载入，按各自的源缩放生成旋转；未改缩放或验收上限。

持久化工作工程 SHA256 为 `86ac8612dd276e859da6eca91cb12b2e29bdb5de4408bec1645515c72a03b3cb`。post 来自本轮转换后 depsgraph 实际逐帧求值，独立 raw 检查覆盖 46,170 个矩阵、738,720 个元素；上限 3.814697265625e-06，最大绝对差 5.364418029785156e-07，最大位置分量差 0.0 m，超限 0。最差为 R6_Shard_CHAIR_OFFICE.003_201，F112，[行 2, 列 2]（从 0 开始）。

主墙 F104 沿 Y 的分离下界为 211.1130 mm（球支撑点投影越过墙的侧边）；要求约 +0.86 mm。F105（3.4667 s）主墙完整，球支撑点投影位于墙面上，实际净距 206.0914 mm。三个授权构件在完整可见期间均无一次球面相交。F106（3.5 s）主墙碎块才显现，30/30 可见。

使用转换前锁定矩阵和同一球网格交叉核对，F105 沿 Y 分离 206.0916 mm，转换前已存在该缺口。当前结论限于指定输入和整数帧。

原胶囊对 11 个角色逐帧实测，270 行 hits 均为 0；全片最小净空 0.000155296306 m，F1，K2G1_Skeleton_06 对 DESK_WORK.002。主角可见网格与未碎墙相交帧数 0。Skeleton06 保持 (20.39299964904785, 6.599999904632568, 0) m。

五个指定家具接触帧中，仅 CHAIR_OFFICE.003 在 F47 测到球与完整家具相交（12 对三角面）。其余四个指定帧均为 0 对。五个对象均在各自预定的后一帧切到碎块。

父级、源文件、两份母版、参考片、270 份本地缓存及 r10/r11 原 ASK 均已复核。仅本 W 的工作 .blend 与开工副本不同。冻结 runner、两个验收器及 diff 的前后 SHA 一致，详见 frozen_inputs_after.json。

## 待验证与处置

本轮未确定哪份缓存产生简报中的历史墙击。家具全片落地、链球视觉、俯视及镜头对照、9 秒片、ffprobe 和 G5 未验收。未生成 MP4。保持当前 ASK，NOTIFY_PENDING；由现有 runner 收口，不启动后续阶段。

## 本轮证据与 SHA256

路径均相对本 W，STATUS 自身 SHA 见 EXIT。

- `work/K2_006A01_greybox_g1_flail.blend`  `86ac8612dd276e859da6eca91cb12b2e29bdb5de4408bec1645515c72a03b3cb`
- `qa/base_sha_before.json`  `1fe93370ecbe45660809e3585a49b35de8c489f2f30cfabe6b3c0eabed75c71f`
- `qa/base_sha_after.json`  `1fe93370ecbe45660809e3585a49b35de8c489f2f30cfabe6b3c0eabed75c71f`
- `qa/keyframe_bake.json`  `a633f81cc010599e548751a49867d59ad46348f37738474cd5e7642a348342e7`
- `qa/wall_impact.json`  `91ed468c29cee0acb15493b0f5cb037f2244d2831cf98a8f656888a870fe1d11`
- `qa/hero_wall_mesh_overlap.json`  `81d34aceee32de4c769f714bf7bc6a8fa2c34618780be93f0b6e32de584483d4`
- `qa/skeleton06_offset.json`  `a09e3633e9f0fb72ae24ada335f9e07de7e8038fcd6da4da764224317d603577`
- `qa/K2_006A01_g1_flail_collision_summary.json`  `df0f71621d471d0ea4d49536fd23a776087ecfa66fe858702000d2aea494d39b`
- `qa/K2_006A01_g1_flail_collision_frames.csv`  `e7b8d386dd0b3511a37d5528a6580925e3a1305d702c02030256e43eb7d2a8bf`
- `qa/collision_validator_manifest.json`  `fc83772cf65534968fe3650c18521f3a8afdcfcdb46256caf93aa7da26ab2c7f`
- `qa/capsule_definition_provenance.json`  `fed95cc3c0b5e8db16997a9dc985a39a17cbb392bcdd8f55f8e47b7cf4441c17`
- `qa/furniture_break.json`  `1416a6577018c3299a128c9b7edc0129c0f4111a65bf96a79c340447f400ebfd`
- `qa/flail_setup.json`  `a785fc1629a9ed4bbf55ed8d1f5915857852093ebf6b62f5a2ae95c8c2d24b1c`
- `qa/flail_bake.json`  `3b4360a005132159a2c12a5e57bc0709f551468f3cb55621cd74e0260bcd953d`
- `qa/blender_version.json`  `206fdc67129efb9782f02a853952cc2a3786ebe73e229b55df2918907ee6dafe`
- `qa/collision_algorithm_equivalence.json`  `7842ac41adadee9d28e912ff2e1baa5468a0ff38cf38ffe63aaa652646e6adc3`
- `qa/collision_r6_raw_output.json`  `1665ebe6c61985a2ed0fe9e09b90cdce0353ba0cfc6d56f0e8624e3104c083a8`
- `qa/frozen_inputs_after.json`  `368766ca5c1b5f9fb42f7778eae7adc16e58518c88ce74a97b08493bb2ac6fbc`
- `qa/furniture_contact_samples.json`  `d4748a4a08e78cafb90cb3f1c8e3431b4eff0bd3068dacffd29f5fb634f40b12`
- `qa/input_verification.json`  `c877caa1915002934bf8a06d95049ad0cfd3c97f15324b1409044fa199b3fba4`
- `qa/mcp_listen_check.json`  `3ae54f668b5314e60cfb69fa98d54a30329437085664c7949236dbe77b573526`
- `qa/post_keyframe_matrices.npy`  `fe42b2245eafb1b54e5fd447cb9579e9d2e956e0f4427c33553c939ff7bc02c3`
- `qa/pre_input_reuse.json`  `f4093badbc3b3f8a76a6e9b6b3aca7cc857afb574913c79e25c524ccec3a5231`
- `qa/pre_keyframe_matrices/bone_parent_local_channels.json`  `4b64ddbfe76c3c9262176a3b87421ebf280ecaaed01a4f4d2aecfa67dc629613`
- `qa/pre_keyframe_matrices/objects.json`  `210e76d5791f3ea1e9e97fd7428b1a3bb56342f63026c84629bda13e44e0ea75`
- `qa/pre_keyframe_matrices/obstacle_states.json`  `f93e3ce64baa71fffc6e14f0c0367ea0a318817da8cb47f52fa4cba123ec90e2`
- `qa/pre_keyframe_matrices/sampling.json`  `2ebe25979676567efd361171fbe0b557024f9e4c54b3f6ae4803b61973e61d97`
- `qa/pre_keyframe_matrices/world_matrices.npy`  `9e157bfa02d7c6dca4af9aebebffabd415d46ffcaedb97c2ee22ef8bc75b7ea0`
- `qa/runner_matrix_validation.json`  `b5a6911fbbbecef77e8423b3a0a11d33e29a17bbc0421c60fdc5b3257d2a5036`
- `qa/wall_contact_frames.json`  `a29e78636c9f7655390d28eb43ce781e865fa845fd4d68e5a6f7fa32042e45e5`
- `qa/wall_pre_crosscheck.json`  `104b322b9117d81f7c6e7f2fd77a16ce18a77402606db78d5d8873962a8c598c`
- `qa/work_copy_verification.json`  `2f604ed008f59293908e7f0c340434e344940ded8afab508312b2db1796578b8`
- `ref/collision_validator/r6_collision.py`  `3f7cf956ff03008ff4e001d887542241d52ce82b09d92c47feb24eb169596902`
- `_mcp/state/host_ready.json`  `6ae742be9c484a68c461baaab7c626b85badb1e11d53ec4d02bf36789603d5bc`
- `logs/HEADER_G1_FLAIL_r12.txt`  `1d39381e6b9dd4df13c7c81fd8aedbaa3170e4101a932eb57c826c16b35edb4e`
- `backups/20261119_124140/work/K2_006A01_greybox_g1_flail.blend`  `16f6627be1a01c2941d1824fd63d0773867688a6db290d3351fa7f402900d6a8`
- `scripts/audit_contact_r12.py`  `24f3ee2bbc5e61f5131b2a5aa8abfa0fe8204671d904464499f95e514e344993`
- `scripts/capsules_r12.py`  `7e650be89281fb008e5c86aefa0e98e4d6ca07bade37f7440af971baedf2158e`
- `scripts/close_r12.py`  `5574b397eb08fc76ae95a8be874b9343a71cd5a989403e39358c6f6b7bdb125c`
- `scripts/convert_r12.py`  `2213bcf87afa1b56d1ede55449ed87eb8410407c1437ad95d944a1a5c81d2254`
- `scripts/prepare_r12.py`  `87f96461d0a7bd47b31c3788abb5beef85b3a243462a4d73ac382917d80af509`
