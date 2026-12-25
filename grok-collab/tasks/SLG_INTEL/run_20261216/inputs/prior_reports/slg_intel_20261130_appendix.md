# SLG_INTEL 日报附录 · 2026-11-30

## 五维分数与分级

评分按 filter_rules.yaml v0.2：D1 有启发、D2 能拿来做、D3 有可看视频或试玩、D4 贴近课题、D5 海外语境，各 0–2。写得出「我们能怎么用」且 D3=2 才进正文。同对象 7 天内合并：《Probably Stolen》在 11-26 已报店主经营，《Forge the Fates》在 11-26 已报符文格子，《Attack of the Astrals》在 11-27 已报移动即攻击，《Memoria Rhapsody》在 11-27 已报官方宣布预告；上述对象今日新片不进正文充数。IGN 与 Wanderbots 的《Cloudsphere》合并为同一对象，正文主链用 IGN 官方玩法预告。

| 对象 | 源 | D1–D5 与合计 | 级 | 是否进正文 | 是否视频原型 |
|---|---|---|---|---|---|
| Cloudsphere | video_prototype / IGN（同对象另有 Wanderbots） | 2+2+2+2+2=10 | S | 是（条1） | 是 |
| Zero Mass | video_prototype / Splattercatgaming | 2+2+2+2+2=10 | S | 是（条2） | 是 |
| Fleshborn | video_prototype / Wanderbots | 2+2+2+1+2=9 | S | 是（条3） | 是 |
| Lord of Undead | video_prototype / Splattercatgaming | 1+2+2+1+2=8 | S | 是（条4） | 是 |
| Battle for Wesnoth | video_prototype / Nookrium | 1+2+2+1+2=8 | S | 是（条5） | 是 |
| Probably Stolen（Stream 2） | video_prototype / quill18 | — | C | 否（7 天内同对象，11-26 已报首播） | 是 |
| Forge the Fates（DasTactic） | video_prototype / DasTactic | — | C | 否（7 天内同对象，11-26 已报 Nookrium 实玩） | 是 |
| Attack of the Astrals（新角色 / 发售实玩） | video_prototype / Retromation | — | C | 否（7 天内同对象，11-27 已报移动即攻击） | 是 |
| Memoria Rhapsody（IGN 宣布预告） | video_prototype / IGN | — | C | 否（7 天内同对象，11-27 已报 GameTrailers 官方宣布预告） | 是 |
| Cloudsphere（Wanderbots 实玩） | video_prototype / Wanderbots | — | C | 否（与 IGN 同一对象，已合并） | 是 |
| GUNBOAT-8 | video_prototype / Wanderbots | — | C | 否（商店短述为海军子弹地狱肉鸽，Steam 题材关键词未匹配；标题里的 DEVOUR 不能写成经营或吞噬成长） | 是 |
| Arcostate | video_prototype / Nookrium | — | C | 否（传统/科幻 roguelike RPG，Steam 题材关键词未匹配，写不出更具体的课题用法） | 是 |
| Rise of Kingdoms Update 1.1.14 Highlights | video_prototype / Rise of Kingdoms | — | C | 否（标题以 KvK 剧情、主将、圣诞节活动和外观为主，写不出比 11-25 主城主题竞赛更具体的用法） | 是 |
| Peasant Powered Portugal Ep 22 / Ep 23 | video_prototype / quill18 | — | C | 否（长线大策略系列续集，11-24 已对 Ep 19 作相同处理） | 是 |
| Steam Sale 优惠盘点 | video_prototype / Nookrium | — | C | 否（合集盘点，不以旧作优惠条目充今日新灵感） | 是 |
| DRONES / Cards n’ Varmints / Astral Throne 2 | video_prototype / GameTrailers | — | C | 否（综合频道无明确放置、经营、策略或生存证据，不拿来凑数） | 是（已核链，未建立题材证据） |
| PocketGamerbiz 两期节目 | video_prototype / PocketGamerbiz | — | C | 否（按规则只作背景，不计视频原型候选） | 否 |
| 监测清单纯商店变更 5 款 | store_public | — | C | 否（按规则攒入周报） | 否 |

## 抓取统计

阶段 A 在 box 上用既有管理脚本完成（EXIT_fetch PASS，session slg20261130_fetch，2026-11-30T06:03:28+08:00）。标准条目 66，视频主源保留 22 条、视频原型候选 20 条，GP 相对 11-27 可比变化 5 款。公司 PC BJQJPC-0853 本轮 ListMachines 为 connected；抓取按 skill「能用现成脚本完成的，不另开模型会话」走 box 脚本。成稿由 UX 在 box 按 FORMAT_v3 完成，不伪称 EXIT_write。

视频原型候选 20、正文入选 5；不够 6 条已在正文开头写明缺口。

| 源 | 采集数 | 入报数 | 拒收或未用 | 状态或失败原因 |
|---|---:|---:|---|---|
| video_prototype | 22 | 5 | 7 天去重、综合频道无题材证据、系列续集、优惠合集、背景节目等，见上表 | 部分成功；Deconstructor of Fun 停用不抓；Kingshot RSS 为空；25 个日常源完成扫描，8 个频道仅防重复 |
| creator_play | 0 | 0 | — | 缺口或未采（停用源 + 公开页未取得可靠时间与可验视频；Bilibili 两个账号风控 code=-799；Reddit 两个版 SSL 握手超时） |
| store_public | 44 | 0（纯变更进周报） | GP 可比变化 5 款全部留给周报 | 部分成功；Total Battle、Puzzles & Survival GP 包名待补；Rush of Kings GP 404；Age of Apes 与 Evony 的 iOS 补抓本轮连接被对端关闭 |
| steam_public | 0 | 0 | — | 未核到可独立入库的窗口内新视频；已有 YouTube 实玩不重复计数；优惠盘点带出的部分 Steam 页出现 302 重定向循环，已标缺口 |
| sensortower_public | 0 | 0 | — | 今日周一；公开博客未核到可引用的新大盘结论或窗口内可观看素材，标缺口。脚本状态里误留「周五不采周报榜单数字」，不以该句作结论 |
| ad_library_public | 0 | 0 | — | Google Ads Transparency 落地页可开、检索未完成，标缺口；Meta / TikTok 维持缺口 |
| x_public | 0 | 0 | — | 账号清单待补 |
| industry_news | 0 | 0 | — | RSS 列表待补 |
| github | 0 | 0 | — | 停用不抓 |
| feishu_internal | 0 | 0 | — | 不重抓；飞书群未接入；inbox 最新仍为 jarvis_fyi_20261126.md，本轮只作筛选补充、未改写飞书结论 |
| 登录态源（datalens_creative、sensortower、xiaohongshu、agg、ux_insights、own_perf） | 0 | 0 | — | 未采 |
| steam_next_fest | 0 | 0 | — | 开展前不当日常源（仅有 2027-02 预告页） |

## 未采到的源

- Kingshot：RSS feed 为空，最近视频未核到。
- 试玩广告合集频道仍缺；Google Ads Transparency 落地页可开，检索未完成，标缺口。
- Meta Ad Library、TikTok 广告库：维持缺口，不写成已能抓。
- creator_play 的 X / 博客公开页未取得含可靠发布时间与可验视频的帖子；Bilibili「SLG军师玖月」「SLG伯约」均为风控 code=-799；Reddit 两个版 SSL 握手超时。
- x_public 账号清单待补；industry_news RSS 列表待补。
- 登录态源（Datalens、adclaw Sensor Tower、小红书、AGG、UX Insights、own_perf）未采。
- Steam Next Fest：开展前不当日常源（仅有 2027-02 预告页）。
- 飞书群未接入，不重抓。inbox/jarvis_fyi_20261125.md 与 jarvis_fyi_20261126.md 的转述条目进入周报引用，不改写飞书结论，也不把未打开的文档或录屏写成已核验视频原型。
- TouchArcade、Homa、Voodoo、Lilith、Kwalee、FunPlus、Supersonic、Whiteout Survival 官方只作防重复核时，不指望供新片。
- Deconstructor of Fun、Apk Gaming、TapTap 安卓预约榜、github 停用不抓。
- 脚本汇总商店节仍写「同平台、同包名匹配 11-25 的 28 个 GP 基线」，与本轮脚本实际 baseline_ref=20261127 不符，不引用该句；今日 5 款变化以 11-27 基线字段和 jsonl 为准。
- 脚本汇总仍写 Age of Apes、Puzzles & Survival、Miniclip「最近一条早于 2026-08-26」；本轮日常扫描判定线已改为 2026-09-01T00:00:00+08:00，不以该旧日期作结论。Last War、Age of Apes、Puzzles & Survival 的官方身份不作已证实表述。
- Sensor Tower 公开博客本轮未核到可引用的新大盘结论，周一周报标缺口，不为日报凑榜单数字。

## 用到的 UX 理论清单条目

用到：(4) 用机制说明对应何种可见体验；(11) 事实、假设、待验证分开；(14) 统一用 11-27 07:15 之后至今日的窗口，并沿用 11-27 商店基线；(16) 每条正文都写出可交给谁的下一步。

未用原因：本交件是公开视频与商店扫描，不是单款深拆或销量估计。(1)(2)(3)(5) 需要实机和玩家任务深拆；(6)(7)(8) 本轮没有采用新的下载或评论估数；(9) 条 1–5 已用频道说明加已读的 Steam appdetails 作第二来源，仍不是完整三角验证；(10) 先不把未跑通产品的预告当素材方案；(12) 已排除无明确题材证据的综合频道条目，但未另列失败对照样本；(13) 未使用评论区样本；(15) 未实机前 30 分钟，机制细节以已抓说明和已读的商店公开元数据为准，画面仍待创意策划看片。

## 原文摘录

事实 / 假设 / 待验证分开。0 编造。未下载、未观看视频文件；「看到了什么」依据频道标题、RSS 说明、已核 oEmbed，以及本轮实际读取的 Steam 公开 appdetails。观看次数抄自对应 RSS，不当作热度结论。

1. Cloudsphere
   - 事实：IGN 标题为 “Cloudsphere - Official Gameplay Trailer”；RSS 说明写 Take a look at the Gameplay Trailer for Cloudsphere, a roguelike deck-building game developed by Laki Studios. Players will fight across the cloud world with powerful cards, strategic plays, and an unwavering thirst to seek revenge on the leviathan. Cloudsphere is coming soon to PC (Steam)。链接 https://www.youtube.com/watch?v=KLGVvtyP4GM ，oEmbed HTTP 200，RSS 显示观看次数 98526。Wanderbots 标题为 “This New Shipbuilder Roguelike Is STUNNINGLY GORGEOUS - Cloudsphere”，链接 https://www.youtube.com/watch?v=QtNldv2g2WA ，oEmbed HTTP 200，RSS 观看次数 35045，说明几乎原文引用商店短述。本轮读取 Steam 公开 appdetails https://store.steampowered.com/app/4485070/Cloudsphere/ ：Developer / Publisher 为 Laki Studios，Release Date 为 Coming soon；short_description 写 A roguelike deckbuilder where your ship is your deck. Build modular sky-vessels block by block - every module adds a card to your deck! Chase outrageous builds, push overclocks to the limit, conquer the cloud world, and take revenge on the leviathan that destroyed your home。genres 含 Strategy。此前日报未出现该作。
   - 假设：官方预告能把“模块装上船”和“卡组变强”看成同一套成长。
   - 待验证：画面是否足够让观众指出模块与卡牌的对应关系；发售日期仍为 Coming soon，需以 Steam 当时状态为准。

2. Zero Mass
   - 事实：Splattercatgaming 标题为 “A New Space Mining Sandbox That's Totally Free! - Zero Mass”；RSS 说明写驾驶采矿拖船打碎太空岩石并搭建设施赚钱，并给出 Steam 链。链接 https://www.youtube.com/watch?v=1O6x-rI4HO4 ，oEmbed HTTP 200，RSS 观看次数 128054。本轮读取 Steam 公开 appdetails https://store.steampowered.com/app/5504190/Zero_Mass/ ：is_free=true；developers 为 veta、Wombex Games，publisher 为 Wombex Games，Release Date 为 Nov 23, 2026；short_description 写 Turn massive asteroids into absolutely nothing! Mine, break, and dismantle procedurally generated space rocks from 100% to 0%. Collect valuable resources, upgrade your mining ship, deploy drones, and automate your operation in this satisfying space-mining incremental。
   - 假设：实玩能让人看懂“百分比下降”和随后的自动化是同一套开采循环。
   - 待验证：画面里百分比、无人机和自动化是否足够清楚；与 W7 #94/#100/#101 的差异是否大到需要单独立项，交产品策划判。

3. Fleshborn
   - 事实：Wanderbots 标题为 “Building The Ultimate Flamethrower To Escape An SCP Meat Dungeon - Fleshborn”；RSS 说明几乎原文引用商店短述，并给出 Steam 链。链接 https://www.youtube.com/watch?v=-hF9JkqwsTg ，oEmbed HTTP 200，RSS 观看次数 23518。本轮读取 Steam 公开 appdetails https://store.steampowered.com/app/4193300/Fleshborn/ ：Developer / Publisher 为 Castitatis Games，Release Date 为 Nov 25, 2026；short_description 写 A short incremental game where you are tasked to clean a lab from fleshy growths using your flamethrower. Collect resources and spend them in a vast upgrade tree to unlock new abilities。视频标题中的 “SCP Meat Dungeon / Escape” 未出现在商店短述里，不以标题里的逃出地牢改写商店机制。
   - 假设：清理肉块和升级树能被看成同一条增量循环。
   - 待验证：画面是否足够让人看懂清理结果和升级反馈；与 #103 的表达差异交创意策划看片后判断。

4. Lord of Undead
   - 事实：Splattercatgaming 标题为 “A New Undead Apocalypse RPG Where You ARE The Evil Overlord! - Lord of Undead”；RSS 说明写带领丧尸大军起义、清除活人之地，并给出 Steam 链。链接 https://www.youtube.com/watch?v=TmPjx6lXTok ，oEmbed HTTP 200，RSS 观看次数 108247。本轮读取 Steam 公开 appdetails https://store.steampowered.com/app/4018330/Lord_of_Undead/ ：Developer / Publisher 为 Megame LLC，Release Date 为 Nov 18, 2026；short_description 写 Destroy the castle on the hill in this grim RPG where you play as the Dark Lord. Collect souls, summon an undead army, master dark abilities, craft powerful gear, build your base, and desecrate the lands of a vast open world。本轮 Steam 扫描记录为「题材未匹配，跳过」，本条不把该作写成已通过题材筛的策略/经营产品。
   - 假设：实玩里能够单独看清招兵或基地变大，而不必先看懂开放世界 RPG 的其他系统。
   - 待验证：画面是否真的把建基地和招亡灵讲清楚；不据此推荐做黑暗领主或丧尸题材原型。

5. Battle for Wesnoth
   - 事实：Nookrium 标题为 “The Ultimate Free Turn Based Wargame - Battle for Wesnoth”；RSS 说明写开源、高奇幻回合策略，十七个单人战役和大量多人地图，并给出 Steam 链。链接 https://www.youtube.com/watch?v=sEdwmMy9lXM ，oEmbed HTTP 200，RSS 观看次数 23136。本轮读取 Steam 公开 appdetails https://store.steampowered.com/app/599390/Battle_for_Wesnoth/ ：is_free=true；developer 为 The Battle for Wesnoth Project，publisher 为 Wesnoth Inc.，Release Date 为 May 1, 2018；short_description 与频道说明一致。
   - 假设：实玩仍能当作回合站位和战役推进的结构参考。
   - 待验证：这支新片相对既有战棋表达是否真有新的可抽结构，需看片确认；不以 2018 年免费经典当作新品。

## 配置版本

- filter_rules.yaml version 0.2，SHA256 9280490b54f3200cddb0622ee3f7f224ed8ae03fadf66199a53e016f114fd4da
- sources.yaml version 0.4，SHA256 a11456c217cf618da96340d31d043fa99b4cb5d9efc83b2a4f9239b058806b09
- video_sources_v1.md SHA256 90ca42796139e86b9f5056e9bb5a5a1ea468b62799794a8bbf3af6d1417f41b0
- video_sources_scan_rules_v1.md SHA256 d27dc1f89cb6367827043f5158e038ccd2e0125974951c70aff476620252d58c
- FORMAT_v3.md SHA256 65d05f3329dc1f7658954b362a02b3b16328ff47b29e426ef292e1a6800c5731
- 交件时上述 SHA 均对任务卡目录 /workspace/tasks/SLG_INTEL/config 与 FORMAT_v3.md 用 Python hashlib 实算，与 inputs 副本一致。
