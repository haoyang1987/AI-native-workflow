你在公司 PC 的新工作目录做 006「裂巷救援」拓展战斗 v1.4 实现。制作流程走 Codex。底座是本目录 official/006_editor_compare_playable.zip 的只读拷贝，不要悄悄换成 EFFECT_3、Mac 另包或旧工程。

必读：materials/BRIEF_IMPLEMENT_v1_4.md（派单正文）、materials/TECH_PLAN_v1_4.md、materials/CONFIG_V1_4_ADDENDUM.json、materials/LEVEL_PLAN.md、materials/DECISIONS_v1_4.md、materials/WORDING.md。需要旧尺度、坐标或双门时再读 materials/FREEZE_TECH_PLAN.md（只读不改写）及其所列 materials/TECH_PLAN.md、materials/TECH_PLAN_v1_3.md、materials/CONFIG_APPROVED_SNAPSHOT.json。v1.4 未列出的尺度、坐标、双门、半径、质量、升棚/升球花费仍认旧稿。不要读 TASK 历史来改已冻口径。

目标：以编辑器对照包为底座，按已冻 v1.4 增补做出可运行的 006 拓展战斗正式包。本轮先出包，不做桌面实拖，不要因屏保或桌面核验尚未可跑就整条停住，也不要解锁、关屏保或轮询。

实现不得默改：
- 保留对照版物理和操作；美术往 EFFECT_3、006 原片和 K2 靠（牌楼、仓棚、墙面铁丝、光影、镜头留白）。compare/006_v1.3_effect_3_playable.zip 只作美术对照，不当改写起点。
- 冻结坐标里的既有实例不要重摆，只新增 Boss 脚点 C-boss (0.00, −17.20)，面朝 +Z。
- 不要整份搬晨湾 schema.mjs / march/runtime.mjs。按 skill 补稳定字段：墙段档位、砖类型、血量、伤害。
- 8 段初档可破掉普通砖 24 块；B-front/B-back 要 2 档、C-front/C-back 要 3 档，掉高级砖 12 块；墙上不挂血条；升棚仍 8/12 普通砖，满级货架 4+12=16；小怪 30 血、球伤害 10/15/30，C-boss 90 血掉 12 币，全图金币 48，升球仍 10/12；命中仍走 4 m/s 与 1.15 Ns 双门；待救者不受击；救出 C 房须先清掉小怪和 Boss。
- 半径 0.34/0.425/0.51 m、每档质量 2.80 kg、链长 2.16 m、门净宽 3.00 m、墙顶 2.40 m 不改。必须改门才能保住破墙/打怪则停住交回，不得自行改门。发现技术说明有错则停止实现、交回修订，禁止静默回退。
- 不改已冻 CONFIG 快照字节；v1.4 数值只按增补落地。不要改共享 TASK.md / 规则层。不要改全局 config.toml。一律不得删除任何文件。公司原片/模型/内部工程不得默认上传外部 AI。不要踩 006_editor_compare、EFFECT_3 核验目录、任何 007 目录。

用词必须按 materials/WORDING.md：转圈用原话「身体跟着动，不能只有铁链在甩」（甩=U+7529），不得写完整链弧/绕身一周才算过；不得挤进左侧长凳（凳=U+51F3）。STATUS 写「左侧长凳」，禁止「长决」「长击」。

硬门（本轮能生成的自检，不是桌面手拖收口）：
- 底座与契约文件 SHA 必须与 BRIEF 一致，不得改写这些原件或只读副本。
- 初档能砸开 A 房墙并打掉普通骷髅且跳出伤害数字；1 档砸不开 B-front；2 档能砸开并拿到高级砖；3 档能砸开 C-front、打倒 Boss；C 房救援条件含清掉小怪和 Boss；升棚只消耗普通砖。
- 官方 EXIT=PASS 只表示能生成（及本机/工作副本能打开的证据若有）。能生成 ≠ 能跑 ≠ 桌面手拖 ≠ 效果定稿。不要把 CDP 探针写成手拖 RAN。不要把包发给浩洋。

只读原件期望 SHA（复算后须一致，严禁改写）：
- official/006_editor_compare_playable.zip SHA256 69445d927e77422a953f22bfe9d1b857c194ed20c4d1bbd17cff723ad51b6ea5（11160974）。不要用 Mac 另包 351a1a2d…。
- compare/006_v1.3_effect_3_playable.zip SHA256 08b70208d289247554ce55e853dffff2a9a376c4b0db187bffea5f8f806760f9（6339129）。

禁止 resume：01a22b44-58d2-7952-9a11-827d963aff60、01a22590、01a224bc、01a2216d、01a22165、01a221c5、01a21d0f、01a21db6、01a21fac、01a21e20、01a220d8、01a21bbb、01a22267 及更早禁名单。必须全新会话。不要 danger-full-access，不要 bypass，不要 --resume。

方案尽量简单。不影响效果的细节不得停流程。广告体积、9:16 录屏等次要，不挡交包。

产物写在本工作目录（不要覆盖对照包/EFFECT_3 原件或只读副本）：
- 可运行正式包：006_v1.4_expand_combat_playable.zip（新 SHA）。Windows 与 Mac 都能解压启动（保留 Unix 属性，含 start.command 与 start.cmd），并在 STATUS 写明本地启动方式。
- STATUS_IMPLEMENT_v1_4.md（简体中文 UTF-8，无 BOM）。
- EXIT_IMPLEMENT_v1_4.json：必须含 result（PASS 或 FAIL）、session、stage（IMPLEMENT_v1_4_EXPAND_COMBAT）、evidence 列表；每一项是 {"check","path","sha256"}，SHA 写全长。空 evidence 不能写 PASS。
HEADER 由 runner 实核后写，不必你改 runner 锁文件。

分层验证必须分开写：能生成、能跑、是否已在本机实拖过、效果是否收口、是否已定稿。不要混成一道门。FAIL/ASK 不自动重开。不要自建例程。不要给浩洋发消息。
