# SLG_INTEL 日报附录 · 2026-11-26

## 五维分数与分级

评分按 filter_rules.yaml v0.2：D1 有启发、D2 能拿来做、D3 有可看视频或试玩、D4 贴近课题、D5 海外语境，各 0–2。写得出「我们能怎么用」且 D3=2 才进正文。窗口内 16 条候选均已核链；综合频道未采用无明确放置/经营/策略/生存/试玩广告证据的条目（含 GTA 6）。

| 对象 | 源 | D1–D5 与合计 | 级 | 是否进正文 | 是否视频原型 |
|---|---|---|---|---|---|
| Going Medieval: The Champion's Inn | video_prototype / GameTrailers | 2+2+2+2+2=10 | S | 是（条1） | 是 |
| Zodiac Legion | video_prototype / Splattercatgaming | 2+2+2+2+2=10 | S | 是（条2） | 是 |
| My Own Hero Party | video_prototype / GameTrailers | 2+2+2+2+2=10 | S | 是（条3） | 是 |
| Woodland Rebels | video_prototype / GameTrailers | 2+2+2+2+2=10 | S | 是（条4） | 是 |
| Probably Stolen | video_prototype / quill18 | 2+2+2+2+2=10 | S | 是（条5） | 是 |
| Company of Heroes 3: Operation Torch | video_prototype / IGN | 1+2+2+1+2=8 | S | 是（条6） | 是 |
| Forge the Fates | video_prototype / Nookrium | 1+2+2+1+2=8 | S | 是（条7） | 是 |
| Thornspell | video_prototype / GameTrailers | 1+1+2+1+2=7 | A | 否（卡牌肉鸽，预告只写摆植物连击，表达与条7相近且弱于已选） | 是 |
| Cloudsphere | video_prototype / GameTrailers | 1+1+2+0+2=6 | B | 否（卡牌肉鸽，缺少比已选条目更清楚的「能怎么用」） | 是 |
| Tavern Rivals | video_prototype / Retromation | 1+1+2+0+2=6 | B | 否（自动战斗卡牌，孵化已不优先卡牌；标题对比未单独核玩法差异） | 是 |
| Vampire Crawlers（两条同对象） | video_prototype / Wanderbots | 1+1+2+0+2=6 | B | 否（Vampire Survivors 衍生卡牌肉鸽，含赞助片，不另开条） | 是 |
| Peasant Powered Portugal（系列第21集） | video_prototype / quill18 | 0+0+2+0+2=4 | C | 否（长系列续集，说明未给出可独立写成用法的新钩子） | 是 |
| Starcult Night: Twisted Age | video_prototype / GameTrailers | — | C | 否（心理恐怖恋爱视觉小说，题材标签「生存」不能证明是生存玩法） | 是 |
| GTA 6: Kitty Litter Lab | video_prototype / IGN | — | C | 否（无明确策略/经营等题材证据，不拿来凑数） | 是 |
| We Were Here Tomorrow | video_prototype / Retromation | — | C | 否（合作解谜，与日报课题无关） | 是 |
| 监测清单纯商店变更 3 款 | store_public | — | C | 否（按规则攒入周报） | 否 |

## 抓取统计

阶段 A 在 box 上用既有管理脚本完成（EXIT_fetch PASS，session slg20261126_fetch，2026-11-26T07:03:57+08:00）。标准条目 55，视频原型候选 16，GP 相对 11-25 可比变化 3 款。公司 PC BJQJPC-0853 本轮 ListMachines 为 connected；抓取按 skill「能用现成脚本完成的，不另开模型会话」走 box 脚本。成稿由 UX 在 box 按 FORMAT_v3 完成，不伪称 EXIT_write。

视频原型候选 16、入选正文 7。

| 源 | 采集数 | 入报数 | 拒收或未用 | 状态或失败原因 |
|---|---:|---:|---|---|
| video_prototype | 16 | 7 | 9 条未进正文，见上表 | 部分成功；Deconstructor of Fun 停用不抓；Kingshot RSS 为空；25 个日常源完成扫描，8 个频道仅防重复 |
| creator_play | 0 | 0 | — | 缺口或未采（停用源 + 公开页未取得可靠时间与可验视频；Bilibili 风控 -799；Reddit 404 或连接被关闭） |
| store_public | 39 | 0（纯变更进周报） | 3 款 GP 可比变化全部留给周报 | 部分成功；Total Battle、Puzzles & Survival GP 包名待补；Rush of Kings GP 404；部分 iOS 连接失败；Last Stronghold 旧店内视频 oEmbed 429，未以旧片补新条目 |
| steam_public | 0 | 0 | — | 未核到可独立入库的窗口内新视频；已有 YouTube 实玩不重复计数 |
| sensortower_public | 0 | 0 | — | 公开博客未核到窗口内可观看素材；脚本汇总仍误留「周五」字样，实际今日是周四，结果仍为 0 条 |
| ad_library_public | 0 | 0 | — | Google Ads Transparency 落地页可开、检索未完成，标缺口；Meta / TikTok 维持缺口 |
| x_public | 0 | 0 | — | 账号清单待补 |
| industry_news | 0 | 0 | — | RSS 列表待补 |
| github | 0 | 0 | — | 停用不抓 |
| feishu_internal | 0 | 0 | — | 不重抓；飞书群未接入；inbox 新增 jarvis_fyi_20261125.md，本轮只作筛选补充、未改写飞书结论 |
| 登录态源（datalens_creative、sensortower、xiaohongshu、agg、ux_insights、own_perf） | 0 | 0 | — | 未采 |
| steam_next_fest | 0 | 0 | — | 开展前不当日常源（仅有 2027-02 预告页） |

## 未采到的源

- Kingshot：RSS feed 为空，最近视频未核到。
- 试玩广告合集频道仍缺；Google Ads Transparency 落地页可开，检索未完成，标缺口。
- Meta Ad Library、TikTok 广告库：维持缺口，不写成已能抓。
- creator_play 的 X / 博客公开页未取得含可靠发布时间与可验视频的帖子；Bilibili 风控 -799；Reddit 一个版 404、一个版连接被关闭。
- x_public 账号清单待补；industry_news RSS 列表待补。
- 登录态源（Datalens、adclaw Sensor Tower、小红书、AGG、UX Insights、own_perf）未采。
- Steam Next Fest：开展前不当日常源（仅有 2027-02 预告页）。
- 飞书群未接入，不重抓。inbox/jarvis_fyi_20261125.md 转述了 Last Beacon: Survival、TileFront: Territory、原型复刻工作流和 UX 竞品素材周报，均无本轮已核开的可看视频或试玩，不进正文，也不改写飞书结论。
- TouchArcade、Homa、Voodoo、Lilith、Kwalee、FunPlus、Supersonic、Whiteout Survival 官方只作防重复核时，不指望供新片。
- Deconstructor of Fun、Apk Gaming、TapTap 安卓预约榜、github 停用不抓。
- 抓取汇总缺口段仍有「检查 16 个 Steam 应用公开页」字样，与本轮 steam_public 实为 0 条不符，不引用该句。阶段 B 只打开了正文用到的 Steam/官网：Zodiac Legion、My Own Hero Party、Forge the Fates、Going Medieval 开发商公告、Woodland Rebels 官网；Probably Stolen 的 Steam 页本轮未打开。
- 脚本汇总仍误留「周五不采周报榜单数字」，实际今日是周四；公开博客结果仍为 0 条。
- Age of Apes、Puzzles & Survival、Miniclip 按 ACTIVE 线 2026-08-28T00:00:00+08:00 不纳入日常扫描。Last War、Age of Apes、Puzzles & Survival 的官方身份不作已证实表述。

## 用到的 UX 理论清单条目

用到：(4) 用机制说明对应何种可见体验；(11) 事实、假设、待验证分开；(14) 统一用 11-25 07:09 之后至今日的窗口，并沿用 11-25 商店基线；(16) 每条正文都写出可交给谁的下一步。

未用原因：本交件是公开视频与商店扫描，不是单款深拆或销量估计。(1)(2)(3)(5) 需要实机和玩家任务深拆；(6)(7)(8) 本轮没有采用新的下载或评论估数；(9) 条 2、3、4、7 已用视频说明加已打开的 Steam/官网作第二来源，其余条目仍主要依据频道说明与可打开链接；(10) 先不把未跑通产品的预告当素材方案；(12) 已排除无明确题材证据和卡牌相近条，但未另列失败对照样本；(13) 未使用评论区样本；(15) 未实机前 30 分钟，机制细节以已抓说明和已打开的商店/官网为准，画面仍待创意策划看片。

## 原文摘录

事实 / 假设 / 待验证分开。0 编造。未下载、未观看视频文件；「看到了什么」依据频道标题、RSS/预告说明、已核 oEmbed，以及阶段 B 实际打开的 Steam/官网。观看次数抄自对应 RSS，不当作热度结论。

1. Going Medieval: The Champion's Inn  
   - 事实：GameTrailers 标题为 “Going Medieval - Official The Champion's Inn DLC Teaser Trailer”；说明写 Take a look at The Champion's Inn DLC Teaser Trailer for Going Medieval, a medieval management simulation game developed by Foxy Voxel. Players can check out a look at the upcoming DLC, including the tournament to host brawlers, archers, and jousting knights alike. The Champion's Inn DLC for Going Medieval is coming soon to PC (Steam)。链接 https://www.youtube.com/watch?v=eZdqmUEIJrY ，oEmbed HTTP 200，RSS 显示观看次数 27。开发商 Foxy Voxel 于 2026-11-23 在 https://foxyvoxel.io/2026/11/23/the-champions-inn-dlc-announcement/ 宣布同一 DLC，并写新剧本是三名定居者修复旧酒馆、接待客人，以及建造比武场地举办近战、射箭和马上比武；该公告页本轮已打开。此前日报未出现该作。  
   - 假设：预告能把酒馆接待和比武看成同一套聚落成长。  
   - 待验证：画面是否足够让观众指出接待和比赛的因果关系；官网宣布日早于本窗口，需看预告是否只是转发、是否包含比武和酒馆的可见过程。

2. Zodiac Legion  
   - 事实：Splattercatgaming 标题为 “A Deep and Satisfying New Medieval Strategy RPG! - Zodiac Legion”；说明写 Let's Play Zodiac Legion and check out a game where you'll lead a squad of super powered soldiers through conflict to spur your industry forward，并给 Steam 页 https://store.steampowered.com/app/812910/Zodiac_Legion/ 。链接 https://www.youtube.com/watch?v=VNB7Snsyy-o ，oEmbed HTTP 200，RSS 显示观看次数 17228。本轮已打开 Steam 页与官网 https://www.zodiac-legion.com/ ：官方写 turn-based tactical RPG，含 lethal combat、formation fighting、squad management and kingdom building；Steam 写计划 2027 年第一季度抢先体验。频道说明中的 “super powered soldiers / industry” 与官网表述不完全一致，不以频道说明覆盖官方设定。  
   - 假设：实玩会展示阵型或站位如何改变战斗结果。  
   - 待验证：开局是否能看清相邻单位互相加强或落单被打；城堡建设在片中如何出现，会不会被看成摆地块。

3. My Own Hero Party  
   - 事实：GameTrailers 标题为 “My Own Hero Party - Official Launch Trailer”；说明写 an upcoming pixel-art casual incremental auto-battler RPG where every dungeon expedition is a race against your Stamina timer. Recruit allies (Warrior, Archer, Priest), clear 20-room dungeons, collect gold, and invest in a persistent upgrade tree so every run pushes further. My Own Hero Party will be available on Steam on December 4, 2026. A demo is out now on Steam。链接 https://www.youtube.com/watch?v=4K53aKTkde0 ，oEmbed HTTP 200，RSS 显示观看次数 52。本轮已打开 Steam 页 https://store.steampowered.com/app/4833220/My_Own_Hero_Party/ ：官方写从一名战士起步逐步招募同伴，Use abilities manually at key moments during automatic combat，并把收益投入 permanent talent tree；发行日写为 Dec 4, 2026，Developer: Sekhmet Games，Publisher: Gamersky Games。  
   - 假设：预告会把组队、出征和天赋成长接成一条可见循环，并可能出现手动放技能的节拍。  
   - 待验证：体力计时和 20 房间结构在预告里是否能看清；手动放技能是否出现在画面中。

4. Woodland Rebels  
   - 事实：GameTrailers 标题为 “Woodland Rebels - Official Gameplay Trailer | Games Without AI Showcase 2026”；说明写 upcoming 2D survival game with focus on building a community to survive as opposed to surviving alone. Play as an animal species of your choice, meet with other npc villagers, build relations with the towns, assign tasks to npc villagers and recruit them under your banner to face a looming threat: humans. Woodland Rebels will be available on Windows, Mac, and Linux. A demo is out now。链接 https://www.youtube.com/watch?v=KrSTzusxiQ4 ，oEmbed HTTP 200，RSS 显示观看次数 809。本轮已打开官网 https://woodlandrebels.com/ ：官方写 survival game with town management elements，并举例 forager / guard / farmer 等职责；官网另有 “a free demo will be available later this year” 的表述，与预告 “A demo is out now” 不完全一致，Demo 是否已上线以可核页面为准，本轮未另打开 Demo 页。  
   - 假设：预告能展示派职责、村民自动干活和抵御人类是同一条合作链。  
   - 待验证：职责分配和防守是否在同一段画面里被讲清；Demo 是否确实可玩。

5. Probably Stolen  
   - 事实：quill18 标题为 “Probably Stolen - Cyberpunk Shopkeeper Sim - FIRST STREAM”；说明引用 “Probably Stolen is a cyberpunk shopkeeping simulator set in a dystopian space station. Craft, trade, and smuggle goods of questionable origin, navigate faction loyalties, and decide how far you’re willing to go to stay afloat. Earn enough to buy out your shop before rising rent forces your hand.” 并给 Steam 页 https://store.steampowered.com/app/4348910/Probably_Stolen_Cyberpunk_Shopkeeper_Sim/ 。链接 https://www.youtube.com/watch?v=xcYgFjF2Zh4 ，oEmbed HTTP 200，RSS 显示观看次数 5583。本轮未打开该 Steam 页。  
   - 假设：首播会把租金压力和买下店铺的目标拍成可见循环。  
   - 待验证：实玩是否展示租金到期或买下店铺的结果；Steam 页内容待打开后再核。

6. Company of Heroes 3: Operation Torch  
   - 事实：IGN 标题为 “Company of Heroes 3 - Official Operation Torch Launch Trailer”；说明写 Don't miss the launch trailer for the new single player DLC Operation Torch for the WW2 strategy game Company of Heroes 3! Manage the battlefield in this single-player campaign across 15 unique missions in North Africa, 1942. Take part in the iconic battles like Hill 609, and Kasserine Pass as you master the battlefield with new vehicles, weaponry and upgrades. Company of Heroes 3 Operation Torch is out now for PC (Steam), PlayStation 5 (PS5) and Xbox Series X|S。链接 https://www.youtube.com/watch?v=gSuLlouraiw ，oEmbed HTTP 200，RSS 显示观看次数 28326。平台和任务数量均抄自该说明，未另核商店页。  
   - 假设：预告会用连续任务把战场调度和推进结果讲清楚。  
   - 待验证：15 个任务和点名战役在画面里如何出现；是否足够作为 K1 战役表达对照。

7. Forge the Fates  
   - 事实：Nookrium 标题为 “Rune Building Turn Based Tactics - Forge the Fates”；说明写 Take deckbuilding to the next level. Transform your hand of cards into a tactical grid of runes. Plan, shift, and strike to unleash powerful combos and chain match-3 bonuses，并给 Steam 页 https://store.steampowered.com/app/3911490/Forge_the_Fates/ ，同时写 Thank you Surefire Games for sponsoring this video。链接 https://www.youtube.com/watch?v=q_HNH2r3Pig ，oEmbed HTTP 200，RSS 显示观看次数 3647。本轮已打开 Steam 页：官方写格子会保留到后续回合，Release Date: Nov 25, 2026，Developer: Chaos Logic Studios，Publisher: Surefire.Games。  
   - 假设：“符文落格→连击结算”能被看成一眼能懂的表达，但不适合作为孵化原型。  
   - 待验证：实玩里三消和回合规划的理解成本是否仍然偏高。

未进正文的窗口内视频只保留核链事实，不展开用法。inbox 转述条目未作为正文事实来源。

## 配置版本

- filter_rules.yaml version 0.2，SHA256 9280490b54f3200cddb0622ee3f7f224ed8ae03fadf66199a53e016f114fd4da
- sources.yaml version 0.4，SHA256 a11456c217cf618da96340d31d043fa99b4cb5d9efc83b2a4f9239b058806b09
- video_sources_v1.md SHA256 90ca42796139e86b9f5056e9bb5a5a1ea468b62799794a8bbf3af6d1417f41b0
- video_sources_scan_rules_v1.md SHA256 d27dc1f89cb6367827043f5158e038ccd2e0125974951c70aff476620252d58c
- FORMAT_v3.md SHA256 65d05f3329dc1f7658954b362a02b3b16328ff47b29e426ef292e1a6800c5731
- 交件时上述 SHA 均对任务卡目录 /workspace/tasks/SLG_INTEL/config 与 FORMAT_v3.md 用 Python hashlib 实算，与 inputs 副本一致。
