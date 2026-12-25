# SLG_INTEL 日报附录 · 2026-12-02

## 五维分数与分级

评分按 filter_rules.yaml v0.2：D1 有启发、D2 能拿来做、D3 有可看视频或试玩、D4 贴近课题、D5 海外语境，各 0–2。写得出「我们能怎么用」且 D3=2 才进正文。同对象 7 天内合并：《Attack of the Astrals》在 11-27、11-30 已报，12-01 已作为同对象再次合并。已报对象不因换作者或续集自动进正文：《Bannerlings》在 11-17、11-18 已报组军自动战斗；《Peasant Powered Portugal》在 11-16 起多次按长线续集处理，最近一次是 11-30 对 Ep 22 / Ep 23。

| 对象 | 源 | D1–D5 与合计 | 级 | 是否进正文 | 是否视频原型 |
|---|---|---|---|---|---|
| Kingdom Two Crowns: Pharaoh Lands | video_prototype / Wanderbots | 2+2+2+2+2=10 | S | 是（条1） | 是 |
| Bannerlings | video_prototype / Splattercatgaming | — | C | 否（11-17、11-18 已报同一对象；今日为另一作者新实玩，说明未给出新钩子） | 是 |
| Attack of the Astrals（Let's Try Part 7） | video_prototype / Retromation | — | C | 否（7 天内同对象，11-27、11-30 已报，12-01 已合并） | 是 |
| Peasant Powered Portugal Ep 24 / Ep 25 | video_prototype / quill18 | — | C | 否（长线大策略系列续集，说明仍是频道套话，写不出新的课题用法；两集合并记录） | 是 |
| One More | video_prototype / GameTrailers | — | C | 否（综合频道仅因说明出现 strategy 一词保留；预告与商店短述均为多人轮盘/喝酒派对，不拿来凑数） | 是（已核链，未建立可借鉴的策略循环） |
| Pale Coins | video_prototype / Nookrium | — | C | 否（开放世界动作 RPG，商店题材为 Action / Adventure / Indie / RPG，未建立放置、经营、策略或生存证据） | 是 |
| 综合频道其余窗口内预告（GTA 6、Diablo 4、Minecraft Dungeons 2、Marathon、Grass、Foxy Dumplings 等） | video_prototype / IGN、GameTrailers、GameSpot、PC Gamer | — | C | 否（综合频道无明确放置、经营、策略或生存证据，不拿来凑数） | 是（部分已核链，未建立题材证据） |
| 监测清单纯商店变更 6 款 | store_public | — | C | 否（按规则攒入周报） | 否 |

## 抓取统计

阶段 A 在 box 上用既有管理脚本完成（EXIT_fetch PASS，session slg20261202_fetch，2026-12-02T07:08:30+08:00）。标准条目 50，视频主源保留 7 条、视频原型候选 7 条，GP 相对 12-01 同平台基线可比变化 6 款。公司 PC BJQJPC-0853 本轮 ListMachines 为 connected；抓取按 skill「能用现成脚本完成的，不另开模型会话」走 box 脚本。成稿由 UX 在 box 按 FORMAT_v3 完成，不伪称 EXIT_write。父端抽查：EXIT 中「抓取汇总」SHA 与文件实算一致（7455cfe96e65ae1b3843b9b513003755250c206dbd2d350e852c05c57c18eb01）；正文 1 条 YouTube oEmbed 阶段 B 再核 HTTP 200。

视频原型候选 7、正文入选 1；不够 6 条已在正文开头写明缺口。

| 源 | 采集数 | 入报数 | 拒收或未用 | 状态或失败原因 |
|---|---:|---:|---|---|
| video_prototype | 7 | 1 | 7 天去重、已报对象、长线续集、综合频道无题材证据、派对游戏与动作 RPG 等，见上表 | 部分成功；Deconstructor of Fun 停用不抓；Kingshot RSS 为空；25 个日常源完成扫描，8 个频道仅防重复 |
| creator_play | 0 | 0 | — | 缺口或未采（停用源 + 公开页未取得可靠时间与可验视频；Bilibili「SLG军师玖月」「SLG伯约」均 HTTP 412；Reddit 两个版 SSL 握手超时） |
| store_public | 43 | 0（纯变更进周报） | GP 可比变化 6 款全部留给周报 | 部分成功；Total Battle、Puzzles & Survival GP 包名待补；Rush of Kings GP 404；Last War: Survival、Z Route: Redemption、Last Stronghold: Idle Survival 的 iOS 页远程连接被关闭 |
| steam_public | 0 | 0 | 阶段 A 未核到可独立入库的窗口内新视频 | 未核到可独立入库的窗口内新视频；已有 YouTube 实玩不重复计数。阶段 B 另按游戏名检索并读取 Pharaoh Lands（4742120）、Bannerlings（4613340）、One More（4869190）与 Pale Coins（2438330）的公开 appdetails，供筛选与正文引用 |
| sensortower_public | 0 | 0 | — | 公开博客未核到窗口内可观看的素材或试玩案例，标缺口。脚本状态里误留「周五不采周报榜单数字」，今日是周三，不以该句作结论 |
| ad_library_public | 0 | 0 | — | Google Ads Transparency 落地页可开，检索未完成，标缺口；Meta / TikTok 维持缺口 |
| x_public | 0 | 0 | — | 账号清单待补 |
| industry_news | 0 | 0 | — | RSS 列表待补 |
| github | 0 | 0 | — | 停用不抓 |
| feishu_internal | 0 | 0 | — | 不重抓；飞书群未接入；inbox 最新仍为 jarvis_fyi_20261126.md，本轮只作筛选补充、未改写飞书结论 |
| 登录态源（datalens_creative、sensortower、xiaohongshu、agg、ux_insights、own_perf） | 0 | 0 | — | 未采 |
| steam_next_fest | 0 | 0 | — | 开展前不当日常源（仅有 2027-02 预告页） |

## 未采到的源

- Kingshot：RSS feed 为空，最近视频未核到；本轮 GP 页已采到并标 gp=成功，不与 RSS 缺口混写。
- 试玩广告合集频道仍缺；Google Ads Transparency 落地页可开，但检索未完成，标缺口。
- Meta Ad Library、TikTok 广告库：维持缺口，不写成已能抓。
- creator_play 的公开页未取得含可靠发布时间与可验视频的帖子；Bilibili「SLG军师玖月」「SLG伯约」均 HTTP 412；Reddit 两个版 SSL 握手超时。
- x_public 账号清单待补；industry_news RSS 列表待补。
- 登录态源（Datalens、adclaw Sensor Tower、小红书、AGG、UX Insights、own_perf）未采。
- Steam Next Fest：开展前不当日常源（仅有 2027-02 预告页）。PC Gamer 窗口内有一条关于 Steam Next Fest 的节目，未作为视频原型保留，也不据此改写上述口径。
- 飞书群未接入，不重抓。inbox 最新仍为 jarvis_fyi_20261126.md，不改写飞书结论，也不把未打开的文档或录屏写成已核验视频原型。
- TouchArcade、Homa、Voodoo、Lilith、Kwalee、FunPlus、Supersonic、Whiteout Survival 官方只作防重复核时，不指望供新片。
- Deconstructor of Fun、Apk Gaming、TapTap 安卓预约榜、github 停用不抓。
- 脚本汇总商店节仍写「同平台、同包名匹配 11-25 的 28 个 GP 基线」，与本轮脚本实际 baseline_ref=20261201 不符，不引用该句；今日 6 款变化以 12-01 基线字段和 jsonl 为准。
- 脚本汇总仍写 Age of Apes、Puzzles & Survival、Miniclip「最近一条早于 2026-08-26」；本轮日常扫描判定线已改为 2026-09-03T00:00:00+08:00，不以该旧日期作结论。Last War、Age of Apes、Puzzles & Survival 的官方身份不作已证实表述。
- 脚本汇总仍写「从本轮新视频原文取得并检查 16 个 Steam 应用」；本轮 steam_public 阶段 A 未核到可独立入库新视频，不以 16 作结论。阶段 B 另检索并读取了 4 个应用的公开 appdetails。
- Sensor Tower 公开博客本轮未核到窗口内可观看素材，不为日报凑榜单数字。

商店相对 12-01 同平台 GP 基线的 6 款变化（只供周报，不进日报正文）：Last War: Survival 的 updated_on 由 2026-11-17 变为 2026-11-24（whats_new 未变，版本号本轮未展示，不把 null 当成版本变化）；Rise of Kingdoms 的 whats_new 由 Thanksgiving Event Series 变为即将到来的 Season of Conquest 故事 March of the Legions（说明点名 Civitas Battles、Ladders、Seasonal Strategies、New Commanders、Commander-Exclusive Artifact），updated_on 由 2026-10-22 变为 2026-11-25（版本号本轮未展示）；Evony 的 updated_on 由 2026-11-28 变为 2026-12-01（version 仍为 5.39.1，whats_new 仍为 Bug fixes and improvements）；Dark War: Survival 的 version 由 1.250.672 变为 1.250.673（updated_on 与更新说明未变）；Top Survivors（江娱）的 updated_on 由 2026-11-26 变为 2026-12-01（whats_new 仍为 bugfix，版本号本轮未展示）；Survival Refuge（三七）的 whats_new 由 “fix bugs” 变为 “Fix bugs”，updated_on 由 2026-11-23 变为 2026-11-30（不把大小写差异解释成新内容）。

## 用到的 UX 理论清单条目

用到：(4) 用机制说明对应何种可见体验；(9) 条 1 已用频道说明加已读的 Steam 公开 appdetails 作第二来源，仍不是完整三角验证；(11) 事实、假设、待验证分开；(14) 统一用 12-01 07:06 之后至今日的窗口，并沿用 12-01 商店基线；(16) 每条正文都写出可交给谁的下一步。

未用原因：本交件是公开视频与商店扫描，不是单款深拆或销量估计。(1)(2)(3)(5) 需要实机和玩家任务深拆；(6)(7)(8) 本轮没有采用新的下载或评论估数；(10) 先不把未跑通产品的预告当素材方案；(12) 已排除无明确题材证据的综合频道条目，以及已报对象和新钩子不足的续集，但未另列失败对照样本；(13) 未使用评论区样本；(15) 未实机前 30 分钟，机制细节以已抓说明和已读的商店公开元数据为准，画面仍待创意策划看片。

## 原文摘录

事实 / 假设 / 待验证分开。0 编造。未下载、未观看视频文件；「看到了什么」依据频道标题、RSS 说明、已核 oEmbed，以及本轮实际读取的 Steam 公开 appdetails。观看次数抄自对应 RSS，不当作热度结论。

1. Kingdom Two Crowns: Pharaoh Lands
   - 事实：Wanderbots 标题为 “I Will Never Tire Of Playing This Game! - Kingdom: Pharaoh Lands”；RSS 说明写 Get Kingdom: Pharaoh Lands: https://store.steampowered.com/app/4742120/Kingdom_Two_Crowns_Pharaoh_Lands/ ，并写 Beneath a scorching sun, a vista of rolling dunes and massive pyramid monuments rising towards the sky reveals itself. In Kingdom Two Crowns: Pharaoh Lands, you are setting out on a new adventure in the Valley of Kings and the domain of powerful gods in an ancient Egypt-inspired setting, only to discover the Greed now stalks the nights unleashed by foreboding chaos。链接 https://www.youtube.com/watch?v=P1vO4661AKs ，oEmbed HTTP 200（阶段 A 与阶段 B 再核均为 200，标题一致），RSS 显示观看次数 2423，发布时间 2026-12-02T04:11:41+08:00。阶段 B 按游戏名检索 Steam 公开接口（storesearch HTTP 200，首条即为 4742120 / Kingdom Two Crowns: Pharaoh Lands）后读取 appdetails https://store.steampowered.com/app/4742120/Kingdom_Two_Crowns_Pharaoh_Lands/ ：Name 为 Kingdom Two Crowns: Pharaoh Lands，type 为 dlc，fullgame 为 Kingdom Two Crowns（appid 701160），Developer 为 Aurora Punks，Publisher 为 Raw Fury，Release Date 为 Dec 1, 2026（coming_soon 为 false）；short_description 写 Pharaoh Lands is a DLC for the side-scrolling micro strategy game, Kingdom Two Crowns. Adventure within the Valley of Kings and discover the domain of powerful gods in an ancient Egypt-inspired setting as you uncover the source of the chaos throughout the land。genres 含 Adventure、Indie、Simulation、Strategy。频道标题写成 Kingdom: Pharaoh Lands，商店官方名为 Kingdom Two Crowns: Pharaoh Lands，视为同一 DLC 的不同写法。“Greed now stalks the nights” 出自频道说明，未出现在本轮读取的 Steam short_description 中。此前日报未出现该 DLC。
   - 假设：实玩能让观众在埃及包装下看懂“白天把领地或防线往外推、夜里威胁再过来”。
   - 待验证：画面是否足够清楚；Greed 夜间威胁是否在片中被看见，而不是只在频道说明里出现；DLC 玩法边界以官方说明和 Steam 当时状态为准。

未入正文但需记录：

- Bannerlings：Splattercatgaming 标题 “A New Fantasy Army Building Strategy Roguelike! - Bannerlings”，链接 https://www.youtube.com/watch?v=G4Oe9fAi0JU ，oEmbed HTTP 200，RSS 观看次数 15901，说明含 Steam 页 https://store.steampowered.com/app/4613340/Bannerlings/ ，并写 lead an army of the light against endless hordes of darkness。阶段 B 读取的 appdetails：Developer / Publisher 为 Frostwind，Release Date 为 Nov 13, 2026（coming_soon 为 false）；short_description 写 Build an unstoppable army in this strategy roguelite auto-battler. Fuse your Bannerlings, create powerful emblem synergies, and overcome unpredictable encounters on the road to the final boss。11-17、11-18 已报同一对象（当时用 Retromation 实玩与商店“布阵 / 融合 / 徽章”说明），今日只作已报对象记录。
- Attack of the Astrals：Retromation 标题 “Mr. Kill Your Team | Attack of the Astrals”，链接 https://www.youtube.com/watch?v=g2xoTq8bMa8 ，oEmbed HTTP 200，RSS 观看次数 5539，说明含 Steam 页 https://store.steampowered.com/app/3991790/Attack_of_the_Astrals/ ，并标 #AttackOfTheAstrals #Part7。11-27、11-30、12-01 已报同一对象，今日只作去重记录。
- Peasant Powered Portugal Ep 24 / Ep 25：quill18 标题分别为 “Peasant Powered Portugal - 1.4 Rio Salado -  Ep 24” 与 “Ep 25”，链接 https://www.youtube.com/watch?v=5MO7qxSwSdM 、https://www.youtube.com/watch?v=si678DcyW1Q ，oEmbed HTTP 200，RSS 观看次数分别为 6499、3046；两集说明均为频道套话，未给出作品名或可独立写成用法的新钩子。不编造具体游戏名。11-16 起已多次按长线续集处理，今日两集合并记录、不进正文。
- One More：GameTrailers 标题 “One More - Official Announcement Trailer”，链接 https://www.youtube.com/watch?v=6EVFES58Ua8 ，oEmbed HTTP 200，RSS 观看次数 2407，发布时间 2026-12-02T03:26:42+08:00。RSS 说明写 a multiplayer Russian roulette strategy game developed by One More Team. Players will trade out bullets for booze to earn abilities, play their cards right, and avoid getting too drunk in the process. One More is coming soon to PC (Steam)，并给出 https://store.steampowered.com/app/4869190/One_More/ 。阶段 B storesearch 在同名结果中核到 4869190 / One More；appdetails：Developer / Publisher 为 One More Team，Release Date 为 Coming soon（coming_soon 为 true）；short_description 写 Multiplayer Russian roulette for 1–4 players, with booze instead of bullets. Drink, bluff, and screw over your friends! Make their shots stronger, turn your booze into water, and be the last one at the table. How about one more?；genres 含 Casual、Indie、Massively Multiplayer、Simulation、Strategy。综合频道因说明出现 strategy 一词保留，但可核对内容是多人轮盘/喝酒派对，不作为策略循环参考，也不进正文。
- Pale Coins：Nookrium 标题 “Open World Dark Fantasy RPG - Pale Coins”，链接 https://www.youtube.com/watch?v=O641ZFRbakE ，oEmbed HTTP 200，RSS 观看次数 10124，说明含 Steam 页 https://store.steampowered.com/app/2438330/Pale_Coins/ ，并写 an old-school fantasy RPG. Face punishing bosses, goblin-infested dungeons, and discover legendary weapons as you customize your champion and fight across Grenmark for the fabled Champion's Coin；说明另标该视频为赞助。阶段 B 读取的 appdetails：Developer / Publisher 为 Lukas Irzl，Release Date 为 Oct 22, 2025（coming_soon 为 false）；short_description 与频道说明一致；genres 为 Action、Adventure、Indie、RPG，不含 Strategy。未建立放置、经营、策略或生存证据，不进正文。

## 配置版本

- filter_rules.yaml version 0.2，SHA256 9280490b54f3200cddb0622ee3f7f224ed8ae03fadf66199a53e016f114fd4da
- sources.yaml version 0.4，SHA256 a11456c217cf618da96340d31d043fa99b4cb5d9efc83b2a4f9239b058806b09
- video_sources_v1.md SHA256 90ca42796139e86b9f5056e9bb5a5a1ea468b62799794a8bbf3af6d1417f41b0
- video_sources_scan_rules_v1.md SHA256 d27dc1f89cb6367827043f5158e038ccd2e0125974951c70aff476620252d58c
- FORMAT_v3.md SHA256 65d05f3329dc1f7658954b362a02b3b16328ff47b29e426ef292e1a6800c5731
- 上述 SHA 均在交件时对 /workspace/tasks/SLG_INTEL/config 与 FORMAT_v3.md 实算，与 inputs 副本一致。
