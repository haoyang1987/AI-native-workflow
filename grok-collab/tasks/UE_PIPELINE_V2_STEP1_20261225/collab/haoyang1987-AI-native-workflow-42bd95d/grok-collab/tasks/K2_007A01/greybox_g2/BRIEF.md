# BRIEF · K2_007A01 灰模 G2（16–26s，S05–S06）
- 日期：2026-11-12（北京时间）；hop=1；派活：素材制作（Grok）；执行：公司 PC BJQJPC-0853 Codex
- 档位：gpt-6-astra，reasoning effort=ultra，speed=default（priority 禁开）——镜头接续 + 尸潮阵型视觉判断（AGENTS §6.1 第 3 条）
- 截止时间：自 HEADER_OK 起 90 分钟（Asia/Shanghai）。派活岗只建该时刻的一次性兜底例程，禁止周期性看守；到点无 EXIT 则一对一报 Jarvis，到点后例程自删、不续期。
- 工程目录 W=`C:\Users\Administrator\k2_replica\K2_007A01_greybox_g2`（新目录，禁止覆盖旧 G1 树 `K2_007A01_greybox_g1`，禁止写入 `K2_007A01_layout_l2`）
- 流程 skill：`codex-dispatch`、`blender-greybox-delivery`；本阶段止于 G5，不开 Seedance。
- **启动条件：MCP（127.0.0.1:9876）空闲；无第二份 Blender、无本任务 RUNNING.lock。006 G2_PHYS / Seedance / 旧片拼接均不在本会话。006 G1_PHYS 补实时回放等本阶段官方收口后再开，本会话不做。不得杀其他任务进程。**

## 1. 目标一句话
浩洋 2026-11-12 12:01（Grok 选择卡）定：「007 继续做 16–26 秒，尸潮改成参考那样成片压过来」。本阶段只做第二段（16–26s，S05–S06）：从已核收 G1 结束姿态与镜头无缝接续向东撤，并把尸潮从 G1 的窄队列改成参考片那样宽密、成片压过来的阵型。交出可播灰模片 + 穿插=0 + 俯视动线；不改母版、不重渲 0–16s、不渲 26s 之后、不开 Seedance。

## 2. 版本与输入锁（SHA256 全长）
- 母版 M=`C:\Users\Administrator\k2_scn01\v3e_r9_build`（只读）：assembled `K2_SCN01_assembled_v3e_r9.blend` = 9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297；modules `K2_SCN01_modules_v3e_r9.blend` = 17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399
- 起点工作复制件（只读源，禁止改 G1 树）：`C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\work\K2_007A01_greybox_g1.blend` = 9d1bff579aa08d5e84d758da98bf09eb6115703e78819cd66603e406f7c44c92。拷到 `W\work\K2_007A01_greybox_g2.blend`。拷前把源件 SHA 写入 `qa\g1_copy_sha_before.json`，拷后先核工作复制件与源件一致再改，只改本目录。
- 已核收 G1 成片（只读，不覆盖）：`C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\K2_007A01_g1_S01-S04.mp4` = 182246d2c166a437b4adb8778a13d127475814cf6309ad90fcb2c65fce36168b（H.264、16.000s、480 帧、30fps、720×900）。G1_r2 官方 PASS：EXIT_G1_r2.json = 757ff0cc3f11cb6b88f6896dbdbf03254f1750f606ad199c7e4a2c49ea86a403。
- G1 结束镜头（必须接续，禁止跳切）：t=16.000s / 记录帧 481，location=`[18.0, 29.0, 10.0]`，rotation_degrees≈`[30.00183815571279, -8.24771547199838e-06, -89.999995674289]`，lens_mm=14.0，sensor_width_mm=36.0，shift_y≈-0.0845。来源 `greybox_g1\qa\camera_parameters.json`。G2 第 1 帧（本段 16.000s）镜头与英雄/小队姿态须与此对齐，之后沿 y=29 继续向东。
- L2 源（只读，禁止改 L2 目录）：`C:\Users\Administrator\k2_replica\K2_007A01_layout_l2\work\K2_007A01_layout_l2_copy.blend` = 8bbe03d2dfd6ef33f0db4ccbb3893e9917e5d57b54116817cbc05a819e4df6f2
- 参考片 `W\ref\1614_20260917-150825.mp4` = 2bcd92ac3923ec8585099c152d9ae6d2967934519b8fdefaa20bcc72b65fa79f（50.83s / 1525 帧 / 30fps / 720×900；本段只用 16–26s）
- 布局锁（浩洋 2026-11-11 23:49 批布局，动线不得改）
  - shotlist = 8b98815278b989dc6160c0447bef08c35127e88c76d380cc42850f1335bde200
  - overview = 536fbcd824ca705320efe36334b2f1d080f9192bd114f870f1b52f77af671359
  - tile_note = 6693bdaae65dd225dbfc5c95c6cec4ef01923ab7e0fce44ca034a171b1202481
  - S05 = b0999d50c5e83b66827fae27f19bc014f45b917bbcc16f2ea4df2a64feefe995
  - S06 = d5a1655d7dc1b60183d7228b311c2cba46d6a89196a93e28df10d60fdb9cd894
  上述文件放入 `W\ref\` 与 `W\ref\layouts\`，文件名与 layout_l2 相同。
- 已核只读勿覆盖：EXIT_L2.json = b026889f2bac39544f774d9908b33a67d98de4a944d16271d922d9ea194960c5
- 创意拆解 `W\ref\CREATIVE_breakdown_v0.md` = 34b5ee981f0dfd0da0d94a391dae63a52cbf4193995a518e9bdbb3939645578b（资料）。规则：`W\_rules\AGENTS.md` c6db5437b9d7e352ad645b02c955117a49f3becb401ac77393315c29797cb974（只读 §6）；`W\_rules\K2.md` 6e0eb753a21f6647ee2fbc77847f207b21dfcc562028434f976cd2dfc40c6505

## 3. 冻结项与禁改项
- 母版 M 只读：不写、不覆盖、不回写；开工前、收尾后各核一次 SHA，写 `qa\base_sha_before.json` / `qa\base_sha_after.json`。
- 已批准 L2 动线保持：后撤中心线 y=29，主段 x=2–35.5；第二段 `ROAD_NORTH_TILE_02`（几何接合 x=36.484，逻辑接缝 x=35.5）。不得改路线重排，不得回写母版或改 L2 / 旧 G1 工程树。穿插冲突时穿插=0 优先，局部微调须写入 STATUS（事实/假设/待验证）。
- 16s 是会话分段点（S04 结束 / S05 开始），不是已批准跳切。必须从 G1 结束姿态与镜头接续，不得为「接上」新造穿过实体的连接动线，不得把 16s 写成切镜。
- x=14 / x=26、「镜头是否出台阶」、门/武器触发时序仍为待验证；无新证据不得改写成已验证，也不得把镜头带出台阶。
- 灰模口径（K2.md）：无贴图灰阶，禁 ImageTexture，禁「贴图去色」；UI/FX 只留锚点。加人门/武器/Boss/CTA 继续用 L2 占位，除非 C18 资产库已有可复用正式件（有则复制入库，无则保持占位并写入 STATUS）。不把占位登记进正式模块库。
- **尸潮阵型（本阶段硬改点，浩洋 12:01 原话）**：改成参考片那样「成片压过来」——宽密、成面/成片从东向西压，不得再排成 G1 那种单列窄队。方向仍为东→西，纵深约 12m。G2 第 1 帧（t=16.000s）起就必须是宽密阵型，不要在本段中途再从窄队切到密阵。0–16s 的 G1 成片保持原样、本会话不重渲；接缝处阵型会跳变，把这点写入 STATUS 软注，不要自行返工 G1。
- 「200–380 可见实例」仍是假设，不得当成数量硬门。本段用可读的灰色实例或代理拉出宽密阵型，把实际可见数量、排布范围（左右宽度、纵深）写入 STATUS 与 `qa\horde_formation.json`。
- 不渲 26s 之后（S07–S10 / Boss / CTA），不拼 0–26s 全片；不调用 Seedance；不上传、不发布、不对外发消息（C14）。不重渲、不覆盖 G1 成片与 G1 工作复制件。
- Blender 只经 runner 已起的 MCP 宿主（127.0.0.1:9876），`--background --factory-startup`，日志进 `W\logs`；不自起第二个 Blender；不杀进程；会话内不 sleep/轮询；不改 `~/.codex/config.toml`。
- 006 任何阶段不在本会话范围内。

## 4. 硬门与验收（EXIT 机器门）
- 片段规格：10.0s、300 帧、30fps、720×900（与参考片一致，不要改成 800×1000）；内容为参考时间轴 16–26s。产物 `out\K2_007A01_g2_S05-S06.mp4`（H.264，无音轨）。
- 本段覆盖：S05 16–20s 加人门 +3（`K2_L2_GATE_ADD_02@x=26` 为本段可见占位，触发时序仍待验证）；S06 20–26s 武器 / Boss 前（`K2_L2_WEAPON_ICON_02@x=32`）。小队沿 y=29 向东撤，从 x≈18 继续前进。
- 镜头接续：`qa\camera_vs_g1_end.json` 必须写明 G2 第 1 帧与 G1 结束镜头的位置/旋转/焦距差值；位置差与旋转差须小到接上看不出跳切（记录数值，不得口头声称连续）。成片镜头保持斜俯视透视跟拍，禁止改成正下方 ORTHO。
- 尸潮证据：`qa\horde_formation.json`（阵型=wide_dense_press，is_narrow_queue=false，可见数量、宽度、纵深、来向）+ 至少一张俯视尸潮排布图 `out\K2_007A01_g2_horde_top.png` + 并排图里能看出成片压过来，而不是一条窄队。
- 穿插=0：`qa\K2_007A01_g2_collision_summary.json` + 逐帧 CSV；hits=0。本段无「要砸墙」清单，不得隐藏/切开母版墙体或道路。动态尸潮实例排除在胶囊固体之外，但仍须与地面/未破墙做碰撞；角色与墙/家具 hits=0。
- 俯视：`out\K2_007A01_g2_top_S05.png` / `_S06.png` 与总览 `out\K2_007A01_g2_top_overview.png`；路径沿中心线，不穿实体障碍。
- 镜头对照：每镜一张「参考帧 vs 灰模帧」`out\compare\K2_007A01_g2_S0n_sidebyside.png`（S05、S06）。
- `qa\greybox_review.json`（静音、小屏、关键帧联系表）。**G5 实时静音回放为硬项**：用已跑通的 ffplay 方法（可见窗口、静音、正常速度、不跳播），墙钟 ≥10.0s；写成 `qa\g5_playback.json`（performed=true 仅当确实完整播放）。Chrome/UI 自动化失败就直接用 ffplay，不要再空耗一轮。环境再次拒绝就如实写 FAIL，不得用解码或连帧图冒充实时回放，不开 Fin-only。
- 先查 C18：英雄/小队/尸潮优先复用已有资产。
- STATUS 简体中文 UTF-8，写完回读，出现 `?` 乱码须重写。session 写本轮真实会话 id，不要写 unknown。
- EXIT：`W\EXIT_G2.json` = {result PASS|FAIL, session, stage:"G2", base_sha_before, base_sha_after, evidence:[{check,path,sha256}]}，mp4、collision、俯视图、并排图、horde_formation、camera_vs_g1_end、greybox_review、g5_playback、工作复制件、g1_copy_sha_before、base_sha_before/after、STATUS 各一项。用合法 JSON 一次写成（UTF-8 无 BOM），禁止在 JSON 后再追加字面量。runner 校验须在覆写 EXIT 前先备份；复核文件存在、SHA 一致、mtime 晚于本会话开始、母版前后 SHA=锁值、G1 树锁值未变、L2 目录锁值未变、collision hits=0、mp4 为 10.0s±0.08 / 300 帧 / 30fps / 720×900、horde_formation.is_narrow_queue=false；任一不符改写 FAIL。

## 5. 浩洋最新原话（仍生效）
- 2026-11-12 12:01（Grok 选择卡）：「007 继续做 16–26 秒，尸潮改成参考那样成片压过来」
- 2026-11-12 09:24（Grok 选择卡）：「007 按现版 L2 布局开灰模」
- 2026-11-11 23:49（私聊）：「那两个片子的布局我没什么太大问题，先继续推进吧，我先睡觉了」
- 2026-11-11 15:45（K2 群）：「尝试用blender我们搭的场景母版和MCP复刻这两条素材」

## 6. 当前一步 / 下一步
- 当前：G2 的16–26秒已完成编辑、300帧渲染与全部自检；300帧穿插hits=0，最小保守净距0.0500156257m；相机和原有两人起点差值均为0；ffplay实时静音回放10.172471秒。工作副本已保存，M/G1/L2锁定文件前后SHA一致，MCP缓存已删除。正式结论以EXIT_G2.json及官方验证结果为准。
- 本轮真实会话：01a1cdf2-68ae-7600-b96c-0c2a97c53a80；hop=1。交付目录仍为本W，不写旧树。
- 下一步：素材制作收EXIT与证据交Jarvis核收。本会话止于G5；不自动开26秒之后、Seedance、G1返工或0–26秒拼接；006任何工作仍不在本阶段。

## 7. 已知软注
- 16秒处尸潮阵型直接由G1窄队列变为宽密阵列；G1成片未动。第一帧真实可见155个，横宽7.10m、纵深12.20m。关键帧可见数155/142/133/105/97；后半段保持围墙而局部留空。
- 角色仅局部绕开比例人形和咖啡桌；英雄y范围27.76–29.56，相机仍沿y=29。母版墙体、道路与家具未移动、隐藏或切开。
- 加三人演示时间19.3/19.5/19.7秒属灰模假设。x=14/x=26、镜头是否出台阶、门/武器正式触发时序继续待验证；约40m、第二tile约6.5m、尸潮200–380仍为假设。
- C18主角/骷髅网格复用；门、武器仍为L2占位，Boss/CTA不激活。小屏武器文字偏弱，部分门标签受现有几何遮挡；灯光曝光保持G1。未把占位登记进正式资产库。
- MCP缓存已清；本阶段无需续旧会话。任何后续阶段须另开授权范围。
