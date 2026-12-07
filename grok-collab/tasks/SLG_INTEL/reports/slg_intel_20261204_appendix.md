# SLG_INTEL 日报附录 · 2026-12-04

## 五维分数与分级

评分按 filter_rules.yaml v0.2：D1 有启发、D2 能拿来做、D3 有可看视频或试玩、D4 贴近课题、D5 海外语境，各 0–2。写得出「我们能怎么用」且 D3=2 才进正文。同对象 7 天内合并：《Attack of the Astrals》在 11-27、11-30 已报，12-01、12-02、12-03 已作为同对象再次合并。《Cronos: Lazarus》在 12-03 已作为综合频道生存恐怖动作 DLC 拒收。

| 对象 | 源 | D1–D5 与合计 | 级 | 是否进正文 | 是否视频原型 |
|---|---|---|---|---|---|
| Walk Hero | video_prototype / Wanderbots | 2+2+2+2+2=10 | S | 是（条1） | 是 |
| Colonials | video_prototype / Splattercatgaming | 2+2+2+2+2=10 | S | 是（条2） | 是 |
| Noble Fates | video_prototype / Nookrium | 2+2+2+2+2=10 | S | 是（条3） | 是 |
| Highland Gods | video_prototype / GameTrailers | 2+2+2+2+2=10 | S | 是（条4） | 是 |
| Gladiatoria | video_prototype / PC Gamer | 2+2+2+2+2=10 | S | 是（条5） | 是 |
| Thief: Reign of Ash | video_prototype / IGN | 2+2+2+1+2=9 | S | 是（条6） | 是 |
| Thief: Reign of Ash（GameTrailers 同期片） | video_prototype / GameTrailers | — | C | 否（与 IGN 为同一条官方预告，正文已用 IGN） | 是 |
| Attack of the Astrals（Oracle 新一期） | video_prototype / Retromation | — | C | 否（7 天内同对象，11-27、11-30 已报，12-01 至 12-03 已合并） | 是 |
| Cronos: Lazarus（DLC 上线预告） | video_prototype / GameTrailers | — | C | 否（12-03 已拒收同一对象；可核对内容仍是生存恐怖动作 DLC，未建立放置、经营、策略或据点生存循环） | 是 |
| Perfect Hosts | video_prototype / IGN、GameTrailers | — | C | 否（综合频道因说明出现 tactical / survive 保留；可核对内容是第三人称动作射击，写在末世挪威对抗外星入侵，未建立放置、经营、策略或据点生存循环） | 是 |
| Plants vs. Zombies: Replanted | video_prototype / GameTrailers | — | C | 否（Apple Arcade 重制上线预告，说明只写高清重制和新增内容，没有可独立写成用法的新循环，不拿来凑数） | 是 |
| Volvy's Game Factory | video_prototype / PC Gamer | — | C | 否（Devolver Direct 叙事短片，说明是贫民进入神秘游戏工厂接受品行考验；“经营”为题名误触，不是经营玩法预告） | 是 |
| Strategic Command: Korea | video_prototype / DasTactic | — | C | 否（赞助发售直播，说明几乎是频道导流，没有可独立写成用法的可见循环） | 是 |
| GTA 6: How to Stealthily Rob a Bank | video_prototype / IGN | — | C | 否（综合频道因文内 Strategy Guide 误触“策略”；内容是银行潜行抢劫指南，不在放置、经营、策略、生存、试玩广告口径内） | 是 |
| Rise of Kingdoms 联盟竞猜短片 | video_prototype / Rise of Kingdoms | — | C | 否（猜 10 月第一联盟的短片，没有可看清的玩法循环，不拿来凑视频原型） | 是 |
| 监测清单纯商店变更 8 款 | store_public | — | C | 否（按规则攒入周报） | 否 |

## 抓取统计

阶段 A 在 box 上用既有管理脚本完成（EXIT_fetch PASS，session slg20261204_fetch，2026-12-04T07:01:37+08:00）。标准条目 63，视频主源保留 16 条、视频原型候选 16 条，GP 相对 12-03 同平台基线可比变化 8 款。公司 PC BJQJPC-0853 本轮 ListMachines 为 connected；抓取按 skill「能用现成脚本完成的，不另开模型会话」走 box 脚本。成稿由 UX 在 box 按 FORMAT_v3 完成，不伪称 EXIT_write。父端抽查：EXIT 中全部 7 项证据 SHA 与文件实算一致（抓取汇总 c35a1088f0748b512d07c98ba7e673524a808d3248db50117b2c2b6de2aba742）；正文 6 条 YouTube oEmbed 阶段 B 再核均为 HTTP 200。

视频原型候选 16、正文入选 6。

| 源 | 采集数 | 入报数 | 拒收或未用 | 状态或失败原因 |
|---|---:|---:|---|---|
| video_prototype | 16 | 6 | 7 天去重、已报对象、综合频道无独立循环、题名误触、联盟竞猜短片或发售直播无写法，见上表 | 部分成功；Deconstructor of Fun 停用不抓；Kingshot RSS 为空；25 个日常源完成扫描，8 个频道仅防重复 |
| creator_play | 0 | 0 | — | 缺口或未采（停用源 + 公开页未取得可靠时间与可验视频；Bilibili「SLG伯约」HTTP 412；Reddit 两个版 SSL 握手超时） |
| store_public | 47 | 0（纯变更进周报） | GP 可比变化 8 款全部留给周报 | 部分成功；Total Battle、Puzzles & Survival GP 包名待补 |
| steam_public | 0 | 0 | 阶段 A 未核到可独立入库的窗口内新视频 | 未核到可独立入库的窗口内新视频；已有 YouTube 实玩不重复计数。阶段 A 已读取 Colonials（5501070）、Walk Hero（1970220）、Noble Fates（1769420）、Attack of the Astrals（3991790）的公开 appdetails。阶段 B 另按游戏名检索并读取 Highland Gods（5275570）、Gladiatoria（5112330）与 Thief: Reign of Ash（4708820）的公开 appdetails |
| sensortower_public | 0 | 0 | — | 今日是周五，不采周报榜单数字；公开博客未核到窗口内可观看的素材或试玩案例，标缺口 |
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
- creator_play 的公开页未取得含可靠发布时间与可验视频的帖子；Bilibili「SLG伯约」HTTP 412；Reddit 两个版 SSL 握手超时。本轮错误清单未出现「SLG军师玖月」。
- x_public 账号清单待补；industry_news RSS 列表待补。
- 登录态源（Datalens、adclaw Sensor Tower、小红书、AGG、UX Insights、own_perf）未采。
- Steam Next Fest：开展前不当日常源（仅有 2027-02 预告页）。
- 飞书群未接入，不重抓。inbox 最新仍为 jarvis_fyi_20261126.md，不改写飞书结论，也不把未打开的文档或录屏写成已核验视频原型。
- TouchArcade、Homa、Voodoo、Lilith、Kwalee、FunPlus、Supersonic、Whiteout Survival 官方只作防重复核时，不指望供新片。
- Deconstructor of Fun、Apk Gaming、TapTap 安卓预约榜、github 停用不抓。
- 脚本汇总商店节仍写「同平台、同包名匹配 11-25 的 29 个 GP 基线」，与本轮脚本实际 baseline_ref=20261203 不符，不引用该句；今日 8 款变化以 12-03 基线字段和 jsonl 为准。
- 脚本汇总仍写 Age of Apes、Puzzles & Survival、Miniclip「最近一条早于 2026-08-26」；本轮日常扫描判定线已改为 2026-09-05T00:00:00+08:00，不以该旧日期作结论。Last War、Age of Apes、Puzzles & Survival 的官方身份不作已证实表述。
- 脚本汇总仍写「从本轮新视频原文取得并检查 16 个 Steam 应用」；本轮 steam_public 阶段 A 实际读取 4 个应用公开页，不以 16 作结论。阶段 A 与阶段 B 实际读取的公开 appdetails 见上表。

商店相对 12-03 同平台 GP 基线的 8 款变化（只供周报，不进日报正文）：Last War: Survival 的 updated_on 由 2026-11-24 变为 2026-12-02（whats_new 未变，本轮与基线版本号均未展示）；Last Asylum: Plague 的 version 由 1.0.124 变为 1.0.125，updated_on 由 2026-11-26 变为 2026-12-02（whats_new 仍为 New Update.，不把这句解释成新内容）；Top Lords（江娱）的 version 由 1.0.47 变为 1.0.48，updated_on 由 2026-11-26 变为 2026-12-02，whats_new 由原先的 Rock Paper Scissors 等表情，变为新增 Chat 快速反应表情 Joy 以及 Coin Toss 表情（措辞抄自本轮页面）；Z Route: Redemption（三七）的 updated_on 由 2026-12-01 变为 2026-12-03（version 仍为 1.45.01，whats_new 仍为 New Version.）；Frontier War（江娱）的 updated_on 由 2026-11-26 变为 2026-12-03（version 与 whats_new 本轮与基线均未展示或为空）；Top Survivors（江娱）的 updated_on 由 2026-12-01 变为 2026-12-03（whats_new 仍为 bugfix，版本号本轮与基线均未展示）；Fight For America: Country War 的 version 由 3.45.7 变为 3.46.0，updated_on 由 2026-11-06 变为 2026-12-04（whats_new 本轮与基线均为空）；Tiles Survive! 的 version 由 2.6.500 变为 2.6.600，updated_on 由 2026-11-16 变为 2026-12-01，whats_new 由即将推出的 Pawsome Toyland 小游戏说明，变为新增 Mariner 阵营分支、提高暴风雪纪元赛季指挥官等级上限并加入新的 Commander Mastery 效果，以及改进 Nuclear Fuel Weekly Pass Trial 图标（措辞抄自本轮页面）。iOS 日期回退命中 0 款。

## 用到的 UX 理论清单条目

用到：(4) 用机制说明对应何种可见体验；(9) 正文各条已用频道说明加已读的 Steam 公开页作第二来源，仍不是完整三角验证；(11) 事实、假设、待验证分开；(14) 统一用 12-03 07:10 之后至今日的窗口，并沿用 12-03 商店基线；(16) 每条正文都写出可交给谁的下一步。

未用原因：本交件是公开视频与商店扫描，不是单款深拆或销量估计。(1)(2)(3)(5) 需要实机和玩家任务深拆；(6)(7)(8) 本轮没有采用新的下载或评论估数；(10) 先不把未跑通产品的预告当素材方案；(12) 已排除无独立循环的综合频道条目、题名误触、已报对象和写法不足的直播或短片，但未另列失败对照样本；(13) 未使用评论区样本；(15) 未实机前 30 分钟，机制细节以已抓说明和已读的商店公开元数据为准，画面仍待创意策划看片。

## 原文摘录

事实 / 假设 / 待验证分开。0 编造。未下载、未观看视频文件；「看到了什么」依据频道标题、RSS 说明、已核 oEmbed，以及本轮实际读取的 Steam 公开 appdetails。观看次数抄自对应 RSS，不当作热度结论。

1. Walk Hero
   - 事实：Wanderbots 标题为 This New Roguelike Combines The Best Parts Of Loop Hero & Vampire Survivors! - Walk Hero；RSS 说明写 Get Walk Hero: https://store.steampowered.com/app/1970220/Walk_Hero/ ，并写 Go forward. Kill enemies. Collect loot. Get stronger. And again. An unusual mix of genres will allow you to focus solely on the choice of equipment and upgrades. 链接 https://www.youtube.com/watch?v=d1l12hjWZZg ，oEmbed HTTP 200（阶段 A 与阶段 B 再核均为 200，标题一致），RSS 显示观看次数 991，发布时间 2026-12-04T04:02:03+08:00。阶段 A 已读取 Steam 公开 appdetails https://store.steampowered.com/app/1970220/ ：Name 为 Walk Hero，type 为 game，Developer / Publisher 为 TERNOX，Release Date 为 Dec 2, 2026（coming_soon 为 false）；short_description 与频道说明一致；genres 为 Adventure、Indie、RPG。此前日报未出现该作。
   - 假设：实玩能让观众看懂“往前走、捡到装备或升级、再打下一波”。
   - 待验证：画面是否足够清楚；装备选择是否在片中被看见，而不是只在说明里出现。

2. Colonials
   - 事实：Splattercatgaming 标题为 A Fresh Planetary Invasion Space Marine Strategy Game! - Colonials；RSS 说明写 Colonials gameplay with Splattercat! Let's Play Colonials and check out a sci fi planetary defense game where you'll array your forces against endless hordes of enemy bugs! 并给出 https://store.steampowered.com/app/5501070/Colonials/ 。链接 https://www.youtube.com/watch?v=TfQpJ55KoXg ，oEmbed HTTP 200（阶段 A 与阶段 B 再核均为 200，标题一致），RSS 显示观看次数 6708，发布时间 2026-12-04T03:30:16+08:00。阶段 A 已读取 Steam 公开 appdetails https://store.steampowered.com/app/5501070/ ：Name 为 Colonials，type 为 game，Developer / Publisher 为 Root Gang，Release Date 为 Dec 2, 2026（coming_soon 为 false）；short_description 为 Pixelart Auto Battler about turning one expendable trooper into an army of Space Colony. You give the orders. They fight the bugs.；genres 为 Action、Casual、Strategy。此前日报未出现该作。
   - 假设：实玩能让观众看懂士兵养成殖民地军队、再下令去打虫子。
   - 待验证：画面是否同时看见“一个士兵变成军队”和“摆开部队做行星防御”；二者分别来自商店短述和频道说明，不能事先当成同一镜头。

3. Noble Fates
   - 事实：Nookrium 标题为 Noble Fates in 2026 - High Fantasy Kingdom Builder；RSS 说明写 A cannibal raider sect, a human supremacist warrior clan or an elven convent that protects all life: Noble Fates is a living fantasy kingdom sim where you create the Kingdom of your dreams and stories emerge from a deep simulation of the ambitions, beliefs and memories of the mortals of your world. 并给出 https://store.steampowered.com/app/1769420/Noble_Fates/ ；章节时间点包括 2:29 Creating the tribe、6:34 Settling by the river、10:01 Building the first hall、12:38 Managing beliefs、27:55 First enemy raid、1:15:27 Planning a raid 等。链接 https://www.youtube.com/watch?v=RPMwb59DOWQ ，oEmbed HTTP 200（阶段 A 与阶段 B 再核均为 200，标题一致），RSS 显示观看次数 5507，发布时间 2026-12-03T22:02:38+08:00。阶段 A 已读取 Steam 公开 appdetails https://store.steampowered.com/app/1769420/ ：Name 为 Noble Fates，type 为 game，Developer 为 Xobermon, LLC，Publisher 为 Living World，Release Date 为 Nov 12, 2026（coming_soon 为 false）；short_description 与频道说明一致；genres 为 Action、Indie、RPG、Simulation、Strategy。此前日报未出现该作。
   - 假设：章节时间点对应的画面能让人看懂建厅堂、管信念和挡袭击。
   - 待验证：各章节在片中是否真按说明顺序出现，以及信念管理是否可被看见。

4. Highland Gods
   - 事实：GameTrailers 标题为 Highland Gods - Official Announcement Trailer；RSS 说明写 Get a look at the Announcement Trailer for Highland Gods, a real-time strategy roguelike developed by Ant Workshop. Players will raise a powerful army to dish out potent abilities on enemies, line up new combinations, and lay waste to the Highlands and rival clans alike to ascend to godhood. Highland Gods is coming soon to PC (Steam). 链接 https://www.youtube.com/watch?v=OWIAKq00XZw ，oEmbed HTTP 200（阶段 A 与阶段 B 再核均为 200，标题一致），RSS 显示观看次数 329，发布时间 2026-12-04T05:00:25+08:00。阶段 B 按游戏名检索并读取 Steam 公开 appdetails https://store.steampowered.com/app/5275570/ ：Name 为 Highland Gods，type 为 game，Developer / Publisher 为 Ant Workshop，Release Date 为 2027（coming_soon 为 true）；short_description 写 The comet heralds an ancient rite: possess the standing stones to wield the power of gods. Smash strongholds in fast paced roguelike RTS battles. Build an army, find powerful combos of squads & buffs, and meet weird Scottish NPCs. The time is near, seize the circle and claim your destiny!；genres 为 Action、Adventure、Indie、RPG、Strategy。此前日报未出现该作。
   - 假设：官方预告能让观众看懂拉起军队、靠组合再去砸据点。
   - 待验证：立石夺神和苏格兰 NPC 是否在预告里被看见，而不是只在商店短述里出现。

5. Gladiatoria
   - 事实：PC Gamer 标题为 Gladiatoria reveal trailer - PC Gaming Show: Most Wanted 2026；RSS 说明写 Train criminals to become champions in Gladiatoria, a blood-soaked strategy autobattler set in the arenas of ancient Rome. 链接 https://www.youtube.com/watch?v=Kj-4k0cRly4 ，oEmbed HTTP 200（阶段 A 与阶段 B 再核均为 200，标题一致），RSS 显示观看次数 338，发布时间 2026-12-04T05:55:27+08:00。阶段 B 按游戏名检索并读取 Steam 公开 appdetails https://store.steampowered.com/app/5112330/ ：Name 为 Gladiatoria，type 为 game，Developer 为 Grenaa Games，Publisher 为 Hooded Horse，Release Date 为 2027（coming_soon 为 true）；short_description 写 Fortune favors the bold as swords clash, crowds roar, and the mighty gladiators of Rome bleed upon the sands of its arenas. Train, equip, and tend to your fighters in this gladiator management game as you carve a bloody road from the fringes of the empire to the Eternal City itself.；genres 为 RPG、Simulation、Strategy。此前日报未出现该作。
   - 假设：揭示预告能让观众至少看清训练或送上竞技场中的一层。
   - 待验证：片中是自动战斗、经营培养，还是两者都有；频道说明与商店短述不一致，不能事先合成一句。

6. Thief: Reign of Ash
   - 事实：IGN 标题为 Thief: Reign of Ash - Official Announcement Trailer；RSS 说明写 Check out the Announcement Trailer for Thief: Reign of Ash, a turn-based stealth tactical adventure game developed by Waves All Day. Players will embody Ash, a young apprentice of master thief Garrett, to master the ways of infiltration and stealing what's ripe for the taking. Navigate environments across grid-based levels, assemble a powerful deck, and make key decisions to shape the narrative. Thief: Reign of Ash is coming soon to PC (Steam). 链接 https://www.youtube.com/watch?v=jIsv7qlFzgE ，oEmbed HTTP 200（阶段 A 与阶段 B 再核均为 200，标题一致），RSS 显示观看次数 1622，发布时间 2026-12-04T05:58:28+08:00。阶段 B 按游戏名检索并读取 Steam 公开 appdetails https://store.steampowered.com/app/4708820/ ：Name 为 Thief: Reign of Ash，type 为 game，Developer 字段为“ Waves All Day”（前有空格），Publisher 为 Big Fan，Release Date 为 2027（coming_soon 为 true）；short_description 写 Infiltrate, steal, and shape your legacy in Thief: Reign of Ash, an innovative and dark adventure where immersive stealth tactics and deckbuilding converge. From the co-creators of the original Thief trilogy.；genres 为 Adventure、Indie、Strategy。GameTrailers 同期片 https://www.youtube.com/watch?v=ebjvqzaKZEo ，说明与 IGN 一致，oEmbed 阶段 A 为 HTTP 200。此前日报未出现该作。
   - 假设：官方预告能让观众看懂格子关卡潜入和组牌中的至少一层。
   - 待验证：组牌和格子潜入是否在预告里都被看见；“原版三部曲共同创作者”只出现在商店短述，不以预告正文转述。

## 配置版本

- filter_rules.yaml version 0.2，SHA256 9280490b54f3200cddb0622ee3f7f224ed8ae03fadf66199a53e016f114fd4da（交件时对任务卡目录实算，与冻结值一致，本轮未改）
- sources.yaml version 0.4，SHA256 a11456c217cf618da96340d31d043fa99b4cb5d9efc83b2a4f9239b058806b09（交件时实算，与冻结值一致，本轮未改；FORMAT_v3 仍写 version 0.3，此处以文件头版本为准）
- video_sources_v1.md SHA256 90ca42796139e86b9f5056e9bb5a5a1ea468b62799794a8bbf3af6d1417f41b0
- video_sources_scan_rules_v1.md SHA256 d27dc1f89cb6367827043f5158e038ccd2e0125974951c70aff476620252d58c
- FORMAT_v3.md SHA256 65d05f3329dc1f7658954b362a02b3b16328ff47b29e426ef292e1a6800c5731
- UX_theory_checklist.md SHA256 8111783d967ea742c1b66360eed760356e4394ec735c0f56bb100141acd58866
