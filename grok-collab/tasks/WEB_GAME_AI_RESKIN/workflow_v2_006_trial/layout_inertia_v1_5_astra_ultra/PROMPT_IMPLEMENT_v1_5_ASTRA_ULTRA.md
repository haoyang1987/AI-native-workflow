你在公司 PC 的新工作目录做 006「裂巷救援」布局与操作 v1.5 的 Astra Ultra 再实现。制作流程走 Codex。档位必须是 gpt-6.2-astra / ultra / default。改写起点是本目录 official/006_v1.5_layout_inertia_playable.zip 的只读拷贝，不要悄悄换成 v1.4、对照包、EFFECT_3、Mac 另包或更旧工程。不要写入 006_layout_inertia_v1_5、006_expand_combat_v1_4、006_editor_compare、EFFECT_3 核验目录或任何 007 目录。不要覆盖盒上或本机已发 v1.5 正式包原件。

开场只读：rules/START.md、rules/AGENTS.md 第 6 节、rules/K2.md、rules/PLAYABLE_DEMO_WORKFLOW.md（需要时再读 rules/PLAYABLE_COMMON_RULES_v1.1.html）、materials/BRIEF_IMPLEMENT_v1_5_ASTRA_ULTRA.md（派单正文，SHA256 5a35628f85e96971178a7d3f8ffc8ca8fe5dd1d38a982d1db4709c0d5f6f3e8e，13312 字节；旧稿 44696935… 与 14f796a8… 作废，不要再引用）、materials/FREEZE_TECH_PLAN.md（当前冻结登记，只读不改写，SHA256 228c5d2a52943f506592e54d5f0cb42ba6a8ae627b4c1af29b3143e382c1de46，6741 字节）及其表内全部契约、official/006_v1.5_layout_inertia_playable.zip 只读拷贝、frames/orig/ 原片抽帧。不要读 TASK 历史来改已冻口径。不要把原片视频字节发送到模型会话或上传外部 AI。

下面两节必须按原文执行，不得改写口径。不得借课题定位自行加门、解冻或改契约。本轮仍按已冻 v1.5 契约先交可运行正式包；广告体积、9:16 录屏等次要，不挡交包。仍不得改冻结数值或坐标。

## 课题定位与完整目标

试玩 demo 这条线，是希望做成网页版的原型玩法验证：先把一条可操作的玩法在网页里跑通，验证循环和手感是否成立，并要能支持把验证过的原型录成素材视频，供后续投放或创意库使用。006「裂巷救援」是这条线上的垂直切片，用来把工作流跑通，不是一次性演出包。

本轮仍按已冻 v1.5 契约先交出可运行正式包，让浩洋能实拖核验收效果。干净录屏导出的规格与实现以已冻技术说明为准；广告体积、9:16 录屏等次要，不挡本轮交包。不得借课题定位自行加门、解冻或改契约。

## 最终要达成的目标（做成什么样）

玩家在这一局里，应能亲手在开敞基地和纵向裂开的巷道之间控制英雄，只用单摇杆走位，靠移动的物理惯性把铁球甩起来：砸碎拦路的石墙、打到游荡的骷髅和 Boss、救出三间房里的三名待救者，并把砖运回基地扩建仓棚、用金币把铁球升到更大更有伤害。这是一局随时可操作的完整玩法，不是定时动画；玩家始终有完整摇杆控制。

实拖时应能直接看到这些效果（细则只读创意方案与效果目标，不得另改已冻数值或坐标）：
- 场景布局靠近 006 原片，不是上一版（EFFECT_3）的布局或构图；K2 风格可用，但空间关系跟原片走。
- 转圈时角色身体跟着动，不能只有铁链在甩；须在只用单摇杆走位时就能看出是人在带链转，只靠手臂、躯干不转不算过。
- 铁球要能甩开、带得动、有份量，松手后继续受惯性，不得强制收回。
- 用这样的甩动去砸可破坏墙时，墙要能稳定砸开，破口可以走进去；打骷髅要有伤害，升级铁球后伤害增加，也能砸开更高等级的墙。
- 美术第一眼明显更贴近 K2 正式资产，样式和整体比例仍对标原片：夸张、好认，不必按写实抠。上一版美术稍好、对照版物理和操作更好，这一版要在同一套已冻契约里把这两头都尽量做上去。
- 转圈不得挤进左侧长凳。不改成双球。

只读依据（字节不改）：CREATIVE_PLAN.md 第一节（SHA 见冻结登记）、EFFECT_GOALS_v1_3.md 第 2 节四点（同上）。第九章建议改值仍只作观察，不得写入实现。

浩洋原话必须按原句执行：
考虑把试玩demo的任务在codex上用6.2 astra ultra再做一次，可以基于通用规则文档新建会话来做。
哦对了还有个规则补充，给codex的话，可以把我们最终想要达成的目标也同步给他。
尤其是用高级模型的时候，把我们要做什么东西补充进去，比如试玩demo是希望能够做网页版的原型玩法验证，并能支持录制验证原型的素材视频，之类的完整项目/课题定位和目标。
场景要靠近视频的布局，不是上一版的，还有就是操作规则上，只需要单摇杆移动就好，不需要单独操作铁球，铁球是靠移动的物理惯性模拟甩起来的。
转圈验收原话仍生效：身体跟着动，不能只有铁链在甩。须在只用单摇杆走位时就能看到。
仍有效：不要因为不影响效果的细节问题就终止流程；正式包一出来就交实拖，不要只交截图或短录屏就停。

必读契约（字节不改）：materials/TECH_PLAN_v1_5.md、materials/CONFIG_V1_5_ADDENDUM.json、materials/LEVEL_PLAN_v1_5.md、materials/DECISIONS_v1_5.md、materials/WORDING.md、materials/COORDINATES_IMPLEMENT_v1_5.md（已冻新坐标表，本轮不得重摆或改这些坐标；C-boss 脚点为 (1.40, −19.18)，面朝 +Z；左侧长凳为 base-bench-left (−4.28, 9.55)）。v1.4 契约正文不改：materials/TECH_PLAN_v1_4.md、materials/CONFIG_V1_4_ADDENDUM.json、materials/LEVEL_PLAN_v1_4.md、materials/DECISIONS_v1_4.md。需要旧尺度、双门或效果目标时再读 materials/FREEZE_TECH_PLAN.md 及其备份 materials/FREEZE_TECH_PLAN.md.bak_v1.5、materials/FREEZE_TECH_PLAN.md.bak_v1.4，以及 materials/TECH_PLAN.md、materials/TECH_PLAN_v1_3.md、materials/CONFIG_APPROVED_SNAPSHOT.json、materials/CREATIVE_PLAN.md、materials/EFFECT_GOALS_v1_3.md、materials/EFFECT_GOALS_v1_3_DECISIONS.md、materials/K2_ASSETS_RAW_INVENTORY_v1_3.md。v1.5 覆盖布局对标与操作输入；已冻坐标以 COORDINATES_IMPLEMENT_v1_5.md 为准；v1.4 未改的战斗、经济与物理仍认旧稿。

布局主对标本目录 frames/orig/ 抽帧（尤其 orig_t00p00_open.png、orig_t07p00_inside_breached_room.png、orig_t35p00_later_art_layout.png）。不要拿 EFFECT_3 当布局或构图样板。坐标已冻结，必须与已冻坐标表一致，不得重摆。循环仍是 1 个开敞基地 + 纵向 3 间房。墙段 ID、房间角色和档位映射保持不变。

输入只保留 {x,z}。必须去掉独立甩球：空格、按住场景、第二摇杆、swing 位、按住驱动握把、甩球按钮。试玩摇杆随手指触点浮现，不固定位置。WASD 或方向键只映射为同一套移动，不能变成第二种甩球操作。铁球靠走位惯性甩起，松开摇杆后球链继续接受惯性与接触，不得在松手时被强制收回或冻结。「握把发力甩开」不再作为单独操作门，改看走位惯性能否把球甩开并仍有份量。转圈验收原话「身体跟着动，不能只有铁链在甩」须在只用单摇杆走位时成立。不得写成完整链弧或绕身一周才算过。转圈不得挤进左侧长凳。

不得默改：半径 0.34/0.425/0.51 m、每档质量 2.80 kg、链长 2.16 m、门净宽 3.00 m、墙顶 2.40 m、梁下净高 2.30 m、砸墙/打怪双门 4 m/s 与 1.15 Ns、升棚 8/12 普通砖、容量 8/12/16、升球花费。墙上不挂血条。待救者不受击。不改成双球。8 段初档可破掉普通砖 24；B-front/B-back 要 2 档、C-front/C-back 要 3 档，掉高级砖。小怪 30 血，伤害 10/15/30，Boss 90 血掉 12 币，全图金币 48。救出 C 房须先清掉该房小怪和 Boss。3 档大球仍须能过 3.00 m 门洞。必须改门、改半径/质量/链长、改已冻坐标或改已批数值才能保住砸墙或打怪则停住交回，不得自行改这些项。发现技术说明有错则停止实现、交回修订，禁止静默回退。不要整份搬晨湾 schema.mjs / march/runtime.mjs。不要把移动城堡录屏或 16:9 编辑器壳当 006 动作或布局样板。本线底座仍是研发 skill 开发架构 / 对照版衍生包。

用词必须按 materials/WORDING.md：甩=U+7529，凳=U+51F3。STATUS 写「左侧长凳」，禁止「长决」「甥」。

只读原件期望 SHA（复算后须一致，严禁改写）：
- materials/BRIEF_IMPLEMENT_v1_5_ASTRA_ULTRA.md SHA256 5a35628f85e96971178a7d3f8ffc8ca8fe5dd1d38a982d1db4709c0d5f6f3e8e（13312）
- materials/FREEZE_TECH_PLAN.md SHA256 228c5d2a52943f506592e54d5f0cb42ba6a8ae627b4c1af29b3143e382c1de46（6741）
- materials/COORDINATES_IMPLEMENT_v1_5.md SHA256 5eb316bdb6bfaed503e6563bb5723fc1828538c0b9ac189186b52538158cc56b（4658）
- official/006_v1.5_layout_inertia_playable.zip SHA256 b27a7b4243f5e1763b730db9cff3349502e5dc761324931a3213373db859678e（11175941）
- 不得覆盖：v1.4 ae67c3ac354a4bfab2addd6ac59a5ef0cbf9f6852886e6572d3c6a0bac5b305f（11163607）；对照包 69445d927e77422a953f22bfe9d1b857c194ed20c4d1bbd17cff723ad51b6ea5（11160974）；EFFECT_3 08b70208d289247554ce55e853dffff2a9a376c4b0db187bffea5f8f806760f9（6339129）。不要用 Mac 另包 351a1a2d…。

本轮先出包，不做桌面实拖，不要因屏保或桌面核验尚未可跑就整条停住，也不要解锁、关屏保或轮询。官方 EXIT=PASS 只表示能生成（及本机/工作副本能打开的证据若有）。能生成 ≠ 能跑 ≠ 桌面手拖 ≠ 效果定稿。不要把 CDP 探针写成手拖 RAN。不要把包发给浩洋。

禁止 resume：01a22c01-2ce0-7f13-b685-c75064b0cd1e、01a22bd1-1015-7532-bd12-dd38c69d390f、01a22b44-58d2-7952-9a11-827d963aff60、01a22590、01a224bc、01a2216d、01a22165、01a221c5、01a21d0f、01a21db6、01a21fac、01a21e20、01a220d8、01a21bbb、01a22267 及更早禁名单。必须全新会话。不要 danger-full-access，不要 bypass，不要 --resume。不要改全局 config.toml。不要改共享 TASK.md / 规则层。一律不得删除任何文件。

方案尽量简单。不影响效果的细节不得停流程。广告体积、9:16 录屏等次要，不挡交包。不得借课题定位自行加门、解冻或改契约。

产物写在本工作目录（不要覆盖 v1.5/v1.4/对照包/EFFECT_3 原件或只读副本）：
- 可运行正式包：006_v1.5_astra_ultra_playable.zip（新 SHA）。Windows 与 Mac 都能解压启动（保留 Unix 属性，含 start.command 与 start.cmd），并在 STATUS 写明本地启动方式。
- STATUS_IMPLEMENT_v1_5_ASTRA_ULTRA.md（简体中文 UTF-8，无 BOM）。须确认坐标与已冻坐标表一致，并写明「左侧长凳」。
- EXIT_IMPLEMENT_v1_5_ASTRA_ULTRA.json：必须含 result（PASS 或 FAIL）、session、stage（IMPLEMENT_v1_5_ASTRA_ULTRA）、evidence 列表；每一项是 {"check","path","sha256"}，SHA 写全长。空 evidence 不能写 PASS。
HEADER 由 runner 实核后写，不必你改 runner 锁文件。

分层验证必须分开写：能生成、能跑、是否已在本机实拖过、效果是否收口、是否已定稿。不要混成一道门。FAIL/ASK 不自动重开。不要自建例程。不要给浩洋发消息。
