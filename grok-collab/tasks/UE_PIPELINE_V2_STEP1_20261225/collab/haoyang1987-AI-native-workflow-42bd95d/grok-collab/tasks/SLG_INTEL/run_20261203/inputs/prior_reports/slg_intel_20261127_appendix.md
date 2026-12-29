# SLG_INTEL 日报附录 · 2026-11-27

## 五维分数与分级

评分按 filter_rules.yaml v0.2：D1 有启发、D2 能拿来做、D3 有可看视频或试玩、D4 贴近课题、D5 海外语境，各 0–2。写得出「我们能怎么用」且 D3=2 才进正文。窗口内主源保留 8 条，另对综合频道两条说明已写明经营/生存但关键词未命中的预告补做 oEmbed 核链；综合频道未采用无明确放置/经营/策略/生存/试玩广告证据的条目（含 GTA 6）。

| 对象 | 源 | D1–D5 与合计 | 级 | 是否进正文 | 是否视频原型 |
|---|---|---|---|---|---|
| Chaos Islands | video_prototype / GameTrailers | 2+2+2+2+2=10 | S | 是（条1） | 是 |
| Imperialist | video_prototype / GameTrailers | 2+2+2+2+2=10 | S | 是（条2） | 是 |
| Station to Station | video_prototype / GameTrailers（阶段 B 按说明补入） | 2+2+2+2+2=10 | S | 是（条3） | 是 |
| Starsector Survival Mode | video_prototype / Nookrium | 2+2+2+2+2=10 | S | 是（条4） | 是 |
| Fishing Inc | video_prototype / GameTrailers | 2+2+2+2+2=10 | S | 是（条5） | 是 |
| Food Devils | video_prototype / Retromation | 2+2+2+2+2=10 | S | 是（条6） | 是 |
| Attack of the Astrals | video_prototype / Wanderbots | 2+2+2+1+2=9 | S | 是（条7） | 是 |
| Memoria Rhapsody | video_prototype / GameTrailers | 1+2+2+1+2=8 | S | 是（条8） | 是 |
| The Spotter: Dig or Die | GameTrailers（阶段 A 关键词未命中，阶段 B 已核链） | 2+2+2+2+2=10 | S | 否（正文已满 8 条；守基地打波次与条1相近，不另开条） | 是（已核链，未入主源 jsonl） |
| Last War: Monica Episode 3 Thanksgiving | video_prototype / Last War:Survival Game | 1+1+2+1+2=7 | A | 否（节日角色短片，不是玩法展示；官方身份未核实，不写成官方） | 是 |
| BATTLEPLAN | DasTactic（行业源，仅保留 RSS） | 1+0+2+1+2=6 | B | 否（说明几乎是频道推广，未给出可独立写成用法的玩法句；赞助商为 Slitherine） | 否（未入原型候选） |
| Hotel Architect: Poolside Paradise | GameTrailers | — | C | 否（综合频道简介未建立明确经营/策略等关联，不补数） | 否 |
| Dungoku / Appulse 等综合频道未命中条 | GameTrailers / IGN / GameSpot / PC Gamer | — | C | 否（数独、弹球、GTA 6、访谈等无明确题材证据，不拿来凑数） | 否 |
| 监测清单纯商店变更 | store_public | — | C | 否（按规则攒入周报；GP 可比变化 4 款） | 否 |

## 抓取统计

阶段 A 在 box 上用既有管理脚本完成（EXIT_fetch PASS，session slg20261127_fetch，2026-11-27T07:07:05+08:00）。标准条目 54，视频主源保留 8 条、视频原型候选 8 条，GP 相对 11-26 可比变化 4 款。公司 PC BJQJPC-0853 本轮 ListMachines 为 connected；抓取按 skill「能用现成脚本完成的，不另开模型会话」走 box 脚本。成稿由 UX 在 box 按 FORMAT_v3 完成，不伪称 EXIT_write。

视频原型候选 8、阶段 B 按预告说明补入 Station to Station 1 条，入选正文 8；Last War 短片未进正文。The Spotter: Dig or Die 已核链但未进正文。

| 源 | 采集数 | 入报数 | 拒收或未用 | 状态或失败原因 |
|---|---:|---:|---|---|
| video_prototype | 8 | 7（另补入未入库的 Station to Station） | Last War 短片未进正文；其余见上表 | 部分成功；Deconstructor of Fun 停用不抓；Kingshot RSS 为空；25 个日常源完成扫描，8 个频道仅防重复 |
| creator_play | 0 | 0 | — | 缺口或未采（停用源 + 公开页未取得可靠时间与可验视频；Bilibili 两个账号 HTTP 412；Reddit 两个版 SSL 握手超时） |
| store_public | 46 | 0（纯变更进周报） | GP 可比变化 4 款全部留给周报 | 部分成功；Total Battle、Puzzles & Survival GP 包名待补；Rush of Kings GP 404；本轮 iOS 补抓 18 条，未再出现昨日那样的大面积连接失败 |
| steam_public | 0 | 0 | — | 未核到可独立入库的窗口内新视频；已有 YouTube 实玩不重复计数 |
| sensortower_public | 0 | 0 | — | 今日周五，不采周报榜单数字；公开博客未核到窗口内可观看素材 |
| ad_library_public | 0 | 0 | — | Google Ads Transparency 落地页可开、检索未完成，标缺口；Meta / TikTok 维持缺口 |
| x_public | 0 | 0 | — | 账号清单待补 |
| industry_news | 0 | 0 | — | RSS 列表待补 |
| github | 0 | 0 | — | 停用不抓 |
| feishu_internal | 0 | 0 | — | 不重抓；飞书群未接入；inbox 新增 jarvis_fyi_20261126.md，本轮只作筛选补充、未改写飞书结论 |
| 登录态源（datalens_creative、sensortower、xiaohongshu、agg、ux_insights、own_perf） | 0 | 0 | — | 未采 |
| steam_next_fest | 0 | 0 | — | 开展前不当日常源（仅有 2027-02 预告页） |

## 未采到的源

- Kingshot：RSS feed 为空，最近视频未核到。
- 试玩广告合集频道仍缺；Google Ads Transparency 落地页可开，检索未完成，标缺口。
- Meta Ad Library、TikTok 广告库：维持缺口，不写成已能抓。
- creator_play 的 X / 博客公开页未取得含可靠发布时间与可验视频的帖子；Bilibili「SLG军师玖月」「SLG伯约」均为 HTTP 412；Reddit 两个版 SSL 握手超时。
- x_public 账号清单待补；industry_news RSS 列表待补。
- 登录态源（Datalens、adclaw Sensor Tower、小红书、AGG、UX Insights、own_perf）未采。
- Steam Next Fest：开展前不当日常源（仅有 2027-02 预告页）。
- 飞书群未接入，不重抓。inbox/jarvis_fyi_20261126.md 转述了「类似 Wanderburg 的竞品 SLG」文档（候选名单未列出）和 Dark War Survival 素材拆解（DataAI 页与原片未打开），均无本轮已核开的可看视频或试玩，不进正文，也不改写飞书结论。
- TouchArcade、Homa、Voodoo、Lilith、Kwalee、FunPlus、Supersonic、Whiteout Survival 官方只作防重复核时，不指望供新片。
- Deconstructor of Fun、Apk Gaming、TapTap 安卓预约榜、github 停用不抓。
- 抓取汇总商店节仍写「同平台、同包名匹配 11-25 的 28 个 GP 基线」，与本轮脚本实际 baseline_ref=20261126 不符，不引用该句。
- 脚本汇总仍写 Age of Apes、Puzzles & Survival、Miniclip「最近一条早于 2026-08-26」；本轮日常扫描判定线已改为 2026-08-29T00:00:00+08:00，不以该旧日期作结论。Last War、Age of Apes、Puzzles & Survival 的官方身份不作已证实表述。
- 阶段 B 打开了正文用到的 Steam/开发商页：Chaos Islands、Imperialist 及试玩页、Fishing Inc、Food Devils、Attack of the Astrals、Memoria Rhapsody、Starsector 0.98.5a 发布说明；Station to Station 本轮未另开 Steam 页，依据预告说明与 oEmbed。The Spotter: Dig or Die 只做了 oEmbed，未进正文。

## 用到的 UX 理论清单条目

用到：(4) 用机制说明对应何种可见体验；(11) 事实、假设、待验证分开；(14) 统一用 11-26 07:08 之后至今日的窗口，并沿用 11-26 商店基线；(16) 每条正文都写出可交给谁的下一步。

未用原因：本交件是公开视频与商店扫描，不是单款深拆或销量估计。(1)(2)(3)(5) 需要实机和玩家任务深拆；(6)(7)(8) 本轮没有采用新的下载或评论估数；(9) 条 1、2、4、5、6、7、8 已用视频说明加已打开的 Steam 或开发商页作第二来源，条 3 主要依据频道说明与已核链接；(10) 先不把未跑通产品的预告当素材方案；(12) 已排除无明确题材证据的综合频道条目，但未另列失败对照样本；(13) 未使用评论区样本；(15) 未实机前 30 分钟，机制细节以已抓说明和已打开的商店/开发商页为准，画面仍待创意策划看片。

## 原文摘录

事实 / 假设 / 待验证分开。0 编造。未下载、未观看视频文件；「看到了什么」依据频道标题、RSS/预告说明、已核 oEmbed，以及阶段 B 实际打开的 Steam/开发商页。观看次数抄自对应 RSS，不当作热度结论。

1. Chaos Islands  
   - 事实：GameTrailers 标题为 “Chaos Islands - Official Gameplay Trailer”；说明写 Check out gameplay from Chaos Islands in this trailer for the upcoming city-builder that unites deck-building and tower defense mechanics with roguelite elements. As the last bastion of humanity forced to escape to the skies to hide from invading forces of demons. Protect your settlement and do not let the evil forces pass. Chaos Islands will be available on PC in 2027. The Playtest begins on Steam on December 4, 2026。链接 https://www.youtube.com/watch?v=lNQ3aealciM ，oEmbed HTTP 200，RSS 显示观看次数 4267。本轮已打开 Steam 页 https://store.steampowered.com/app/2891320/Chaos_Islands/ ：Developer / Publisher 为 Sirex Productions，Release Date 为 Coming soon；About This Game 写 Establish and expand your floating settlement in the skies, strategically placing structures to gather essential resources. Raise defenses to protect against demon attacks… Customize your arsenal by collecting cards that represent various constructions and spells…；并写 The Playtest will be added to your Steam Library when its available。此前日报未出现该作。  
   - 假设：预告能把空中聚落经营和卡牌防守看成同一套守城循环。  
   - 待验证：画面是否足够让观众指出卡牌/防御与聚落幸存的因果关系；试玩 12 月 4 日是否如期开始，需以 Steam 当时状态为准。

2. Imperialist  
   - 事实：GameTrailers 标题为 “Imperialist - Official Demo Trailer”；说明写 an upcoming turn-based 4X grand strategy game of the colonial age, spanning 1500 to 1950. Lead one of seven European great powers: chart the coasts of the New World, claim land, trade with or conquer native tribes, and ship the wealth home to industrialise your Capital. Goods move by wagon, railway and cargo ship, prices rise and fall on a supply-and-demand world market… Imperialist will be available on Steam (Windows, MacOS, and Linux) on Q1 2027. A demo is out now on Steam。链接 https://www.youtube.com/watch?v=Sl0Uj6CeVkg ，oEmbed HTTP 200，RSS 显示观看次数 14832。本轮已打开 https://store.steampowered.com/app/4351070/Imperialist/ 与 https://store.steampowered.com/app/5274690/Imperialist_Demo/ ：开发商 BRR Games；主页写 There is no prize for painting the map… what it produces means nothing till you transport it home；试玩页写 Resources travel by wagon over your roads and railways, and by cargo ship across the oceans，以及 The first 150 turns of the campaign, from 1500 to 1775、Your Demo saves carry over to the full game；试玩页 Release Date: Nov 23, 2026。此前日报未出现该作。  
   - 假设：预告能看清资源经铁路或货船运回首都。  
   - 待验证：画面里铁路运输是否足够作为 NEO 铁路包装对照，而不是一闪而过的地图装饰。

3. Station to Station  
   - 事实：GameTrailers 标题为 “Station to Station - Official Console Launch Trailer”；说明写 Station to Station is available now on PlayStation 5 (PS5) and Nintendo Switch 2. It is also available on PC. Get another look at the voxel-art world of Station to Station in this trailer for the minimalist and relaxing game about building railway connections. Grab your conductor’s hat and bring the voxel-art world to life through the magic of trains!。链接 https://www.youtube.com/watch?v=i0aGbpI6q5g ，阶段 B 补做 YouTube oEmbed，HTTP 200，title 与类型均为可嵌入视频，作者 GameTrailers；候选 RSS 显示观看次数 4144。阶段 A 因综合频道关键词未命中「经营」等词而标记跳过，未写入主源 jsonl。本轮未打开该作 Steam 页，主机具体上线日期不以第三方新闻补写。此前日报未出现该片。  
   - 假设：预告能看清把轨道连上之后世界随之运转。  
   - 待验证：画面是解谜铺轨还是经营运货，需看片后才能判断能迁到 NEO 的是哪一段。

4. Starsector Survival Mode  
   - 事实：Nookrium 标题为 “Starsector in 2026 - Survival Mode Update & Space Fleet RPG”；说明写 Starsector (formerly “Starfarer”) is an in-development open-world single-player space-combat, roleplaying, exploration, and economic game. You take the role of a space captain seeking fortune and glory however you choose. 并给出 https://fractalsoftworks.com/ 。链接 https://www.youtube.com/watch?v=7YvVFRe4hwI ，oEmbed HTTP 200，RSS 显示观看次数 13751。章节表含 Update Overview & Survival Mode Intro、Character Creation & Starting Fleet、Smuggling Runs、Scavenging Fleet Battles、Trading in the Corvus System、Joining the Station Defense Battle、Rebuilding Fleet 等。本轮已打开 https://fractalsoftworks.com/2026/11/11/starsector-0-98-5a-release/ ：Posted November 11, 2026 by Alex；写 Added new “Survival Mode”… Radical rebalancing of economic progression… Extends the earlier part of the game, where the player is slowly growing their fleet；并记录 11/12 至 11/23 的热修复。章节标题中的数字（如 60k Bounty）只作章节名，不当作官方数值。  
   - 假设：实玩能展示生存模式下从小舰队养到能防守站点的过程。  
   - 待验证：该片约三小时，需创意策划确认可剪的段落是否足够清楚；生存模式与原战役模式的差异以开发商说明为准，不以实玩解说覆盖官方设定。

5. Fishing Inc  
   - 事实：GameTrailers 标题为 “Fishing Inc - Official Mobile Launch Trailer”；说明写 Cast your line, upgrade your gear, and become the ultimate angler in this cozy incremental fishing adventure… Starting with simple equipment and modest catches, players will explore new fishing spots… Fishing Inc. is available now on iOS and Android. It is also out on PC。链接 https://www.youtube.com/watch?v=umZv_Xyz9ms ，oEmbed HTTP 200，RSS 显示观看次数 3052。本轮已打开 https://store.steampowered.com/app/4126480/Fishing_Inc/ ：Developer / Publisher 为 BigBonk Studio，Release Date: Apr 14, 2026；About This Game 写 Catch fish, earn cash, and unlock powerful skills… Back from a fishing trip, spend your hard-earned money on upgrades… Roguelike Mode… Start from nothing and make the daily quota, or your run is over… pick one of three random augments。移动商店页本轮未打开，不以 Steam 评论数或第三方通稿补写发行方。  
   - 假设：移动上线预告能在短时间内看懂上鱼和升级的循环。  
   - 待验证：预告是否以增量循环为主，还是以风景或物种图鉴为主；Roguelike 定额失败是 PC 商店文案，不能直接当成移动版功能。

6. Food Devils  
   - 事实：Retromation 标题为 “Impressive New Tactical RPG Roguelike | Food Devils”；说明给出 https://store.steampowered.com/app/2861730/Food_Devils/ ，并写这是 Let's Try 系列的首轮上手。链接 https://www.youtube.com/watch?v=GM_Cp2KSexk ，oEmbed HTTP 200，RSS 显示观看次数 14804。本轮已打开该 Steam 页：开发商 Studio Daimon，Release Date: Nov 24, 2026，Early Access；官方写 You're the last chef in a post-apocalyptic world. Attract adventurers with monstrous food, make them sign contracts with the Food Devils and organize expeditions to collect wicked ingredients! Customize your characters, build the perfect restaurant and plan every move in this Tactics-RPG Roguelite。  
   - 假设：实玩能看清出征取材和餐厅/队伍变强的衔接。  
   - 待验证：餐饮题材和战术肉鸽的理解成本是否过高，不适合作为孵化原型；以看片为准。

7. Attack of the Astrals  
   - 事实：Wanderbots 标题为 “The Trickiest Roguelike I've Played All Year! - Attack of the Astrals [Sponsored]”；说明写 Heroes and villains fight the cosmos in this tactical roguelike! Every move unleashes an attack in quick battles that reward creative strategies. Combine necromancy, explosives, mimicry and more… 并给出 Steam 页。链接 https://www.youtube.com/watch?v=YhgfteHO2RE ，oEmbed HTTP 200，RSS 显示观看次数 4271。本轮已打开 https://store.steampowered.com/app/3991790/Attack_of_the_Astrals/ ：Developer 为 Hewer's Workshop，Publisher 为 Goblinz Publishing, Gamirror Games，Release Date: Nov 26, 2026；官方写 Champions swap tiles with units in their path and automatically unleash an area attack at their destination… Each turn is a fluid 3-move combo, with no menu navigation necessary。该片为赞助内容。  
   - 假设：实玩能看清“走一步就打一下”的因果关系。  
   - 待验证：赞助片是否完整展示 3 步连击和换位，需看片确认。

8. Memoria Rhapsody  
   - 事实：GameTrailers 标题为 “Memoria Rhapsody - Official Announcement Trailer”；说明写 a turn-based strategy RPG developed by 8leaf Studios. Players will fight through the world of Hellenistic through third-person tactical battles, a narrative full of political intrigue, and a nation that hangs in the balance. Memoria Rhapsody is coming soon to PC (Steam)。链接 https://www.youtube.com/watch?v=1OnqW0Q41Zg ，oEmbed HTTP 200，RSS 显示观看次数 109096。本轮已打开 https://store.steampowered.com/app/5434820/Memoria_Rhapsody/ ：Developer / Publisher 为 8leaf Studios，Release Date: To be announced；官方写 story-driven tactical JRPG set in a Hellenistic fantasy world… Take direct third-person control of each character on their turn. Move freely across gridless battlefields, unleash cinematic attacks, and respond to enemy strikes actively with dodges, blocks, and parries。  
   - 假设：预告能看清第三人称走位和主动防御如何改变战局。  
   - 待验证：宣布预告是否只是过场和概念，缺少可对照的战斗过程。

9. 未进正文的核链条目  
   - 事实：Last War:Survival Game 频道标题为 “🦃 Last War | Monica Episode 3: A Thanksgiving Surprise! [official]  #lastwar #lastwarsurvival”（主源 jsonl 标题中的官方标记被写成空括号，oEmbed 标题含 [official]）；说明是感恩节社区感谢与角色短片，写 Sit back, relax, and enjoy a little laughter with your favorite Last War characters；链接 https://www.youtube.com/watch?v=zSSMEC7scEM ，oEmbed HTTP 200，RSS 显示观看次数 5219；metrics.official_identity_verified 为 false，不写成官方。The Spotter: Dig or Die 预告说明写 Build your home base, scavenge resources and build big guns to destroy waves of mutants coming to take your turf，并写已在 PC、PS5 与 Xbox Series X|S 上线；链接 https://www.youtube.com/watch?v=pd7IwUq4udw ，阶段 B oEmbed HTTP 200，RSS 显示观看次数 2996；阶段 A 因关键词未命中而跳过。DasTactic《BATTLEPLAN》说明以频道推广和 Slitherine 赞助为主，未写入原型候选。  
   - 假设：无。  
   - 待验证：Last War 短片是否含可迁移的节日包装节拍，需另看片，不在本次正文使用。

商店留给周报的 GP 可比变化（数字均抄自本轮与 11-26 基线快照，不进日报正文）：Last Asylum: Plague 版本 1.0.121（updated_on 2026-11-20）→ 1.0.123（2026-11-25）；Top Lords 版本 1.0.46→1.0.47，whats_new 改为 “Added 1 Rock Paper Scissors Emote and 9 Lord Emotes for use in Chat and in the World.”，updated_on 2026-11-26；Frontier War 与 Top Survivors 仅 updated_on 变化（分别为 2026-11-23→2026-11-26、2026-11-24→2026-11-26），版本号两期均为 null。

## 配置版本

- filter_rules.yaml version 0.2，SHA256 9280490b54f3200cddb0622ee3f7f224ed8ae03fadf66199a53e016f114fd4da
- sources.yaml version 0.4，SHA256 a11456c217cf618da96340d31d043fa99b4cb5d9efc83b2a4f9239b058806b09
- video_sources_v1.md SHA256 90ca42796139e86b9f5056e9bb5a5a1ea468b62799794a8bbf3af6d1417f41b0
- video_sources_scan_rules_v1.md SHA256 d27dc1f89cb6367827043f5158e038ccd2e0125974951c70aff476620252d58c
- FORMAT_v3.md SHA256 65d05f3329dc1f7658954b362a02b3b16328ff47b29e426ef292e1a6800c5731
- 交件时上述 SHA 均对任务卡目录 /workspace/tasks/SLG_INTEL/config 与 FORMAT_v3.md 用 Python hashlib 实算，与 inputs 副本一致。

