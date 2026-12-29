# K2_007A01 灰模 G1 交付状态

结论：FAIL。0–16秒的灰模视频、逐帧碰撞、俯视与镜头对照交付已完成，但 G5 完整实时静音回放未完成。浏览器控制宿主不可用，本地窗口输入返回“拒绝访问”；不能把全片解码或17张静帧检查写成实时回放通过。

本轮真实会话：01a1cd63-aa7c-7803-829b-23ebe248bf1a；阶段 G1；hop=1。启动 HEADER：gpt-6-astra、ultra、speed=default。未进入 G2，未调用 Seedance，未上传、发布或对外发送。

## 已完成交付与技术检查

- 视频：H.264 / yuv420p，16.000000秒，480帧，30/1 fps，720×900，无音轨；全片480帧解码通过，480个解码帧摘要均不同，无空白帧。
- 逐帧碰撞：480帧、18,060条有效角色帧记录，hits=0；保守最小净空 0.060558525059 米；295个墙、门、家具及其他高于0.3米的实体网格参与 BVH。
- 方法：胶囊中心轴采样间距不超过0.04米，最近距离扣除半步长作为保守下界；对可能包含轴点的网格做三向射线奇偶多数判定。道路/地面和低矮路缘不作为墙门家具，L2 UI/FX占位为非物理锚点。结论限于配置胶囊，不宣称所有伸出的手臂或武器网格逐面互撞为零。
- 四镜俯视图和总览采用母版真实求值网格的多边形投影、逐帧实际路径；四张参考对照取2/6/10/14秒。
- 灰模材质为无贴图等值RGB；ImageTexture节点为0。8位PNG最大RGB通道差为1，记录为量化/抖动误差，不视为彩色贴图。原始352个网格位置和渲染可见性保持，未切墙、隐藏母版墙体或改道路。
- 所有渲染仅经 runner 的后台 Blender MCP 宿主，输出在本目录 out/qa；未另起Blender、未杀进程、未改RUNNING.lock或用户配置、未访问或操作006任务目录。

## 本段动作与连续性

|分镜|时间|中心线主进度|本段表现|
|---|---|---|---|
|S01|0–4秒|x=2→6|小队起步，向东移动|
|S02|4–8秒|x=6→10|6秒由1人变2人；门x=14可见，临时加一时序未获触发验证|
|S03|8–12秒|x=10→14|x=20武器继续作为前方锚点，未虚构本段已触发该武器|
|S04|12–16秒|x=14→18|经过x=14候选坐标，保持连续相机和角色运动|

两处局部避墙范围约为x=5.8–12.2与12.8–16.4，y=29最多偏到29.95，最大横移0.95米。跨越x=14门底占位时局部抬脚0.36米；母版墙体、道路与L2占位物保持。穿插=0优先，未改变东向主路线。

最后渲染帧为480，对应15.966667秒；16秒边界状态为481帧、主角x=18、y=29，另存qa/continuity_at_16s.json。16秒是本会话分段边界，不是已批准切镜；下一阶段必须连续接续，未生成穿实体连接路线。

## 镜头参数

|分镜参考时刻|相机位置 x/y/z 米|焦距|俯角|主角中心纵向位置|
|---|---|---|---|---|
|2秒|4.000 / 29.000 / 10.000|14mm|59.998°|约0.640H|
|6秒|8.000 / 29.000 / 10.000|14mm|59.998°|约0.640H|
|10秒|12.000 / 29.000 / 10.000|14mm|59.998°|约0.640H|
|14秒|16.000 / 29.000 / 10.000|14mm|59.998°|约0.640H|

相机传感器宽36mm，shift_y=-0.0845；相机投影全程y=29，不转入支路。原场景没有名称可识别的台阶对象，台阶语义仍待验证，不能宣称“镜头是否出台阶”已获验证。受保留母版实体与安全通道约束，背景及尸潮横向分布与参考不同；未为贴合参考而切墙或重排路线。

## 资产与G5观察

- 已复用本工作树C18中的CHR-0001_zhujiao_Rig.blend主角网格和CHR-0004_kulou01.blend骷髅低模，均改为无贴图灰模。来源副本保留，工作派生物未登记进入正式模块库。
- 本地C18检索到4个角色blend，无动作库、正式加人门、正式武器图标或尸潮控制模块。Boss角色文件虽在本地清单，本段不启用Boss或CTA；L2加人门、武器、尸潮区、Boss区和CTA区占位保留。
- 本段尸潮实际实例数36，纵深布置12米，东→西移动；抽查关键帧36个实例中心均在视锥内，这不等同于逐像素无遮挡统计。200–380仍为假设，未作为硬门。小队1→2人。
- G5静音项：无音轨、全片解码检查完成；完整实时播放器回放未完成。Chrome控制宿主不可用，桌面窗口输入拒绝访问。此项构成当前FAIL原因。
- G5小屏项：每镜180×225真实缩图已检查；小队数量与移动可见，但主体偏暗，人形辨识弱。门横杆可辨，武器仍为小方块锚点，标签在小屏不稳定可读。
- G5关键帧联系表：逐秒加末帧共17张已检查，未见明显突兀切镜。尸潮为窄长队列，与参考宽密尸潮差距明显；此观察不代表正式视觉或触发时序已获批准。

## 事实 / 假设 / 待验证

事实：24项锁定输入在开工与收尾核对均无不符；工作起始SHA与L2相同；最终工作副本已保存。局部避墙上限0.95米，角色胶囊hits=0。36个尸潮实例、2名小队、14mm连续相机均为本轮实际数据。

假设：约40米总有效路线、第二tile有效延伸约6.5米、尸潮200–380实例仍未验证；本段未把这些数字变成已确认事实。

待验证：x=14/x=26作为接缝的意义；镜头是否出台阶；正式加人门/武器触发时序。当前S02在6秒演示加一，门x14的空间接触约在12秒；x20武器在本段仅前方可见。母版阻挡导致局部绕墙和与参考构图不同。下一阶段不得直接继承“已验证”标签。

待办：补完整实时静音回放；人工审阅小屏角色、武器锚点与尸潮阵形差异。当前仅交付可审阅灰模和技术证据，不把缺失QC记作PASS。

## 只读来源 SHA256

|对象|开工SHA256|收尾SHA256|核对|
|---|---|---|---|
|C:\Users\Administrator\k2_scn01\v3e_r9_build\K2_SCN01_assembled_v3e_r9.blend|9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297|9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297|一致|
|C:\Users\Administrator\k2_scn01\v3e_r9_build\K2_SCN01_modules_v3e_r9.blend|17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399|17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399|一致|
|C:\Users\Administrator\k2_replica\K2_007A01_layout_l2\work\K2_007A01_layout_l2_copy.blend|8bbe03d2dfd6ef33f0db4ccbb3893e9917e5d57b54116817cbc05a819e4df6f2|8bbe03d2dfd6ef33f0db4ccbb3893e9917e5d57b54116817cbc05a819e4df6f2|一致|
|C:\Users\Administrator\k2_replica\K2_007A01_layout_l2\EXIT_L2.json|b026889f2bac39544f774d9908b33a67d98de4a944d16271d922d9ea194960c5|b026889f2bac39544f774d9908b33a67d98de4a944d16271d922d9ea194960c5|一致|
|C:\Users\Administrator\k2_replica\K2_007A01_layout_l2\STATUS.md|cf00dc9d7c76d99aaab0382b4aba70602677057be6a57afd1a1212d54d33b186|cf00dc9d7c76d99aaab0382b4aba70602677057be6a57afd1a1212d54d33b186|一致|

工作副本起始SHA256：8bbe03d2dfd6ef33f0db4ccbb3893e9917e5d57b54116817cbc05a819e4df6f2。runner原始拷贝记录保留在qa/l2_copy_sha_before.json。
工作副本最终SHA256：9d1bff579aa08d5e84d758da98bf09eb6115703e78819cd66603e406f7c44c92。

## 失败与调用记录

- 当前未解决交付阻断项：1项（G5实时静音回放未完成）。
- Blender MCP失败调用：1次，当前版本Action无fcurves属性；已按layer/strip/channelbag接口修复。所有Blender MCP调用有逐条起止、耗时、结果记录。
- 已纠正自检规则：2项（非凸网格内外判定、灰阶8位量化容差）。初始误报未被当作最终碰撞结果。
- 已恢复命令编排错误：5项，详见qa/failure_ledger.json。
- 回放工具访问失败：3项。5条额外CUA工具调用已补记实际工具耗时，但原始起止时间和响应字节数未取得，日志为null，未编造。
- 本轮Blender缓存k2_007_g1已删除，宿主保持运行。官方校验器结果写入EXIT_G1.validation.json；本轮如实提交result=FAIL，不以技术规格通过代替G5完成。

## 主交付与证据 SHA256

下列为完整绝对路径及SHA256。STATUS自身SHA由EXIT_G1.json引用，避免文档自引用；官方校验记录在EXIT写出后由校验器生成。

|文件|SHA256|
|---|---|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\K2_007A01_g1_S01-S04.mp4|182246d2c166a437b4adb8778a13d127475814cf6309ad90fcb2c65fce36168b|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\qa\K2_007A01_g1_collision_summary.json|7d03ab02bce589248c87bb21b21230b7fea68d09f78b62cf0301fa5e80d584b8|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\K2_007A01_g1_top_S01.png|bb26ddeaa55292b189bcb9d137c6d42670f7e2cf4eda4d9d252eadc0c2f3a7e7|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\K2_007A01_g1_top_S02.png|b9a344dd3a1ad40698b2e00c6fdb711f117131db804dec74f7935c97c164dc8f|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\K2_007A01_g1_top_S03.png|238dfac2258074624a351e1328456fa4a1120d2079783e60445755be22f01d5d|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\K2_007A01_g1_top_S04.png|6314db96d8e02d2c2c8a84576baed9d8e17b97cb314970fde38c753628d9bc26|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\K2_007A01_g1_top_overview.png|1e765cdf07b1203498d47d7266c940d3ac912376f58d7abf3490545cb2968811|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\compare\K2_007A01_g1_S01_sidebyside.png|be2738fb092c1bfb6f02e7736b56702b74075f06acd1de4def13b401b3c6cc35|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\compare\K2_007A01_g1_S02_sidebyside.png|ebf2645451af938e2f98d08321b09c2e4edb1ecae970a1866d673b53ceeccbfa|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\compare\K2_007A01_g1_S03_sidebyside.png|c6dc187b6bd1efca0657bb9d71502f9694973032d8f6c581f633ac75083ebee6|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\compare\K2_007A01_g1_S04_sidebyside.png|d8f1584bf12a2c33e61866307dae1ca951f1a35b90f8ad2dcf44d831cd323621|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\qa\greybox_review.json|3c2d351ad5b9bf4c8c5be86714e67cb4ae6414d888f17188c602cfa761ad0eac|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\work\K2_007A01_greybox_g1.blend|9d1bff579aa08d5e84d758da98bf09eb6115703e78819cd66603e406f7c44c92|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\qa\l2_copy_sha_before.json|0d8af91c41958ced60b1615beb2deab8e36d5bd9472ce1948cc8a7dfcef48995|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\qa\base_sha_before.json|2ad211836d2f3396c8f11374bfdb22ff6f3e53e82e1d6b945b21fc96992ce0c1|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\qa\base_sha_after.json|49b6e981cd34e4db9edfe178bcbd7fb4e70d8747ce3022fa07b92dc572b992f0|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\qa\K2_007A01_g1_collision_per_frame.csv|e731ca673a26a0195e1979aa23ce6218c1d7ffa5c2fe5796b4fc00447b0b254c|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\qa\K2_007A01_g1_capsules.csv|aa8d812067beb111df92efe6f7e5ac0906468d28a6bf8a4b4f29de4782ba6faa|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\qa\collision_method_review.json|8d348908aa96e0359f8da43edb2d88e999e2438b0a67c4a8c77aa8aab860d32d|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\qa\camera_parameters.json|0c13bd2c42ad2adedb22a86af5bdfb56bf44e99aa3b8fec229a1fdba77af7b4a|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\qa\continuity_at_16s.json|5b8198d00a142ef5c535f95f8a29fe0c65a15c82a86911ad302af59f8e4d01db|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\qa\visual_review\keyframe_contact.png|9e02a60c8acaed7db8536718a61910079b85b29a9b031f31e65f85792a8829aa|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\qa\visual_review\small_screen_contact.png|f0b6fcce135eea5b34346829f865b1f1c543dc96bf6fd35cd370c72c8dd07e20|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\qa\visual_review\visual_findings.json|292ab3931b6b1b8ecd28c024d40eff858e5de548dcd478f4ffd36f66227c7141|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\qa\reference_review\reference_findings.json|034b660ed8efc1737b32b9a29d0d7dee61a1fe94bbd8efa4e4d1b7cee6eab390|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\qa\reference_review\top_overlay_notes.json|433d6504bb9c9c98a45c8c34f70b495e50925b0d8bbf6b98f9c6d4b5f46f75bd|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\qa\media_probe.json|df2344b7d5eca54bbe6f01829b1824a4ab966f358071df905634fdce345cae60|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\qa\media_checks.json|2b7a11e9264c4e63ef54e976df04c51da82661c98e452e0666963885c10a9585|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\qa\decoded_frames.framemd5|f96b1159200c294df80a6b4e10a0bda48c20f5aa35aecb2fc556303e68903555|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\qa\render_frame_manifest.csv|0be2e321f40fae76aca9e0071580600c72a5c534f0f00681177ea65fcd0dd83c|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\qa\scene_integrity.json|1092e7609dc3a9bccede4997f3c55cef9000da87f3e05a893c6ed08ed8c95014|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\qa\c18_inventory.json|6448bec7dca001aea08194a69c6d3f2105267a959a667edb8abddbad7bb84704|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\qa\animation_metadata.json|2de0c8d638516ce87134d57f43effc1a789c9045d6a97c2bb6fc44e512b04774|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\qa\cache_cleanup.json|94cd9c76b6e6eb567d6b5e28b898a4e383ba400120ed171ccdbd5357ca5df5e9|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\qa\mcp_calls.jsonl|c15727ca1389194a81eb2bda4f42fd94cb7d469d360681bd458e4bf0e0937cba|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\qa\failure_ledger.json|01e461343a4e2a6b534cd3e978cbddc1465a5a604b5a7cc03952bb7cbbfb6d7a|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\qa\setup_g1.py|c3b487d455ed9eb1f98e020e347dcdc35b4b4fa33152df1bb1482d1e5fe729e7|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\qa\finalize_scene_g1.py|1e5d99c669b28060affce7b7467e33de2d7460915500a1a1ea528f6f56ff6b5e|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\qa\collision_g1.py|6f65041bed7f4461dd4cde8f093429907eafd56fb9e8f9f6291a3821d23eddff|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\qa\verify_media.py|dcdffc506463fd378f45d2b5d4d452306a399eabb622699af8f034f46dd48acf|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\work\K2_SCN01_modules_v3e_r9.blend|17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399|

## 渲染帧完整清单

480帧全部保留，仅覆盖本段。

|文件|SHA256|
|---|---|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0001.png|74d3005c6b591b4803a73c9cc28fbf756c25ed02a9f357b899bc493c4ddcf4d6|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0002.png|d35f44bede7954d3ec5427d4ee4ace5c8d29507e8e56ba66db8fe77494636c6b|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0003.png|757d377af7e5bfa6a18daf4bf38f744143079a3edf9ebb56961baf1bc674aa90|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0004.png|ac41afa1a5cfeee03aa680cdeed4c8f70bf9a75d90b3ce6f2c37342b934bf374|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0005.png|e173fd8198d4d6bbd963371f049eabccc85e0b053d699e33d1273490318634aa|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0006.png|e269edc0b5ccc26f9f7c7fe13f08f53b27bd112f54433c3264a762db1c4d0c73|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0007.png|b44586867f168f666dc60975714172ce68f331477ede00749a2088d81fed6354|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0008.png|9f37b8712a2e4ac74ac3308490a539757cf03aeaee30f983ee5c1f7e7487c22f|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0009.png|8c5ee938be1b0f5afc139cfbefd70b4dfb9d181672f1b5c85a112e694c00b882|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0010.png|bb2b8e68dafb0356338bf73dfc4b8003f21d46fea4bb228d24e8d1eb29176c9e|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0011.png|61f956e662200a902dd975ab56ed5717e09066cda9bfb099a46b78378d2a3320|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0012.png|82ee2d13ba508c79b0192b99990afcf456b9c4ee890698ed334d03b8ad1355d5|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0013.png|0c4c9478cf75319dc5cd585d945591a7f176e622b422f4569cc598280ab6afcc|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0014.png|d5289c162c92ae9c48e77dc811e38e04291efb57652405e5d6bfd939b37b819c|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0015.png|41666e421c08b0be9dc1a9edd29b86d846c0e467d16acea1b70a7d0025939cf6|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0016.png|cab499e3639896111c91153936ccdc4248ce070b1441bd09c5c1b89ba76c1d18|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0017.png|320fb5d5ec0165b0290a8290ecb371ba0bc5eeb9450147ea977919db994ea265|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0018.png|17743420ff9a5a230b1fd3f662dd5242fd552fa886d5aa5929a2bcbc7657f3fb|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0019.png|ec617018b23f3bedfce02cd7630e329ff0c78a06cc3dab7975041692e7aec4ac|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0020.png|aa1bfc8858487e35cac39e1c29d4af36735d9dd13a49b7d0ccddff4760b5b217|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0021.png|0424ecaa33d46821b56f6c46a2b2ac9b9b69f47e84b66a2c9300513a588db59e|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0022.png|8b368ff6f5a7466f9a30c648ef1acab33eefddbcdfbf5a9499f44699ba23ff10|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0023.png|c168e4dda4145f80dc0ab1fe3cd385699033c6b784967d9a352400e85b33b916|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0024.png|aceb2e487e41501d5313e08cfb53b8d6da6881c0dbfd28f520373304a0fa2a4e|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0025.png|91858436e6a703a76b81363d3735b0053ee0eb4acd93e66d7494a78f311fd178|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0026.png|c43c579a150410bcc98f5172813b8b624964b0caeed1f7f74afdc0fef77f0b8b|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0027.png|822a565f7ca7ae2e2418a263d604f66a757ec9ac6250283c8b2cb79c6612b4d8|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0028.png|95c8c6413698a90b9fc68ab34b4a0741c591373629319cb49edfa3f8c8be124d|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0029.png|be588a45719e533de2546b949eed8bf856e4899f9651878bddc5d50cdd79d3a7|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0030.png|498b27a9edcd3fd94436758a914c92fa16b124ecd9554d03cac1d993a81371a6|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0031.png|e207127378bcf15cc167898767705902a32ea7cddcc16a33971d80574b314342|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0032.png|f884a020fbe2971a2b53a2258f04ab3a0921fef2dd0b8c69e4e46f3a68b6d007|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0033.png|820c4d1c6cdfbd3c7b676862bc2dc6f7a1090feb8245419fc26c713b666d4251|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0034.png|9a7f33a6288f085bed196cc1b264f5b9bfbfdfb0731f15332d04159720f5c2f3|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0035.png|bfc4bd2e7390ef4a43119d888e49699efcc9c6b5d3e25312528778aa95d42516|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0036.png|fa6912eba3343b2c2e899ab523268663486c9b108c2ef280b13591f52ced45b4|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0037.png|9f28465a4b3f37adeb207e7d061937d7e22e52052f35ff8393ddfc11f67a3408|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0038.png|074b0e71935e18a6926d5e158c599bcf6f235bb4fcd4cea26d1440d361c2faf8|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0039.png|baf521fdca69af82c80b72f8c3d99f9e79dbc1f10ccc4aa97431f7460d19c81c|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0040.png|3ba052df407224967c38dc166df9e04afa1f47ff1d83c3e65601b91a0f7a6c85|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0041.png|c02ec34a7076160dd544f07f31386bdbdb03f0ddbcee0579dc7a567e426e466e|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0042.png|f6243565c1d4abf87f4bedbf607567e3c3851b9434c0c9039e47408872818044|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0043.png|33becd09cbda7563b92c54908759695ab71d6fc8983c20226738ca3e368bcdc6|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0044.png|4dff49c8ff430a58a0cf24c004b29e5f9a6bb0bcfc6b97d18e174a63a6ba564f|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0045.png|4a61c72b4622dbf5acc8562073178c268e3d074bff9b1180d7cc13500382b1dd|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0046.png|c7f7ff5508bbad9e18b338ddbdd480946400454d4a7a02522c98534b2cfd7b16|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0047.png|ba9affd52e23d4d0243fa095a419357d7190f85433fb93afb4694026a9ea2eaa|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0048.png|9ac9a6653fab52ea3d9c35f81205757eb175487b2d6d56ecfed2c97be5248077|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0049.png|6f4fbfa414c7bc92e3470f69d6a83385c0a5919ebc965eea1b72c9d249c7f505|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0050.png|817c42544dcd58e83c50e1981364c3f08015e76bc494272e471b1d773d20503e|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0051.png|df5ce7b0b3a05ac836d86eec5574161dd2dd9e45686ef61c821884f6055b482a|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0052.png|7ced03785ff42cd76290275e3eefd70a6a5f2405712f9b3c6179d90975e7350f|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0053.png|064476ab630922fb6f69e8450f167dca69d2f4fe88c359daa9661e92c1404348|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0054.png|60b0308b822a0539d7517a1ce91cc5aed89836764969335dd34e0b2d79a1876e|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0055.png|5c88889b452bf5ecacd617c464006da604235639df328b03099a5d2cadc64808|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0056.png|202362832aa8688ed157fd59a56a1a64feebbb1388a2b8ae6852a80f3d173b1f|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0057.png|ec8f9191dc1aaaa82d0adf7d15a616e47964fd68d0de6d978203526ff6ed3d78|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0058.png|3f90bff79f7290f26a496f912ddbd694b6fb8cf86cbdc220e94f3bb5570a79bc|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0059.png|63da60a0e924907e84cc91d05b2c86602f1729d67fa3a7c550d113d57e85e98d|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0060.png|1983ebc9f0692cb6b8c3823f2099d52601ef7b986d8b9373a309cdb44fc58fe0|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0061.png|a02135fa5f473229bb0851aee6c2a75b149f0b5f81d31748e6d84b0a5bc2741d|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0062.png|fce5a18bcca55fac693260946125955188851664e11c0aecd1d350b3e33877da|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0063.png|10c738af46c334a53a6964b6d5cfa64d44ceb65d378d2c9d69d366fc010c4438|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0064.png|442a64e3c0eaa31df72581e306a87056d3c62ce377a6870d40666d14a931bd53|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0065.png|57d7b35f80b39e66475afa7951ab4fa457bd8d91facc58e1b2707854233cdfcb|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0066.png|a8b13daacf0af1d451932d9e72d210908766b2a0210d8a6d089fe7c1db514fb1|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0067.png|3d168db7599c8a36185066adc05aaf23c58ee56c456cb28d7e92d9dfeaf3c469|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0068.png|f391e2aa4f16c0aa7c9c340b280db741750d4292c712f59e5d396288d96fa939|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0069.png|47f3193fe35f3640551523a3d03b68e4b94d0c4c9e36255d61a6927183d1ad20|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0070.png|aa8faa2854f1b12245a0f2596cde7f75cf85b332f7181e8e29069210adc25e9d|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0071.png|5fc8bc64ef010bfd843e824b53d09f07d184e08eaf6d3aeeaf88edfccc8aff8f|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0072.png|a425de938b9d0d13ef5e12abbc660cc14f0896369db76b963bcf62e29c7cce27|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0073.png|5d0e7e46a14de76fcfbe39898144da5835fb5e8ed137224e02d091e6f5143503|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0074.png|293aa294637425a8f78c8d7c241da1c326a28778f08dbe945e2f838b0e64262a|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0075.png|4521c9034e14eb1a52b52a82845335037491b243aec46895ad15a9d49db8c7d9|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0076.png|80b790d2806cd41fb10d5480954628706c7b1a52492fe20f8fdf10480c97d09d|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0077.png|260d26b89ba8f526ce5a8a1f016585ebd91502c4c060025377a6f9cd38ba3ee3|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0078.png|b22c0bb889872faab4bb1793e3579c418b27d7aa63cf230bd9d984eee0246f93|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0079.png|07aed279dbd40cb5532fad8b6e2b0dea7d697c66391ad2eaf5672e061af698bd|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0080.png|63f02b6df517b36f5a6b3c084576f079a03b34e09c7a0c5591bcfa236ce73954|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0081.png|63839fc0c7cbbe5774002b30b2fed1dd474b3f58594c8462ce9c93a8e29fab9e|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0082.png|d4763c8ccff09a7d0bd114f885836dedf5a4c9077f00ed315c10d25e1b7ebbb0|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0083.png|c88e1ca5cedb69d4f14251904a5b106d83e924157128f7dcbda54a8eb8b33b24|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0084.png|837007b63a25bb2c174a7e55ab5c23432286922a34b9ff1a0e208ec3376cc0d0|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0085.png|dd061189bd836d68a68beee9762ee0a63941411adc264949779825201f8f4cf9|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0086.png|11ed322118f029b2d1530aa0188337e0a9811485fafdbb78dcc59d862703437e|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0087.png|42339d6f083f9a6652a79fe40f5cbeb2670507ae0b0f5fd36f717f488d58a1b2|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0088.png|0b18df80b88d3ba1154d8722072007be833fae39d72ec7a01b0fb04017be562c|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0089.png|799e2c6cd5ab8f4fa77564aef247e2f4c82050e156dd65ac12ec50f83637a911|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0090.png|e3d24511432ea20d25e28af15b88e8651597a13f7de3494342e8679e62b9ec4e|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0091.png|cfdb3cc83d1c26935942226e2d2132ac0838f68897adac7dc0035d4da9a9a0fb|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0092.png|100f56962f084f5c4df73379196d9b8620371d10a2ff2ccaf94768373f1a48fc|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0093.png|78899a05d691e774861d7c3c5dfd03529e4e8f3f27a5bf3e432b191b494f4d37|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0094.png|aa9207e6befa15ec17d810ed43643085183231685e2fb64464e0b579159367ae|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0095.png|d6aa0de13126e9c778acb6dbb638dac10eac2a9b779e9dd728ffb81b661d774a|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0096.png|a3bfc7f5c66fe093af8c617851224f6288b9b253b2206950562f9b28ba433003|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0097.png|7635cbc50f6416b07a5673de3803e5fcfaa71edc465b611f2056989a57e71a0e|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0098.png|e9beec66412f377884f458ca1798624712251e9f381ed9f55023a2771d4fa86e|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0099.png|987e48993898d61ce2b05681e6b4377703469694c9dc49ee8dd435bf6424f544|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0100.png|4bca068886d835a566b4f6b264562b7613f43f15a0892c5d9b8c6ad95104e97b|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0101.png|580ab1d36a538540e095cb448194a0a2a427c252500ce80309dc83267704d357|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0102.png|c49eaf4e5aaf575928178881b3a2ecd6bbfdf394aefbfba0a37c3bfbf87e13b8|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0103.png|75228ddecb028171f5f4342cb15fa82200df00b4729c4e813adf7657a1e411bd|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0104.png|a36844f2ea1b5e0537e52661af8a71074e789f74bce8ec7de2851e03f06f0e6b|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0105.png|5dfc17bb0e87cf6509dad78d392af467de8b3b037a693f0fd87b498f5ee7142f|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0106.png|7ab1e4ec95f67de4f91f54672ef59cdcbcd71b18af1c9f8715e850bca30674b6|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0107.png|4eaed586fbbfbbf2fce8c4991f59983dc409d4eaeaa1f7dd3b35f4345c56680a|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0108.png|6bce0407ab499995a496dbef64eccf2740f8468ba49e97b5001b86594501af29|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0109.png|598ba143c67b4adddd9ad4aa3b9d77ae4df3782aff82dac2bb95386fa4b1e28c|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0110.png|1fe1f02b7ed5ee731da21af61e248de82535d5d084b3b8d818918622d714553c|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0111.png|5649306a6dfa96c60f6d803bc738540e481909e100e84dae312a696ab145e98f|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0112.png|3ccad86ecf588adc68a7e85530924457dd34acf75e7b1f078dabfe292d18149e|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0113.png|3770e7f0b92abf707746e27f33e9b995b642b706b754d4b8ccefc63ffec49549|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0114.png|7dd9953ceb472505696e1c96e1c888db3b7008c16b6e97d1490ab9e61efe88fb|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0115.png|8738303d9c1ea635b81215880dcca4bd9fa182f3ba59c17848e66d0550fde86e|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0116.png|3aaef461970bdf82ed2f8486b688bdd596dd34d9ab2013ef8edb3da34cc905fd|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0117.png|d33bd03502b66d8a67b17dcba95106b123752848a962040e236d9ce6450cc70c|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0118.png|f93af750c62ee58fe837a7df6e1e366467ddbdd879e44fe245deb867e5639106|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0119.png|d87ee18cdc73fbdb39b9ccea70fc0d7d8d6cc0459abd6fecbe7aa80fa2316195|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0120.png|3f82059a0fe03c63490d0c7952ab1b1ebbd9c6c9c8a704ca5914bfdaaca46a68|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0121.png|ae06b576ff844b00223ce37cd624e379514a12be88415f91a74f08d427868f21|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0122.png|228b18cf476342bae1679f28a67de12c7d5f6c806e9670973acf7801cb02ff2d|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0123.png|6d81a446d8c4ff18cad16f6ba4f26ae48366cf6cbfbb7e7f1290e0bbf5fed2e1|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0124.png|2dbad55ab243b1ffb24f6e5009cc8ee288c732487ccba95be7ba89276bbe03f5|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0125.png|30b86aabc80d1f61c428d9e68db8f9905f86db3527578e7bd3c1c1e0d951af6b|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0126.png|f2d6a55aad5670569dca0e83df4a0ecd4dfa0c42cf87e8326762ea36a587be80|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0127.png|c4dd6fb4e1458e9b6978c590d7f19a85a9b9c230468ed3a4e9cc0fa3b92d6387|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0128.png|0158a94d0004cfa1c3a6c7a1152d36a35b042cba70ce5350ed45974f96919e5d|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0129.png|bc09a406ed5e5267745164f6f5326417238dfdf462b184aa1327c27a15d97ab2|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0130.png|11ee5f7fc7ca6405ab78edd71f29661281eadf11199b8a4675ce7c6486d2139d|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0131.png|ea5cbd4669ac68f2dacf4f61a8c288f1502501acbd44d673e686513aa24de0c3|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0132.png|5667b28ed3118f8a4694f1c5828a739d2ddf92e1113f34e079b4a7358604e7cf|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0133.png|a7021c602fd4b6710bec5276c1c1a21debc2010ab68e2317b663fd6969b1a825|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0134.png|54b6960ab79076e6060188d7cf1d184935422d080b2e4ed9b775a6e3d94b5c0b|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0135.png|856c8a80782b80aa2ae71f197b902a5ab50a0a8815d213dddd7bbe978f2c1438|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0136.png|483d3f6c579e9ddea6d652d625d0c15762e203b922b86d28dea92a5534729534|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0137.png|20b145a905c41536671dd2d3fd394a873135d27f7f7ead765d14210414c06ca1|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0138.png|467de4ce3d1a12ad33c90059d3a523bf9dfb0d33d922ce30940a00e373332771|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0139.png|2591cdebabbdfbff0f9c1476a25cd5bf2786cd9bdcf0f6606c43c4de7dc1a5c8|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0140.png|e3cea3a770bac49997242acb6563a126f3af818154339cbb6b7bab4bb146a2a2|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0141.png|63ada9518d8c8f09c6b1485c658a7660ae3f7f0901634ee82d4f1cd6a9f4d653|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0142.png|a6f4eb9eaf09bf316f9909abc0bc0671841129241378b322acaa0e79104c29ea|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0143.png|9897d2cdfb8f43beb025e2a75e0224cc0b1e8da26663b31b281684803b0d2711|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0144.png|a34d6c048ba28b857f2fc9bb2bf768b411aa039d0542ab3fcfc7d5bbfc17d08a|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0145.png|221b8cf1747b82b09b68e36dc4ae7218b99f920292a4cc784a49855d94d12dce|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0146.png|e024552622a7b4c544047d5e6518b12e4884a3647a143d17525e4e8f607bbd65|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0147.png|0b77b54241d0fd32670b95e5279331c4f1f39f51e81e2f5b93773a837f6b9088|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0148.png|a4171a5e7a2503a31e58a9752da492d7b179e76355000e89c2221a68848e8a14|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0149.png|18900490e0a2318247064ce73f6556f45b01a88d5b5dad87a09fa9941bf24cb3|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0150.png|c436b19886ab96b130ff72104fb22a34809ced4e1c4ca92b9c092bfcd1dc32eb|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0151.png|e0da0e662657d020af60b814388576b34aed522e8577ebc8fbe994b4f2c8acbc|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0152.png|704f1fde7daccca200d9a79ae28fe5c236013bc2629b0facecf313189d163e44|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0153.png|a5a036421b2ee6ed88626426a413ef22d4770f04c33745fcb5a0f507210f384b|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0154.png|a2ba398b5915a40a7e076ea5e5118cda5e8b274be34ef75031633144db190d62|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0155.png|030495aa2dc2eb4a074e3af391aac49f31bd3597ec3f23ff7b7b697e58ef755d|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0156.png|b9197fea24242643fa4c36f32e77e4678de2569e34a395daf4f5cb6459465854|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0157.png|3774153b48f569e62ca5a81b6a2ccae94e1810043327cadc2b8087cb7b6f2ebf|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0158.png|21ce5b6fe47c32fdc998337273cf914437fe8c20140b4a7f9bfb9529a6814027|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0159.png|9e90e20be4616c65bf048d28fe353942a0736f4fad825d4646bd4c19e8c15ebe|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0160.png|b5c23f6f23018416a56f07bf77e8ca8528d64ce92755d72315a8918033a1615e|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0161.png|1bc81b06475f8082a738b8557e8c630fcab84d33753687809ae99621f819b769|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0162.png|774aa44b6bb41f95c710a7c4f9a8df0f2ab91821b06924785624e5787b63e8a2|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0163.png|7d0e227657a7e5b1b74937ad9aaafd4ba9495a14e96cf9e4b9b802d46c442687|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0164.png|5eccdce9f6334fe800a151bde6eb213147064d8c9c8e21bb91a8f1c66ba4c0b1|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0165.png|34e47dc035ade94b0e1b4f09c3a8f76ff30af691cbb41e45fe97720b8128a48b|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0166.png|a9cc617fb97a8f7f3ad8e127989f66ebbece005c0548ca59f8155358cd6267b3|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0167.png|0632707d74a8e3409c7bf15191665852af3d5c4cbe8d137bdda493b58a7b6a40|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0168.png|df1ca3e7875f4f78f30ed9b13e5fdbf3d24d9de64b54f68b883b7b3d2e795a45|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0169.png|86922aac83d3b8fefc17a2347bab02eb5b7b25de26ed8c6b421f7e3ac20acc43|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0170.png|f8a0d4be5db888c5e24b087ed3a1e8211e2ce9c895468554a0a9bab69eb79b30|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0171.png|3444e7a1496197b98bd6152420344c6c2f6b3cd3de81bfdb6d009cfc2b74f59b|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0172.png|9e7100ddfb4b4ec51fa11d38fd65525d7772f3d2ac277810f892fc62d65f4e97|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0173.png|da01a7c7726372beb7ede77d9ff42639dedbbd7882caf737998b8bcd21341f89|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0174.png|009d8211af1ba466edea271afcf814697c5c356dec9b18d6253cf4a191f4c1e2|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0175.png|9bab3a2f7c17e7bf3284c147cd983bfa851d973eb750be225312bc9f4e4c31f0|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0176.png|70f0d0b6124da242ab4c70362fd6dc49f73ae163f6efaa332e9fd7f671103e7a|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0177.png|b5af5b8c15424b313ef8267f10f5a366710bb2ea33f513f1e463c391c81792d6|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0178.png|ceb94c0b511445a0f537ed118e9ff98dd97e6d3c08758f18ffb5531ebfbe964a|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0179.png|2bd2f7c6c9849a7d6fddea62f7d188f9268fe68df04c85acab197502ee38e6f5|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0180.png|eb5d1e329454fc7af7535e4c3e5ac8e6d673cb242891ea8efc79f469be255399|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0181.png|cc7309f71f4d7302ded2cce5d10fe585a61fb1ca362f30ac9a419be2d769a85c|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0182.png|7f74ea60b93ac4877a2aa432411d46ae426a558bcefdfaed5f1db19c7668258d|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0183.png|b8597762e99e46bc05d15a3cf4d431ddcd5b192331aa0e0e93c7f2f8d61d2517|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0184.png|be41b6ebfbe7c3c51127e129e4c8d0df1fa5bbe21f05d0505130e86bb1a6a482|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0185.png|c93d7918914954dea65bfa92d489660892cee8c5e27dbde7010e4b325e1f721e|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0186.png|5eb8ea1f4fde61242540f70cde3b93788582537c920f146f3ec5e81ed67a1cc2|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0187.png|a018cb2b27fb50d450bf5a9a4fad79d7c464b717d102fde6052022e5bc6e0a0a|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0188.png|881e542085b74a156a9a5f09486badce2899e2acccbf0c2154371520502bcb29|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0189.png|bfa7531f7b2a6cc0eeebb1cc241a5a571c27f58b5a1e386f2f0d43025087ddc6|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0190.png|6b569736ebc60d0b58a1ffad3026bf5d70c6ee6b6fdba6781ec9ac39398bfe1f|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0191.png|fa493cfac4358eff14cb11872da3ba37866451920eb0db5452ee0468e82051c8|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0192.png|9600f34d0e6ed900c2db1628dacaeca355b71963f6cf798ff691b2371bd28eb7|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0193.png|483365024337607eba75b6238958bafeb4bc7d6f035164e939f23a2b7fe0c645|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0194.png|f3566c67bd2170b0dfc09729be52d1f0a35387500c2fe3bbf0e12bde21e7f444|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0195.png|6bc8172c74fbe338e5421720ca00d8f10ee9eb2bf5f81071da51291e146d61f7|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0196.png|f3298e8eb893162d4a5a798bdf7b4c673d5f3bec56d01ac09413bade5b8bf17d|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0197.png|6a92a12ed9485ad8f302840fffabec408ca74e52d9295f775d987e76b913feba|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0198.png|a7e672771a52c5e607a145a6512e98305b6db9a8e6a647f3450dff92c98b6fce|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0199.png|d9d0512968f1e44c6c570aaa9877998c14c71adeea491b4b5b7480a59995c1b0|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0200.png|53a2d2a827e3ed10a09250391442e7614e1e5026eed433de3466f43c8a93bf63|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0201.png|b38f76c3a4536414948620008c921b2bd0a255efc677f952d9b589e335e8997f|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0202.png|22237d6e45345db5a29cadbe2f476d2a0267925a430eab1c0c7493a75ce0abe1|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0203.png|39031d29572e445a9d34e99006ef5c1ae278a7f7d590b20510d0aef0eb0023e3|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0204.png|833b19f858db190b4a0e33c858460cf7e4702f3194ef4750925e6f48128833e7|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0205.png|2345cf4fd198f6c46ad0036337c481499153eff1fecdecddf60cb801a480902d|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0206.png|5ef60cf7bf7a646f5fbba21d07a9088b367b2386da50de3bba98e721fc62a05b|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0207.png|4e6d3c0aff8f27ed1cfe3738c070bec1c3b116b436c4d4ecb6b10c9f2a342f36|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0208.png|91971dd933b4e1ec4adb71523909eb4e12dfa7fa3791d52e9f7a482bcf0edd10|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0209.png|1ffd44549316b300fc6cd394fa3d72ac294b54c7a36edc3b3763ea30a69e3ae4|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0210.png|b0c8175ff83e89a139c5806412d44841c7d512c1d428b2aadc8c8e2dd6c78aba|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0211.png|d04a3c5283028ef931e24050dd323f412f5b87a73b3dbcf6e573f0c1029c1fbb|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0212.png|30c983a040b90d3683065228c09d4073e1ab44e5f1913d16af16dcaaee3e406f|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0213.png|34ac909d83e185334c282a5a40f5bbc655bad3244f12af55722bcead973270d2|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0214.png|8429a8f3d903637b618c866b3a90ddc0023d763c24f24d47ea06229cf8513afa|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0215.png|acf8d1dfa0fb80f7c4afd24319438d12c269d30fd3bebf412e8e72e9090714ca|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0216.png|00e9c66e1f71dbeb616a12ed71335f9870320fc4ecd86e3408a47989e4dd50d6|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0217.png|0e460cb64e114598631921218e4481e9840c7b84dfd21cb66c3708ea37ee3c7e|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0218.png|05d69d9639271eda80421342a976c0be1db2184eb857aa1f48499990b15dbc33|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0219.png|6c27b6bb26696f5fe513cc69a87099a86b768ede61cea44c05cf45bda85d156b|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0220.png|b6fb32d1ba5686c1afb7f391d08eb5daac9e8935b89541964748ecc1703b7b2e|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0221.png|c50b878d1805f266fac641a965fcf9a170a06fc8d419d214a0bda31ba48dba34|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0222.png|a20090edc56deffa45886144dcf7b7c9d781c64d3d3feb30e96c2cfb5eceaba4|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0223.png|660753df2a36be2624b90516e42658ef0a6b0ed378a59c2b985b172fadbd87ad|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0224.png|dfe71a950ca7adc658520772eab37789ee57e0a7bac4be21008d16840310f636|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0225.png|494ee5808c8e2ee781455a0c46a56e8913afb6dca1a73b09deab66ac134d6eac|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0226.png|3136e8e1508378a058d010475d0ee34a3e122880c56ce238d497bd13eb21df5e|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0227.png|8f7d2152289b3bd2eb43d05c950dcd0413373f307a403cbfaba95ab8c7f9297f|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0228.png|2afe2dc8e583c27f479496c73de79d593c512305f5cd5cd8f209861cda251d00|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0229.png|d0f8170a46e55f0a145210cfb53e569a6dd0cccef9dc484cef37192cb3d1eb26|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0230.png|cd20a22bc8f744b331d8cab51de1d5595988932f13b0848453f2856d77ccd310|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0231.png|c5626d9fc27beff83a49930512cd0935124cea6ca6cbca18d31dba0e0e98d5db|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0232.png|f52f9d7d873512a92b298ce1d93b7580430aa50b7132e9711510520942bac2fd|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0233.png|6425832da34a7288b2d532ba6b89f26c80fd267c72e88291b098f2b0db0970c3|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0234.png|9d400935fe29bf3b3cece5db2f03b9aba8dc269490754582697b1e1f7ff04f4e|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0235.png|14342192f723fe04a20937b0d29ef0c81f10f6db1901025436090aa26960703f|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0236.png|e232a23da2b999b2245e88322decde268dcfc03cfc0c736ab0b03f197c14a623|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0237.png|cad43590838bcb102d2b515a3d3a8e8010ed1508c02200a1ddf62b6c32f5c683|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0238.png|a4a75f266c6fcbdc29a0187323d9b4a4ad80fc63d609aac47fd6ff304ca307e1|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0239.png|f81c4e5c1f2c845e07a53c399e86fce8a4fa8d7daa9a446d447c7cb80df0bef5|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0240.png|66a7a1bdce5fedee8b74dca0db702d28711bbe9c907453ad238dc2d72b439b6e|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0241.png|29c705a1cfc265b5a3ba18fb2d797b58e4273e969e0bf0035f829f7dce5b2f2f|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0242.png|4d778d230e358b364fc4e8867ec90395bb608b6528baf387e194d62eadba2ee3|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0243.png|7d6e0ce42e316a883329d7ba7ed8126f088cd7e56280e9bd11421116b1ce97d7|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0244.png|191193ee5b781373adacdffb43346ef3b6b03b23c6a7f291a1b0e8360dcc0a14|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0245.png|09cab37c63544b6173bcaa4b35e3edaaf519764a8faf80fc0f10159c450b5813|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0246.png|fc6ce511cd4ba18aead148cef9084a504fef4aecfb539b6751f2659fcbb9964a|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0247.png|676f674d4f477000d13e605512b1eca8f8b438d2484a8ec90144c103da50d579|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0248.png|ff181029ae1f9bc9b5b877db60921d8006302334c6843a5847475c6113e5352c|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0249.png|4a20f44e3822507656a1b3733bd305148fa6b302536f19f86f60425c1da9492f|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0250.png|f02dfabfd763d46700b50c007662498c2465dcd69e8c8c5effa12a44167da99b|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0251.png|3cdd16feddc2b4636286a944172de160ba371cb1de0df139fd63a9e9200882be|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0252.png|2d41b6c5b15ff167f05a290c74b3e40274e4e933899dbd4abf0181868270f56a|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0253.png|c7426deaafb8c6623a55508bc6f37fa8d81add1385ad50c6bf9dce39b15415f9|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0254.png|642976ea3ea3aabe304a4b5a02a50caf2cf5df21d4436d3789900d5f0d4a2bd5|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0255.png|124faecf343173e76b5a59d12f47a21be9c2869bb666b0b810dff8747778d076|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0256.png|a4c91176f8cd21423e64738a8405d04d793bc400ce04bd237dfea81e5932c4ce|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0257.png|834381537c6c04bc94d253a1bfb875cc5e5775f6ef924b9b527f909acb4c29c0|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0258.png|891701fbb0ed516b49b3856871dde5b3d09040638f3821fe2744d04d20d503b0|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0259.png|ac302fb8caacfca7a13d9f6b4079366ecfba162d7385436d40bfa74deea833cd|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0260.png|9427990b93987845824c29a464ab18e3502be0d71ee2c56a36129ef4829a7cb4|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0261.png|eb8ea981acac65a19297b167a2a7b2ebdc1f8125b88d58e6accae33fabf959e0|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0262.png|aa1d36f9f4a08e4b34688c84b0bca3856d79786d8e74f794d20aa7d5c7ae95a4|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0263.png|6120c095c65a23b9105304abd447d26ac09ee9e46b494140dd510a162ad796d2|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0264.png|31e097f366ff510a75723c0de2f8226c903dcbbcbf14e4363d6ca4c2378ce905|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0265.png|7164aad41a816ac60bf3615b3f9939e7f0ac5a724654b0622f5a9e62eed35d2e|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0266.png|c98d2e9ece96239e67235eb23f9ea92d86d42d617257ff83b06f07c008954cf8|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0267.png|72adaf7b4b29b5178c731a7f2e82cca462104331f0768b712c4ba246e91b2300|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0268.png|8988351404ba90692f550873f40c4ff06bb5b420d9d129d55f591290f687cb1e|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0269.png|366afce076f3ba617102e2bea38c856b7d7b0a515bddb5cd6991c4d156a370df|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0270.png|5ef186bbfe52d258cda138517c361067fd5c918a47b6b457cccd110915ea9522|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0271.png|9c02b3bc2aab25780a69264e5ddf15457b3238ccda76207a457f45ec442e1861|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0272.png|86bf6ce06948e52cd5608ee1ced38442f51c352e53f84c5e10eb888c4fc9107e|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0273.png|a9101620dc92eb1de6ef49f30aa36e5c53df7f911adf0db6511d62e59a22b19e|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0274.png|81ad2e5ebf513c8066c2c51eee99f2714579b94fa2fe81c22b2f511c0659a825|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0275.png|46147574715a80c3e5f701f6d40a55ca33804ec0f04e7429f2438cfaef266bac|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0276.png|cee33c81c533758cf936682633a33fb6a5802d884a1056c57257bff50055c92c|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0277.png|6b9cdcc35ab501a8ece76451e9ca18651a8cc398a2007133a3d49b033c74ba76|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0278.png|848d44ecbe325e7a2d3d40d005c54479d6e73a6cb809f888e2571664a4868060|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0279.png|d9a801b9fa037f1894b0891a3b44521b417caeee7dbbfd48da1c86a8e00ad31b|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0280.png|3b628bced6e11a3b0b97fe6851095c9bf9f618a11b1f8346541d513bde45554f|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0281.png|e9d4fd227e3f4b403d2384b18475c2615bc0989a7d8c71f60d467cafb4cef171|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0282.png|c8a6216d17bc121c58d8e6fbcbcf6e3419a7e889657e33acdd5c0dd48ddda567|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0283.png|7a46e80b347f078fccb9feb899d40317eb3c7974184f59c1d0925e8c9660f917|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0284.png|ea00a724efb80d7151cdd1a15060ae1210013191ca95ef3a5ef2322019189386|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0285.png|56f242fc1f0b9d1dfcbec6824aa5925cffee175553ebcbb15bea660d6f3a7694|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0286.png|1a0ffb39e0dfa8488be3be84078ae76bfbd9694f5c713a2817ff17feb294ae04|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0287.png|e156393f0a7541902defdf4f72f334f48a984262922fff619e0073ca7454b4b6|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0288.png|9abb586ccfb938bbfa74c634095fc565118482fa403177c8e8c9c2494452a09e|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0289.png|f49f58fa78405d8bebeb4eafa480c5dc2eb9cf2dc71f3a841e040dfe6b315114|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0290.png|3abd4965f6f2d86054e1b639b8a4fa5875743e927c38af9959ecc8098d4e87d4|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0291.png|1deb44553a54c646176fa88864c7e29430aff85735ba71086391f4d8876256f5|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0292.png|987a2517e4a471a7de983806a0fe92bb7179be6785612d7b83664fd5925210c7|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0293.png|a9f5b7cc23ce4228ce21668cf02e95728bdf02efa4a1094effccb4546aa1d553|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0294.png|5eb1cc7338002edce863f393ccad70bc63ec60673aaf8970a0f4afbde7e3c7f5|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0295.png|e406547e48760b3843297faacb1f2b3439d97aabf3a728be00caa7413d680a3f|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0296.png|473ae7efd76fcf00e773aab67e5d619030dda19f42a7a681e545d20d369d420f|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0297.png|e76521f05d218ecb32c89713ca8e215bd6441ac20557889b9fd949fc1785d71c|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0298.png|83c9f0c2fa68ae030e97a01fd0658727d94e43b9ab6cfd32c7f5337eb968132c|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0299.png|b53f843354e6de2165b3652bff07f70ee821cc1adc2530bcc23e63ec172c5e45|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0300.png|bc2346767a976f4c172d3ea629f582c5f225af29bdd679a6e5daafef88018e75|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0301.png|7b9e568c0012d203295b6ee0919cc7afb6cae37525007a65d1c0e30cd79477cf|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0302.png|b917e837706933fa93962a64e1672a31498904af9dfa1d92ecbf7176365ee7c7|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0303.png|a59b066c3a3add02bc20c3711c8f473e6c7e1ef0fe51bc0ca152b94188cf7d75|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0304.png|4fbe965db8e8ea1b06e35146d822244e9e224376499e69d47270e8c5a823ae8a|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0305.png|942c9b365f653346dcc6923722f68de7385075fff2e67c37b5a3dec7b1791b27|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0306.png|26ec89167a4b2b7edb7c339647a8eaea6d7325e02868d92b26ea9cae8d533ec6|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0307.png|2cb6f23371080d4eb67a740b5d44a1106a2de83df4a0083cb5b99202f66f7d3a|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0308.png|db989d27686d4259bbe7f3676bb5b090210ce94a50330263d246401bf9ba139d|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0309.png|4614ee9e64e796dfc318825ee08cb87ac433f80b27cc34ad17d52e9c0f628a57|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0310.png|26006d0406866abe9fc7805291bceaaf68c6cb9d3901758f18bde638fccd76aa|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0311.png|b7f28a305ac012c2a24bc97e01fcd2dd0fc34dd609b578703609ad98ee676bb8|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0312.png|95114cd385c4e08786bc7691b4e3aeccbd67bda7211108c735c80eed5de006f3|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0313.png|d49f77c8a40655c9a01348ec263852e36547be8fa83aef9e24a891186fb2c0dc|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0314.png|4b58404c1b6d15013f1ad5e6eedc7bfe2989aa507e25704237abdd081944732b|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0315.png|5c817c249f5b038689fc599c393de674df2c8acbaf3cdf953bf3754539118df5|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0316.png|bd0084e9cb6004e3271a523dc298bd902b72fc249d4a5d7352d09081a3479e8b|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0317.png|6ce8ebb592f4814767ab090d43348ac34599f8644e4adaf6fe0df13d489ade0e|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0318.png|8fff7e27ad7491195b00b360cd8e2eb6f9de26e82217227ff055cccc672cb946|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0319.png|8c2ddd1ac20e0b3f45ecf0e3025e5270135022b3760461da9dad8c50c8c7fd8e|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0320.png|cba687a1aa2d141ef23f0b0d6f500fc94cbf1358fc8df64846074d915d69dcc6|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0321.png|2000b869fac1f93f1b7499861a3efe0ac56ee30fcebeba9f83fc05a19567cd00|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0322.png|a0e68e7bbdcc09af375acd7298ec50eafbce10014141b1c29eeccfcb44db998c|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0323.png|5d6ce30ae9837d3280966871642ad727763050454ab9d68989cec42bec04e23b|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0324.png|78c0486d9933196c69fcfc0c469cd9fbd1ddea95f3eab223d063aacb3c6dd384|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0325.png|e1f8f244e07fa60ca53d52a00589b8e14f52c86aae3474a0053dc3b29c00071d|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0326.png|eff8e029e29746cc075669e4f6ab0a6982d63a5d5c9a1a14b6bc94838eb57d5d|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0327.png|a42c5e3f1f75e1cf44466b507ce8e5e2b4467572aa18c297f5f8bb5f7de30529|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0328.png|5b75d617a62c2a4a565865a4ed5a0c947e3c42aba240e56db6587d33d53a805f|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0329.png|741742e684f3609cbe5acd7e0e03c3df11d47be80a1953b67cd0e08fd64d2b09|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0330.png|82c18f2b684eb62f833b717e7d8c58d7fbfd6f410876cf81df1f6aa55647ff4d|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0331.png|3470c2526a19025ac4acfcb03522c693c5ed0009b62bfef64b26fc2547358580|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0332.png|61111217a761ecbfc7588d22d0b9fa9e0bf4f8ce02c5a4e4d4874ff06bb4798b|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0333.png|842f838d23280bf705c9a1a476cc26ae2ed122c8384209c1d002f5fcd8cb2891|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0334.png|5f95ccfea5bc4e765328d77eb4cd50665a5d9f72332fcd952d9888d173b8ef7a|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0335.png|b1345b0ae9b36d1b5116cde39b8aa29426f197d38492eecca927206c0a6b5e2b|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0336.png|387db050049f62930b92228b0b2730a13d63ec50c3f6b6d0c348c8e581920e39|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0337.png|85ee080383ed2fac5a5fa541f193d2fbf7cfa5e557f33fe07faf1619b36e026f|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0338.png|fba9cbe75d5e35deaebe501e48f5252d0c05abb976d061a3cfd0fc55a9a4bcf5|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0339.png|f7c8ca29fa1d7bc44226438a1d768ae88a520fdbd4e501760c217e15fea58848|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0340.png|84d86a691399d274327a5fab385928f00e190918c5a5a4e01194e0d05c0b5008|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0341.png|79cd4634979cd8ca391b4ed60e811419041573b253a2d8dadc012299de2d3ee5|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0342.png|61aca7bf0f1b95f5ec2b7a739e6ea33c654ea0cf8146496ca60567e825561383|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0343.png|447c0a2884aec999d1567dda77fe603436b88726e8dd076f0f8dff0b7b353a07|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0344.png|a4d2c1a8be26ef72c55562997e188815c065af8dbfdfdb4d0b285c6399d97df5|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0345.png|f1d5f11bbd4043c4d730f8f5e7828090196d48b530eaadaa473fae6783f40c52|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0346.png|d75e56c0a9b16b2c7cc1f3b16c4c098d6cff27b9a4402831dd7d40d119f2b5f2|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0347.png|aa43b981aeada1446e09babd912d7946e809bd6a8be8b254c5f63e87bc8b0d7a|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0348.png|97bb9aee4ce1d35507e833fa7fd9a960d396964135bf7aea616d67b5529698f5|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0349.png|2d817d2d2a603b007aad8f0baff35d8d1e83125afef78359af444f807e212bcb|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0350.png|65777a53b7465544acfdc30eaa8633f96a4cc080bf64ff340124e47e349dc854|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0351.png|25ae006af64522a0303aa1d50a362c99f58916a4d1a2d715cece3da8ccf96059|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0352.png|959f18e2662b55e29503516ebc4b5a56dbfeb062479ae74bf6624971541f6906|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0353.png|62f80d3ffd665f2013d018f9c172a8b5bc1b48bf774061e635c182938b4c8899|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0354.png|0dc252326d7d7bfdfe215049316b2c0efdc6ea8b0fe03f42fa6716d37200f78f|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0355.png|32b9302c71b675990421c6b3ed684d66e517f725e77ce5b6aa08048200c781c2|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0356.png|261da044fcd9be349d6fa21cd2806958d086e1170b55659c7a9a236cb9fe1acd|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0357.png|23638f25b741bca372e2e15adf181b22227b9848e606a7c3bebe22257bf02dc6|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0358.png|0681b87fb57bb87db08dfc8d6d53ae326840cffe8305ab245160e4928bcd3ad1|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0359.png|fbd4c72f7225e4c7ebe57a22f9dfae8300ea1129d2159fc38e0417106e8e4925|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0360.png|af01a3bb8ed4109d319793858ed5f9735f3f085e473811bf989365d2c8274c37|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0361.png|18a818e0a907f7e30b2807a110628e9e06ac19f56b33a6ef808acb3629f43cbf|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0362.png|81fd3d5541045951a58add88f5bfbc60f3b923c758c4c40c24616d5dda49f1e2|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0363.png|4dbf0ec991be9f360019ba6d1af9276c28d6eb4b3a63b2b48d60b44aa272f05f|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0364.png|ac730a06d6ce2ef80db5e675b5caee128692e64ea4e7d58bcc60c9c65251c3c5|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0365.png|b1d5b5c046bb1b8dad3673a88b6ab9999361ddfc1877144b316affc1b9ee4287|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0366.png|3c8d706fd074cf2e61eb78f6745189963ab1381bddb5778add124d3ea7867f06|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0367.png|ee03f6a714f55c9f69e008b4ad9d086f448429ec1c8bfdadee5881575bd3ee95|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0368.png|c2c5e5e822e17ba24b7aac563c9736b483869f0777199dd9bffe2471777535a5|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0369.png|4e2bab5bbd36725ed287ebdd9c1e9c4048c2670f2dd3368d0c0b6423c858f1d2|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0370.png|54084c03291c01db20514a222e024047a9edf80a133a2fa781d541466da85cf9|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0371.png|3ea82ef023c0fe5d7d90a659a54a895b88b1260ef1dbb810bf185e5ec1793446|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0372.png|17f4569b9c241d0f6fc4ca96f33b489c9393e01d64a3ed4abf4479895c1a764a|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0373.png|740d8282289e24a26503589dc3bbef4f151000c510d84e1b46bc04c7ebe82472|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0374.png|7944b8378febe49d9d7377bc59a792545fec0530d6beeb3178ff25f4e946e00c|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0375.png|1492b39cfd2830d54eb68ea375cd9edc7c5b6b6ae888ca84875e5b2ab1de6312|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0376.png|206afefaaf7ff19d91d1a9da1bc259e1e53dfe4baf4b0d387b650f3718028a39|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0377.png|0d08d3a1f68b89f3dc9a841f06384fc8f16300e110562f56539d2a5281671deb|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0378.png|758bff23cbaf4d9c13fe3e4fc5dae5828f7e0d517531d5bd1d2531c1129ec10b|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0379.png|94a91622e820dba352e341cf571f54cd052740f5f4b08a0aae9a2ba07025012a|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0380.png|cfa60506641f5ecbce71ff8bd73f9c7f0edc7ca34745d9a8857c7012ae1dbd8b|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0381.png|8bfec0fcf0356fcf84337783a73ab300c9d0bd5fd40520890dd9c0bf195864c5|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0382.png|7054d8d0492349013d94af4d740bcf01849521c5b6d672a777427997ec3131b3|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0383.png|5d20041ae81b76c9761e00331886f1040630a983928d49656a16aeb5966faa16|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0384.png|de39d93ff20f306eb10a26bfe7d44ed0a2f1015356bc71ed946d1c729860c4c1|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0385.png|0c35223961b1ed017c48ecc0686334b49247117b7ee5ef3d4319d32c5d4a2dd6|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0386.png|795837ff7922bf70b22f47a6e8fb52905b4c4c6fc3f7aa73e39814629566eae6|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0387.png|237d8ca7971fa275f50199cb47591c8ef5e58ffa4318ebeaf7a8cdf45c413ed6|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0388.png|8662ec81023056a7301ddbc8f76689e1756834786c3c3b552cb3c5145d33cbc8|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0389.png|e289afefe322cb863d622c71780fe2f64f36011664531552410431d6819aeaa9|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0390.png|634fffd0adb61aa49305ab06e385e6dc7e8be2c2af9f6122d3d580fac015f21b|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0391.png|7f7a7304ccd22fbcf8995265514cdaddcb3812a64300abfc9738196bb1c486c4|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0392.png|aefe9cdad38f5ad4838d7263d3e97a297cc6fa842a956fba6d78268d29cb532d|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0393.png|e0e6cbf2a907e7b0f37eee1349a5e0d257cb6bd85f8dcdbec504eb89a5d8562f|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0394.png|41c8cb1024191bf764c46fd31e0ce1c1f757c9b160586f5e421c60b71974bf16|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0395.png|47a4ffb4e059e07ff2ac03b0c2527ae54c9ce57b0ce542ce8f931719d2403972|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0396.png|f794f886c1f602ba05135254737335df40ce3115f97f123c0ce3381a3ead0fca|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0397.png|7487e55d788089ab2a174d0232447a335a12e015275bf9c51bf6568e5d292eb5|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0398.png|bd2a6f2aeb612b33576bf97a6f2411144929483dc5aa4af84bad7ba768247d4a|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0399.png|84464c71b963670c0568d85d38ceb0f04b7d12c5c7e97a98efbb3877837ab647|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0400.png|7bf597c80d58b5324229bd74fcb48ed39914f767ec2adf3bd9176da1ed8d7e6f|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0401.png|856d563d3d809320a3f84b36a151c3a632ff7fb6350c5e4536a21bd3f41f07fd|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0402.png|82c5ea1a23418aa3c0eab46e496d67eda8e92db5f7c072ad42c9a5f93b4cd157|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0403.png|315f42342f8a23332cb001b9a0759667fafbb4aae49aeb0b10ec88178505fed0|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0404.png|9d5d9238b0f32465fcdecd02a82a7cf1712cc22771dd1259041523810d339f71|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0405.png|e1bf3632751254da9e84e26657aaf77fa39741fefe3bd03349d7e389b24d156f|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0406.png|249293141790f66c6508b1a54c21fb5a9744290754b7eb79711b868591ec4080|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0407.png|ba2f532e28510233a3661646270b1fc2cce35527b49d22c7fe4235c5e76bb5d1|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0408.png|7816c783982eb53b4e78e85510d75ab1a2dd22aa00c122103632de57603ddebc|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0409.png|4c5b6aa6a3fa5c98fd2606a6245595df40db31ff628e9a7227583adf02246ac1|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0410.png|e98236e9693f5ec3c03e2074bf4784e5cc940a51ab09f2604c5e3722d71a154c|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0411.png|977d342e71d8846231a030286e28bb88a294b6eafb5107813d2d9fdcc068e308|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0412.png|e567dff2c64bb67e6f656a4ee44b94b966c6059c95fb07f09402fe765c9bff69|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0413.png|f4939c51be0ee15f314bb4417cc4d2fe5d3c77a0899ea3f0a239896ec096f38c|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0414.png|cb50fd90efd792b18d1f3a3a01078a077bcb652285e0e822bf87dd554d90b8f0|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0415.png|4dc39679b02ee8ba6588e4487388315e5e04747a97fca49655e899326e72ee93|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0416.png|4f077073572d65aa327cb7d955827325a437345d387deb546c83efad638d0085|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0417.png|29aa16bbc4ce2fafe8db8741d28b1d4d5b691dff7e7bb4b13f686c344160b61f|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0418.png|1962567a9fd8f72be0c3722087931caa910ae853b83482ee9f8fbee3922ff4cc|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0419.png|0792ed3f643b483ea959f15d0578ef6d865ea7ee085137cb735cc3dbe91f304e|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0420.png|f2aefcdc9b8a77c1563c301cef0deffdd439f972280c69d1a8f26aa8141e65e3|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0421.png|6f011540f583bf428875b090832c78d168d22bea992efc910fc2a7fb0f1aa8f2|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0422.png|8dc44db552bc2dc3445411c1c52878f51c6832cd41699bde22e7869e7a418512|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0423.png|256043c3d658aefa65c26ee0ed69a08573e3790d4994814d913c05489b1c5111|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0424.png|5c8a7f3bd617083ab73c7b10d54c927481a72eb6d0ad9efbb46a0deaea58f8e2|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0425.png|1d69fbcd621f5adf327532627d3141af00e6d36e815c0ae582bf01a94d3f498f|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0426.png|da9d5976a3ef1e86f571aa676f014d47c6527a2a277a72470f4aa5a26d1e5279|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0427.png|d09c63832efe2a9bb844400c61b77ce41eb49446fb8ba1c8b7e98431f285521e|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0428.png|681f841675a5dbac8ca8c34e0c767ffa14f84b21d7917806396b0dfee1009287|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0429.png|2ce845fe3915560398bb1fc79b68152a7361760cd14ff3dc26f9c11b6b0a8438|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0430.png|23b6ce14dcd09b787e3577a0cff6a4e75c41bb783b56056b4a678f23d352ad00|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0431.png|ba09d4e51338bb5f7e41589d6164c16dfe8009792df387f44fbe3ed3881b8cf4|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0432.png|ccfcd96af283513b31450d9edbc6ab1d131c600bcc9406a4cc177e0ec3230701|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0433.png|b03ecf5a9d6c976015d7f11f81fdfd9fc4ede658e0950f38f2ba255585247d21|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0434.png|8cad179e3fa9225b70eb23a9311d5aa131e2e51591e2cdbf53a66d7b0c2109ba|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0435.png|6564ebf837c2baccda135d8b10bcaebc42d7ec9e4568fb71f7bdd869a460d270|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0436.png|7d805eabf24ffbefb415583469730f78f5ff3c98352a66e463e01e9607208b80|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0437.png|2ed866d46831499bae2a86ecd530b99bbc4fb2f3227349f091e13c2552c6147f|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0438.png|2fcc73d9d537195107c49bc8b430d34dff25bff3050118fee24453192118d74f|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0439.png|3188e5880cd995ddb3bd9fc0a66f78f31c8f322be051e449363c40121c5c983b|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0440.png|5a014db191ca919bf221c6d68f4ad9e6f3b1c8768d4ebfdfc602fab5507149e6|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0441.png|4f9d6f7deaa02afe468af9e6cef617da22536ef990e1b993aa5d60224fcb1d8e|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0442.png|68d211a14551a31a6b227a4300996613814816aa9b80a025cde32898f360df65|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0443.png|05aaa01d11a5fbde8076c50c01bba3a9c49a792065eb84f18fcd17e3067e10d6|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0444.png|4d14426d178517597f4b2aa5f83f42f64046b6ab052289ed047f987a525502dc|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0445.png|15f24be2564e2d8dedf01d2b7e785bdc862530ddea970fc669c90cc33abeaa82|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0446.png|62f2abd9fc77813e91d15a54359b3393e7fe895a54bab9011746a75bcd93f9d7|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0447.png|5d8eff622a4c1f8822d8666c95b29d8510ab61a75392a1dc6caf2c03db1d19b0|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0448.png|70a39d89adce0e13244a9457535fdc68fbc1ac932673a378b7f99bf7311aca7c|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0449.png|eeea88fe14974d3cfe9f73e584354dc497a4527d0f158bdd62dce4d1700bae34|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0450.png|2fda4e30f117e98cd8db8842daf1a8395a988e2cb8e54a16abf3479c95731a79|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0451.png|6e9e806087b44c4b0c6916f140b4089c518d9f7f1a51eda494c0fdb95c329438|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0452.png|0c9525ae72574b1ea66fc8badb4d22b6407bb8cec6d277854a71fb12e071d959|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0453.png|1f9f841cdbbef47d2b7503026943e6beaa8ebd4aa7c1c01a0a4fbd92db44dcc7|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0454.png|130a89611177992f49774011da34c067756c8de8e3dc6cb963020d5a374f9117|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0455.png|2536bc7d714eb7a2b81d834eb89324574e03253517febc7dbdbe13ed442e3c37|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0456.png|d9a62d91c40b3319810495a5e273aa53368bc1983ae306b0bb54016de510b654|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0457.png|ce76584333c2adaa61348f216599b26993d54e90150775574518a1aaa74d10fb|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0458.png|ca559388dca6b655be60e0793a5cc88f691bff24248a3fbb60f176cb6384c777|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0459.png|87137716050deef5236868494a725458028ba7e8f319df734870a9a49e59053d|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0460.png|6f4a69fbaf47bd78bd42499db0f2813beaa8149f17ff9a8be13db6c4fbdf2d10|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0461.png|d2e9f54490d6783897f932030e2d55fdcb52ba3b4ac2aa0a8e6b6cdc8d405d3c|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0462.png|a61018c31f44450190e57ee87964b5f67c80146ba3f5004a0687162c21d96511|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0463.png|db3bbb6a4cc9e65b7afcf3279dd71e01d32b7dc5a7730052b0f14008ede0f7ba|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0464.png|b377188b3fa6499319af617bda6f956137b4cf4d1b66f7d96e475bc368357dce|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0465.png|45e395b8778802d75588ed8ed4e4153eb64e0d668d32773bfd529958198b4d87|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0466.png|f0ad7c66f4e589c98eb91e96cdeb0ec14cc0b8ad723e8fe7e0d711d69b449e26|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0467.png|dd6cf39afdfe42968cc7889a9e4c9f43d2503584e3ac45893f464144fef953c1|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0468.png|b1afcd441d30e13d00a5c8c31f2165153c4922d4baa4024eb21236edb6edffb5|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0469.png|7ad92adf79069ae2c05352950048636fa8185d5dc0eeaa7d4e260965a3c1729e|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0470.png|7232928514a3c165ecaebb2299966e7652cf47a8a7aad562dc30aaf072cebf72|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0471.png|538f30dffc72a53dec315751465917ce560d4148293371f007a979ef841d9c9b|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0472.png|139d688e70a53ebf3175b69625679a7fb9e9ade77f6c6bee2dd490f71f333104|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0473.png|412192cbfe0acbab9a389bbedc71cc3680fb0c618effa6bb3efe749ca840fc8b|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0474.png|fb4a0bfc6e0663e0c538ff47c60df4ac892789215253621d20cc888f9df93945|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0475.png|79a3ec45bc59e4cf701179bab0f002abb613a9b335ecccf8711022490e1b0aa6|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0476.png|0dcca4d51ae2e5774d45b24659a712eac7acc20becad98728aca78317cf3f154|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0477.png|5e74214a1202ef02ada4b5a73348bb9504ac97e1950610a65bc3abb50bb4e456|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0478.png|578fcf3def5a5e547303b4f4ba929beace91fddb937a0abba7f1b6786ce23730|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0479.png|8dd5a91576b5af7bf5e219d14ccde45e647cb4ce4add8b572fbb72c18eae3579|
|C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\frames\frame_0480.png|5504452fd54caeea68920b661d9bb13a4bf7ef114918c8ea5f81c09fbfa663bd|
