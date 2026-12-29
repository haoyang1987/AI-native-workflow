# SLG_INTEL 日报附录 · 2026-12-07

## 五维分数与分级

评分按 filter_rules.yaml v0.2：D1 有启发、D2 能拿来做、D3 有可看视频或试玩、D4 贴近课题、D5 海外语境，各 0–2。写得出「我们能怎么用」且 D3=2 才进正文。同对象 7 天内合并：《Attack of the Astrals》在 11-27、11-30 已报，12-01 至 12-05 已作为同对象再次合并；《Probably Stolen》在 11-26 已报店主经营，12-03 为 Stream 3，今日为 Stream 4；《Dungeonbound》在 11-17 已报背包与自动战斗，今日只是另一位作者的新实玩，说明未给出可独立写成用法的新钩子。

| 对象 | 源 | D1–D5 与合计 | 级 | 是否进正文 | 是否视频原型 |
|---|---|---|---|---|---|
| Aldmark Calls for Aid | video_prototype / Splattercatgaming | 2+2+2+2+2=10 | S | 是（条1） | 是 |
| Solitary Singleplayer Offline MMORPG | video_prototype / Wanderbots | 2+2+2+2+2=10 | S | 是（条2） | 是 |
| Onward! Autobattles | video_prototype / Retromation | 2+2+2+2+2=10 | S | 是（条3） | 是 |
| Mirklurk: Every Step Matters | video_prototype / Nookrium | 2+2+2+2+2=10 | S | 是（条4） | 是 |
| Dungeons & Dragons: Long Rest Tavern | video_prototype / IGN | 2+2+2+2+2=10 | S | 是（条5） | 是 |
| Game About Botting in an MMORPG | video_prototype / Wanderbots | 2+2+2+2+2=10 | S | 是（条6） | 是 |
| Neighborhoods | video_prototype / IGN | 2+2+2+2+2=10 | S | 是（条7） | 是 |
| Veil of Ashes | video_prototype / Nookrium | 2+2+2+1+2=9 | S | 是（条8） | 是 |
| Mirklurk（Retromation 同期实玩） | video_prototype / Retromation | — | C | 否（与条4为同一对象，正文已用带章节的 Nookrium 实玩） | 是 |
| Attack of the Astrals（Architect 新一期） | video_prototype / Retromation | — | C | 否（7 天内同对象，11-27、11-30 已报，12-01 至 12-05 已合并） | 是 |
| Probably Stolen（Stream 4） | video_prototype / quill18 | — | C | 否（7 天内同对象，11-26 已报店主经营，12-03 为 Stream 3） | 是 |
| Dungeonbound（Nookrium 新实玩） | video_prototype / Nookrium | — | C | 否（11-17 已报背包与自动战斗，今日说明未给出可独立写成用法的新钩子） | 是 |
| Peasant Powered Portugal Ep 26 | video_prototype / quill18 | — | C | 否（长线大策略系列续集，说明仍是频道套话；12-02 已对 Ep 24 / Ep 25 同样处理） | 是 |
| BLUE PRINCE（Day 1–2 共 3 条） | video_prototype / quill18 | — | C | 否（说明只写和同伴一起玩解谜，没有核到放置、经营、策略或生存证据，未拿来凑数） | 是 |
| GTA 6 Lets You Rescue Furries From the Police | video_prototype / IGN | — | C | 否（综合频道因文内 Strategy Guide 误触“策略”；内容是开放世界随机遭遇，不在放置、经营、策略、生存、试玩广告口径内） | 是 |
| Everbloom | video_prototype / GameTrailers | — | C | 否（综合频道因说明出现种植或建造保留；可核对内容是轻松社交种植，没有可独立写成用法的经营循环，不拿来凑数） | 是 |
| Queen's Domain | video_prototype / Nookrium | — | C | 否（商店短述与频道说明均为动作角色扮演与探索，未建立放置、经营、策略或据点生存循环） | 是 |
| AscendiA | video_prototype / Wanderbots | — | C | 否（赞助实玩，说明是动作肉鸽爬塔，未建立放置、经营、策略或据点生存循环） | 是 |
| Witherbloom | video_prototype / Splattercatgaming | — | C | 否（生存动作角色扮演搜刮，本轮正文优先更能写成短循环的条目，不拿来凑数） | 是 |
| Rise of Kingdoms / Call of Dragons 巴黎社区聚会回顾 | video_prototype / Rise of Kingdoms、Call of Dragons | — | C | 否（活动回顾，没有可看清的玩法循环，不拿来凑视频原型） | 是 |
| Rise of Kingdoms「One flag at a time」延时短片 | video_prototype / Rise of Kingdoms | — | C | 否（RSS 说明为空，无法据此写出可见循环，不拿来凑数） | 是 |
| Warpath BLACK JACK 军官教程短片 | video_prototype / Warpath | — | C | 否（RSS 说明为空，无法据此写出可复用的玩法循环） | 是 |
| 监测清单纯商店变更 4 款 | store_public | — | C | 否（按规则攒入周报） | 否 |

## 抓取统计

阶段 A 在 box 上用既有管理脚本完成（EXIT_fetch PASS，session slg20261207_fetch，2026-12-07T05:57:45+08:00）。标准条目 72，视频主源保留 25 条、视频原型候选 25 条，GP 相对 12-04 同平台基线可比变化 4 款。公司 PC BJQJPC-0853 本轮 ListMachines 为 connected；抓取按 skill「能用现成脚本完成的，不另开模型会话」走 box 脚本。成稿由 UX 在 box 按 FORMAT_v3 完成，不伪称 EXIT_write。父端抽查：EXIT 中全部 7 项证据 SHA 与文件实算一致（抓取汇总 9a1d50a9491930926ce3d50d24cdd8da6a6b9485564703d36c06d4f1648bc1f7）；正文 8 条 YouTube oEmbed 阶段 B 再核均为 HTTP 200。

视频原型候选 25、正文入选 8。

| 源 | 采集数 | 入报数 | 拒收或未用 | 状态或失败原因 |
|---|---:|---:|---|---|
| video_prototype | 25 | 8 | 7 天去重、已报对象、综合频道无独立循环、说明过空或社区回顾、动作 RPG / 种植社交未建立循环，见上表 | 部分成功；Deconstructor of Fun 停用不抓；Kingshot RSS 为空；25 个日常源完成扫描，8 个频道仅防重复 |
| creator_play | 0 | 0 | — | 缺口或未采（停用源 + 公开页未取得可靠时间与可验视频；Bilibili「SLG军师玖月」接口风控 code=-799，「SLG伯约」HTTP 412；Reddit 两个版 SSL 握手超时） |
| store_public | 47 | 0（纯变更进周报） | GP 可比变化 4 款全部留给周报 | 部分成功；Total Battle、Puzzles & Survival GP 包名待补 |
| steam_public | 0 | 0 | 阶段 A 未核到可独立入库的窗口内新视频 | 未核到可独立入库的窗口内新视频；已有 YouTube 实玩不重复计数。阶段 A 已读取 Queen's Domain（1799840）、Witherbloom（2838030）、Veil of Ashes（3511540）、Mirklurk（3972980）、Attack of the Astrals（3991790）、Probably Stolen（4348910）、Onward! Autobattles（4621680）、Game About Botting in an MMORPG（4767390）、Solitary Singleplayer Offline MMORPG（4961370）、Aldmark Calls for Aid（5168960）、Dungeonbound（5200620）的公开 appdetails。阶段 B 另按游戏名检索并读取 Long Rest Tavern（2837690）及其 Demo（4978340）、Neighborhoods（3922000）及其 Demo（5475710）的公开 appdetails |
| sensortower_public | 0 | 0 | — | 脚本汇总仍写「周五不采周报榜单数字」，今日是周一，不以该句作结论；公开博客未核到窗口内可观看的素材或试玩案例，标缺口，未为日报凑榜单数字 |
| ad_library_public | 0 | 0 | — | Google Ads Transparency 本轮公开访问失败（HTTP 429），检索未完成，标缺口；Meta / TikTok 维持缺口 |
| x_public | 0 | 0 | — | 账号清单待补 |
| industry_news | 0 | 0 | — | RSS 列表待补 |
| github | 0 | 0 | — | 停用不抓 |
| feishu_internal | 0 | 0 | — | 不重抓；飞书群未接入；inbox 最新为 jarvis_fyi_20261203.md，本轮只作筛选补充、未改写飞书结论 |
| 登录态源（datalens_creative、sensortower、xiaohongshu、agg、ux_insights、own_perf） | 0 | 0 | — | 未采 |
| steam_next_fest | 0 | 0 | — | 开展前不当日常源（仅有 2027-02 预告页） |

## 未采到的源

- Kingshot：RSS feed 为空，最近视频未核到。
- 试玩广告合集频道仍缺；Google Ads Transparency 本轮 HTTP 429，检索未完成，标缺口。
- Meta Ad Library、TikTok 广告库：维持缺口，不写成已能抓。
- creator_play 的公开页未取得含可靠发布时间与可验视频的帖子；Bilibili「SLG军师玖月」code=-799、「SLG伯约」HTTP 412；Reddit 两个版 SSL 握手超时。
- x_public 账号清单待补；industry_news RSS 列表待补。
- 登录态源（Datalens、adclaw Sensor Tower、小红书、AGG、UX Insights、own_perf）未采。
- Steam Next Fest：开展前不当日常源（仅有 2027-02 预告页）。
- Sensor Tower 公开博客未核到可引用的新大盘结论或可看素材案例，标缺口。

- 脚本汇总仍写 Age of Apes、Puzzles & Survival、Miniclip「最近一条早于 2026-08-26」；本轮日常扫描判定线已改为 2026-09-08T00:00:00+08:00，不以该旧日期作结论。Last War、Age of Apes、Puzzles & Survival 的官方身份不作已证实表述。
- 脚本汇总仍写「从本轮新视频原文取得并检查 16 个 Steam 应用」；本轮 steam_public 阶段 A 实际读取 11 个应用公开页，不以 16 作结论。阶段 A 与阶段 B 实际读取的公开 appdetails 见上表。

商店相对 12-04 同平台 GP 基线的 4 款变化（只供周报，不进日报正文）：War Day: Survival（即 LW2）的 whats_new 由 “1909 (1.0.12)” 变为 “Version 1.0.14 1919”，updated_on 由 2026-11-20 变为 2026-12-04（版本号本轮与基线均未展示，不把更新说明里的版本字样写成已核实的 GP 版本字段）；Dark War: Survival 的 updated_on 由 2026-12-02 变为 2026-12-05（version 仍为 1.250.673，whats_new 仍为修复与体验优化）；Frontier War（江娱）的 updated_on 由 2026-12-03 变为 2026-12-04（version 与 whats_new 本轮与基线均未展示或为空）；Top Survivors（江娱）的 updated_on 由 2026-12-03 变为 2026-12-04（whats_new 仍为 bugfix，版本号本轮与基线均未展示）。iOS 日期回退命中 0 款。

## 用到的 UX 理论清单条目

用到：(4) 用机制说明对应何种可见体验；(9) 正文各条已用频道说明加已读的 Steam 公开页作第二来源，仍不是完整三角验证；(11) 事实、假设、待验证分开；(14) 统一用 12-04 07:07 之后至今日的窗口，并沿用 12-04 商店基线；(16) 每条正文都写出可交给谁的下一步。

未用原因：本交件是灵感日报，不是单款深拆或销量估计。(1)(2)(3)(5) 需要实机和玩家任务深拆；(6)(7)(8) 未采用新的下载或评论估数；(10) 不把未跑通产品的预告当素材方案；(12) 未另列失败对照样本；(13) 未使用评论区样本；(15) 未实机前 30 分钟，正文已写「画面是否足够清楚，仍待看片确认」。

## 原文摘录

事实 / 假设 / 待验证分开。数字只抄来源原值。阶段 B 再核 YouTube oEmbed 均为 HTTP 200，标题与阶段 A 一致。

- Aldmark Calls for Aid
  - 【事实】Splattercatgaming 标题为 A New Castle Siege Defense Game That Knocked My Socks Off! - Aldmark Calls for Aid；RSS 说明写 Download Aldmark Calls For Aid : https://store.steampowered.com/app/5168960/Aldmark_Calls_for_Aid/ ，并写 lead the heroic last defense of a dying kingdom。链接 https://www.youtube.com/watch?v=EoL1KsJt0pk ，oEmbed HTTP 200（阶段 A 与阶段 B 再核均为 200，标题一致），RSS 显示观看次数 6948，发布时间 2026-12-07T03:46:17+08:00。阶段 A 读取 Steam 公开 appdetails：name 为 Aldmark Calls for Aid，developers/publishers 为 Studio Miley，release_date 为 Nov 9, 2026，coming_soon 为 false；short_description 为 A medieval siege-defence strategy game where a rival crown comes for your city. Command your troops on the walls and in the field, and between rounds light beacons to choose which allies will march to your aid. Win or lose, every battle earns renown to make Aldmark stronger.；genres 为 Indie、Strategy、Early Access。
  - 【假设】片中能看清墙头指挥、烽火选援和下一轮承压；用法交给创意策划对照后判断。
  - 【待验证】画面是否足够清楚，须看片确认；声望成长是否在片中被看见。

- Solitary Singleplayer Offline MMORPG
  - 【事实】Wanderbots 标题为 A Perfect Brain-Off Idle Game For Tired People - Solitary Single Player Offline MMORPG；RSS 说明写 Try Solitary Single Player Offline MMORPG: https://store.steampowered.com/app/4961370/Solitary_Singleplayer_Offline_MMORPG/ ，并写 Run an MMORPG guild in this incremental management game. Recruit new members, upgrade your guild, promote leaders to automate the busywork, and grind for the best gear. All to earn the Server-First achievements for every raid。链接 https://www.youtube.com/watch?v=R76gZAjojxw ，oEmbed HTTP 200，RSS 观看次数 28347，发布时间 2026-12-06T04:57:34+08:00。阶段 A 读取 Steam 公开 appdetails：name 为 Solitary Singleplayer Offline MMORPG，developers/publishers 为 GrimnirDotDev，release_date 为 Q2 2027，coming_soon 为 true；short_description 与频道说明一致；genres 为 Casual、Indie、Simulation。
  - 【假设】片中能看清招募、升级和提拔后自动化。
  - 【待验证】画面是否足够清楚；正式发售时间以 Steam 当时状态为准。

- Onward! Autobattles
  - 【事实】Retromation 标题为 New Squad Building Autobattler Roguelike | Onward Autobattles；RSS 说明写 Play Onward Autobattles - https://store.steampowered.com/app/4621680/Onward_Autobattles/ 。链接 https://www.youtube.com/watch?v=VGVI2ze1Bzg ，oEmbed HTTP 200，RSS 观看次数 36130，发布时间 2026-12-06T00:04:47+08:00。阶段 A 读取 Steam 公开 appdetails：name 为 Onward! Autobattles，developers/publishers 为 Dream Parable，release_date 为 Nov 19, 2026，coming_soon 为 false；short_description 为 Plan your line-up, set your formation and unleash devastating synergies to crush your enemies. Win battles to unlock more unique units and powerful artifacts in Onward! Autobattles - a roguelike autobattler, where positioning is everything.；genres 为 Indie、Strategy。
  - 【假设】片中能看清摆阵和自动战斗结果。
  - 【待验证】画面是否足够清楚。

- Mirklurk: Every Step Matters
  - 【事实】Nookrium 标题为 Open World Wilderness Survival - Mirklurk: Every Step Matters；RSS 说明给出章节时间点，并给出 Steam 页 https://store.steampowered.com/app/3972980/Mirklurk_Every_Step_Matters/ ；章节包括 0:00 Intro、2:20 Talking to Captain Eir、4:25 Entering the swamp、7:48 Crafting a bedroll、11:34 Searching for rocks, flint, & maggots、14:04 First combat、16:40 Setting up a campfire、19:03 Building a hidden hollow、23:34 Lighting the night fire、26:28 Surviving the first night 等。链接 https://www.youtube.com/watch?v=kr_ufxOjB24 ，oEmbed HTTP 200，RSS 观看次数 9750，发布时间 2026-12-05T22:02:10+08:00。阶段 A 读取 Steam 公开 appdetails：name 为 Mirklurk: Every Step Matters，developers/publishers 为 Edym Pixels，release_date 为 Nov 25, 2026，coming_soon 为 false；short_description 为 You've been exiled to The Mirk - an unforgiving swampland where every step could be your last. You must constantly make choices: what paths to take, which tree to shelter under, what beasts to engage or avoid, what items to bring into the darkness of dungeons, and what treasures to leave behind.；genres 为 RPG。Retromation 同期实玩 https://www.youtube.com/watch?v=E8eMmmeeegE ，标题 Deep New Strategy Survival Roguelike | Mirklurk，发布时间 2026-12-07T00:00:31+08:00，oEmbed HTTP 200，未另写入正文。
  - 【假设】过夜循环能在章节对应画面里被看清。
  - 【待验证】画面是否足够清楚；商店短述未写建营过夜，不能把短述和章节混成已同时被商店证实的功能。

- Dungeons & Dragons: Long Rest Tavern
  - 【事实】IGN 标题为 Dungeons & Dragons: Long Rest Tavern - Official Gameplay Overview Trailer | Wholesome Snack 2026；RSS 说明写 Get a deep dive into the gameplay, customization options, and more from Dungeons & Dragons: Long Rest Tavern in this trailer for the upcoming fantasy management sim game. Dungeons & Dragons: Long Rest Tavern will be available on PC on January 21, 2027. A demo is out now on Steam. Tired of going on adventures? Build and run the finest tavern in the coziest corner of the Dungeons & Dragons universe. Let heroes face danger, while you turn their tales into your fortune. Every legend needs a long rest. 链接 https://www.youtube.com/watch?v=BbjtLvxKlA8 ，oEmbed HTTP 200，RSS 观看次数 67144，发布时间 2026-12-06T02:00:24+08:00。阶段 B 读取 Steam 公开 appdetails：app 2837690 name 为 Dungeons & Dragons: Long Rest Tavern，developers 为 Homo Ludens，publishers 为 Dotemu，release_date 为 Jan 21, 2027，coming_soon 为 true，genres 为 Casual、Simulation，短述与预告说明一致；Demo app 4978340 type=demo，release_date 为 Dec 3, 2026，coming_soon 为 false，短述为 Experience the first taste of Dungeons & Dragons: Long Rest Tavern. Build your tavern, welcome heroes, cook magical meals, and begin your journey to becoming Faerûn's favorite innkeeper.
  - 【假设】预告能看清开店、接待和收入回落。
  - 【待验证】画面是否足够清楚；试玩与正式发售时间以 Steam 当时状态为准。

- Game About Botting in an MMORPG
  - 【事实】Wanderbots 标题为 Turning The Grindiest MMORPG Into An Idle Game! - Game About Botting An MMORPG [Demo]；RSS 说明写 Try Game About Botting An MMORPG: https://store.steampowered.com/app/4767390/Game_About_Botting_in_an_MMORPG/ ，并写 Why grind when you can cheat? Start as a novice grinder and work your way towards total automation. Unlock Bot Modules, configure combat behavior, optimize farming routes and build the ultimate grinding machine in this incremental MMORPG simulator。链接 https://www.youtube.com/watch?v=fv_BO6jTb8c ，oEmbed HTTP 200，RSS 观看次数 19520，发布时间 2026-12-04T22:00:39+08:00。阶段 A 读取 Steam 公开 appdetails：name 为 Game About Botting in an MMORPG，developers 为 YaxWorks，publishers 为 2 Left Thumbs，release_date 为 Q1 2027，coming_soon 为 true；短述与频道说明一致。
  - 【假设】片中能看清模块装上之后刷本自动跑起来。
  - 【待验证】画面是否足够清楚；正式发售时间以 Steam 当时状态为准。

- Neighborhoods
  - 【事实】IGN 标题为 Neighborhoods - Official Demo Launch Trailer | Wholesome Snack 2026；RSS 说明写 Get a fresh look at Neighborhoods and a deep dive into gameplay in this new trailer for the upcoming cozy city sim where you shape streets to help people thrive, gather, and develop strong opinions about a particular bench. We're reimagining the city builder as a city fixer. Neighborhoods will be available on PC. A demo is out now on Steam。链接 https://www.youtube.com/watch?v=e57hN0_K4Rc ，oEmbed HTTP 200，RSS 观看次数 43632，发布时间 2026-12-06T02:00:15+08:00。阶段 B 读取 Steam 公开 appdetails：app 3922000 name 为 Neighborhoods，developers/publishers 为 E-Line Media，release_date 为 To be announced，coming_soon 为 true，genres 为 Indie、Simulation、Strategy、Early Access，短述与预告说明一致；Demo app 5475710 type=demo，release_date 为 Dec 5, 2026，coming_soon 为 false，短述为 This demo features the first level of Neighborhoods.
  - 【假设】预告能看清改路或修街区之后人聚起来。
  - 【待验证】画面是否足够清楚；正式发售时间以 Steam 当时状态为准。

- Veil of Ashes
  - 【事实】Nookrium 标题为 Veil of Ashes - Steam Powered RTS；RSS 说明几乎只有商店链接 https://store.steampowered.com/app/3511540/Veil_of_Ashes/ 。链接 https://www.youtube.com/watch?v=ledGO6tWvfc ，oEmbed HTTP 200，RSS 观看次数 1402，发布时间 2026-12-04T10:48:47+08:00。阶段 A 读取 Steam 公开 appdetails：name 为 Veil of Ashes，developers 为 Greifenmaer，publishers 为 Slitherine Ltd.，release_date 为 To be announced，coming_soon 为 true；short_description 为 Veil of Ashes is a real-time strategy game set in a dark universe with steam-powered war machines. Command infantry, tanks, and colossal behemoths across destructible battlefields. Build your army from a variety of units, and experience immersive single-player and multiplayer battles.；genres 为 Indie、Strategy。
  - 【假设】实玩能看清组军和可破坏战场，但频道说明本身几乎没有玩法句，需以 Steam 短述和画面对照。
  - 【待验证】画面是否足够清楚；发售时间以 Steam 当时状态为准。

## 配置版本

- filter_rules.yaml version 0.2，SHA256 9280490b54f3200cddb0622ee3f7f224ed8ae03fadf66199a53e016f114fd4da（交件时实算，与冻结值一致，本轮未改）
- sources.yaml version 0.4，SHA256 a11456c217cf618da96340d31d043fa99b4cb5d9efc83b2a4f9239b058806b09（交件时实算，与冻结值一致，本轮未改；FORMAT_v3 仍写 version 0.3，此处以文件头版本为准）
- video_sources_v1.md SHA256 90ca42796139e86b9f5056e9bb5a5a1ea468b62799794a8bbf3af6d1417f41b0
- video_sources_scan_rules_v1.md SHA256 d27dc1f89cb6367827043f5158e038ccd2e0125974951c70aff476620252d58c
- FORMAT_v3.md SHA256 65d05f3329dc1f7658954b362a02b3b16328ff47b29e426ef292e1a6800c5731
