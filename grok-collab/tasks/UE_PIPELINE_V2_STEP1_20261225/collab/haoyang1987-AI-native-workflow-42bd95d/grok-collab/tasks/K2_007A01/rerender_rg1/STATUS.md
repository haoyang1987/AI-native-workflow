结论：PASS。

会话：`01a1cee6-5aa6-7d22-9cfb-79363352b744`。阶段：RG1，仅参考时间 0–16 秒，S01–S04。

## 本轮事实

媒体实测规格：`{"codec":"h264","duration_s":16.0,"frames":480.0,"fps":30.0,"width":720,"height":900,"audio_streams":0}`。四段对应 S01 0–4秒、S02 4–8秒、S03 8–12秒、S04 12–16秒；本轮不含16秒后的渲染。

视觉事实：第20、410帧的非实体门板锚点短暂遮挡部分队员，联系表保留真实画面；360×450小屏下门、武器文字偏淡，仅按占位锚点使用。

碰撞记录检查帧数 `480`；`hits=0`，`horde_wall_hits=0`；净空保守下界 `min_clearance_m=1.4552160312319984e-06`，小队 `2.2587442420030897`，尸潮 `1.4552160312319984e-06`。这些数值是算法证明的保守下界，不能表述为实际几何最小距离。

本段实际障碍范围为8个路缘和14个护栏，共22项。道路内墙、实体门、家具沿用L3移除；路外街区在工作副本中隐藏。非实体玩法锚点及可行走地面排除，名单与胶囊包络依据见 collision_scope.json 和 geometry_proofs.json。

镜头与 L3 的最大差值：`{"max_location_delta_m":0.0,"max_rotation_delta_deg":0.0,"max_lens_delta_mm":0.0}`。

| 分镜/采样 | 帧 | 位置差向量（米） | 旋转差向量（弧度） | 焦距差（毫米） |
|---|---:|---|---|---:|
| S01/开始 | 1 | `[0.0,0.0,0.0]` | `[0.0,0.0,0.0]` | 0.0 |
| S01/同期静帧 | 61 | `[0.0,0.0,0.0]` | `[0.0,0.0,0.0]` | 0.0 |
| S01/结束 | 121 | `[0.0,0.0,0.0]` | `[0.0,0.0,0.0]` | 0.0 |
| S02/开始 | 121 | `[0.0,0.0,0.0]` | `[0.0,0.0,0.0]` | 0.0 |
| S02/同期静帧 | 181 | `[0.0,0.0,0.0]` | `[0.0,0.0,0.0]` | 0.0 |
| S02/结束 | 241 | `[0.0,0.0,0.0]` | `[0.0,0.0,0.0]` | 0.0 |
| S03/开始 | 241 | `[0.0,0.0,0.0]` | `[0.0,0.0,0.0]` | 0.0 |
| S03/同期静帧 | 301 | `[0.0,0.0,0.0]` | `[0.0,0.0,0.0]` | 0.0 |
| S03/结束 | 361 | `[0.0,0.0,0.0]` | `[0.0,0.0,0.0]` | 0.0 |
| S04/开始 | 361 | `[0.0,0.0,0.0]` | `[0.0,0.0,0.0]` | 0.0 |
| S04/同期静帧 | 421 | `[0.0,0.0,0.0]` | `[0.0,0.0,0.0]` | 0.0 |
| S04/结束 | 481 | `[0.0,0.0,0.0]` | `[0.0,0.0,0.0]` | 0.0 |

16.000秒、第481帧的接续相机完整数值如下；包含位置、旋转、焦距、传感器和偏移：

```json
{
  "session": "01a1cee6-5aa6-7d22-9cfb-79363352b744",
  "stage": "RG1",
  "frame": 481,
  "time_s": 16.0,
  "object": "K2_L3_纵向连续透视",
  "location": [
    24.309999465942383,
    29.399999618530273,
    8.979999542236328
  ],
  "rotation_euler_rad": [
    0.7853982448577881,
    3.893860878179112e-08,
    1.5707964897155762
  ],
  "lens_mm": 31.799999237060547,
  "sensor_width_mm": 36.0,
  "sensor_height_mm": 24.0,
  "sensor_fit": "HORIZONTAL",
  "shift_x": 0.0,
  "shift_y": 0.0,
  "type": "PERSP"
}
```

人数实际变化：`[{"frame":1,"time_s":0.0,"count":1},{"frame":21,"time_s":0.6666666666666666,"count":2},{"frame":411,"time_s":13.666666666666666,"count":4}]`；L3变化：`[{"frame":1,"time_s":0,"count":1},{"frame":21,"time_s":0.6666666666666666,"count":2},{"frame":411,"time_s":13.666666666666666,"count":4}]`；对照一致：`true`。0.65秒与13.65秒是语义拍点，沿用L3量化至第21帧与第411帧，即0.666667秒与13.666667秒；本段为1→2→4人，21.65秒的再增3人属于后续阶段。

尸潮动画：现有C18骷髅网格整体位移加轻微起伏；各实例独立速度、朝向和步幅相位；抵近前沿后短距缩小回收，在远端重新进入。 数据记录的实例总数为 `4441`，此值不是屏内同时可见人数。相对推进速度范围 `[2.25,2.65]` 米/秒，起伏范围 `[0,0.048]` 米，前沿间距参数 `[1.35,2.3]` 米。位置、朝向、速度及步幅相位按实例打散；近端缩小回收、远端重新进入的行为如实保留在动画记录中。

路外处理：实际改动记录共191项，其中隐藏街区物件189项，添加路外空地对象2项。记录的编辑范围为RG1工作副本；相机是否改动记录为 `false`。源目录保持情况以本页SHA及只读目录核验结果为准，最终观感以本轮同期对照和视觉审阅记录为准。

本轮已目视确认：建筑壳已去除，路外左侧仍有少量低矮路缘线条；未改相机。路外未完全清空，保留此软注。

材质实测记录：`{"image_texture_nodes":0,"image_texture_details":[],"non_grayscale_materials":0,"non_grayscale_details":[],"materials_inspected":15,"engine":"BLENDER_EEVEE"}`。

已记录ImageTexture节点数为0。已记录非灰阶材质数为0，材质均为灰阶。

驱动命名空间清理记录：`{"session":"01a1cee6-5aa6-7d22-9cfb-79363352b744","namespace_key":"k2_007_rg1","deleted":true,"present_after":false,"filepath":"C:\\Users\\Administrator\\k2_replica\\K2_007A01_rerender_rg1\\work\\K2_007A01_rerender_rg1.blend","background":true,"frame":480,"frame_end":480,"note":"本轮缓存键已删除；工作副本此前已保存，相机与动画驱动不依赖此缓存键。"}`。该记录用于核对本轮结束时 `bpy.app.driver_namespace['k2_007_rg1']` 的清除情况。

资产库命中：`CHR-0001_zhujiao_Rig.blend`、`CHR-0004_kulou01.blend`、`CHR-0005_kulou02.blend`、`CHR-0010_Model_basketball_leader_monster.blend`。

资产缺口：已查C18资产未发现可复用走路 action。本轮按授权使用现有骷髅代理的整体位移与轻微起伏，采用独立相位；未把它写成已复用骨骼走路动作。门、武器仍为L2占位锚点，UI/FX仅保留锚点，未登记到正式模块库。

G5记录：`{"performed":true,"wall_clock_sec":16.162808,"muted":true,"player":"ffplay","command":"C:\\Users\\Administrator\\AppData\\Local\\Microsoft\\WinGet\\Links\\ffplay.exe -loglevel info -stats -an -sn -volume 0 -sync video -noframedrop -vf showinfo -window_title \"K2 RG1 G5 实时静音回放\" -left 80 -top 70 -x 720 -y 900 C:\\Users\\Administrator\\k2_replica\\K2_007A01_rerender_rg1\\out\\K2_007A01_rg1_S01-S04.mp4"}`。开始与结束截图作为独立证据列在下表；视频探测、静帧和解码不替代此实时回放。

母版及源文件SHA：

| 文件身份 | 开工SHA256 | 收尾SHA256 |
|---|---|---|
| `mother_assembled` | `9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297` | `9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297` |
| `mother_modules` | `17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399` | `17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399` |
| `l3_work_blend` | `b1df2dc80afbc9f258bcf1e9b67711e6a72a4760cef4e8167e55a48ecc2a8fa5` | `b1df2dc80afbc9f258bcf1e9b67711e6a72a4760cef4e8167e55a48ecc2a8fa5` |
| `g1_film` | `182246d2c166a437b4adb8778a13d127475814cf6309ad90fcb2c65fce36168b` | `182246d2c166a437b4adb8778a13d127475814cf6309ad90fcb2c65fce36168b` |
| `g2_film` | `e5e4faeeab6788c8c8f955f401ca1744fc16908da9b5db922e08058ef2473d15` | `e5e4faeeab6788c8c8f955f401ca1744fc16908da9b5db922e08058ef2473d15` |

工作副本初始SHA256：`b1df2dc80afbc9f258bcf1e9b67711e6a72a4760cef4e8167e55a48ecc2a8fa5`；当前SHA256：`c7c796e05353c1f546da7c7b0acf9af71e917a8b01950e4e92f5620e2aa001d0`。只读目录元数据未变：`True`；会话开始后无新写：`True`。完整输入逐项SHA见 base_sha_before.json / base_sha_after.json。

## 假设

- 尸潮200–380的参考数量范围仍是假设，不冒充本轮实例数或屏内可见数。
- 31.8mm焦距、45°俯角、离路面8.8m是一组可行的单目反推解，不宣称它们是原片真实相机内参。

## 待验证与软注

- Jarvis及后续人工QC仍待执行；本轮未取得后续实验数据，不据此宣告投放或成片效果。
- L3历史软注：S03尸潮离小队略远于参考，S06略近，量测口径不同。它们不作RG1硬门；S06不属于本轮，未在此重新验证。
- 本轮停止于G5。RG2、16秒以后的内容、Seedance、拼接及K2_006A01均未启动。

## 交付路径与SHA256

下列SHA256均从实际文件计算。STATUS自身摘要只写入EXIT，避免自引用；逐帧图像摘要以frames_sha256.json清单承载。

| 证据 | 绝对路径 | SHA256 |
|---|---|---|
| 片段成片 | `C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\out\K2_007A01_rg1_S01-S04.mp4` | `8f3a4aed5adb31d9c5972aa3cee10f5039addd772a9e9e6db58efc6904b333bf` |
| 碰撞汇总 | `C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\qa\K2_007A01_rg1_collision_summary.json` | `49f57eede3fb150dd0ce55b0f2bdd19b7ffdf2c51ee19a90173cde96cee29934` |
| 逐帧碰撞表 | `C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\qa\K2_007A01_rg1_collision_per_frame.csv` | `8b4352598c96bc2f74d4c88bd7502ee969660ece99ed653adcd42e6eaca9c3ec` |
| 十六秒结束相机 | `C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\qa\camera_end_16s.json` | `ee238505b997b88ea3d413eb6186fb8f288010e918f0267c8e32572c6c97d135` |
| 镜头与L3对照 | `C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\qa\camera_vs_l3.json` | `40add21a70ef97b5de78242c185acd5a72aba52ae8ef7d7824bc0ca1588f5981` |
| 人数与L3对照 | `C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\qa\squad_vs_l3.json` | `6c61fe38fd90ffedb559cb9a218dfcde477615822b958f0ed0f7c36596f2999f` |
| S01俯视动线 | `C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\out\K2_007A01_rg1_top_S01.png` | `911529e8e472565936091803df92c9c711df1196fb2d8cbd3c3c8390077689e0` |
| S02俯视动线 | `C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\out\K2_007A01_rg1_top_S02.png` | `e765ea56222e128e03c85dbe5b183e741515d315162dfd57142ad8c201b0fa78` |
| S03俯视动线 | `C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\out\K2_007A01_rg1_top_S03.png` | `91a44939ce86e1e27d343aa7da84d454382fd29ff1af5d240d8cc463fa808056` |
| S04俯视动线 | `C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\out\K2_007A01_rg1_top_S04.png` | `0392dda095fed85f7f20f391c325c05df70a499fe4007b5799dd300bd8edf27e` |
| 俯视总览 | `C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\out\K2_007A01_rg1_top_overview.png` | `0f31539c89d8f841367a11f27a90de73277965a3503b48d5a10d568e596df605` |
| S01同期画面对照 | `C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\out\compare\K2_007A01_rg1_S01_sidebyside.png` | `4b02f17451ce3cd4eab3ad291b4704660452b23d59816228fd299e5071aca985` |
| S02同期画面对照 | `C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\out\compare\K2_007A01_rg1_S02_sidebyside.png` | `335696e00ddef7b937b6330630f6793dd92db4c953f7633ac4f62477d13ebc5f` |
| S03同期画面对照 | `C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\out\compare\K2_007A01_rg1_S03_sidebyside.png` | `c787dfc2cecbc8ed4751143d17b10bf0fdd7b020c1ea7612e789b96cc773020f` |
| S04同期画面对照 | `C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\out\compare\K2_007A01_rg1_S04_sidebyside.png` | `b3eb80f6474b2706f323a9f0de109b6593419d095790c0b9cc1e967bb0cc02ce` |
| 灰模审阅 | `C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\qa\greybox_review.json` | `19de56547e4a04200ac8555687486c7288b43b09be416161ec49f069fb42ac68` |
| 实时静音回放 | `C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\qa\g5_playback.json` | `9442e3014b8008182a894160e861bd91bb899e2016a8b9e4c25bde2cb6b90a4c` |
| 回放开始截图 | `C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\qa\g5_playback\start.png` | `75b08c5fa547e05f4b302dc4d9398bf499c503d76e3176489a95db57bd39ce77` |
| 回放结束截图 | `C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\qa\g5_playback\end.png` | `30ec1484f60f2d19c0147d49afd97917ebbd784ffcb31424266275403bb27c5c` |
| RG1工作副本 | `C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\work\K2_007A01_rerender_rg1.blend` | `c7c796e05353c1f546da7c7b0acf9af71e917a8b01950e4e92f5620e2aa001d0` |
| 源副本初始核验 | `C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\qa\src_copy_sha_before.json` | `b49b3acede1f78f27b6b4bd70a667a60feea477ae0c5b97fe7285937ddbfba5a` |
| 输入初始SHA | `C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\qa\base_sha_before.json` | `17898dbe2bfe51749776e435021a4a0b4a40d2ee7828b95f748c712949b58a12` |
| 输入收尾SHA | `C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\qa\base_sha_after.json` | `8ec969751a9d85aa9da8822189da51dfe9e8af3f4182eaaa6da66fe497c1d947` |
| 补充证据或脚本 | `C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\qa\fbx_action_inspection.json` | `038bb519879b841be35eeb18844e053373eeae1e0579d26deef285b3e983ad08` |
| 补充证据或脚本 | `C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\qa\material_checks.json` | `50a480872aa61a5cedfac6ab25aff1fddafb9ea04941bc2f2ab59708c3b118eb` |
| 补充证据或脚本 | `C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\qa\encode_rg1.py` | `635df5749bceed3d60b73a6dafe9212edd0ed4dbbc6080d28161b778e46e82c0` |
| 补充证据或脚本 | `C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\qa\encode_record.json` | `1659047f54288ea4f9e6a832f758097b28ca0ded2035b3c66228c986c9b71e20` |
| 补充证据或脚本 | `C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\qa\encode_stderr.log` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| 补充证据或脚本 | `C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\qa\make_motion_samples.py` | `a66f85edbbe8f3e79a19133329035f8c4cf788fb60ffbe63a71b842f6df3827e` |
| 补充证据或脚本 | `C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\qa\media_probe.json` | `0f5fd1ed3844b5e51f75b18831192dab6cde7d8f279e9f2a69a02606e7a81c22` |
| 补充证据或脚本 | `C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\qa\frames_sha256.json` | `ca6e490dd360a7f592b92c8229d367352402b339648b008bca2576ea190bbbee` |
| 补充证据或脚本 | `C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\qa\collision_scope.json` | `43b605e99cacd2399f059eb003d151a674dff8710c827174473c0416e4d34c34` |
| 补充证据或脚本 | `C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\qa\geometry_proofs.json` | `0912b6b07b18b4fac068fe6477a099a22158b518f9993696d993b23d682c5540` |
| 补充证据或脚本 | `C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\qa\asset_inspection.json` | `fc507fd00525ac5267d83f88ad2efb65571ae7036f9640bd6aa38dd2d84c8cd2` |
| 补充证据或脚本 | `C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\qa\rg1_edits.json` | `6be02067232552369208af773efa7c5159ab5090fb2fb47d9b3e1d44808d6412` |
| 补充证据或脚本 | `C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\qa\readonly_trees_before.json` | `70b9c7e3668dd05a26aefe8e4daae7879c067d29c2801388edaa07a7d672f9c4` |
| 补充证据或脚本 | `C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\qa\readonly_trees_after.json` | `e8f6ab99d62f94520939b4359e1811bb119c8ff5d27d79a325f35c112377706c` |
| 补充证据或脚本 | `C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\qa\readonly_trees_comparison.json` | `0bac3d19d4694f39094842b03c061826b5df7eca67c3adabc2f67b97630b5d1b` |
| 补充证据或脚本 | `C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\qa\integrity_manifest.json` | `a905c459be3f5f78d9fce35c83d36a4f5c4f099e10d100ccc3f7aaf00bb755ae` |
| 补充证据或脚本 | `C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\qa\prepare_rg1.py` | `a85cd02ee3a36cc38feb9ca8e6f3a7d46a11d4c8923701b2529bc9f303c8d157` |
| 补充证据或脚本 | `C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\qa\render_rg1.py` | `94fdc4b836be053c3316aec77071e9d5e803d78cbe54885f3864bdd0362e1cd5` |
| 补充证据或脚本 | `C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\qa\check_rg1_scene.py` | `ac1ae210174e5aa3f4253085c0efcf8d29bcab677bb5cd668e7122e4ec9e1b43` |
| 补充证据或脚本 | `C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\qa\geometry_proofs.py` | `4a22f1568cfb5e1c74e99b296c195dc913d214b0073d46d7cb058d8e5e8444df` |
| 补充证据或脚本 | `C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\qa\make_evidence_images.py` | `69dfc22e6401738bcfe69c44287e7b8a100a3accce50c43b11366c9933a5b7e6` |
| 补充证据或脚本 | `C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\qa\finish_integrity.py` | `6b7e52d3dcdcb37274b9e60ad2e9587e3c26add93a94aaea6c3785fe96bb0e0e` |
| 补充证据或脚本 | `C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\qa\write_delivery.py` | `1d6770d7e0b4b7b585b06ab869b892496921ec9a1cb6f4bb54c0b64792995a7d` |
| 补充证据或脚本 | `C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\qa\g5_playback\run_live_playback.py` | `e302a730417661109084b7369bfa6d54a8009ac6c499848d9cc0a5b7dadbb037` |
| 补充证据或脚本 | `C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\qa\g5_playback\result.json` | `9442e3014b8008182a894160e861bd91bb899e2016a8b9e4c25bde2cb6b90a4c` |
| 补充证据或脚本 | `C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\qa\contact_sheet.png` | `508f80f0c2006967d4f0d3f0a802602e8db879e923cff5e408fd6123196c97d7` |
| 补充证据或脚本 | `C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\qa\small_screen.png` | `8697b43e0c1823e997441395cec1ba2a31cbc8008892b9e8f367a76548af28d3` |
| 补充证据或脚本 | `C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\qa\image_evidence_manifest.json` | `6b5346097fe7d948119f024debcdd684ff88cad30eff5ce2367e3fe74d19d5a5` |
| 补充证据或脚本 | `C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\qa\scene_geometry.json` | `75cc9c4ab42332b228df93ed6214ac23d280932c42f5164b8ab1465dd64cfbaf` |
| 补充证据或脚本 | `C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\qa\render_batches.jsonl` | `dd164b0e4e69f9ebbec3cbb86f39370f71fb61a06bbdfeaa0c394ac7231d098a` |
| 补充证据或脚本 | `C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\qa\render_frame_integrity.json` | `323a05306382877da86e24e20ae1e89989f66ce235562ff60141342761ceb2b2` |
| 补充证据或脚本 | `C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\qa\horde_motion_samples.json` | `a340ab7391e9cfd4508d291e06039e2e428ec6960659064fc7247fd0f7d679b4` |
| 补充证据或脚本 | `C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\qa\runtime_cleanup.json` | `438a19b250762c87c8e82295a9fee6be48f4329022016711e3481767d8f63869` |
| 本轮补充记录 | `C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\qa\animated_preview_0061.png` | `a24279c90b32d8882e1f6d466d2e68c160bbc6788c90b82cb7dd0e83d1485d5f` |
| 本轮补充记录 | `C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\qa\approved_preview_0061.png` | `9d28ad0a45dcfc85571a023cd00c385714ebdbd46a50ddcfd79932d1f1f01943` |
| 本轮补充记录 | `C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\qa\approved_preview_0181.png` | `f3a1f1d83add04c789a635eed0d84b9e470b073d568b0d354ea948005ea7548d` |
| 本轮补充记录 | `C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\qa\approved_preview_0301.png` | `d5fa47d524fc0d3b43f00bd5f8e64e91e865bb101faa2ef7bf5edcd4f05c9328` |
| 本轮补充记录 | `C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\qa\approved_preview_0421.png` | `b4e6ac31a960b58ae47bdf152e876b9ed668f29f5c976ee74752275ff337b2c0` |
| 本轮补充记录 | `C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\qa\baseline_frame_0061.png` | `552b65f4a919947018e80ef61bb1db5ae6a2dab101725d6e95a27621e8e442e1` |
| 本轮补充记录 | `C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\qa\g5_playback\ffplay_stderr.log` | `266069a8d9513be52c533a06251e9926404149e82fa3dbc3813faddfd5b2d91e` |
| 本轮补充记录 | `C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\qa\integrity_check.py` | `a63af2841650ff05d4c0e3ca45b0264b6381eefcf426e43f01f5525839cd722f` |
| 本轮补充记录 | `C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\qa\mcp_listen_check.json` | `eae83942a680319ad22a3588cab646dfaacd1022151b638d30292b8ae51098a3` |
| 本轮补充记录 | `C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\qa\preview_contact.png` | `3a24816a27bfbb5ee97a7fabfb0cb2fe521bf1401945757fa07be8deb0781d72` |
| 本轮补充记录 | `C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\qa\reference_frames\reference_2s.png` | `f386ec45c272c533f8bcd2e5b8767787cc92e39dd6453f07f568944500caf338` |
| 本轮补充记录 | `C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\qa\reference_frames\S01_02.000s.png` | `f386ec45c272c533f8bcd2e5b8767787cc92e39dd6453f07f568944500caf338` |
| 本轮补充记录 | `C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\qa\reference_frames\S02_06.000s.png` | `cb037c223a75b6da2fc371aae484301ff0176d9bac64374b240cd9c25469a0ea` |
| 本轮补充记录 | `C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\qa\reference_frames\S03_10.000s.png` | `9f343fdb53a477ecfdcb1bed57c0d123589536bf03998dfd5995a5007d04164e` |
| 本轮补充记录 | `C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\qa\reference_frames\S04_14.000s.png` | `d90c30897975ab01283a3f939e3fd3897a30a81a67c7a9a5c618ae8f2f0fd0dc` |
| 本轮补充记录 | `C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\qa\runner_input_sha.json` | `01a54dcdcd27af38f2548a465b135f1095033c225ad861837c846d213a3b2f93` |
| 本轮补充记录 | `C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\qa\write_review.py` | `872889e089896f6f770acb959cc598df53756104f81e85df31437839abdecb07` |
