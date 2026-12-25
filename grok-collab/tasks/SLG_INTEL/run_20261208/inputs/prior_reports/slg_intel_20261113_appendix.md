# SLG_INTEL P0 日报附录 · 2026-11-13

## 五维分数与分级

本轮只有 Top Lords、Top Force 达到 B 级且通过 actionable_gate。按 FORMAT_v2.md 的最低成稿门槛，合格对象不足 3 个，正文只写「今日无重点」；两项候选保留在本附录，不拆成多卡，不生成 SEL 选题。

**硬筛与去重口径**：仅使用指定输入及 work/raw 中已抓记录。先核对启停、reject、id 和昨日变化，再做 topics 硬筛。商店原始 `type=app_update` 且 `changed=true`，按结构化语义归一到 `competitor／版本更新` 监测话题；这只是话题命中，不证明实际升级。仅版本字段补齐的记录仍列入低分审查，防止把快照可见性变化写成新机制。创作者标题和简介未命中 topics 的记录不评分；不以英文单词内部的 `ua` 等子串制造命中，也不靠新增建议反向制造命中。

**评分判断**：D1=素材试玩下一步，D2=新机制新形态，D3=竞品读数，D4=AI 工作流可抄，D5=海外 UA 语境；各 0–2。下列分数是本轮分析判断，不是外部观测数字。D1 均为 0：虽有产品／UX 研究动作，但没有足够依据形成素材或试玩方案；D2=1 表示更新说明有具体功能名或操作描述，机制效果未验证；D3=2 表示有明确的功能文案差异，D3=1 仅有版本／日期／占位文案差异，D3=0 仅补字段。D4 均为 0；D5=1 仅依据 US 英文商店语境，不代表已有投放效果证据。

分级按配置：S 为合计 ≥8 且 D1 或 D4=2；A 为 6–7；B 为 4–5；C 为 <4。写不出具体下一步直接降 C；本轮低分项均未通过 actionable_gate，维持 C，不用「继续观察」充当具体动作。

| 对象 | 源 | D1 / D2 / D3 / D4 / D5；合计 | 级 | 是否进正文 |
|---|---|---|---|---|
| [Top Lords（江娱）](https://play.google.com/store/apps/details?id=com.gamespark.topking.gp&hl=en&gl=US) | store_public | 0 / 1 / 2 / 0 / 1；4 | B | 否；B 级候选仅留附录 |
| [Top Force: Commander（点点）](https://play.google.com/store/apps/details?id=com.project.idle.cd&hl=en&gl=US) | store_public | 0 / 1 / 2 / 0 / 1；4 | B | 否；B 级候选仅留附录 |
| [Last Asylum: Plague](https://play.google.com/store/apps/details?id=com.phs.global&hl=en&gl=US) | store_public | 0 / 0 / 1 / 0 / 1；2 | C | 否；C 级，行动门槛未通过 |
| [Z Route: Redemption（三七）](https://play.google.com/store/apps/details?id=com.zroute.global&hl=en&gl=US) | store_public | 0 / 0 / 1 / 0 / 1；2 | C | 否；C 级，行动门槛未通过 |
| [Wild Water World / 疯狂水世界（益世界）](https://play.google.com/store/apps/details?id=com.iyagames.flotshelter&hl=en&gl=US) | store_public | 0 / 0 / 1 / 0 / 1；2 | C | 否；C 级，行动门槛未通过 |
| [Frontier War（江娱）](https://play.google.com/store/apps/details?id=com.fynx.frontier.gp&hl=en&gl=US) | store_public | 0 / 0 / 1 / 0 / 1；2 | C | 否；C 级，行动门槛未通过 |
| [Empire: Titans & Dragons（Goodgame）](https://play.google.com/store/apps/details?id=com.goodgamestudios.empiretitansdragons&hl=en&gl=US) | store_public | 0 / 0 / 1 / 0 / 1；2 | C | 否；C 级，行动门槛未通过 |
| [Last Z: Survival Shooter](https://play.google.com/store/apps/details?id=com.readygo.barrel.gp&hl=en&gl=US) | store_public | 0 / 0 / 0 / 0 / 1；1 | C | 否；C 级，行动门槛未通过 |
| [Evony](https://play.google.com/store/apps/details?id=com.topgamesinc.evony&hl=en&gl=US) | store_public | 0 / 0 / 0 / 0 / 1；1 | C | 否；C 级，行动门槛未通过 |
| [Dark War: Survival](https://play.google.com/store/apps/details?id=com.readygo.dark.gp&hl=en&gl=US) | store_public | 0 / 0 / 0 / 0 / 1；1 | C | 否；C 级，行动门槛未通过 |
| [Last Human: Final Stand（江娱）](https://play.google.com/store/apps/details?id=com.avenue.zombie.gp&hl=en&gl=US) | store_public | 0 / 0 / 0 / 0 / 1；1 | C | 否；C 级，行动门槛未通过 |
| [Last Stronghold: Idle Survival](https://play.google.com/store/apps/details?id=com.cww.laststronghold&hl=en&gl=US) | store_public | 0 / 0 / 0 / 0 / 1；1 | C | 否；C 级，行动门槛未通过 |
| [Fight For America: Country War](https://play.google.com/store/apps/details?id=com.Hitica.FightForAmerica&hl=en&gl=US) | store_public | 0 / 0 / 0 / 0 / 1；1 | C | 否；C 级，行动门槛未通过 |

**自家对照组单列**（不占竞品 TopN）：

| 对象 | 源 | D1 / D2 / D3 / D4 / D5；合计 | 级 | 是否进正文 |
|---|---|---|---|---|
| [Tiles Survive!](https://play.google.com/store/apps/details?id=com.funplus.ts.global&hl=en&gl=US) | store_public | 0 / 0 / 0 / 0 / 1；1 | C | 否；仅补版本字段，旧更新说明不重复当今日机制 |

同对象聚簇按监测清单产品名合并同类商店更新，平台和包名／App ID 保留在原始记录；Top Lords、Z Route、Wild Water World 的平台记录分别合并，不重复占名额。聚簇只合并引用，不改原文。

TopN 在分级和行动门槛后执行：本轮合格候选总计 2／上限 12，竞品 2／上限 5，creator_play 0／上限 3，工具 0／上限 3；正文入选为 0。评分审计表不是 TopN 入选清单，C 级记录仅供追溯。配置窗口为 7 天；本轮可核对的是 raw 内昨日基线元数据和本轮 id，完整 7 天 seen 历史未作为输入提供，跨日覆盖标为待验证。

reject 已逐条检查：大模型八卦／融资、国内短视频带货、非 SLG 品类买量且无迁移点、AI 写作变现／情绪鸡汤、无链接且无可标注来源的转述均不纳入。当前标题与简介不能提供迁移依据的普通新品和行业消息在 topics 层拒收；不把这些消息硬判成「非 SLG 买量」。监测清单中 Last Stronghold、Fight For America 的 SLG 判定仍为待判，本轮也没有新机制依据。

创作者硬筛记录（不赋 D1–D5 分数）：

| 对象／已抓主题 | 源与链接 | 硬筛结果 | 原始记录 |
|---|---|---|---|
| Poppy Playtime 新章节发售 | creator_play · [Pocket Gamer](https://x.com/PocketGamer/status/2120940333466788212) | topics 未命中，不进入评分 | `work/raw/creator_play/20261113.jsonl:1` |
| PUBG Mobile Flash 安装体积宣传 | creator_play · [Pocket Gamer](https://x.com/PocketGamer/status/2120914988831281152) | topics 未命中，不进入评分 | `work/raw/creator_play/20261113.jsonl:2` |
| Umamusume 与日本大奖赛联动 | creator_play · [Pocket Gamer](https://x.com/PocketGamer/status/2120896014257148281) | topics 未命中，不进入评分 | `work/raw/creator_play/20261113.jsonl:3` |
| Inside 计划登陆 Android | creator_play · [Pocket Gamer](https://x.com/PocketGamer/status/2120879938001572295) | topics 未命中，不进入评分 | `work/raw/creator_play/20261113.jsonl:4` |
| Transformers: Eternal War 上线 | creator_play · [Pocket Gamer](https://x.com/PocketGamer/status/2120861885268418866) | topics 未命中，不进入评分 | `work/raw/creator_play/20261113.jsonl:5` |
| Playnest 关闭消息 | creator_play · [mobilegamer.biz](https://x.com/mobilegamerbiz/status/2120909068424425818) | topics 未命中，不进入评分 | `work/raw/creator_play/20261113.jsonl:6` |
| 欧盟法案相关评论 | creator_play · [mobilegamer.biz](https://x.com/mobilegamerbiz/status/2120836620564021403) | topics 未命中，不进入评分 | `work/raw/creator_play/20261113.jsonl:7` |
| 移动游戏行业播客摘要 | creator_play · [mobilegamer.biz](https://x.com/mobilegamerbiz/status/2120826648333525352) | topics 未命中，不进入评分 | `work/raw/creator_play/20261113.jsonl:8` |

## 抓取统计

【事实】原始总条数为 54：store_public 46、creator_play 8。商店成功覆盖 31／31 款，其中 Google Play 29 条、App Store 17 条；14 款被标记有变化（含自家对照组），其中 7 款仅补版本字段。上述数字来自 work/fetch_summary.md 和各源 status.json，并与本轮 JSONL 本地计数核对。

统计口径：采集数为 JSONL 条数；入报数为正文采用的原始记录数；拒收数为未变化、topics 不通过或 C 级记录；B 级但因正文不足最低卡数而保留附录的记录另计。附录中的拒收审计记录不算入报。下表筛选数为本轮本地计数，不是外部业务指标。

| 源 | 采集数 | 入报数 | 拒收数 | 合格但仅留附录 | 状态或失败原因 |
|---|---:|---:|---:|---:|---|
| store_public | 46 | 0 | 43 | 3 | 成功，有局部缺口；合格记录聚簇后为 2 个对象 |
| creator_play | 8 | 0 | 8 | 0 | 成功；均未命中 topics；仅采公开标题简介 |
| sensortower_public | 0 | 0 | 0 | 0 | 未采：非周一不跑 |
| x_public | 0 | 0 | 0 | 0 | 未采：账号清单待补 |
| industry_news | 0 | 0 | 0 | 0 | 未采：RSS 列表待补 |
| ad_library_public | 0 | 0 | 0 | 0 | 未采：见飞书周报，本轮不抓 |
| feishu_internal | 0 | 0 | 0 | 0 | 未采：P0 不接登录态源 |
| datalens_creative | 0 | 0 | 0 | 0 | 未采：P0 不接登录态源 |
| adclaw_sensortower | 0 | 0 | 0 | 0 | 未采：P0 不接登录态源 |
| xiaohongshu | 0 | 0 | 0 | 0 | 未采：P0 不接登录态源 |
| agg | 0 | 0 | 0 | 0 | 未采：P0 不接登录态源 |
| ux_insights | 0 | 0 | 0 | 0 | 未采：P0 不接登录态源 |
| own_perf | 0 | 0 | 0 | 0 | 未采：P0 不接登录态源 |
| 合计 | 54 | 0 | 51 | 3 | 采集数 = 入报数 + 拒收数 + 合格但仅留附录 |

停用源的状态只列在「未采到的源」。46 条商店记录中，29 条 changed=false，不进入评分；17 条 changed=true，合并为 14 个对象，分为 2 个 B 级对象和 12 个 C 级对象。C 级对应 14 条平台记录。8 条创作者记录均在 topics 硬筛拒收；本轮 id／URL 重复数均为 0。

相对昨日基线：使用已抓 `metrics.baseline_ref=20261112` 与 `baseline_values`，逐平台比较版本、完整 What's new 和更新日期；基线指向 `run_20261112/work/raw/store_public/20261112.jsonl`，不是版式示例中的旧日期。只把 changed=true 的对象纳入变化审查；本阶段未另读昨日目录或联网核对。

Total Battle、Puzzles & Survival 的 App Store 条目标记 baseline_missing=true，阶段 A 仅按更新日期是否落在 2026-11-12 或 2026-11-13 回退；对应日期为 2026-11-09、2026-11-11，changed=false，均不纳入。各平台在 US 区分别比较，不把 GP 与 App Store 的版本差异当作跨日变化。

creator_play 的时间下界为 2026-11-12T07:30:16+08:00，严格晚于下界且不晚于抓取时刻；沿用阶段 A 的昨日 URL 去重。YouTube 的 TouchArcade、DroidCrunch、Liftoff Mobile 均新增 0；X 的 Pocket Gamer 新增 5、mobilegamer.biz 新增 3，TouchArcade、Sensor Tower、GameRefinery 新增 0。X 仅本次公开单页可见内容，不代表完整时间线。独立 x_public 插件未采，与 creator_play 内的 X 账号采集口径不同。

本阶段链接轻量访问为 0；未联网补抓。收入、榜单、在投素材：见飞书周报。

## 未采到的源

| 源／对象 | 状态与原因 |
|---|---|
| github | 停用，未抓（停用不抓） |
| TapTap 安卓预约榜 | creators_disabled，未抓（停用不抓） |
| Apk Gaming | creators_disabled，未抓（停用不抓） |
| Deconstructor of Fun | creators_disabled，未抓（停用不抓） |
| sensortower_public | 未采；非周一不跑 |
| x_public | 未采；账号清单待补 |
| industry_news | 未采；RSS 列表待补 |
| ad_library_public | 未采；在投素材见飞书周报，本轮不抓 |
| feishu_internal | 未采（P0 不接登录态源） |
| datalens_creative | 未采（P0 不接登录态源） |
| adclaw Sensor Tower（adclaw_sensortower） | 未采（P0 不接登录态源） |
| 小红书（xiaohongshu） | 未采（P0 不接登录态源） |
| AGG（agg） | 未采（P0 不接登录态源） |
| UX Insights（ux_insights） | 未采（P0 不接登录态源） |
| own_perf | 未采（P0 不接登录态源） |
| Age of Apes／App Store | 采集失败：SSL UNEXPECTED_EOF_WHILE_READING；GP 已有成功记录 |
| Total Battle: War Strategy／Google Play | 未采：输入缺少链接；已有 App Store 成功记录 |
| Puzzles & Survival／Google Play | 未采：输入缺少链接；已有 App Store 成功记录 |
| creator_play／Reddit r/iosgaming | 未采：本轮仅 YouTube RSS／X 公开页，该平台不在本轮范围 |
| creator_play／Reddit r/AndroidGaming | 未采：本轮仅 YouTube RSS／X 公开页，该平台不在本轮范围 |
| creator_play／Bilibili SLG军师玖月 | 未采：本轮仅 YouTube RSS／X 公开页，该平台不在本轮范围 |
| creator_play／Bilibili SLG伯约 | 未采：本轮仅 YouTube RSS／X 公开页，该平台不在本轮范围 |
| creator_play／其余非 P0 账号 | 阶段 A 汇总记录 27 行未请求；本阶段不补采、不评价其内容 |

以上仅记录采集状态，依据 work/fetch_summary.md 及 work/raw 下各源 status.json／error；未采内容不作质量评价。

## 用到的 UX 理论清单条目

实际用于候选判断与证据边界的是 (9)(11)(13)(14)(15)(16)；(6)(10)(12) 已做适用性检查，缺少相应数据，未据其推导效果。清单其余条目的未用原因如下。

| 编号 | 条目 | 本轮使用或未用原因 |
|---|---|---|
| 1 | 用户任务理论 | 未用；更新说明不足以确认玩家任务 |
| 2 | 玩家类型 | 未用；没有玩家行为样本，不推定人群类型 |
| 3 | 动机模型 | 未用；只有功能名称，不能给动机标签赋权 |
| 4 | MDA | 未用；没有实机动态与体验证据，不由系统名推导体验 |
| 5 | 核心循环拆解 | 未用；没有实机循环与付费点证据 |
| 6 | 下载估算有偏差 | 已检查；未引用估算数据，收入等见飞书周报 |
| 7 | 评论数代理 | 未用；没有销量估算任务或评论数证据 |
| 8 | 买量与自然量区分 | 未用；不引用榜单数字，不推断自然爆款 |
| 9 | 三角验证 | 已用作限制；同一产品的两个商店仍属同一发布方，未满足独立来源交叉印证，效果结论待验证 |
| 10 | 先产品后素材 | 已检查；缺少当前产品留存及承接证据，不生成 SEL 素材候选 |
| 11 | 事实／假设／待验证分开 | 已用；原文事实、设计假设、验证缺口分别列示 |
| 12 | 幸存者偏差 | 已检查；没有成败样本对照，不用更新频率或功能名推断成功率 |
| 13 | 样本偏差 | 已用；样本是商店自述及公开单页标题简介，不代表玩家反馈或完整市场 |
| 14 | 时间窗口 | 已用；昨日基线、同地区同平台分别比较；各平台发布日期单列 |
| 15 | 实机体验优先 | 已用作边界；本轮未实机，不认定机制细节、体验收益或效果已证实 |
| 16 | 可执行结论 | 已用；仅两项候选能写出负责人及草图／走查任务，其余门槛未通过 |

## 原文摘录

### 【事实】

下列均为已抓快照及其基线元数据，不是本阶段重新访问结果。英文仅保留原文摘录；原文中的版本、日期和数字原样引用。所有评分对象均可回到下面的 URL 与 JSONL 行号；商店内容只证明发布方如此表述。

**Top Lords（江娱）**：新增文案在 GP 与 App Store 一致，平台差异仍分别保留；用于评分的原文如下。(9)(11)(14)(15)

来源：[Google Play](https://play.google.com/store/apps/details?id=com.gamespark.topking.gp&hl=en&gl=US)，`work/raw/store_public/20261113.jsonl:24`；[App Store](https://apps.apple.com/us/app/id6767834940)，`work/raw/store_public/20261113.jsonl:25`。

> Added the [Retainer] System.
> Added the [Praise King] feature.
> Added the [Merchant Ship] feature.
> Added Auto-Translate. You can turn it on or off in chat.

**Top Force: Commander（点点）**：仅 GP 的本轮文案变化用于评分；App Store 记录未变，不用其旧内容凑新条目。(9)(11)(14)(15)

来源：[Google Play](https://play.google.com/store/apps/details?id=com.project.idle.cd&hl=en&gl=US)，`work/raw/store_public/20261113.jsonl:26`。

> 【New Features and Improvements】
> 1. Added an extra confirmation prompt when starting "Joint Exercise".
> 2. After cross-server raiding unlocks, a prompt warns when raiding a Covert Mission on your own server.
> 3. Added local/server time switching for some events; scheduling automatically shows local time based on the selected server time.
> 4. Increased the Presidential Mail character limit.

**各评分对象的字段原值与变化证据**（版本字段 null→可见值仅称补齐；下列均来自 changed=true 的原始记录）：

| 对象与平台 | 字段原值：昨日 → 本轮 | 评分使用的内容边界 | raw 行号 |
|---|---|---|---|
| [Last Z: Survival Shooter／Google Play](https://play.google.com/store/apps/details?id=com.readygo.barrel.gp&hl=en&gl=US) | `version`：`null` → `1.250.732` | 仅补版本字段；更新说明、更新日期未变，不复用旧机制 | `work/raw/store_public/20261113.jsonl:12` |
| [Last Asylum: Plague／Google Play](https://play.google.com/store/apps/details?id=com.phs.global&hl=en&gl=US) | `version`：`null` → `1.0.115`；`updated_on`：`2026-11-06` → `2026-11-11` | “New Update.” 未变；没有机制说明 | `work/raw/store_public/20261113.jsonl:15` |
| [Evony／Google Play](https://play.google.com/store/apps/details?id=com.topgamesinc.evony&hl=en&gl=US) | `version`：`null` → `5.38.0` | 仅补版本字段；更新说明、更新日期未变，不复用旧机制 | `work/raw/store_public/20261113.jsonl:17` |
| [Dark War: Survival／Google Play](https://play.google.com/store/apps/details?id=com.readygo.dark.gp&hl=en&gl=US) | `version`：`null` → `1.250.671` | 仅补版本字段；更新说明、更新日期未变，不复用旧机制 | `work/raw/store_public/20261113.jsonl:20` |
| [Top Lords（江娱）／Google Play](https://play.google.com/store/apps/details?id=com.gamespark.topking.gp&hl=en&gl=US) | `version`：`null` → `1.0.45`；`whats_new`：已变化，本轮全文见上方原文块，旧值保留在 baseline_values；`updated_on`：`2026-11-04` → `2026-11-11` | 只据商店自述评价文案新增；机制效果未验证 | `work/raw/store_public/20261113.jsonl:24` |
| [Top Lords（江娱）／App Store](https://apps.apple.com/us/app/id6767834940) | `version`：`1.0.44` → `1.0.45`；`whats_new`：已变化，本轮全文见上方原文块，旧值保留在 baseline_values；`updated_on`：`2026-11-05` → `2026-11-12` | 只据商店自述评价文案新增；机制效果未验证 | `work/raw/store_public/20261113.jsonl:25` |
| [Top Force: Commander（点点）／Google Play](https://play.google.com/store/apps/details?id=com.project.idle.cd&hl=en&gl=US) | `version`：`null` → `3.5.3`；`whats_new`：已变化，本轮全文见上方原文块，旧值保留在 baseline_values；`updated_on`：`2026-11-04` → `2026-11-12` | 只据商店自述评价文案新增；机制效果未验证 | `work/raw/store_public/20261113.jsonl:26` |
| [Z Route: Redemption（三七）／Google Play](https://play.google.com/store/apps/details?id=com.zroute.global&hl=en&gl=US) | `version`：`null` → `1.42.01`；`whats_new`：（空串）→ “New Version.” | 本轮文案 “New Version.”；未说明具体机制 | `work/raw/store_public/20261113.jsonl:28` |
| [Z Route: Redemption（三七）／App Store](https://apps.apple.com/us/app/id6762268182) | `version`：`1.41.01` → `1.42.01`；`updated_on`：`2026-11-04` → `2026-11-12` | 本轮文案 “New Version.”；未说明具体机制 | `work/raw/store_public/20261113.jsonl:29` |
| [Wild Water World / 疯狂水世界（益世界）／Google Play](https://play.google.com/store/apps/details?id=com.iyagames.flotshelter&hl=en&gl=US) | `version`：`null` → `1.4.4` | GP 文案为空；App Store 文案 “System optimization and bug fixes.” 未变 | `work/raw/store_public/20261113.jsonl:30` |
| [Wild Water World / 疯狂水世界（益世界）／App Store](https://apps.apple.com/us/app/id6780387121) | `version`：`1.2.4` → `1.2.5`；`updated_on`：`2026-11-02` → `2026-11-12` | GP 文案为空；App Store 文案 “System optimization and bug fixes.” 未变 | `work/raw/store_public/20261113.jsonl:31` |
| [Frontier War（江娱）／Google Play](https://play.google.com/store/apps/details?id=com.fynx.frontier.gp&hl=en&gl=US) | `updated_on`：`2026-11-06` → `2026-11-13` | 更新说明为空；仅记录日期变化 | `work/raw/store_public/20261113.jsonl:32` |
| [Last Human: Final Stand（江娱）／Google Play](https://play.google.com/store/apps/details?id=com.avenue.zombie.gp&hl=en&gl=US) | `version`：`null` → `2.50.16` | 仅补版本字段；更新说明、更新日期未变，不复用旧机制 | `work/raw/store_public/20261113.jsonl:34` |
| [Empire: Titans & Dragons（Goodgame）／Google Play](https://play.google.com/store/apps/details?id=com.goodgamestudios.empiretitansdragons&hl=en&gl=US) | `updated_on`：`2026-11-04` → `2026-11-11` | 更新说明为空；仅记录日期变化 | `work/raw/store_public/20261113.jsonl:41` |
| [Last Stronghold: Idle Survival／Google Play](https://play.google.com/store/apps/details?id=com.cww.laststronghold&hl=en&gl=US) | `version`：`null` → `1.11.0` | 仅补版本字段；更新说明、更新日期未变，不复用旧机制 | `work/raw/store_public/20261113.jsonl:42` |
| [Fight For America: Country War／Google Play](https://play.google.com/store/apps/details?id=com.Hitica.FightForAmerica&hl=en&gl=US) | `version`：`null` → `3.45.3` | 仅补版本字段；更新说明、更新日期未变，不复用旧机制 | `work/raw/store_public/20261113.jsonl:44` |
| [Tiles Survive!／Google Play](https://play.google.com/store/apps/details?id=com.funplus.ts.global&hl=en&gl=US) | `version`：`null` → `2.6.400` | 仅补版本字段；更新说明、更新日期未变，不复用旧机制 | `work/raw/store_public/20261113.jsonl:45` |

仅版本字段补齐的 7 款为 Last Z、Evony、Dark War、Last Human、Last Stronghold、Fight For America、Tiles Survive!；本轮不据此声称它们实际升级。其余 C 级对象即使有真实版本号或日期差异，也没有足以支撑产品／素材下一步的具体文案。未变化对象的旧机制不列入变化条目。

### 【假设】

以下是候选研究建议，不是已执行任务或已证实的产品收益，也不代表浩洋已拍板。K2／孵化的现有功能与需求本轮没有核实，适配关系须先核对。

**Top Lords → K2／孵化**：可开关的聊天自动翻译可能降低跨语言协作的理解成本。UX 与产品策划为 K2／孵化的跨语言协作方案画出聊天自动翻译开关流程；将原文查看与关闭入口作为我方设计建议，并用误译后回看原文的任务走查。先核对项目是否存在该需求。 验证方法：在我方流程草图中走查能否发现开关、关闭翻译并回看原文；原文查看是我方建议，不能写成竞品已有功能。新增 Retainer、Praise King、Merchant Ship 仅知名称，暂不推断玩法、奖励或商业效果。(9)(11)(13)(15)(16)

**Top Force → K2／孵化**：确认提示与时间切换可能减少误发起及排期理解错误。UX 与产品策划为 K2／孵化中适用的活动排期及发起操作画流程草图，明确服务器时间、本地时间、确认与取消；用选错服务器时间和误发起的任务走查，并先核对现有项目入口。 验证方法：按既有方案与草图分别完成相同操作任务，记录是否理解时间、识别提醒和取消操作；本轮未开展走查，没有错误率或效果数字。(9)(11)(13)(15)(16)

### 【待验证】

- 商店说明与实际客户端入口、解锁条件和操作行为是否一致；本轮未进行实机体验。
- Top Lords 新系统的完整机制，以及两项候选对我方具体项目的适配、体验收益与后端承接；本轮缺少独立实机、评论或实验佐证。
- 7 天完整跨日指纹去重：本轮只核对已提供 raw 内的昨日基线元数据与本轮 id／URL；未宣称完成全窗口 seen 检查。
- 昨日商店比较使用阶段 A 留存的 baseline_values，并在本地复算 changed_fields；没有在阶段 B 独立读取昨日文件或补访网页。
- 收入、榜单、在投素材及产品表现需要时见飞书周报；本轮没有该数据，不推断产品成功、投放强弱或排名变化。

## 配置版本

- filter_rules.yaml：version 0.1；Python hashlib.sha256 实算 `687c8b0c480663e50427304bfc3f8321ec8da3d5ee8f323f7886effdfdc29fb2`；与 BRIEF 一致，相对昨日未变。
- sources.yaml：version 0.2；Python hashlib.sha256 实算 `c52d2ffc2950767d6e57b045c407062f0332c3fe9c9ba2df36c7a905cd45e41e`；与 BRIEF 一致，相对昨日未变；启停与 creators_disabled 按本轮配置执行。
- 正文／附录使用 inputs/FORMAT_v2.md；只沿用 inputs/plan_v2_s2_s4.md 的 §3 筛选，不使用七节旧正文。
- 监测范围依据 inputs/competitor_watchlist_v1.csv 的监测清单及自家对照组；理论编号依据 inputs/UX_theory_checklist.md。
- 外部事实数字只取指定输入／raw 原值；评分、筛选计数和文件 SHA 是本轮本地计算或判断，已与外部事实区分。
- 完整逐记录筛选去向、聚簇引用和输入完整性校验见 work/write_selection_20261113.json；复核脚本为 work/write_stage_b.py。
- 本阶段 hop=1，无转派、无联网补抓、无轻量访问、无登录、无消息、无上传；指定只读输入与 raw 未改动。
