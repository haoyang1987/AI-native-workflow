# SLG_INTEL 日报附录 · 2026-12-08

## 五维分数与分级

评分按 filter_rules.yaml v0.2：D1 有启发、D2 能拿来做、D3 有可看视频或试玩、D4 贴近课题、D5 海外语境，各 0–2。写得出「我们能怎么用」且 D3=2 才进正文。同对象 7 天内合并：Retromation《CitaDrill》在 12-01 已作为正文条 1（Wanderbots 实玩）报过，今日为另一位作者的新实玩，说明只有 Let's Try 系列套话加商店链接，没有新钩子；quill18《Probably Stolen》Stream 5 在 11-26 已报店主经营，12-03、12-07 已按系列续集合并。DasTactic《Dawn of War IV》在 12-01 已报官方发售预告，今日阶段 A 已按题材筛掉，未入库。

| 对象 | 源 | D1–D5 与合计 | 级 | 是否进正文 | 是否视频原型 |
|---|---|---|---|---|---|
| STEEL CORE | video_prototype / Splattercatgaming | 2+2+2+2+2=10 | S | 是（条1） | 是 |
| Reboop | video_prototype / GameTrailers | 2+2+2+1+2=9 | S | 是（条2） | 是 |
| Bellwright（2026 年 12 月更新预告） | video_prototype / IGN（同对象另有 GameTrailers） | 1+1+2+2+2=8 | A | 是（条3） | 是 |
| The Planet Crafter - Magnetaris（DLC） | video_prototype / Wanderbots | 1+1+2+1+2=7 | A | 是（条4） | 是 |
| Warlords IV: Heroes of Etheria | video_prototype / Nookrium | 1+1+2+1+2=7 | A | 否（回合制奇幻征服，2003 年作品重上 Steam；浩洋孵化口径里回合战棋负担重，用法写不出比条 1 更具体的可见节拍，留作附录） | 是 |
| CitaDrill（Retromation Let's Try） | video_prototype / Retromation | — | C | 否（7 天内同对象，12-01 已报） | 是 |
| Probably Stolen（Stream 5） | video_prototype / quill18 | — | C | 否（系列续集，11-26 已报店主经营，12-03、12-07 已合并） | 是 |
| Dawn of War IV（DasTactic） | video_prototype / DasTactic | — | C | 否（阶段 A 题材筛掉，未入库；12-01 已报官方发售预告） | 未入库 |
| GameTrailers / IGN / GameSpot / PC Gamer 其余窗口内条目 | video_prototype / 综合频道 | — | C | 否（射击、格斗、角色扮演 DLC、赛车、电影预告或新闻短片，没有放置、经营、策略、生存或试玩广告的可写循环，不拿来凑数） | 否 |
| PocketGamerbiz 6 条（PGC Jordan 访谈、播客） | video_prototype / PocketGamerbiz | — | C | 否（只作背景，不拿来凑视频原型条数） | 否 |
| DroidCrunch 3 条（LFCS、CKA、Cyber Week） | creator_play / DroidCrunch | — | C | 否（Linux / Kubernetes 认证内容，不是游戏） | 否 |
| 监测清单纯商店变更 2 款 | store_public | — | C | 否（按规则攒入周报） | 否 |

## 抓取统计

阶段 A 在 box 上用既有管理脚本完成（EXIT_fetch PASS，session slg20261208_fetch，2026-12-08T07:02:26+08:00）。标准条目 63，视频主源保留 14 条窗口内新视频，视频原型候选 11 条（含 creator_play 的 DroidCrunch 3 条，非游戏），GP 相对 12-07 同平台基线可比变化 2 款。抓取按 codex-dispatch skill「能用现成脚本完成的，不另开模型会话」走 box 脚本，与 11-20 至 12-07 回退路径相同；成稿由 UX 在 box 按 FORMAT_v3 完成，不伪称 Codex EXIT_write。父端抽查：EXIT 中 7 项证据 SHA 与文件实算一致；正文 4 条 YouTube 链接阶段 B 再核 oEmbed 均为 HTTP 200，标题与阶段 A 一致。

视频原型候选 11、正文入选 4（均为可参考视频原型）。

| 源 | 采集数 | 入报数 | 拒收或未用 | 状态或失败原因 |
|---|---:|---:|---|---|
| video_prototype | 14 | 4 | 7 天同对象、系列续集、综合频道无独立循环、PocketGamerbiz 背景、Warlords IV 留附录，见上表 | 部分成功；Deconstructor of Fun 停用不抓；Kingshot RSS 为空；25 个日常源完成扫描，8 个频道仅防重复 |
| creator_play | 3 | 0 | DroidCrunch 3 条为 Linux/Kubernetes 认证内容 | 部分成功（停用源 + 公开页未取得可靠时间与可验视频；Bilibili「SLG军师玖月」HTTP 412、「SLG伯约」接口风控 code=-799；Reddit 两个版 SSL 握手超时） |
| store_public | 46 | 0（纯变更进周报） | GP 可比变化 2 款全部留给周报 | 部分成功；Total Battle、Puzzles & Survival GP 包名待补；Rush of Kings（三七）GP HTTP 404 |
| steam_public | 0 | 0 | 阶段 A 未核到可独立入库的窗口内新视频 | 未核到可独立入库的窗口内新视频；已有 YouTube 实玩不重复计数。阶段 A 已读取 CitaDrill（3465440）、Probably Stolen（4348910）、STEEL CORE（4749570）、Warlords IV（4834780）、The Planet Crafter - Magnetaris（5478920）的公开页。阶段 B 另按游戏名检索并读取 Bellwright（1812450）、Reboop（3211730）的公开 appdetails，并重读 STEEL CORE、Warlords IV、Magnetaris 的公开 appdetails |
| sensortower_public | 0 | 0 | — | 公开博客未核到窗口内可观看的素材或试玩案例，标缺口 |
| ad_library_public | 0 | 0 | — | Google Ads Transparency 公开访问失败（HTTP 429），检索未完成，标缺口；Meta / TikTok 维持缺口 |
| x_public | 0 | 0 | — | 账号清单待补 |
| industry_news | 0 | 0 | — | RSS 列表待补 |
| github | 0 | 0 | — | 停用不抓 |
| feishu_internal | 0 | 0 | — | 不重抓；飞书群未接入；inbox 最新为 jarvis_fyi_20261203.md，其后无新转条目 |
| 登录态源（datalens_creative、sensortower、xiaohongshu、agg、ux_insights、own_perf） | 0 | 0 | — | 未采 |
| steam_next_fest | 0 | 0 | — | 开展前不当日常源（仅有 2027-02 预告页） |

## 未采到的源

- Kingshot：RSS feed 为空，最近视频未核到。
- 试玩广告合集频道仍缺；Google Ads Transparency 本轮 HTTP 429，检索未完成，标缺口。
- Meta Ad Library、TikTok 广告库：维持缺口，不写成已能抓。
- creator_play 的公开页未取得含可靠发布时间与可验视频的帖子；Bilibili「SLG军师玖月」HTTP 412、「SLG伯约」code=-799；Reddit 两个版 SSL 握手超时。
- x_public 账号清单待补；industry_news RSS 列表待补。
- 登录态源（Datalens、adclaw Sensor Tower、小红书、AGG、UX Insights、own_perf）未采。
- Steam Next Fest：开展前不当日常源（仅有 2027-02 预告页）。
- 脚本汇总仍写 Age of Apes、Puzzles & Survival、Miniclip「最近一条早于 2026-08-26」；本轮日常扫描判定线已改为 2026-09-09T00:00:00+08:00，不以该旧日期作结论。Last War、Age of Apes、Puzzles & Survival 的官方身份不作已证实表述。

商店相对 12-07 同平台 GP 基线的 2 款变化（只供周报，不进日报正文）：War Day: Survival（即 LW2）的 whats_new 由 “Version 1.0.14 1919” 变为 “new version 1.0.14 1921”，updated_on 由 2026-12-04 变为 2026-12-07；Last Human: Final Stand（江娱）的 version 由 2.50.19 变为 2.50.20，updated_on 由 2026-11-26 变为 2026-12-03。iOS 日期回退命中 0 款。

## 用到的 UX 理论清单条目

用到：(4) 用机制说明对应何种可见体验；(9) 正文各条已用频道说明加已读的 Steam 公开 appdetails 作第二来源，仍不是完整三角验证；(11) 事实、假设、待验证分开；(14) 统一用 12-07 06:04 之后至今日的窗口，并沿用 12-07 商店基线；(16) 每条正文都写出可交给谁的下一步。

未用原因：本交件是灵感日报，不是单款深拆或销量估计。(1)(2)(3)(5) 需要实机和玩家任务深拆；(6)(7)(8) 未采用新的下载或评论估数；(10) 不把未跑通产品的预告当素材方案；(12) 未另列失败对照样本；(13) 未使用评论区样本；(15) 未实机前 30 分钟，正文已写「画面是否足够清楚，仍待看片确认」。

## 原文摘录

事实 / 假设 / 待验证分开。数字只抄来源原值。阶段 B 再核 YouTube oEmbed 均为 HTTP 200。

- STEEL CORE
  - 【事实】Splattercatgaming 标题为 A New Base Building Heavy Mech Strategy RPG! - Steel Core；RSS 说明写 Steel Core gameplay with Splattercat! Let's Play Steel Core and check out a game where you'll lead a team of mech pilots into the fray against thousands of pissed off alien bugs! 并给出 Steam 页 https://store.steampowered.com/app/4749570/STEEL_CORE/ 。链接 https://www.youtube.com/watch?v=Hse-6s50NN4 ，oEmbed HTTP 200（阶段 A 与阶段 B 再核均为 200），RSS 显示观看次数 17896，发布时间 2026-12-08T03:30:48+08:00。阶段 B 读取 Steam 公开 appdetails（sha256 42a729f03a32ad3e8ae5eb48b8da8e5ef12393afafd71460f1e9e096af06b0e6）：name 为 STEEL CORE，developers 为 Starni Games，publishers 为 Palaye，release_date 为 Q1 2027，coming_soon 为 true；short_description 为 STEEL CORE is a tactical turn-based strategy about giant mechs defending mining outposts on hostile worlds. Build each mech from parts, fortify your base, and survive an escalating roguelite campaign against an overwhelming alien enemy. Frontier work pays well, for those who survive it.；商店介绍写 Every contract runs on a tight schedule: BUILD BY DAY. Prepare mechs, install walls, activate turrets, research upgrades, and keep the mining operation running. DEPLOY AT DUSK. Position your squad to meet the enemy. Intelligence shows where the next insect wave is coming from. The rest is on you. FIGHT THROUGH THE NIGHT. Command your mech squad in tactical turn-based grid combat until you break the swarm’s back. Lose the base, lose the contract.；genres 为 Strategy。
  - 【假设】实玩能看清白天修基地、装机甲和夜里守前哨的昼夜节拍。
  - 【待验证】画面是否足够清楚；回合制格子战斗在片中是否显得操作重；发售时间以 Steam 当时状态为准。

- Reboop
  - 【事实】GameTrailers 标题为 Reboop - Official Announcement Trailer；RSS 说明写 Check out the Announcement Trailer for Reboop, an open-world survival crafting game developed by Plot Twist. Players will embody a useful robot to sift through the remnants of humanity to build bases, explore various biomes, and take on rogue machines in metal-to-metal combat. Reboop is coming soon to PC (Steam). 链接 https://www.youtube.com/watch?v=3iMqUt6Md8w ，oEmbed HTTP 200，RSS 显示观看次数 8353，发布时间 2026-12-08T00:45:18+08:00。阶段 B 按游戏名检索 Steam 公开 storesearch（HTTP 200，命中 3211730 Reboop）后读取 appdetails（sha256 ad61235a1bc4626fa7dfb33dd689d23444e6ff59f1d049931a991313ea4a0e27）：developers 为 Plot Twist，publishers 为 Atari、Infogrames，release_date 为 Coming soon，coming_soon 为 true；short_description 为 Dive into an open-world survival crafting co-op sandbox for 1-4 players. Play as a Reboop, a resourceful robot. Tear down the ruins of humanity and turn scrap into your next upgrade. Build your base, program AutoMates, a crew of small worker bots, and fight rogue machines across diverse biomes.；商店介绍写 Teach an AutoMate by showing it what to do, or program its behavior yourself for more precise control.；genres 为 Action、Adventure、Early Access。
  - 【假设】宣布预告能看清拆废墟、建基地和小机器人工人干活。
  - 【待验证】宣布预告可能偏氛围，玩法画面是否足够清楚须看片确认；发售时间以 Steam 当时状态为准。

- Bellwright
  - 【事实】IGN 标题为 Bellwright - Official December 2026 Update Launch Trailer；RSS 说明写 Don't miss the December 2026 Update Launch Trailer for Bellwright, an open-world survival medieval city-building game developed by Donkey Crew. Players can now access a new update for the game, packed with a farming overhaul, new features for horses, improved animal caravans, and so much more. 链接 https://www.youtube.com/watch?v=IkeypUtndyI ，oEmbed HTTP 200，RSS 显示观看次数 30417，发布时间 2026-12-08T02:00:29+08:00。GameTrailers 同标题预告 https://www.youtube.com/watch?v=hVkr8ZFr-bI ，oEmbed HTTP 200，发布时间 2026-12-08T02:00:17+08:00，合并为同一对象。阶段 B 按游戏名检索 Steam 公开 storesearch（HTTP 200，命中 1812450 Bellwright）后读取 appdetails（sha256 fc1d6f40b39ad72784c8acc4eb84753bd6e64a04d7994ae18c7e1464b38344ac）：developers 为 Donkey Crew，publishers 为 Donkey Crew、Snail Games USA，release_date 为 Apr 23, 2024，coming_soon 为 false；short_description 为 Establish and expand your own settlements, liberate the land and assist its villagers, and recruit others to your cause while learning more about a life you had to leave behind. Command your forces, prove your valor through combat, and cement yourself as the hero of your people.；genres 为 Action、RPG、Simulation、Strategy、Early Access。
  - 【假设】更新预告能看到中世纪定居点里的农业、马匹和动物商队画面。
  - 【待验证】更新预告是否以定居点生活为主、还是以战斗为主，须看片确认；商店页未单独列出本次更新内容。

- The Planet Crafter - Magnetaris
  - 【事实】Wanderbots 标题为 The Most Substantial Incremental I've Ever Played - Planet Crafter: Magnetaris；RSS 说明给出 Steam 页 https://store.steampowered.com/app/5478920/The_Planet_Crafter_Magnetaris/ ，并写 The “Magnetaris” DLC takes you to an unknown planet, battered by electrical storms and strongly affected by magnetic fields. You will have to stabilize it using new technologies and machinery. 链接 https://www.youtube.com/watch?v=hR375FcOm98 ，oEmbed HTTP 200，RSS 显示观看次数 3272，发布时间 2026-12-08T03:41:42+08:00。阶段 B 读取 Steam 公开 appdetails（sha256 1ef1e5d6f72df302c8985e7a4a3b00fa749cee7c72ffa0a48d3faef521296c2d）：name 为 The Planet Crafter - Magnetaris，type 为 dlc，developers/publishers 为 Miju Games，release_date 为 Dec 8, 2026，coming_soon 为 true；介绍写 KEEP ON BUILDING! Make yourself at home, build new machines, and settle your dream exploration base!；genres 为 Adventure。
  - 【假设】实玩能看清造机器和稳定星球的推进。
  - 【待验证】“增量”仅来自频道标题，商店未写增量机制；画面是否足够清楚；DLC 发售时间以 Steam 当时状态为准。

- Warlords IV: Heroes of Etheria（未进正文）
  - 【事实】Nookrium 标题为 Fantasy Empire Building Strategy - Warlords 4；RSS 说明写 Warlords IV: Heroes of Etheria is a turn-based fantasy strategy game of conquest and heroes. Capture cities, recruit armies from ten distinct factions, level up your units, and clash in fast one-on-one duels where the marching order you choose decides the battle. 链接 https://www.youtube.com/watch?v=bJs8aHJr86U ，oEmbed HTTP 200，RSS 显示观看次数 5124，发布时间 2026-12-07T22:02:13+08:00。阶段 B 读取 Steam 公开 appdetails（sha256 aa563c5b87ed0ec15cb0e164f8ccf413f95b6d3d3133232131213657a06f4604）：developers 为 Infinite Interactive，publishers 为 SNEG，release_date 为 Nov 20, 2026，coming_soon 为 false；介绍写 Originally released in 2003。
  - 【假设】占城、招兵、守城可以作为奇幻征服的表达参考，但回合制决策负担较重。
  - 【待验证】是否值得作为 K1 表达参考，由创意策划看片判断。

## 配置版本

- filter_rules.yaml version 0.2，SHA256 9280490b54f3200cddb0622ee3f7f224ed8ae03fadf66199a53e016f114fd4da（交件时实算，与冻结值一致，本轮未改）
- sources.yaml version 0.4，SHA256 a11456c217cf618da96340d31d043fa99b4cb5d9efc83b2a4f9239b058806b09（交件时实算，与冻结值一致，本轮未改；FORMAT_v3 仍写 version 0.3，此处以文件头版本为准）
- video_sources_v1.md SHA256 90ca42796139e86b9f5056e9bb5a5a1ea468b62799794a8bbf3af6d1417f41b0
- video_sources_scan_rules_v1.md SHA256 d27dc1f89cb6367827043f5158e038ccd2e0125974951c70aff476620252d58c
- FORMAT_v3.md SHA256 65d05f3329dc1f7658954b362a02b3b16328ff47b29e426ef292e1a6800c5731
