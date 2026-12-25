# SLG_INTEL 日报附录 · 2026-12-03

## 五维分数与分级

评分按 filter_rules.yaml v0.2：D1 有启发、D2 能拿来做、D3 有可看视频或试玩、D4 贴近课题、D5 海外语境，各 0–2。写得出「我们能怎么用」且 D3=2 才进正文。同对象 7 天内合并：《Attack of the Astrals》在 11-27、11-30 已报，12-01、12-02 已作为同对象再次合并。《Kingdom Two Crowns: Pharaoh Lands》在 12-02 已报；《Probably Stolen》在 11-26 已报店主经营，11-30 已合并 Stream 2。

| 对象 | 源 | D1–D5 与合计 | 级 | 是否进正文 | 是否视频原型 |
|---|---|---|---|---|---|
| Cannon Keep | video_prototype / Wanderbots | 2+2+2+2+2=10 | S | 是（条1） | 是 |
| Boom Busters: Island Battles | video_prototype / SayGames | 2+2+2+2+2=10 | S | 是（条2） | 是 |
| State of Decay 3 | video_prototype / GameSpot | 2+2+2+2+2=10 | S | 是（条3） | 是 |
| Blind Descent | video_prototype / GameTrailers | 2+2+2+2+2=10 | S | 是（条4） | 是 |
| No Man's Home | video_prototype / Splattercatgaming | 2+2+2+1+2=9 | A | 是（条5） | 是 |
| Red Skies at Dawn | video_prototype / IGN | 2+2+2+1+2=9 | A | 是（条6） | 是 |
| Red Skies at Dawn（GameTrailers 同期片） | video_prototype / GameTrailers | — | C | 否（与 IGN 为同一条官方预告，正文已用 IGN） | 是 |
| Attack of the Astrals（Let's Try Part 8） | video_prototype / Retromation | — | C | 否（7 天内同对象，11-27、11-30 已报，12-01、12-02 已合并） | 是 |
| Kingdom Two Crowns: Pharaoh Lands | video_prototype / Nookrium | — | C | 否（12-02 已报同一对象；今日为另一作者新实玩，且标明赞助，说明未给出可独立写成用法的新钩子） | 是 |
| Probably Stolen（Stream 3） | video_prototype / quill18 | — | C | 否（7 天内同对象，11-26 已报首播，11-30 已合并 Stream 2；今日说明仍是同一段商店介绍加频道套话） | 是 |
| Cronos: Lazarus | video_prototype / IGN、GameTrailers | — | C | 否（综合频道因说明出现 survival 一词保留；可核对内容是生存恐怖动作 DLC，未建立放置、经营、策略或据点生存循环） | 是 |
| Jurassic World Evolution 3: Sanctuary Expansion | video_prototype / GameTrailers | — | C | 否（综合频道经营向扩展预告，只展示两个新物种，没有可独立写成用法的经营循环，不拿来凑数） | 是 |
| Planet Zoo 2 Update 1 | video_prototype / GameTrailers | — | C | 否（更新概览只写新动物、功能和景观以及修复，没有可独立写成用法的经营循环） | 是 |
| Cities: Skylines 2 - Park Adventures | video_prototype / GameTrailers | — | C | 否（公园扩展预告以摆放公园、步道和喷泉为主，没有可独立写成用法的新经营循环） | 是 |
| 监测清单纯商店变更 4 款 | store_public | — | C | 否（按规则攒入周报） | 否 |

## 抓取统计

阶段 A 在 box 上用既有管理脚本完成（EXIT_fetch PASS，session slg20261203_fetch，2026-12-03T07:04:14+08:00）。标准条目 61，视频主源保留 15 条、视频原型候选 15 条，GP 相对 12-02 同平台基线可比变化 4 款。公司 PC BJQJPC-0853 本轮 ListMachines 为 connected；抓取按 skill「能用现成脚本完成的，不另开模型会话」走 box 脚本。成稿由 UX 在 box 按 FORMAT_v3 完成，不伪称 EXIT_write。父端抽查：EXIT 中全部 7 项证据 SHA 与文件实算一致（抓取汇总 21c8f74027dc9bf92a0d5fa864fecbb766fc384261602e6b6be23a3f8ddf19c7）；正文 6 条 YouTube oEmbed 阶段 B 再核均为 HTTP 200。

视频原型候选 15、正文入选 6。

| 源 | 采集数 | 入报数 | 拒收或未用 | 状态或失败原因 |
|---|---:|---:|---|---|
| video_prototype | 15 | 6 | 7 天去重、已报对象、综合频道无独立经营循环或仅有恐怖动作 DLC，见上表 | 部分成功；Deconstructor of Fun 停用不抓；Kingshot RSS 为空；25 个日常源完成扫描，8 个频道仅防重复 |
| creator_play | 0 | 0 | — | 缺口或未采（停用源 + 公开页未取得可靠时间与可验视频；Bilibili「SLG军师玖月」「SLG伯约」均 HTTP 412；Reddit 两个版 SSL 握手超时） |
| store_public | 46 | 0（纯变更进周报） | GP 可比变化 4 款全部留给周报 | 部分成功；Total Battle、Puzzles & Survival GP 包名待补；Rush of Kings GP 404 |
| steam_public | 0 | 0 | 阶段 A 未核到可独立入库的窗口内新视频 | 未核到可独立入库的窗口内新视频；已有 YouTube 实玩不重复计数。阶段 A 已读取 Cannon Keep（3755200）、No Man's Home（3626760）、Red Skies at Dawn（5268580）、Attack of the Astrals（3991790）、Probably Stolen（4348910）的公开 appdetails。阶段 B 另按游戏名检索并读取 Blind Descent（1209970）、State of Decay 3（1340720）、Cronos: Lazarus（4768180）与 Jurassic World Evolution 3: Sanctuary Expansion（5354250）的公开 appdetails；Boom Busters 的 Steam 检索无对应页，已改核 Google Play |
| sensortower_public | 0 | 0 | — | 公开博客未核到窗口内可观看的素材或试玩案例，标缺口。脚本状态里误留「周五不采周报榜单数字」，今日是周四，不以该句作结论 |
| ad_library_public | 0 | 0 | — | Google Ads Transparency 落地页可开，检索未完成，标缺口；Meta / TikTok 维持缺口 |
| x_public | 0 | 0 | — | 账号清单待补 |
| industry_news | 0 | 0 | — | RSS 列表待补 |
| github | 0 | 0 | — | 停用不抓 |
| feishu_internal | 0 | 0 | — | 不重抓；飞书群未接入；inbox 最新仍为 jarvis_fyi_20261126.md，本轮只作筛选补充、未改写飞书结论 |
| 登录态源（datalens_creative、sensortower、xiaohongshu、agg、ux_insights、own_perf） | 0 | 0 | — | 未采 |
| steam_next_fest | 0 | 0 | — | 开展前不当日常源（仅有 2027-02 预告页） |

## 未采到的源

- Kingshot：RSS feed 为空，最近视频未核到。
- 试玩广告合集频道仍缺；Google Ads Transparency 落地页可开，但检索未完成，标缺口。
- Meta Ad Library、TikTok 广告库：维持缺口，不写成已能抓。
- creator_play 的公开页未取得含可靠发布时间与可验视频的帖子；Bilibili「SLG军师玖月」「SLG伯约」均 HTTP 412；Reddit 两个版 SSL 握手超时。
- x_public 账号清单待补；industry_news RSS 列表待补。
- 登录态源（Datalens、adclaw Sensor Tower、小红书、AGG、UX Insights、own_perf）未采。
- Steam Next Fest：开展前不当日常源（仅有 2027-02 预告页）。
- 飞书群未接入，不重抓。inbox 最新仍为 jarvis_fyi_20261126.md，不改写飞书结论，也不把未打开的文档或录屏写成已核验视频原型。
- TouchArcade、Homa、Voodoo、Lilith、Kwalee、FunPlus、Supersonic、Whiteout Survival 官方只作防重复核时，不指望供新片。
- Deconstructor of Fun、Apk Gaming、TapTap 安卓预约榜、github 停用不抓。
- 脚本汇总商店节仍写「同平台、同包名匹配 11-25 的 28 个 GP 基线」，与本轮脚本实际 baseline_ref=20261202 不符，不引用该句；今日 4 款变化以 12-02 基线字段和 jsonl 为准。
- 脚本汇总仍写 Age of Apes、Puzzles & Survival、Miniclip「最近一条早于 2026-08-26」；本轮日常扫描判定线已改为 2026-09-04T00:00:00+08:00，不以该旧日期作结论。Last War、Age of Apes、Puzzles & Survival 的官方身份不作已证实表述。
- 脚本汇总仍写「从本轮新视频原文取得并检查 16 个 Steam 应用」；本轮 steam_public 阶段 A 未核到可独立入库新视频，不以 16 作结论。阶段 A 与阶段 B 实际读取的公开 appdetails 见上表。
- Sensor Tower 公开博客本轮未核到窗口内可观看素材，不为日报凑榜单数字。

商店相对 12-02 同平台 GP 基线的 4 款变化（只供周报，不进日报正文）：Evony 的 updated_on 由 2026-12-01 变为 2026-12-02（whats_new 仍为 Bug fixes and improvements；本轮版本号未展示，基线为 5.39.1，不把 null 当成版本变化）；Dark War: Survival 的 updated_on 由 2026-11-30 变为 2026-12-02（version 仍为 1.250.673，whats_new 未变）；Z Route: Redemption（三七）的 version 由 1.44.01 变为 1.45.01，updated_on 由 2026-11-27 变为 2026-12-01（whats_new 仍为 New Version.，不把这句解释成新内容）；Empire: Titans & Dragons（Goodgame）的 updated_on 由 2026-11-25 变为 2026-12-02（version 与 whats_new 本轮与基线均未展示）。iOS 日期回退另标 1 款 Z Route: Redemption（三七），不是同源基线对比结论，不并入上述 4 款。

## 用到的 UX 理论清单条目

用到：(4) 用机制说明对应何种可见体验；(9) 正文各条已用频道说明加已读的 Steam 或 Google Play 公开页作第二来源，仍不是完整三角验证；(11) 事实、假设、待验证分开；(14) 统一用 12-02 07:14 之后至今日的窗口，并沿用 12-02 商店基线；(16) 每条正文都写出可交给谁的下一步。

未用原因：本交件是公开视频与商店扫描，不是单款深拆或销量估计。(1)(2)(3)(5) 需要实机和玩家任务深拆；(6)(7)(8) 本轮没有采用新的下载或评论估数；(10) 先不把未跑通产品的预告当素材方案；(12) 已排除无独立经营循环的综合频道条目，以及已报对象和新钩子不足的续集，但未另列失败对照样本；(13) 未使用评论区样本；(15) 未实机前 30 分钟，机制细节以已抓说明和已读的商店公开元数据为准，画面仍待创意策划看片。

## 原文摘录

事实 / 假设 / 待验证分开。0 编造。未下载、未观看视频文件；「看到了什么」依据频道标题、RSS 说明、已核 oEmbed，以及本轮实际读取的 Steam 公开 appdetails 或 Google Play 公开页。观看次数抄自对应 RSS，不当作热度结论。

1. Cannon Keep
   - 事实：Wanderbots 标题为 Using MAD SCIENCE To Absolutely Break This New Tower Defense Roguelike! - Cannon Keep；RSS 说明写 Try Cannon Keep: https://store.steampowered.com/app/3755200/Cannon_Keep/ ，并写 Build your city block by block and defeat waves of mechs in this tower defense roguelike! Combine powerful cannons with unique effects to survive the unforgiving wasteland and explore the underground to gather resources and find powerful relics。链接 https://www.youtube.com/watch?v=A-mHgeZsdbg ，oEmbed HTTP 200（阶段 A 与阶段 B 再核均为 200，标题一致），RSS 显示观看次数 2692，发布时间 2026-12-03T03:54:20+08:00。阶段 A 已读取 Steam 公开 appdetails https://store.steampowered.com/app/3755200/ ：Name 为 Cannon Keep，type 为 game，Developer / Publisher 为 Brainflick，Release Date 为 Dec 2, 2026（coming_soon 为 false）；short_description 与频道说明一致；genres 含 Action、Casual、Indie、Simulation、Strategy、Early Access。此前日报未出现该作。
   - 假设：实玩能让观众看懂“城一块块变大，再靠组合炮挡住下一波机甲”。
   - 待验证：画面是否足够清楚；地下收集资源和遗物是否在片中被看见，而不是只在说明里出现。

2. Boom Busters: Island Battles
   - 事实：SayGames 官方频道标题为 Boom Busters: Island Battles；RSS 说明写 Google Play - https://play.google.com/store/apps/details?id=com.hexa.wars ，并写 TACTICAL HEXA COMBAT ON WATER，以及 Boom Busters delivers a fresh take on action games, battle games, and strategy building games by merging intense artillery combat with creative base construction. Step into a dynamic sea battle where tactical aiming and structural engineering decide every outcome. Fans of classic physics games, modern island games, and strategy war games will discover an engaging loop of launching projectiles and watching the battlefield crumble。链接 https://www.youtube.com/watch?v=iOH5huCiNKQ ，oEmbed HTTP 200（阶段 A 与阶段 B 再核均为 200，标题一致），RSS 显示观看次数 446，发布时间 2026-12-02T19:21:32+08:00。阶段 B 打开 Google Play 公开页（HTTP 200）：title 为 Boom Busters: Island Battles，developer 为 SayGames Ltd，updated_on 为 2026-12-02，version 为 1.0.7，description_excerpt 为 Build bases, aim crazy weapons, and blast rivals on crumbling islands；该页展示视频即为上述 YouTube 链接。Steam storesearch HTTP 200，未返回对应应用。此前日报未出现该作，weekly_candidates 清单中也未列名。
   - 假设：官方预告能让人在前几秒看懂“先把基地搭起来，再一炮把对面打崩”。
   - 待验证：画面是否足够清楚；六角格和基地建造是否在片中被看见，而不是只在说明里出现。本轮未另开其他商店页。

3. State of Decay 3
   - 事实：GameSpot 标题为 State of Decay 3 - Early Access Release Date Reveal Trailer；RSS 说明写 Community is Survival. ... Launching into Early Access for Steam and XBOX PC Game Preview on March 2, 2027. When fully launched, State of Decay 3 will be available on PS5, XBOX Series X|S, and PC。链接 https://www.youtube.com/watch?v=dyW0LpNjJco ，oEmbed HTTP 200（阶段 A 与阶段 B 再核均为 200，标题一致），RSS 显示观看次数 21638，发布时间 2026-12-03T01:40:08+08:00。阶段 B 按游戏名检索 Steam 公开接口（storesearch HTTP 200，首条即为 1340720 / State of Decay 3）后读取 appdetails https://store.steampowered.com/app/1340720/ ：Name 为 State of Decay 3，type 为 game，Developer 为 Undead Labs，Publisher 为 Secret Mode，Release Date 为 Mar 2, 2027（coming_soon 为 true）；short_description 写 Play as a community of survivors, build up your settlements with friends, and destroy zombies in State of Decay 3, the latest in the franchise from developer Undead Labs。genres 为 Action、Adventure。此前日报未出现该作。
   - 假设：发售日预告能一次讲清“幸存者社区、定居点和尸潮”。
   - 待验证：定居点建造是否在片中被看见，而不是只在商店短述里出现；抢先体验可玩范围以官方当时说明和 Steam 当时状态为准，不以系列前作功能冒充。

4. Blind Descent
   - 事实：GameTrailers 标题为 Blind Descent - Official Early Access Launch Trailer；RSS 说明写 a first-person survival exploration game developed by Pokuch. Players will traverse an unforgiving open world to seek out resources, upgrade a base of operations, and fight enemy hostiles alone or with friends in co-op. Blind Descent is available now in Early Access for PC (Steam, Epic Games Store, and GOG)。链接 https://www.youtube.com/watch?v=h7km_6lpqqU ，oEmbed HTTP 200（阶段 A 与阶段 B 再核均为 200，标题一致），RSS 显示观看次数 4623，发布时间 2026-12-02T23:47:28+08:00。阶段 B storesearch HTTP 200，首条为 1209970 / Blind Descent；appdetails https://store.steampowered.com/app/1209970/ ：Developer 为 Pokuch，Publisher 为 META Publishing，Release Date 为 Dec 2, 2026（coming_soon 为 false）；short_description 写 Blind Descent is an open-world survival adventure into the mysteries of the Martian depths. Play solo or with friends in 4-player co-op as you search for the missing team. Adapt to survive by building custom tools, upgrading your base, and/or mutating in this bizarre alien world。genres 含 Action、Adventure、Casual、Indie、RPG、Simulation、Early Access。火星设定、4 人合作、失踪队伍和变异只出现在 Steam 短述，未出现在本轮读取的频道说明中。此前日报未出现该作。
   - 假设：官方预告能让人看懂“外出找资源，再把基地升级后面对威胁”。
   - 待验证：基地升级和敌对单位是否在片中被看见；火星包装与变异是否出现在预告画面中。

5. No Man's Home
   - 事实：Splattercatgaming 标题为 A Post Apocalyptic Mercenary Sandbox That Keeps Getting Better! - No Man's Home；RSS 说明写 you'll take on mercenary contracts inside of a place that's been torn apart by civil war，并给出 https://store.steampowered.com/app/3626760/No_Mans_Home/ 。链接 https://www.youtube.com/watch?v=_ccatdVHZz0 ，oEmbed HTTP 200（阶段 A 与阶段 B 再核均为 200，标题一致），RSS 显示观看次数 14828，发布时间 2026-12-03T03:55:48+08:00。阶段 A 已读取 Steam 公开 appdetails：Name 为 No Man's Home，type 为 game，Developer / Publisher 为 radrunner，Release Date 为 Dec 12, 2025（coming_soon 为 false）；short_description 写 You wander into the dangerous Asran Exclusion Zone. You will have to survive hunger, thirst, dangerous factions, radioactive emissions and the wild life. Remember, this is no man's home and you are not the hero。genres 为 Action、Adventure、Early Access。内战与佣兵合同出自频道说明，饥饿、干渴、阵营、辐射和野生动物出自 Steam 短述。此前日报未出现该作。
   - 假设：实玩能让人把“接一单佣兵合同”和“同时要扛住生存压力”看成同一套负担。
   - 待验证：饥饿、辐射等生存压力是否在片中被看见，而不是只在商店短述里出现。

6. Red Skies at Dawn
   - 事实：IGN 标题为 Red Skies at Dawn - Official Gameplay Teaser Trailer；RSS 说明写 an upcoming first-person ocean survival game developed by Junklab. Players will set sail as storms grow more powerful by the minute on the open seas. Ride the waves and survive until dawn in Red Skies at Dawn, coming soon to PC (Steam), with a demo launching in early 2027，并给出 https://store.steampowered.com/app/5268580/ 。链接 https://www.youtube.com/watch?v=QErEvP3Fh_8 ，oEmbed HTTP 200（阶段 A 与阶段 B 再核均为 200，标题一致），RSS 显示观看次数 21653，发布时间 2026-12-03T03:00:15+08:00。阶段 A 已读取 Steam 公开 appdetails：Name 为 RED SKIES AT DAWN，type 为 game，Developer / Publisher 为 Junklab，Release Date 为 2027（coming_soon 为 true）；short_description 写 Survive severe storms alone on a failing sailboat in this first-person ocean survival game. The weather gets worse every night. Hold the wheel as a wave climbs above the sail, or leave it to pump and fix the rig while the boat swings side-on. Survive until dawn. No crafting, no co-op。genres 为 Action、Adventure、Indie、Simulation。“没有建造、没有合作”和“天气一夜比一夜差”出自 Steam 短述；试玩计划 2027 年初上线出自频道说明。GameTrailers 另有同名官方预告 https://www.youtube.com/watch?v=Bn8SltJwYFk ，oEmbed HTTP 200，RSS 观看次数 6544，说明与 IGN 基本相同，正文以 IGN 为准。此前日报未出现该作。
   - 假设：官方玩法预告能让人看懂“夜里风浪加重，再撑到天亮”。
   - 待验证：风浪加压和修船是否在片中被看见；试玩上线时间以官方当时说明为准。

未入正文但需记录：

- Attack of the Astrals：Retromation 标题 The Impossible Difficulty（Let's Try Part 8），链接 https://www.youtube.com/watch?v=gsQo3h7KaQg ，oEmbed HTTP 200，RSS 观看次数 4660，说明含 Steam 页 https://store.steampowered.com/app/3991790/Attack_of_the_Astrals/ ，并标 #AttackOfTheAstrals #Part8。11-27、11-30、12-01 已报同一对象，12-02 已合并，今日只作去重记录。
- Kingdom Two Crowns: Pharaoh Lands：Nookrium 标题 Egyptian Kingdom Strategy Game - Kingdom Two Crowns: Pharaoh Lands，链接 https://www.youtube.com/watch?v=XSSqFNJqSpE ，oEmbed HTTP 200，RSS 观看次数 3308，发布时间 2026-12-02T22:02:19+08:00。说明含 Steam 短链 https://bit.ly/4kky6P8 ，并写 Gather coins, build defenses and reclaim your fallen Kingdom... protect your crown versus waves of Greed monsters that come at night，另标明 Thank you Raw Fury for sponsoring this video。12-02 已用 Wanderbots 实玩和 Steam appdetails（4742120，发售 Dec 1, 2026）写入正文，今日只作已报对象记录。
- Probably Stolen：quill18 标题 Probably Stolen - Cyberpunk Shopkeeper Sim - Stream 3，链接 https://www.youtube.com/watch?v=FZlAMeD80fI ，oEmbed HTTP 200，RSS 观看次数 4246，发布时间 2026-12-03T05:12:49+08:00。说明引用商店短述并给出 https://store.steampowered.com/app/4348910/Probably_Stolen_Cyberpunk_Shopkeeper_Sim/ 。11-26 已报首播，11-30 已合并 Stream 2；今日说明没有可独立写成用法的新钩子，只作去重记录。该发布时间仍落在 11-26 交件后的 7 天窗口内。
- Cronos: Lazarus：IGN 标题 Cronos: Lazarus - Official DLC Launch Teaser Trailer，链接 https://www.youtube.com/watch?v=h0Jv6-dVWpU ，oEmbed HTTP 200，RSS 观看次数 33175，说明写 an upcoming DLC for the hit third-person survival horror game developed by Bloober Team... launching on December 3 for PlayStation 5 (PS5), Xbox Series X|S, and PC。GameTrailers 同期同名预告 https://www.youtube.com/watch?v=waG8nnJCO3U ，oEmbed HTTP 200，RSS 观看次数 4127。阶段 B storesearch 首条为 4768180 / Cronos: Lazarus；appdetails：type 为 dlc，Developer 为 Bloober Team 与 PixelAnt Games，Publisher 为 Bloober Team SA，Release Date 为 Dec 3, 2026（coming_soon 为 true）；short_description 写 Wield the Warden's power in this combat-heavy expansion to Cronos: The New Dawn. Teleport, strike, and outrun a relentless hunter as you race to revive a lost Essence before the Collective closes in on you。genres 为 Action。综合频道因 survival 一词保留，但可核对内容是生存恐怖动作扩展，不进正文。
- Jurassic World Evolution 3: Sanctuary Expansion：GameTrailers 标题 Jurassic World Evolution 3 - Official Rugops & Sarcosuchus Gameplay Gameplay Trailer，链接 https://www.youtube.com/watch?v=vSeudgU2Hk8 ，oEmbed HTTP 200，RSS 观看次数 2679，说明写 Access the Rugops and Sarcosuchus in the Sanctuary Expansion... launching on December 8。阶段 B storesearch 可见 5354250 / Jurassic World Evolution 3: Sanctuary Expansion；appdetails：type 为 dlc，Developer / Publisher 为 Frontier Developments，Release Date 为 Dec 8, 2026（coming_soon 为 true）；short_description 写 The future of dinosaur survival is in your hands in the Jurassic World Evolution 3: Sanctuary Expansion。预告只展示两个新物种，不进正文。
- Planet Zoo 2 Update 1：GameTrailers 标题 Planet Zoo 2 - Official Update 1 Overview Trailer，链接 https://www.youtube.com/watch?v=luDgNGL4clE ，oEmbed HTTP 200，RSS 观看次数 3187，说明写 Update 1 with the introduction of a new animal, features, and scenery, alongside fixes and improvements. Update 1 for Planet Zoo 2 is available now。没有可独立写成用法的新经营循环，不进正文。本轮未另读该作本体 appdetails。
- Cities: Skylines 2 - Park Adventures：GameTrailers 标题 Cities: Skylines 2 - Official Park Adventures Launch Trailer，链接 https://www.youtube.com/watch?v=Bazb78RjYw4 ，oEmbed HTTP 200，RSS 观看次数 2244，说明写 place lush and vibrant parks... The Park Adventures expansion is available now for Cities: Skylines 2 on PC。阶段 B storesearch 首条为 4544310 / Cities: Skylines II - Park Adventures。预告以公园景观为主，不进正文。本轮未另读该 DLC 的 appdetails。

## 配置版本

- filter_rules.yaml version 0.2，SHA256 9280490b54f3200cddb0622ee3f7f224ed8ae03fadf66199a53e016f114fd4da
- sources.yaml version 0.4，SHA256 a11456c217cf618da96340d31d043fa99b4cb5d9efc83b2a4f9239b058806b09
- video_sources_v1.md SHA256 90ca42796139e86b9f5056e9bb5a5a1ea468b62799794a8bbf3af6d1417f41b0
- video_sources_scan_rules_v1.md SHA256 d27dc1f89cb6367827043f5158e038ccd2e0125974951c70aff476620252d58c
- FORMAT_v3.md SHA256 65d05f3329dc1f7658954b362a02b3b16328ff47b29e426ef292e1a6800c5731
- 上述 SHA 均在交件时对 /workspace/tasks/SLG_INTEL/config 与 FORMAT_v3.md 实算，与 inputs 副本一致。
