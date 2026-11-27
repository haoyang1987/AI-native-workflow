# K2_007A01 · RG5 · G5

当前一步：RG5 制作与 G5 自检通过，failures=0。
下一步：交本次已启动的 runner 独立复核 EXIT；本阶段止于 G5。

## 已核实

- 会话 01a2087e-b17d-7d23-bc62-2fdadae911e8，gpt-6.2-astra / ultra / default。工作目录 C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg5。
- 14 项输入开工与收尾一致，RG4 工程和 8 个依赖在修改前逐文件核对。历史交付目录的本轮写入数为 0。
- 母版 assembled 前后 9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297，modules 前后 17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399。参考片前后 2bcd92ac3923ec8585099c152d9ae6d2967934519b8fdefaa20bcc72b65fa79f。
- 输出 F781–1525，745 帧，720×900，30 fps，H.264 / yuv420p，无音轨。显示 PTS 从 0 到 24.800 秒，视频流排他终点为 745/30 秒。原片最后一个战场帧为 F1454，F1455 硬切宣传棚。
- F781 的 4441 个实例世界变换相同。原有对象、661 个动画动作的既有通道、交接实例、镜头标记签名一致。相机和小队每帧、巨怪与片尾事件实测相同。小队人数依次为 7、5、2、0。
- 全 745 帧检查 2,114,708 个在场实例样本，中心越过最靠来怪侧队员的次数为 0。完整身体对队伍中心横线的最小余量为 0.0172 m。团灭后沿用最后在场位置。
- 举例：实例 3379 在 F878 受击，F883 离场，局部前沿后移 1.146 m。共 2313 个实例按既有命中时序消失。2128 个后排实例共 1,432,144 个连续帧段，停步 0、倒退 0；各帧后排位移中位数最低 0.0400 m/帧。
- F1261 按正面、左翼、右翼计，最近个体距队员分别为 1.22、0.92、1.09 m。可见灰阶画面与局部俯视按同刻配对，四镜动线图另附。
- 胶囊对墙、门、家具等启用网格的逐帧 BVH 检查：hits=0，horde_wall_hits=0。最小余量 0.081446 m，F781，尸潮实例[1676] 对 K2_L3_道路护栏_-2_22.23。材质图像贴图节点 0，彩色材质 0。
- 可见 ffplay 静音 1.0× 全段，745 帧按序显示，墙钟 25.077 秒，360×450 窗口采集 8 次。

## 软注与待验证

- 围攻统计用 F781 实测的邻近距离作对照。674 个战场帧内，正面、左、右在此距离内暂时无个体的帧数分别为 0、11、3。最近距离与 RG4 同刻数据见 encircle_per_frame.csv。
- S10 失败面板遮挡中央区域，因此同时提供局部俯视。31.8 mm 为既有反推，C18 无走路 action。真机观看观感及创意定稿留给人工验收。

## 证据路径与 SHA256

- 26 秒至片尾灰模成片  C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg5\out\K2_007A01_v0_rg5_S07-S10.mp4  1ae0c81c49ce490292222dac9311103a9bf8936ecbae2a7bb528a9d2f4c9d6a9

- 可编辑工作工程  C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg5\work\K2_007A01_rerender_rg5.blend  a608ae64e2d1911f31e26c4a669ea439a16cc44a73ec3740a071033fe38073da

- 14 项输入开工锁  C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg5\qa\input_locks_before.json  6458a88b1a58117dd852a01d7458b96db71b44debc75b8e44c558dbb3f5397d2

- 14 项输入收尾锁  C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg5\qa\input_locks_after.json  d6f7e5fb6a307a39665bca397164dce1ae46d57cff7bbf6b39d44e56d37712d0

- 母版和参考开工 SHA  C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg5\qa\base_sha_before.json  cf9a520949419e503d378e4aea2ac5d6e1c73744df3dbfc181e228cc2dd4dabb

- 母版和参考收尾 SHA  C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg5\qa\base_sha_after.json  ab347530f57a8513f428ce14ecb3f959768eb7554b81136139057d5aaf261db0

- 工作副本和依赖初始 SHA  C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg5\qa\src_copy_sha_before.json  f4188488a4067563d1d56e9d49c1a5d86dbbd486708b5ab0953c8944428c8af0

- 历史交付目录只读检查  C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg5\qa\frozen_path_integrity.json  e156f73cab9f24845c430a84c0211900d0ab3600bd32f3f37308b8849cb02f30

- RG4 原始副本冻结签名  C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg5\qa\frozen_baseline.json  67f0cecae8d2f452473ef902c4002ca3b7bf3de01a4336e1cb1a49b611413555

- RG5 冻结签名  C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg5\qa\frozen_current.json  67f0cecae8d2f452473ef902c4002ca3b7bf3de01a4336e1cb1a49b611413555

- 灰阶及 ImageTexture 审计  C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg5\qa\grey_materials.json  d2fee457ce4f13621702f43d4439c1c9492409f52fa0707fd06345ea0dedb7ce

- 逐帧相机及切点  C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg5\qa\camera_vs_l4.json  336d879b4f9ebda8c60d21baaeab919da7173c0b803db9c080e3752a5136ca31

- 逐帧队员、脚圈及倒地  C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg5\qa\squad_vs_l4.json  9d9eccb62490125c1905ea3d594a56e4cb5dc9acae84b7f14ad9202c8f543907

- 巨怪与片尾事件  C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg5\qa\boss_cta_vs_l4.json  c4766f4c236385406aa145a54140b667b0041ebc05a1c997cf62d6b796e82d55

- 各镜机位实测对照  C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg5\qa\camera_comparison.json  e39f7ac229889670c05b9214be3efeca2d62d03d76bddd7dae00101da6c98192

- 逐帧胶囊对 BVH 汇总  C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg5\qa\K2_007A01_rg5_collision_summary.json  b5ff68d048486a3cac2b30ce1a6c8f837607849b59f486cdefbe64dbd3da1afc

- 活体道路越线及身体包络统计  C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg5\qa\horde_no_overtake_stats.json  8aac690770a5ef5497e23fbd5c1a81a762c782db16455675ffb6832be2451956

- 各镜围攻视觉审阅  C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg5\qa\horde_encircle_review.json  5dce3323aa9748139a93e288861cb481fd395b31839fc6dae5c0e0da320d37fa

- 前排受击与消失事件  C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg5\qa\horde_front_elim_events.json  b0b55b95039b07a69f0781c61391d934c8a69b0092d04794dbb0c27a4c1ad3e7

- 后排持续推进统计  C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg5\qa\horde_rear_advance_stats.json  83471a68862dd6ebb366054e6e5d7f89c0fcba8774c75921a8e1a417dc1fba01

- 按距离分组的后排路向位移  C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg5\qa\rear_pressure_profile.json  e26d39b2e02fcfcb1019a6152264fa8c301ba16f32e8c4a96584df0ef9e32a87

- 正面与侧翼逐镜统计  C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg5\qa\encircle_measured.json  657886b19ae2c66fe84eb4dbcd60e6ae3b32e558d971ad06eee0cbfce13cca10

- 灰模个体几何尺寸  C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg5\qa\rig_dimensions.json  4dee8b64018d96c02b43b2497857bd3d1520f6410ecac361c30421e18b7c25a8

- 视频流规格  C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg5\qa\ffprobe.json  e84517766961298d31535a4d6577d81928770d93246bd9840359b9af08c05201

- 745 个显示时间戳  C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg5\qa\video_timing.json  881941fef32d18fe243cf7d1a39901a1f7bddea84858aa4a9f2cedfcc377deee

- G5 三项审阅  C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg5\qa\greybox_review.json  d5c4eaf8fc701ab514aec032dc88ab4428c3255dba6ea8d0704b588a848ee0c5

- 可见静音全速回放  C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg5\qa\g5_playback.json  138f6349bebab07e90371eabd640f474c3061c40fb8e4dc94088c5855c576dce

- 屏幕捕获与成片逐样本配对  C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg5\qa\playback_pixel_match.json  94de34071b587f339793b3df1bf2eed03749b743ee075c18a0a02980f7c6b26e

- 原参考片、RG4 与 RG5 解码帧来源  C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg5\qa\comparison_sources.json  1ab1f9d274ef202b0abf9200692e52d551027bf40f9e95a9923d85e7fbf978e3

- 编码前独立校验  C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg5\qa\pre_encode_gate.json  64769e4a5ef6f08b5faca31e296b6d496dfe3cfb85363bd20bba34196b189686

- 本 W 宿主回环监听  C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg5\qa\mcp_listen_check.json  fde048f6c9920b82459e644ce8ff577ec57c5d8e42d6fe392bdc77a483741d4a

- 终片可见画面记录  C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg5\qa\g5_visual_observations.json  fa1b5274895bd3f41acc80564b475fe17d34892fe349e81ed87f0a79a9f75c9d

- 碰撞逐帧明细  C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg5\qa\K2_007A01_rg5_collision_per_frame.csv  e9cc5fcdd6506bc68b4263fb62ec1e643e867280e57ca7fe3383d05ae4ab6af9

- 尸潮逐帧明细  C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg5\qa\horde_per_frame.csv  e4ff5eab470a548b2946ce35400491529cd5aa7d553243e0f5e3e7a2f0426293

- 4441 个个体明细  C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg5\qa\horde_per_object.csv  c76fb0a42a816705ada677f4ac02f749463d6378587347f4a7ec19c90b3d4580

- 战场 674 帧三侧最近距离  C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg5\qa\encircle_per_frame.csv  db63bed7bea8440b07b3744f6de53cdd4e9cfb1325888d662c8177116aa30af1

- 依赖图逐实例采样  C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg5\qa\horde_instances.npz  b22f46ad1c3891c7177945b5ededa3de5e9df2974e325e0170774b4778a0a0fa

- 当前会话头原始字段  C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg5\qa\session_header.txt  e6886d950cdc1be39303a0e0cf75fb7722001ba198582ae4ac496bb08a23e5b8

- 终片关键帧联系表  C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg5\qa\keyframe_contact.png  9294437eda09af4ffa34c2e8a5a2e62a418cefa4218f00e5ab07f3ce8fd5f8b5

- 360×450 可见回放联系表  C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg5\qa\playback_contact.png  a381ed23837a7744bc5dbcace1486b31327c56b519bca416377d3095e6ea0471

- RG4 与 RG5 同刻四镜围攻  C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg5\qa\encircle_contact.png  69dd8ead4a9b17a63539522e5d84e976de32ebe09beff94cbe4ea9a39d5b76ea

- 解码帧前排消灭对照  C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg5\qa\front_elim_visual.png  25cf4554191c1303cc1598e639902b4e695cb40fc302717ec0202382afb092d7

- 解码帧后排前压对照  C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg5\qa\rear_advance_visual.png  8706ae0ca94fc1039ceff1cf7d29f6f7b1a931e427fd20521d36e0e12e30cfb4

- 过门前消灭证据  C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg5\qa\preview_front.png  aaacd385931dee282079365e9212a08e6884860b09795e729a66e18bbc0ba4f3

- 过门前前压证据  C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg5\qa\preview_rear.png  37b0ec5a90759e5f63f4b2b69a1ad65c15c12ab1abc90af5360ad431a630705f

- S07 俯视动线  C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg5\out\K2_007A01_rg5_top_S07.png  3a8faa8844840d60b176b1b984d08e3f2bd7f81be8fdc6b5fb410b0c25bb789e

- S08 俯视动线  C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg5\out\K2_007A01_rg5_top_S08.png  85c916e0e198b496da468f6fb555e491693739f1bd2f6e2cc0649ecc910c96f8

- S09 俯视动线  C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg5\out\K2_007A01_rg5_top_S09.png  90b4497cca141ecfb3c8ccaa24ab8b0e86af2aac7134edb6afd91c008c2f3692

- S10 俯视动线  C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg5\out\K2_007A01_rg5_top_S10.png  b1dd44250c6aaf50e73c29dbae0116f37eab97406c8180caf450d6fb6fea8e5c

- overview 俯视动线  C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg5\out\K2_007A01_rg5_top_overview.png  8e88320b8dbf83d69079fffef9e8b118043b32bd12a60a6ce0aee41420e5b584

- 同刻对照 K2_007A01_rg5_S07_sidebyside  C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg5\out\compare\K2_007A01_rg5_S07_sidebyside.png  f51531933844f1e21ca73e521394e2b8699d91c3407558c11222bd4ecb3b4662

- 同刻对照 K2_007A01_rg5_S08_sidebyside  C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg5\out\compare\K2_007A01_rg5_S08_sidebyside.png  b28179ca56d78501c9828cb9d79a999f2984b44dcac5ed35d37ca8d4460f992b

- 同刻对照 K2_007A01_rg5_S09_sidebyside  C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg5\out\compare\K2_007A01_rg5_S09_sidebyside.png  870bc9a9c9a3f5167238ad10e03b07491fdbd450eababf8882ca6286cb745732

- 同刻对照 K2_007A01_rg5_S10_sidebyside  C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg5\out\compare\K2_007A01_rg5_S10_sidebyside.png  8e08a39517a55ac708364f0ad0423361416ec9dd822fef79d356a63634bf76e5

- 同刻对照 RG4_RG5_S07_encircle_F834  C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg5\out\compare\RG4_RG5_S07_encircle_F834.png  bc8aece4f4d1e75f233979cd9094049091f04e0d1974d7407cfe16c3c69f8d25

- 同刻对照 RG4_RG5_S08_encircle_F1051  C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg5\out\compare\RG4_RG5_S08_encircle_F1051.png  ad1cba4908978d6c8871f6812c827f8564962ddbbde0725350f577db130ab74c

- 同刻对照 RG4_RG5_S09_encircle_F1261  C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg5\out\compare\RG4_RG5_S09_encircle_F1261.png  386368474fdb37f621da5c0b23741dc46858597ee74d23d3cbcd30f41d6ead3a

- 同刻对照 RG4_RG5_S10_encircle_F1454  C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg5\out\compare\RG4_RG5_S10_encircle_F1454.png  04b278c988a9eece2ee09b03d71cc8ff25f424e733c9d516e4bf0d5b38b8aece

- 可见回放解码帧 10  C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg5\qa\playback\ffplay_010.png  f2ff8b10fb719b05deac9371ab34a7c2ec92594c5950d80e99df9a7910ce26a0

- 可见回放解码帧 140  C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg5\qa\playback\ffplay_140.png  951d01b84352b85a79b6a78dbc6e497bb25882dea20f0ed7def7dd91a9ced282

- 可见回放解码帧 300  C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg5\qa\playback\ffplay_300.png  cd87812eb00467526142ce72533c8b8ee38d86165cdc76dc0df462507db9f6e6

- 可见回放解码帧 401  C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg5\qa\playback\ffplay_401.png  b843113d6543c88f3d5b84a72764202f2b967d33c271aa217d0dcdb450b62131

- 可见回放解码帧 511  C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg5\qa\playback\ffplay_511.png  8aa73c577c66edca0c4a79c1ecbf89e502cfb7f62fea608c10b8667e23f2ddf9

- 可见回放解码帧 650  C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg5\qa\playback\ffplay_650.png  1635fa25c5e7dca6ea03531d797389c143ec4cb4ad15329711186539455fd56e

- 可见回放解码帧 700  C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg5\qa\playback\ffplay_700.png  72f8edb3932e7f2be087f9ca823761c2d190843aadebce0a787c74cecb0676c8

- 可见回放解码帧 742  C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg5\qa\playback\ffplay_742.png  ea5dfc1d067a44cb04403642e411242f19d188a4829660c260d3116c9854b846

- 完整静音播放解码记录  C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg5\logs\ffplay.log  94f5ce891b348e3b10c61fc0e9f72e8b0e80808c6367555e6a9bb8b5c51350e4

- RG5 验收入口  C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg5\_runner\validate_rg5.ps1  d73df2406d743c84549463e315a88ab747db263f084139033b7ea2d0576d186f

- RG5 独立语义核验  C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg5\_runner\rg5_semantics.py  218c5675a44433b1211acb191da49b1b5a7074a82c1f784e8fd5af0b84c58801

- 本轮尸潮动线实现  C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg5\work\shape_advance.py  8dcdde464cc8298179f5123a2ab1e18e58080dd7d0f4cefe48e1704b8c41f6fa

