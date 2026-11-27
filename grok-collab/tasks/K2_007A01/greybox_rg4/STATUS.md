# K2_007A01 · RG4 灰模交付

当前一步已完成 S07–S10 自检，failures=0。下一步由本次 runner 退出时独立验收，再由父端抽查。范围止于 G5。

## 交付与场景事实

- 视频 `out/K2_007A01_v0_rg4_S07-S10.mp4`，SHA256 `c964da9eff1d40a488f16907b3d4ee64ca72123e8c28f3f6fb894df3e94a9dea`。全局第 781–1525 帧，共 745 帧。ffprobe 实测 H.264 / yuv420p / 720×900 / 30 fps / 无音轨，首 PTS 0，流长 745/30 秒。全局末样本 50.800 秒，排他终点 50.833333333 秒。
- 工程 `work/K2_007A01_rerender_rg4.blend`，SHA256 `cb1ebd8c89e57f177d507027913792b62346ae85f1586c53ada834f83cbf4e26`。RG3 工作工程及 8 个依赖先复制并逐一核 SHA，再启动 RG4 宿主。初始工程 SHA256 `96adceda99eb0040d872922494cd3598e94bfc32e6e3d7fb9626bacadba08b48`。本轮 36 项输入前后与锁一致。
- 会话 `01a20688-f8bb-7e63-8143-ce2cf7198d00`，runner PID 49324，HEADER_OK 于 2026-11-23T11:53:43+08:00，现场 gpt-6.2-astra / ultra，启动速度 default。
- 母版 assembled 前后 `9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297`；modules 前后 `17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399`；参考片前后 `2bcd92ac3923ec8585099c152d9ae6d2967934519b8fdefaa20bcc72b65fa79f`。已通过 0–26 秒视频前后 SHA256 为 `2a1c82f0b319922c5ab62d8c0ac9abb04fae84901a1ab2cfb5561d486d05c169`。
- RG3 与 RG4 的 678 个既有非尸潮对象在 1525 帧的变换、显隐、形态键及相机焦距签名一致。前 780 帧另含实际尸潮实例矩阵，F781 有效尸潮矩阵亦一致。两次取样见冻结签名文件。
- 新副本的同一批 4441 个尸潮实例从交接处继续。沿用 RG3 的英雄枪口时序；逐体前进、受击缩矮、消失，使用短灰射迹连接枪口与受击位置。S10 第 1455 帧切回独立宣传棚。

## 前排消失与后排推进

- 场景中实测 2313 个不同前排 ID 受击后消失。两处图例为 ID 3379（F883 消失，局部前沿后移 1.374 米）和 ID 1407（F1089，1.367 米）。局部前沿按目标 Y 左右 0.55 米范围内最靠近英雄的 X 取值。
- 从 F781 到 F1454，2128 个持续在场的后排实例在 673 个相邻帧间均向英雄方向移动。道路 X 方向每帧 0.04100–0.05000 米；向当帧英雄中心的投影最小 0.02500 米，停步或反向 0 次。F1261–1317，同一 ID 2724、78 分别前压 2.760、2.718 米。
- F1391–1393 英雄末击位移期间，有 945 个对象帧间隔记录到双方距离短暂增大，后排自身位移仍朝向英雄。宣传棚期间场外尸潮冻结。每帧表、每对象表和 NPZ 原始取样均附后。
- 胶囊对墙、门、家具等 63 个启用实体逐帧 BVH 校验，745 帧，共 2114708 个存活实例帧，hits=0，horde_wall_hits=0。最小余量 0.081445754 米，F781，尸潮实例[1676] 对 K2_L3_道路护栏_-2_22.23。隐藏或切除的障碍逐项列于摘要。

## 镜头、队伍与回看

- F781 衔接位置、欧拉角及焦距差均为 0。全段 PERSP，唯一切镜 F1455。人数 7 → 5 → 2 → 0，脚圈 F1083 / 1175 / 1393 扣减，F1089 / 1181 / 1401 倒地。
- Boss 四组动作、回血、末击与片尾锚点依计划复核。回血读数为 6547 / 6858 / 14918 / 15473 / 14379。F1390 末击、F1427 失败面板、F1455 宣传棚。材质扫描 Image Texture=0，彩色材质=0。
- G5 可见 ffplay 360×450、静音、1.0 倍速，顺序播放 745 帧，墙钟 24.948 秒。首次桌面截图调用出错后，重新从头播放并逐一核对真实窗口截图与成片。已审阅实际窗口截图、关键帧、逐镜三方同刻图和两类因果对照。

- S07，F931，31.8 mm。英雄已展开，枪口到前沿可见细灰射迹，前沿各处深浅不齐。参考片横道位于队伍下方，灰模横道在脚下。
- S08，F1051，31.8 mm。尸潮前排在 Boss 两侧仍可见，中部受肢体遮挡。参考扫带宽且伴随地面残迹，灰模保留窄弧线。
- S09，F1291，31.8 mm。回血环带后方仍有后排，两侧 ID 可追踪。灰模两名幸存者间距较大，参考旋涡对躯干的遮挡较密。
- S10，F1519，54.0 mm。F1519 的双行标志、两枚商店徽标和车手构图沿用 RG3。参考为正式标志与角色，灰模使用既有占位造型。

## 假设与待验证

战场 31.8 mm 为反推值，参考原始内参未知。C18 无随附走路 Action。遮挡、路缘残留、较淡小字沿用 RG3 软注。手机小屏代理回看使用可见的 360×450 窗口；实体手机未实机测试。

## 文件与 SHA256

路径相对本工作区。STATUS 自身 SHA256 见 EXIT。

| 用途 | 路径 | SHA256 |
|---|---|---|
| S07–S10 灰模 H.264 | `out/K2_007A01_v0_rg4_S07-S10.mp4` | `c964da9eff1d40a488f16907b3d4ee64ca72123e8c28f3f6fb894df3e94a9dea` |
| 可编辑 RG4 工作工程 | `work/K2_007A01_rerender_rg4.blend` | `cb1ebd8c89e57f177d507027913792b62346ae85f1586c53ada834f83cbf4e26` |
| 输入开工实测 | `qa/input_locks_before.json` | `94b702f025a7d7deadca2de9608379d86b5844ebc263770f88252c2a259adf5e` |
| 输入收尾实测 | `qa/input_locks_after.json` | `db939d3a288569ecff1eddd87151ebcf54fd5c40adfe82e8e59fbb5954087846` |
| 母版及参考开工 SHA | `qa/base_sha_before.json` | `151e2cea6227cb6710b03b6d415e4bd25faf71ab105ce68835f3962261adef8f` |
| 母版及参考收尾 SHA | `qa/base_sha_after.json` | `1d55fb9c027fb0765c739ea2080075f0e5ed512cf4de800011fc1a8177a8c0f5` |
| 源工程及依赖复制校验 | `qa/src_copy_sha_before.json` | `ad9e2f03266dc9f16a28b5c40ed4ab5b0e3c85b64ad4dfe36271f1e76964b795` |
| 视频流规格 | `qa/ffprobe.json` | `5152022a0dc3fc0fce07c12021ffaae1f8c26cac179f5561e8f68bbcf272061f` |
| 只读 RG3 冻结动画签名 | `qa/frozen_baseline.json` | `995ee46d2402675ee22caa51b7a37b4f8ccd8b0c9377cc98de4e5763377b956b` |
| RG4 对应冻结动画签名 | `qa/frozen_current.json` | `995ee46d2402675ee22caa51b7a37b4f8ccd8b0c9377cc98de4e5763377b956b` |
| 逐帧机位与切镜 | `qa/camera_vs_l4.json` | `336d879b4f9ebda8c60d21baaeab919da7173c0b803db9c080e3752a5136ca31` |
| 逐帧人数及倒地时序 | `qa/squad_vs_l4.json` | `9d9eccb62490125c1905ea3d594a56e4cb5dc9acae84b7f14ad9202c8f543907` |
| Boss、回血、失败与宣传锚点 | `qa/boss_cta_vs_l4.json` | `c4766f4c236385406aa145a54140b667b0041ebc05a1c997cf62d6b796e82d55` |
| 纹理与材质扫描 | `qa/grey_materials.json` | `d2fee457ce4f13621702f43d4439c1c9492409f52fa0707fd06345ea0dedb7ce` |
| 碰撞汇总与最小余量 | `qa/K2_007A01_rg4_collision_summary.json` | `8e844d0e670116a3d0bc42eba7bd1c085e0cbf53f5a3a2964ed4158772f81921` |
| 逐帧胶囊对障碍 BVH | `qa/K2_007A01_rg4_collision_per_frame.csv` | `e9cc5fcdd6506bc68b4263fb62ec1e643e867280e57ca7fe3383d05ae4ab6af9` |
| 逐次受击及消失帧 | `qa/horde_front_elim_events.json` | `d693591992f04a8bc89bf1b0e5a87dc386addbb03f3e3e4e5877bef371f41972` |
| 持续前压与英雄方向投影 | `qa/horde_rear_advance_stats.json` | `558528fb0da7ff0c6ae6b5413455b2f67b2536866c296013004988b768931d22` |
| 逐帧逐实例实际世界变换取样 | `qa/horde_instances.npz` | `b06959fc355ec361dc1620efbd6c51a37a72be2190043e918a3e1a09ab3d775b` |
| 各帧前沿、存活、消失和移动数 | `qa/horde_per_frame.csv` | `3575da6ba906904c785bdc93e9ad3030e27355631923287a9f13aac3a5ed5258` |
| 每个实例的生存期和运动 | `qa/horde_per_object.csv` | `16b102d04b2ea47090df438c6859db7679a0163fafd322731335a1b6f31a83c3` |
| 前排消失同刻对照 | `qa/front_elim_visual.png` | `56f1524c45e615f885bce9a98aeeac99dbf0db86bf60bbebd7829d928de141de` |
| 后排推进同刻对照 | `qa/rear_advance_visual.png` | `322621267ca413d56e64eb38db796a8716f6163b0fec16b329743130f6a8c76d` |
| 编码后抽帧的 RGB 校验及图像索引 | `qa/comparison_sources.json` | `971958d61c0b97105b9476f18cb4b4453a97e1db6833b875cf6ba428808b86ca` |
| 每镜机位及参考偏差 | `qa/camera_comparison.json` | `0f0127eab4d964690080c164044e04a18afd4eb2ffd4a6278c015f0eede0add0` |
| 运动路径几何数据 | `qa/motion_geometry.json` | `1c8725cfe6a362dfe2b82db9b3f937ff64f772c77da2a006715420663d85d99f` |
| 动线图障碍投影 | `qa/obstacle_plan_meshes.json` | `f6ba14cb5fca30b925052f88561dcc7a95024cd60950b47f6f223fb6a277762e` |
| 播放进程、实播窗口与时长 | `qa/g5_playback.json` | `d444882b9b551795e760331533fb6f5dc6f2c29b1df5ae3ebc9d83a00da02f11` |
| G5 与因果画面审阅 | `qa/greybox_review.json` | `eeddccff69a98ba529d82cbab915eec597595a2be86fc0b98d6d901d23b77f86` |
| 实际播放窗口小屏联系表 | `qa/playback_contact.png` | `b1f01138a5957fb1b47aba170086b4bc38ad4235ec26ca6f8f5273de96b0f8ff` |
| 编码后关键帧联系表 | `qa/keyframe_contact.png` | `0f9e2d255e0fabc38bba14913d1205b11a005bdc1708b4f118f5fec412efa482` |
| 全段开渲前关键帧 | `qa/preview_contact.png` | `a11647a53fac098abfef074c32e9bac4075a53e4e5aa01259ff6e7f7f08866d9` |
| 画面观察记录 | `qa/visual_notes.json` | `c0ade735a2ca623fa5b4269823af09ee558e194aeddc89f420b45f75d1cc4139` |
| S07 俯视动线 | `out/K2_007A01_rg4_top_S07.png` | `b43c99d289b475f4be4d62accf8bd734a55921ec5ce5211e114967942eb4b2d6` |
| S08 俯视动线 | `out/K2_007A01_rg4_top_S08.png` | `6c80b6f9e81f5f84821862e6f60414a34d5f9d9f21dae517ffc9e22d2fc09b8c` |
| S09 俯视动线 | `out/K2_007A01_rg4_top_S09.png` | `36f819c01c4b12214a3458f8d4c02df74c25dbe30504581460f0acaea6b3a001` |
| S10 俯视动线 | `out/K2_007A01_rg4_top_S10.png` | `25ed548bbea6a2f22639ceec8749f4874ff9ccb2094cdea620447b1599e735ab` |
| overview 俯视动线 | `out/K2_007A01_rg4_top_overview.png` | `c16490b2d6e8ed378545ea3361eaa1f32fc4d7028b51396b9c506dcc2619b813` |
| S07 三方同刻对照 | `out/compare/K2_007A01_rg4_S07_sidebyside.png` | `cde08d0b911f3d33c7e2e70595fa138ca0dcbfaf39ad32d7eb210ecf53d5c36f` |
| S08 三方同刻对照 | `out/compare/K2_007A01_rg4_S08_sidebyside.png` | `9279b4354e7f7d13aaa4be8de5c65a824d67300f42cb82ac1aaba7699e36fdd1` |
| S09 三方同刻对照 | `out/compare/K2_007A01_rg4_S09_sidebyside.png` | `0f13040bc3a0aa9ae82762da9b5651798ddc8e0553d581f982d474756c6bc7ff` |
| S10 三方同刻对照 | `out/compare/K2_007A01_rg4_S10_sidebyside.png` | `5f4ab2db751b59f5300a7071cd7ed563ed7d807642278cc147ed9a530ff9ea81` |
| 实际可见播放截图 | `qa/playback/ffplay_010.png` | `2f25ed498a055e9f96ba0a4d6ed65251ab0265dfe6c6e520565707076bdd06cc` |
| 实际可见播放截图 | `qa/playback/ffplay_140.png` | `c1e0a873641b319f66a6ebdc8d06f2e9db9f34c3cecf635ed803d66dabac2d72` |
| 实际可见播放截图 | `qa/playback/ffplay_300.png` | `6f0611db37c6c6880d3cb2894e81a994dc68189b0004c6b7f26d915acb461b19` |
| 实际可见播放截图 | `qa/playback/ffplay_401.png` | `b29bc5b46fd647f91035890c79bf4906c8415af6c46d8cf3df48fa47a8511f91` |
| 实际可见播放截图 | `qa/playback/ffplay_511.png` | `d4502f3a289529a4c6d32c8b7a81561b95578beda0d587f0e923824edc7a5c8c` |
| 实际可见播放截图 | `qa/playback/ffplay_650.png` | `ab7f8e27762c25d7c0b02ae1d0b93b866c18dca4c36a181ba44ecc2793e6f620` |
| 实际可见播放截图 | `qa/playback/ffplay_700.png` | `72f8edb3932e7f2be087f9ca823761c2d190843aadebce0a787c74cecb0676c8` |
| 实际可见播放截图 | `qa/playback/ffplay_742.png` | `ea5dfc1d067a44cb04403642e411242f19d188a4829660c260d3116c9854b846` |
| 实播截图对交付 MP4 逐像素亮度匹配 | `qa/playback_pixel_match.json` | `4aa11150ff004b061f911dd4a571ea7ea529e984ab876d934e17395db36606e5` |
| 首次截屏错误现场记录 | `logs/play_g5_result.log` | `01aa9ea6003c2f448cfc50225aa81dd65c2dd62febc14619666e3c0e1d07d62b` |
| 完整播放重试与采样结果 | `qa/media_job_result.json` | `f6dd2031b695f7ac2082d0cb4fe997d7fdabf91f61aaea9332b1c6aa03ee94c9` |
| ffplay 顺序解码记录 | `logs/ffplay.log` | `ec3c26e83de3b7b696a7b38420fefee3a9e848ea6e16709415205ec97da58aef` |
| 启动 HEADER | `logs/HEADER_RG4.txt` | `3a368788944fd84026e1b46bc8487e5bf1d507e6b83d25e323bfa2b6943d530f` |
| 本 W 宿主身份 | `_mcp/state/host_ready.json` | `97059dd19333c7497e71e7e665d9bce62eb04e17fdff71f296acfa5d3ad9c4d6` |
| RG4 专用门 | `_runner/validate_rg4.ps1` | `7f99525dca7daf5e47b85e6d03d9f24c7a710abd259dacb4aeec8020f91755d4` |
| 场景与成片证据检查 | `_runner/verify_scene_rg4.py` | `784d5f71930f9262ef38cedc9919c036a7f8090a99f14c4a2126954f2923b9f2` |
| 场景制作或证据复核脚本 | `work/prepare_rg4.py` | `33b6edb8e114495f9455538674214da28102339fa7536f56c37d506fc5943d65` |
| 场景制作或证据复核脚本 | `work/sample_instances.py` | `6f30d22008186b936e657cb5757370cb0b84fd75443cdb5faa85921f9c84a9ad` |
| 场景制作或证据复核脚本 | `work/summarize_instances.py` | `112a29eb379195d7ef2e10e93b8313ac9dea5fa46507eead2c633d3b9fc33ade` |
| 场景制作或证据复核脚本 | `work/object_stats.py` | `cbdd264a88931e1b8c2530ea3517aa241ede24d0adead5c70d88543c46e25b96` |
| 场景制作或证据复核脚本 | `work/check_frozen_scene.py` | `8c0495c1f71e82b4fa0af442431434fcba02342348085550809dbbd2fbeca95e` |
| 场景制作或证据复核脚本 | `work/audit_scene.py` | `74bcb841d3ed03840dd8fab1a1c0671cdb05eae3edc1375ff16c968d45f7b741` |
| 场景制作或证据复核脚本 | `work/plot_routes.py` | `1aff4da7256cfcee9af586a3c093f7a6ab178236cde06141814db65a8e9271aa` |
| 场景制作或证据复核脚本 | `work/preview_rg4.py` | `11f81a349a1a7e17dd37ced21117d0efec3aab5c69468468e0810a1448e9cebd` |
| 场景制作或证据复核脚本 | `work/render_rg4.py` | `99df284c24819dea844015f80214d02e5b78f0a7ab7b448b6dfe323fafc2c18e` |
| 场景制作或证据复核脚本 | `work/compare_rg4.py` | `7aa568ad1cf3625f51460daa83b2baafa9db035a196cea2dd5292a4cef729eee` |
| 场景制作或证据复核脚本 | `work/play_g5.py` | `5a66e85a2254cb04d3cd03d7609dc755324a438503a6897ce45e839ec73f398c` |
| 场景制作或证据复核脚本 | `work/g5_observe.py` | `f9824529d903b7de109f96e5be53ed4bb21ce87522c0f12a307ac2d135fbb3d6` |
| 场景制作或证据复核脚本 | `work/finish_rg4.py` | `ee4c95fc333b5c4555fb7f889c7413aa6b229428a5a76f79261388780deb6796` |
