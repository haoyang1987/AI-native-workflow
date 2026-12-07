# 006 拓展战斗 v1.4 · 实现 BRIEF

- 日期：2026-11-30（Asia/Shanghai）
- 阶段：IMPLEMENT_v1_4_EXPAND_COMBAT（hop=1，新会话）
- 批准：浩洋 17:17 在 Jarvis 私聊选择卡点选「按这个方案解冻并开工」（父端已用 ReadTranscript 核见卡片 outcome，不是只凭转述）。前一张卡已选「这一版就把升级破墙、更高资源、伤害数字和 Boss 一起做进去」。

## 目标一句话

以编辑器对照包为底座，按已冻 v1.4 增补做出可运行的 006 拓展战斗正式包，官方 EXIT=PASS 后交 Jarvis 转浩洋；本轮先出包，不做桌面实拖。

## 当前版本与包 / CONFIG 锁 SHA

- 技术说明增补 v1.4：`expand_combat_v1_4/TECH_PLAN_v1_4.md` SHA256 `3181138b0826c65d7285e591491f32584b971b95636d7e067e6b36f5f9d3f555`（5866）
- 已批数值增补：`expand_combat_v1_4/CONFIG_V1_4_ADDENDUM.json` SHA256 `2bbcbb0228fe169ea2101705b1431ed5828916d9a430deffa72e889c12d6aab5`（2938）
- 行动表与空间表：`expand_combat_v1_4/LEVEL_PLAN.md` SHA256 `fc92ae043801fedf319ff4a99bec68e2d6deae3e1ac476195a49b151c477f11e`（8036）
- 拍板：`expand_combat_v1_4/DECISIONS_v1_4.md` SHA256 `daf889e5ab228bb7846c6bfc336f86f139ec0d49ddab9fb143c0ed25fa31355d`（1659）
- 用词：`expand_combat_v1_4/WORDING.md` SHA256 `6738499bc619e3f2147094da0c6c6a5abcdd12265bc78944c10e37aeb1f3f8b8`（379）
- 当前冻结登记（只读，不改写）：`FREEZE_TECH_PLAN.md` SHA256 `0a6ecf11347b47f58814760e21db9888ebfe5c2bba123f4380a094c7e1d5ff40`（8372）
- v1.2 正文 `TECH_PLAN.md` SHA256 `c4b227eefd02d6edbedea0f1ce759f104f90d4aa326e464c39e06d1ac8e0cb49`（34285）；v1.3 增补 `TECH_PLAN_v1_3.md` SHA256 `4743f1c87c51a93178c316c3ce5b1e979da99671e8bdd01fc72b5952a342d4fa`（8201）；已冻 CONFIG 快照 SHA256 `90f61c67fe504c87a9a97a12175599a48a90c1f75df4ec43c38de57ec270862e`（2476）。以上旧正文字节一律不改。v1.4 未列出的尺度、坐标、双门、半径、质量、升棚/升球花费仍认旧稿。
- 底座只读原件：`006_editor_compare_playable.zip` SHA256 `69445d927e77422a953f22bfe9d1b857c194ed20c4d1bbd17cff723ad51b6ea5`（11160974）。不要用 Mac 另包 `351a1a2d…`。EFFECT_3 官方包只作美术对照：SHA256 `08b70208d289247554ce55e853dffff2a9a376c4b0db187bffea5f8f806760f9`（6339129），不当改写起点，不得覆盖。

## 冻结项与禁改项

- 不改已冻 CONFIG 快照字节；v1.4 数值只按增补落地，不得默改。
- 不改：半径 0.34/0.425/0.51 m、每档质量 2.80 kg、链长 2.16 m、门净宽 3.00 m、墙顶 2.40 m、砸墙/打怪双门 4 m/s 与 1.15 Ns、升棚 8/12 普通砖、容量 8/12/16、升球 10/12、12 段墙既有坐标、6 只普通骷髅与 3 名待救者原位。墙上不挂血条。待救者不受击。
- 只新增 Boss 脚点 `C-boss` (0.00, −17.20)，面朝 +Z；不重摆既有实例。
- 已批分档与掉落不得改：8 段初档可破掉普通砖 24；`B-front`/`B-back` 要 2 档、`C-front`/`C-back` 要 3 档，掉高级砖 12。小怪 30 血，伤害 10/15/30，Boss 90 血掉 12 币，全图金币 48。救出 C 房须先清掉该房小怪和 Boss。
- 保留对照版物理和操作；美术往 EFFECT_3、006 原片和 K2 靠（牌楼、仓棚、墙面铁丝、光影、镜头留白）。
- 不要整份搬晨湾 `schema.mjs` / `march/runtime.mjs`。按 skill 补稳定字段：墙段档位、砖类型、血量、伤害。
- 禁止 resume：`01a22b44-58d2-7952-9a11-827d963aff60`、`01a22590`、`01a224bc`、`01a2216d`、`01a22165`、`01a221c5`、`01a21d0f`、`01a21db6`、`01a21fac`、`01a21e20`、`01a220d8`、`01a21bbb`、`01a22267` 及更早禁名单。必须全新会话。
- 不要踩 `006_editor_compare`、EFFECT_3 核验目录、007 目录；不要用家里电脑做实现；不要改共享 TASK.md / 规则层；不要自建例程；不要解锁、关屏保或轮询；不要把过程发给浩洋；一律不得删除任何文件。公司原片/模型/内部工程不得默认上传外部 AI。
- 必须改门才能保住砸墙或打怪则停住交回，不得自行改门。发现技术说明有错则停止实现、交回修订，禁止静默回退。

## 硬门与验收

- 交付合格：工作目录写出可运行正式包（建议 `006_v1.4_expand_combat_playable.zip`，新 SHA，不覆盖对照包/EFFECT_3 原件）、`STATUS_IMPLEMENT_v1_4.md`、`HEADER_IMPLEMENT_v1_4.json`、`EXIT_IMPLEMENT_v1_4.json`。EXIT 须含 result、session、stage、evidence（对象列表，路径+全长 SHA）。Windows 与 Mac 都能解压启动（保留 Unix 属性，含 `start.command` 与 `start.cmd`）。
- 必须检查：HEADER 实核 model=`gpt-6.2-sol`、effort=`max`、tier=`default`、priority 未开、sandbox 为 workspace-write + elevated、新会话非 resume；底座与契约文件 SHA 与上表一致；初档能砸开 A 房墙并打掉普通骷髅且跳出伤害数字；1 档砸不开 `B-front`；2 档能砸开并拿到高级砖；3 档能砸开 `C-front`、打倒 Boss；C 房救援条件含清掉小怪和 Boss；升棚只消耗普通砖；转圈用语为「身体跟着动，不能只有铁链在甩」，不得写成完整链弧或绕身一周才算过；转圈不得挤进左侧长凳；STATUS 用词「左侧长凳」，禁止「长决」。
- 可选改进：广告体积、9:16 录屏等次要，不挡交包。
- 谁能决定：本轮官方 EXIT=PASS 只表示能生成（及本机/工作副本能打开的证据若有）。能生成 ≠ 能跑 ≠ 桌面手拖 ≠ 效果定稿。桌面实拖等 Jarvis 另派，不得因屏保或桌面核验尚未可跑而整条停住，也不得把 CDP 探针写成手拖 RAN。交包由 Jarvis 发给浩洋。不影响效果的细节不得停流程。

## 浩洋最新原话（仍生效）

- 2026-11-30 17:17：按这个方案解冻并开工。
- 同日上一张卡：这一版就把升级破墙、更高资源、伤害数字和 Boss 一起做进去。
- 对照版物理模拟和操作体验更好，美术上一版稍微好一点；基于研发 skill 的开发结构继续走；继续做和骷髅战斗，甩铁球要能打骷髅并有伤害数值，升级提高打怪效率，并有升级后才能砸开的墙以获取更高级资源，以及普通小怪和 Boss。
- 转圈验收原话：身体跟着动，不能只有铁链在甩。
- 仍有效：不要因为不影响效果的细节问题就终止流程；正式包一出来就交实拖，不要只交截图或短录屏就停。

## 当前一步与下一步

- 当前一步：在公司 PC 工作目录 `C:\Users\Administrator\Documents\Codex\2026-11-30\006_expand_combat_v1_4` 用对照包只读拷贝开工，按本 BRIEF 与 v1.4 契约实现并出包，写 HEADER / STATUS / EXIT。
- 下一步：官方 EXIT=PASS 且 runner 校验通过后，父端抽查并交 Jarvis 转浩洋。桌面实拖另等派发。

## 已知软注

- 对照包桌面核验 r1 因屏保停在 NOT_RUN，与本实现出包分开，不要去重开那轮核验。
- 本 token 在公司 PC 上可能无法 SendInput（ACCESS_DENIED / 5）；本轮不要求桌面手拖。
- 冻结布局没有「左侧长凳」独立 ID；对照物沿用 `A-table` 的推定，实拖时对照历史画面，不得写成「长决」。

## 截止时间

自 HEADER_OK 起 90 分钟（Asia/Shanghai）。未写死钟点。FAIL/ASK 不自动重开。本岗与本会话都不得自建截止例程或周期性看守。

## 机位、会话与只读材料

- 执行机：公司 PC BJQJPC-0853（machineId `d812de87-cbd5-4df2-999c-d02ba6616ca1`）。官方 Codex：现场 WindowsApps `codex.exe`，不要用 `AppData\Local\OpenAI\Codex\bin`。`--ignore-user-config`，`-s workspace-write`，`-c windows.sandbox="elevated"`，`-m gpt-6.2-sol`，`-c model_reasoning_effort="max"`，`-c service_tier="default"`。禁 priority、danger-full-access、bypass、`--resume`。不要改全局 config.toml。
- 只读本 BRIEF、工作目录内 v1.4 契约与 WORDING、冻结登记及其所列 v1.2/v1.3 正文与 CONFIG 快照、对照包只读拷贝、EFFECT_3 只读美术对照，以及需要时的 AGENTS §6 与项目规则。不要读 TASK 历史来改已冻口径。
- 新锁只写新文件（建议 `RUNNING_IMPLEMENT_v1_4.lock`），收口只写 `state=exited`，不删锁、不改写历史锁。
