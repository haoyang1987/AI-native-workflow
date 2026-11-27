# K2_007A01 · RG3 灰模交付
本阶段自检 PASS，failures=0。交付范围为 S07–S10。外层 runner 在会话退出时执行独立收口；最终结果见本目录 EXIT_RG3.runner_gate.json。

## 实测事实

- 会话 `01a1f1ad-d647-76c0-8e51-7bcd72cb1f9f`，本次 runner PID 53220。HEADER_OK 时间为 2026-11-19T10:42:03+08:00。运行档位为 gpt-6.2-astra / ultra，runner 启动配置为 default。
- 视频 `out/K2_007A01_v0_rg3_S07-S10.mp4`，SHA256 `6b82433e9657af6ef0b179dca0fe8d8c8447026b428706000cc4688d439f1cca`。全局第 781–1525 帧，共 745 帧。ffprobe 实测 720×900、H.264、yuv420p、30 fps、1 路视频、0 路音频。视频 PTS 从 0 开始，流长为 745/30 秒，全局末样本为 50.800 秒，排他终点为 50.833333333 秒。
- 可编辑工程 `work/K2_007A01_rerender_rg3.blend`，SHA256 `96adceda99eb0040d872922494cd3598e94bfc32e6e3d7fb9626bacadba08b48`。r3 工程及八个依赖先复制到本工作区，再启动本地 Blender 5.2.4 LTS host。初始工程 SHA256 为 `1027834c53a5ba7c5d2ae64a6d74bf83c9d2ceedb84f0bb31b034f63cca0fcb1`。
- 输入锁涵盖 33 项，开工与收尾全量一致。母版 assembled 前后均为 `9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297`，modules 前后均为 `17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399`，参考片前后均为 `2bcd92ac3923ec8585099c152d9ae6d2967934519b8fdefaa20bcc72b65fa79f`。
- 第 781 帧与 L4 计划的相机位置、欧拉角和焦距差均为 0。全段均为 PERSP，战场持续至 1454，1455 硬切宣传棚，全段共一次切镜。
- 脚圈在 1083 / 1175 / 1393 帧扣减，人数 7 → 5 → 2 → 0。右侧两人、左侧三人、最后两人分别于 1089 / 1181 / 1401 帧倒地落定。前两组分别在 1121、1212 帧隐藏。
- 复用四组 Boss 动作。第 1242 / 1245 / 1305 / 1310 / 1321 帧读取到 6547 / 6858 / 14918 / 15473 / 14379，条宽同步先升后降。1390 末击，1427 起显示失败面板，1455 切车手。1492 / 1508 帧两行标志依次起显，1513 起两枚徽标入画，1517 达全尺寸。
- 沿用 r3 人物与镜头动画，补上存活队员枪口灰锚和第二动作组短落点。材质扫描共 21 种，Image Texture 节点 0，彩色材质 0。
- 碰撞覆盖全部 745 帧，hits=0，horde_wall_hits=0。每帧检查 4441 个尸潮实例，共 3308545 实例帧；63 个启用实体参与检查，停用候选 204 个已具名。最小净空 0.081445774 米，第 781 帧，尸潮实例[1676] 与 `K2_L3_道路护栏_-2_22.23`。
- G5 静音播放、小屏、关键帧联系表三项通过。ffplay 可见窗口 360×450，1.0 倍无跳播，顺序记录 745 帧，墙钟 29.283 秒。审阅覆盖实播窗口截图、14 个关键帧以及 1454 / 1455 切镜双侧。

## 分镜对照

| 分镜与取样帧 | 相机位置（米） | 焦距 | 与参考片的可见偏差 |
|---|---|---:|---|
| S07 · 931 | 2.064, 29.400, 8.980 | 31.8 mm | 参考中的横道位于队列下方。灰模横道已经到达队员脚下，近景命中特效较淡，敌群排布也更规整。 |
| S08 · 1051 | 1.485, 29.400, 8.980 | 31.8 mm | 横扫与横排仍可辨。灰模弧带由两条细边界勾出，参考里的宽扫带与路面残迹更醒目。 |
| S09 · 1291 | 5.017, 29.400, 8.980 | 31.8 mm | 两名幸存者与回血环带可辨。灰模两人之间的间距更大，螺带中可见躯干，参考的旋涡遮挡更密。 |
| S10 · 1519 | 302.550, 295.800, 1.860 | 54.0 mm | 相同帧切入宣传棚。灰模首个宣传帧的摩托轮廓已清楚，参考首帧带有明显运动模糊。末段双行标志和两个徽标沿用灰模版位。 |

## 假设与待验证

- 31.8 mm 为获批的战场机位反推值。参考实拍或引擎原始内参未知。胶囊包覆几何所得净空是保守下界。
- 四组是按画面划分的动作段。官方技能数量与是否永久变异仍待验证。四个 C18 源文件均无随附 Action，队员使用现有网格姿态与位移动画。
- 已有软注保留。路缘残留、局部遮挡与偏淡的小字依旧可见。S07 横道位置、S09 幸存者间距与宣传首帧动感等偏差详见分镜表。
- 本轮止于 G5。外层 runner 独立收口与父端抽查由原流程承接。

## 文件与 SHA256

以下路径相对于本工作区。STATUS 本身的 SHA256 记录在 EXIT 中。

| 用途 | 路径 | SHA256 |
|---|---|---|
| RG3 H.264 成片 | `out/K2_007A01_v0_rg3_S07-S10.mp4` | `6b82433e9657af6ef0b179dca0fe8d8c8447026b428706000cc4688d439f1cca` |
| RG3 可编辑 Blender 工作副本 | `work/K2_007A01_rerender_rg3.blend` | `96adceda99eb0040d872922494cd3598e94bfc32e6e3d7fb9626bacadba08b48` |
| 33 项输入开工校验 | `qa/input_locks_before.json` | `99f14ebde228ac0eadd45856e8aae5299a46d775de692e0818c6aa2821c11536` |
| 33 项输入收尾校验 | `qa/input_locks_after.json` | `b58c5c42ff12c6bbd2b9435b397bcb004b465c5360624a4d55005c70a841ca78` |
| 母版与参考片开工 SHA | `qa/base_sha_before.json` | `93d0575160d369d86c9a3ba7613fd473ce797839a98cd71e8557927fb42bd227` |
| 母版与参考片收尾 SHA | `qa/base_sha_after.json` | `11ea8a59ce9c713148f772c612b3623022a298bf195049ee13cd664068303d51` |
| 初次复制的工程与依赖 | `qa/src_copy_sha_before.json` | `dff7e2318ccb6417fa4c38827cf4de33a7eccdfb62ca2d0963072cffc827d688` |
| C18 资产与动作盘点 | `qa/c18_inventory.json` | `a21a3dd958d96f1793bcbdacea499ef54a7989a951c9638b50f318ee2d7c0aa4` |
| 全场景材质检查 | `qa/grey_materials.json` | `d2fee457ce4f13621702f43d4439c1c9492409f52fa0707fd06345ea0dedb7ce` |
| 成片实测规格 | `qa/ffprobe.json` | `bd5fd3434d645a8524651c7aaa4f88a7c566e28c74ac8045aa8ac3251523c418` |
| 逐帧相机与衔接切点 | `qa/camera_vs_l4.json` | `336d879b4f9ebda8c60d21baaeab919da7173c0b803db9c080e3752a5136ca31` |
| 逐帧人数、脚圈、倒地及隐藏 | `qa/squad_vs_l4.json` | `9d9eccb62490125c1905ea3d594a56e4cb5dc9acae84b7f14ad9202c8f543907` |
| Boss 动作、血条、失败与宣传锚点 | `qa/boss_cta_vs_l4.json` | `c4766f4c236385406aa145a54140b667b0041ebc05a1c997cf62d6b796e82d55` |
| BVH 最小净空与具名障碍 | `qa/K2_007A01_rg3_collision_summary.json` | `4d6d4449e2200fc156a74290cd9c9fe02fdfb27bc065789b8310a11bf8b94870` |
| 745 帧碰撞明细 | `qa/K2_007A01_rg3_collision_per_frame.csv` | `cdcd117b96e5d96281b09c667c977026fe2ce8dbd774baa6c8ced663820ea665` |
| 世界坐标动线取样 | `qa/motion_geometry.json` | `1c8725cfe6a362dfe2b82db9b3f937ff64f772c77da2a006715420663d85d99f` |
| 俯视图的实体投影 | `qa/obstacle_plan_meshes.json` | `b2a6ab3e69d5fe32c4de48f135ea6f642b7584953ed1a40e8734f330d085763e` |
| 四镜参数与实测偏差表 | `qa/camera_comparison.json` | `148bd6311eeab91fdba203bff11e303c6512fc54d0f1acc71c0d7211745b108f` |
| G5 三项观察 | `qa/greybox_review.json` | `ca5e38f128dbe59fd0a5d1a840214631bdce57c6431432164227a0d760a62fd7` |
| 可见静音全速播放 | `qa/g5_playback.json` | `3cc3f95f84bcdbf712a53cab3e5331fe465f2d0d06b34612ea708e7298770ccf` |
| 渲染前置关键帧审阅 | `qa/keyframe_contact.png` | `5c4a09dfb1ac8051a0ef2b67947c160a5abebe3d06e3d14749d5a63353ce62b6` |
| 四镜与切点参考对照 | `qa/compare_contact.png` | `d39e2ecf8fa91701e55084fe01b8823ee067992ceb5c286f36d87b85a6de1eb4` |
| 小屏实际播放窗口截取 | `qa/playback_contact.png` | `e38ebfb65ecbfc9bbf8d7cb42d8d337752a7ce7b36402fbb4ee6f9b9b3ee68f4` |
| 本会话重写的上游计划或参考测量 | `qa/camera_plan.json` | `29854b7c7bc6cfa819f0b6cd2f28c5bf534ee96e55b2b51822db16b4dd8ce0a1` |
| 本会话重写的上游计划或参考测量 | `qa/squad_timeline_26-end.json` | `44517bdbe3dc9c7577d4b5c0268cdfd82cec71ee7959e82e26a856eedc17b202` |
| 本会话重写的上游计划或参考测量 | `qa/boss_cta_plan.json` | `54d19c2e59ab10201071636c4f9ddab20796ed40ccf59fe1561fc37476670941` |
| 本会话重写的上游计划或参考测量 | `qa/ref_timeline_26-end.json` | `640d45486b15fa1424502d2d17f8015f17816c885f7336b9bb7770be6872df1f` |
| 本会话重写的上游计划或参考测量 | `qa/ref_contact_26-end.png` | `b2ad55e17be7c9c0d2a319512ce8fcdfc897a3ff6ee52811ef140bb95f0ede18` |
| S07 俯视动线 | `out/K2_007A01_rg3_top_S07.png` | `32cf01d05aee12b9424e81e9c15eb58edd319450bd1360b1d8a6ffd1deb1270e` |
| S08 俯视动线 | `out/K2_007A01_rg3_top_S08.png` | `28198e14f50e9446e38d1ade9e95fe54b31db6af98a47f8217df24d5de99486d` |
| S09 俯视动线 | `out/K2_007A01_rg3_top_S09.png` | `1063fb8df353a67d8e1dc336fae402869306f703adf8dc4d9c6a642cc60e3866` |
| S10 俯视动线 | `out/K2_007A01_rg3_top_S10.png` | `df01045b056fb45d4e00f38a116374e8ca1bb57ad9327b3bfbde3e56f133ea79` |
| overview 俯视动线 | `out/K2_007A01_rg3_top_overview.png` | `3adce762a9513beb836cc2cc52237e89f98ea6baabd56b35ff97c9f8d9247001` |
| S07 同刻参考与成片 | `out/compare/K2_007A01_rg3_S07_sidebyside.png` | `720ae8e359213072cbaa90650c01c73e4ead8235d69e8dc71bc49b0372cbc947` |
| S08 同刻参考与成片 | `out/compare/K2_007A01_rg3_S08_sidebyside.png` | `815bcff18cfe620edd3835a2775ee35f8bb0660418b26203c0a0cd08e520bb69` |
| S09 同刻参考与成片 | `out/compare/K2_007A01_rg3_S09_sidebyside.png` | `ae24f87db73a4bdfd839ef7022ea4d0785ee1fb64aa9748baf7fa4d0a662a267` |
| S10 同刻参考与成片 | `out/compare/K2_007A01_rg3_S10_sidebyside.png` | `bf3577993e8fcbd32f14caf395f2a1be05c0e75a86606b8cdda61f10b6986086` |
| 切镜两侧同刻对照 | `out/compare/cut_1454.png` | `449e5bfd1d8bf1a9bc4e0adf4454e889b4cbbdcf268842143d9c933b7a189086` |
| 切镜两侧同刻对照 | `out/compare/cut_1455.png` | `856f70665f8f7a3123ac43ec8cdb120cbd96b9f018cb5be732bcf0a25d2936d2` |
| 可见小屏播放窗口 | `qa/playback/ffplay_010.png` | `f85b8f95ec2cd2515595cf996f425addbec92112a269bbc22975ce86caa61e25` |
| 可见小屏播放窗口 | `qa/playback/ffplay_140.png` | `9a0ed110e07948af528d08ead31930e3f76690338d61be7ceafbce5c16383530` |
| 可见小屏播放窗口 | `qa/playback/ffplay_300.png` | `233c4d0d7037dc200e4f472f5f429a207010cc27da96a6cca5c644c89cf6854d` |
| 可见小屏播放窗口 | `qa/playback/ffplay_401.png` | `2d9d4080cf15f074da5af3ae544b8cad6bdffdeae5e1eb79037b8e361ec96217` |
| 可见小屏播放窗口 | `qa/playback/ffplay_511.png` | `b8a089cafaaa5a46d05970818d038f97396500a0840ad2fdcf729f879e25fc58` |
| 可见小屏播放窗口 | `qa/playback/ffplay_650.png` | `2294cb831267e4d0168e9ad4068a58788d99277e2d3b0aa5bef7825755847738` |
| 可见小屏播放窗口 | `qa/playback/ffplay_700.png` | `3216976332a6d66d7946912fa01c07f08a6e7647c606e6120cd11ac722cff308` |
| 可见小屏播放窗口 | `qa/playback/ffplay_742.png` | `6fb43bcbf6038a92710082c08482ed61a239b7cd184c8bc984433b2f5f455a7c` |
| ffplay 顺序解码现场记录 | `logs/ffplay.log` | `243060e42cf097ad85b8b370a6bd77bdc4d7bc0381e5eda638fd066570aa70b8` |
| 会话 HEADER | `logs/HEADER_RG3.txt` | `1c772e348df5319531e934b3d58de87fab9d7d04f00690a694c7cca06688fcf8` |
| RG3 专用验证器 | `_runner/validate_rg3.ps1` | `1ff7537040e5e80d3b98dad51e4f11e520ed1ec75ca6fce5eae79bb51d928312` |
| RG3 实现或证据生成脚本 | `work/prepare_rg3.py` | `e8b93d01aab875480d7bd32a22adab22ccc2e73bed3932353961f9b5a123263a` |
| RG3 实现或证据生成脚本 | `work/audit_scene.py` | `c1ae37e14e6ad7f885e88773fc7c0f9f4a09b8d102edf383005acd4350a64fce` |
| RG3 实现或证据生成脚本 | `work/render_rg3.py` | `5eb99f56168219cabf94992c4ad68707e86a34a3298ce4b7d3cad8b99f60e608` |
| RG3 实现或证据生成脚本 | `work/plot_routes.py` | `d5b22a4d4fca0e35b5ec5b1072d4dba6073cddf7d680144ce5017727c338e43e` |
| RG3 实现或证据生成脚本 | `work/compare_frames.py` | `b2cd710eedb5e5f61e51ed81338a7361e4ba2c30a77519f88ab1fbeabeaa8d80` |
| RG3 实现或证据生成脚本 | `work/play_g5.py` | `fe44a1ab4b1263ab1bc88a193504b3a3facdc0be01e597e52db62f4add250ad4` |
| RG3 实现或证据生成脚本 | `work/finish_rg3.py` | `c0420fe30b30c768c2011652d92ddbcc7d01e7e41937d6b2496dfd8b787adaaf` |
