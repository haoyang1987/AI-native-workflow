# SLG_INTEL 日报附录 · 2026-12-22

## 五维分数与分级

评分按 filter_rules.yaml v0.2：D1 有启发、D2 能拿来做、D3 有可看视频或试玩、D4 贴近课题、D5 海外语境，各 0–2。写得出「我们能怎么用」且 D3=2 才进正文。同对象去重：Nookrium《Citadrill》与 12-01 日报 Wanderbots《CitaDrill》为同一产品，按已报对象不进正文；quill18《Peasant Powered Portugal》Ep 33 延续长线大策略系列续集口径，不进正文。

| 对象 | 源 | D1–D5 与合计 | 级 | 是否进正文 | 是否视频原型 |
|---|---|---|---|---|---|
| War Factory - Merge & Battle | SayGames 频道（阶段 A RSS 429，阶段 B 补抓） | 2+2+2+2+2=10 | S | 是（条1） | 是 |
| Stellar Initiative 2 [Playtest] | Wanderbots（阶段 A RSS 429，阶段 B 补抓） | 2+2+2+1+2=9 | S | 是（条2） | 是 |
| ReStory 手游上线预告 | video_prototype / GameTrailers | 2+2+2+1+2=9 | S | 是（条3） | 是 |
| So Much Tea 公布预告 | GameTrailers（阶段 A 关键词未命中跳过，阶段 B 按说明补入） | 2+2+2+1+2=9 | S | 是（条4） | 是 |
| Wrap It Up 公布预告 | GameTrailers（阶段 A 关键词未命中跳过，阶段 B 按说明补入） | 1+2+2+1+2=8 | S | 是（条5） | 是 |
| Steel Bounty 抢先体验定档预告 | GameTrailers（阶段 A 关键词未命中跳过，阶段 B 按说明补入） | 1+2+2+2+2=9 | S | 是（条6） | 是 |
| DRUDGE 实玩 | video_prototype / Splattercatgaming | 1+2+2+1+2=8 | S | 是（条7） | 是 |
| The Signal: Stranded on Sirenis 抢先体验定档预告 | video_prototype / GameTrailers | 1+1+2+1+2=7 | A | 是（条8） | 是 |
| Call of Dragons 冬季更新预告 1.0.56 | Call of Dragons 频道（阶段 B 补抓） | 1+1+2+2+2=8 | S | 否（更新预告，章节为新活动、玩法改进、赛季系统改进、战斗体验改进，偏版本内容，留给周一周报竞品动态） | 是 |
| Shipping Store Simulator 2037 圣诞 DLC 预告 | SayGames 频道（阶段 B 补抓） | 0+1+2+1+2=6 | A | 否（已有游戏的免费节日 DLC 预告，不是新玩法展示） | 是 |
| Citadrill | video_prototype / Nookrium | — | — | 否（同一产品 12-01 已报） | 是 |
| quill18 Peasant Powered Portugal Ep 33 | video_prototype / quill18 | — | C | 否（长线系列续集，说明为频道套话） | 是 |
| Last War 频道 Chapter:04 - Christmas 2026 | video_prototype / Last War:Survival Game 频道 | — | C | 否（圣诞剧情短片，回顾年度社区记忆，非玩法展示；不写成官方） | 是 |
| Rise of Kingdoms 55 秒战斗短片 | video_prototype / Rise of Kingdoms | 0+1+2+2+2=7 | A | 否（说明只有社媒链接，未写出可判断的玩法内容，留作备选） | 是 |
| Sonance 公布预告 | video_prototype / GameTrailers | 0+1+2+0+2=5 | B | 否（弹幕射击 deckbuilding JRPG，阶段 A 关键词误命中“策略”，非目标品类） | 是 |
| Mosa Lina 合作解谜实玩 | Retromation（阶段 B 补抓） | — | C | 否（解谜 roguelike，非目标品类） | 是 |
| Wide Dark 公布预告 | GameTrailers | — | C | 否（太空沙盒，说明未写出放置、经营、策略或生存循环） | 是 |
| GameTrailers / GameSpot / PC Gamer 其余窗口内条目 | video_prototype | — | C | 否（联动动画、皮肤、格斗、电影、访谈、新闻等非目标品类） | 是 |
| PocketGamerbiz | video_prototype / PocketGamerbiz | — | — | 否（只作背景，窗口内无新条） | 否 |
| 监测清单纯商店变更 | store_public | — | C | 否（按规则攒入周一周报） | 否 |
| inbox Jarvis 转交（12-18 至 12-21） | inbox/jarvis_fyi_20261218_to_1221.md | — | — | 否（休闲盘点 Epic Plane Evolution、Water Power、Slap And Run，休闲简报 Multiply Army、Fort Raiders，新游 The Man Cave；均为文字转述，未附可点开视频，不作视频原型；留给周报或孵化参考，不改写飞书结论） | 否 |

## 抓取统计

阶段 A 在 box 上用既有管理脚本完成（EXIT_fetch PASS，session slg20261222_fetch，2026-12-22T07:07:18+08:00，路径 run_20261222/EXIT_fetch.json，sha256 610f4cb6a2b54bebc64b6108e284f857de305a7cac806405da8520a7cb9b1f50）。标准条目 53；视频主源保留 8 条窗口内新视频，抓取汇总写视频原型候选 8 条。抓取沿用 11-20 至 12-21 的 box 既有脚本回退路径，未交公司 PC Codex；成稿由 UX 在 box 按 FORMAT_v3 完成，不伪称 Codex EXIT_write。

父端抽查：EXIT 中 7 项证据 SHA 与文件实算一致。阶段 A 抓取时视频主源 12 个频道 RSS 返回 HTTP 429（PocketGamerbiz、Call of Dragons、Lilith Games、SayGames、Supersonic、Miniclip、Kwalee、Google Play、IGN、Retromation、Wanderbots、Kingshot）；阶段 B 于 07:07–07:09 放慢重试，补回 11 个，IGN 两次重试仍为 429。补抓结果存 run_20261222/work/retry_rss/，新增窗口内视频：SayGames 2 条、Wanderbots 1 条、Retromation 1 条、Call of Dragons 1 条；PocketGamerbiz 最近一条为 2026-12-19，窗口内无新条；Miniclip 最近一条为 2026-06-25；Google Play 频道最近一条为 2026-12-16；Kingshot RSS 为空。阶段 B 对正文及备选 11 条 YouTube 链接核 oEmbed 均为 HTTP 200，标题与频道一致；同批 watch 页请求返回 HTTP 429，未能复核可播放状态，链接可打开以 oEmbed 为准。正文涉及的 7 个 Steam appdetails（1830110、3812600、1776790、5773860、5696490、1574290、5498180）均为 HTTP 200；Steam 商店页 5498180、3812600 与 War Factory Google Play 页抽查 HTTP 200。

视频窗口：published_at 严格晚于 2026-12-21T06:04:38+08:00（12-21 日报 reports/ 落盘时间）。视频主源扫描 38 个频道状态：阶段 A 18 个完成 RSS 扫描，12 个抓取失败（阶段 B 补回 11 个）；5 个指定频道仅防重复核时；Age of Apes、Puzzles & Survival 超过 90 天未更新，不作日常扫描；Deconstructor of Fun 停用不抓。阶段 A 视频原型候选 8，阶段 B 补抓与复核后正文入选 8（均为可参考视频原型）。

| 源 | 采集数 | 入报数 | 拒收或未用 | 状态或失败原因 |
|---|---:|---:|---|---|
| video_prototype | 8（阶段 B 补抓另得窗口内 5 条） | 8（含补抓 2、阶段 B 补入 3） | 已报对象、系列续集、剧情短片、更新预告、DLC 预告、非目标品类与备选，见上表 | 部分成功；阶段 A 12 个频道 RSS HTTP 429，阶段 B 补回 11 个，IGN 仍 429；Deconstructor of Fun 停用不抓 |
| creator_play | 0 | 0 | — | 缺口或未采；停用源不抓；Bilibili SLG军师玖月、SLG伯约 HTTP 412；Reddit r/iosgaming、r/AndroidGaming SSL 握手超时；Pocket Gamer、TouchArcade 等公开页未取得可靠时间与可验视频 |
| store_public | 45 | 0（纯变更进周报） | 见下节商店说明 | 部分成功；Total Battle、Puzzles & Survival GP 包名待补；Survival Refuge、Rush of Kings GP HTTP 404；阶段 A 两个商店展示视频核链 HTTP 429，阶段 B 复核 oEmbed 均 HTTP 200，均为窗口前旧片 |
| steam_public | 0 | 0 | 未核到可独立入库的窗口内新视频 | 公开页及预告元数据已检查 2 个 app；阶段 B 另读正文相关 Steam 公开 appdetails |
| sensortower_public | 0 | 0 | — | 公开博客未核到窗口内可观看的素材或试玩案例，标缺口（源状态原文写「周五不采周报榜单数字」，为脚本残留文字，今日是周二） |
| ad_library_public | 0 | 0 | — | Google Ads Transparency 公开访问失败，HTTP 429，检索未完成，标缺口；Meta / TikTok 维持缺口 |
| x_public | 0 | 0 | — | 账号清单待补 |
| industry_news | 0 | 0 | — | RSS 列表待补 |
| github | 0 | 0 | — | 停用不抓 |
| feishu_internal | 0 | 0 | — | 不重抓；飞书群未接入；inbox 新增 jarvis_fyi_20261218_to_1221.md，为文字转述，未作视频原型 |
| 登录态源（datalens_creative、sensortower、xiaohongshu、agg、ux_insights、own_perf） | 0 | 0 | — | 未采 |
| steam_next_fest | 0 | 0 | — | 开展前不当日常源（仅有 2027-02 预告页） |

## 未采到的源

- IGN：RSS 抓取失败 HTTP 429，阶段 B 两次重试仍为 429，今日 IGN 窗口内视频未核到。
- Kingshot：RSS feed 为空，最近视频未核到。
- 试玩广告合集频道仍缺；Google Ads Transparency 今日公开访问返回 HTTP 429，检索未完成，标缺口。
- Meta Ad Library、TikTok 广告库：维持缺口，不写成已能抓。
- creator_play 的公开页未取得含可靠发布时间与可验视频的帖子；Bilibili 两个账号 HTTP 412；Reddit 两个版块 SSL 握手超时。
- x_public 账号清单待补；industry_news RSS 列表待补。
- 登录态源（Datalens、adclaw Sensor Tower、小红书、AGG、UX Insights、own_perf）未采。
- Steam Next Fest：开展前不当日常源（仅有 2027-02 预告页）。
- TouchArcade、Homa、Voodoo、Lilith 公司频道、Kwalee、FunPlus 公司频道、Supersonic、Whiteout Survival 官方只防重复，不作日更供片。Last War、Age of Apes、Puzzles & Survival 的官方身份不作已证实表述。Deconstructor of Fun 停用不抓；PocketGamerbiz 只作背景。

商店说明：今日商店条目的 baseline_ref 均为 20261221。脚本汇总开头与商店节写「相对 12-07」「匹配 12-09 的 27 个 GP 基线」，均为脚本残留文字，附录按 baseline_ref 以 12-21 基线表述。GP 同平台基线 changed 13 款、App Store changed 2 款（只供周一周报）：Google Play 为 Whiteout Survival、Kingshot、Call of Dragons、Age of Apes、Last Z: Survival Shooter、Evony、Lordrush、Z Route: Redemption、Wild Water World、Quarantine: Sporefall、Empire: Titans & Dragons、Last Stronghold: Idle Survival、Tiles Survive!；App Store 为 Whiteout Survival、Kingshot。以上不进日报正文。

## 用到的 UX 理论清单条目

用到：(4) 用机制说明对应何种可见体验；(9) 条 1 用频道说明加 Google Play 页，条 2–8 用频道说明加已读的 Steam 公开 appdetails 作第二来源；(11) 事实、假设、待验证分开；(14) 统一用 12-21 06:04:38 之后至今日抓取时刻的窗口，商店基线为 12-21；(16) 每条正文都写出可交给谁的下一步，拍板栏均为「不需要」。

未用原因：本交件是灵感日报，不是单款深拆或销量估计。(1)(2)(3)(5) 需要实机和玩家任务深拆；(6) 只抄 Google Play 页显示的下载量原值并注来源，未作估算；(7)(8) 未采用新的下载或评论估数；(10) 不把未跑通产品的预告当素材方案；(12) 未另列失败对照样本；(13) 未使用评论区样本；(15) 未实机前 30 分钟，正文已写「画面内容仍待看片确认」。

## 原文摘录

事实 / 假设 / 待验证分开。0 编造。未下载、未观看视频文件；「看到了什么」依据频道标题、RSS 说明、已核 oEmbed，以及本轮实际读取的 Steam 公开 appdetails 或 Google Play 页。观看次数抄自对应 RSS，不当作热度结论。

1. War Factory - Merge & Battle
   - 【事实】SayGames 频道标题 “War Factory - Merge & Battle”，链接 https://www.youtube.com/watch?v=iMFjPu_CrEw ，发布 2026-12-21T20:01:04+08:00，RSS 播放数 475；说明写 “War Factory combines smart path building with intense combat, challenging commanders to assemble lethal supply lines and defeat enemies across dynamic fantasy stages. Master deep tower strategy...”。Google Play 页 games.war.factory：开发者 SayGames Ltd，短述 “Merge army pathways to arm marching heroes and conquer enemy strongholds”，100K+ Downloads，Updated on Dec 10, 2026。原始 RSS：run_20261222/work/retry_rss/UCJo0CXvyymBSy-QmsKm5g4w.xml；商店页快照：run_20261222/work/stageB/gp_warfactory.html。
   - 【假设】视频能把合并路径与英雄沿路行进、攻据点的关系展示清楚。
   - 【待验证】画面内容与合并规则。
2. Stellar Initiative 2
   - 【事实】Wanderbots 标题 “I Can't Wait For This BRUTAL New Tower Defense Roguelike! - Stellar Initiative 2 [Playtest]”，链接 https://www.youtube.com/watch?v=rsvIvouEqGY ，RSS 播放数 3976；说明写 “a roguelike tower defense game where you land on alien planets and use your orbital ship to deliver buildings and strike enemies from above”。Steam 5498180：Five Head Games，2027，Strategy。原始 RSS：run_20261222/work/retry_rss/UC2wac-sRkNMPSFEnaOHCL3g.xml。
   - 【假设】空投建筑是这款塔防的主要辨识点。
   - 【待验证】试玩画面内容。
3. ReStory
   - 【事实】GameTrailers 标题 “ReStory - Official Mobile Launch Trailer”，链接 https://www.youtube.com/watch?v=eUNqFhTVZJg ，RSS 播放数 2454；说明写 “chill, narrative-driven shop management sim game... caring for and preserving classic gear and tech”。Steam 3812600：Mandragora / tinyBuild，Aug 6, 2026，Indie、Simulation。
   - 【假设】预告包含拆修设备的前后对比。
   - 【待验证】画面内容。
4. So Much Tea
   - 【事实】GameTrailers 标题 “So Much Tea - Official Announcement Trailer”，链接 https://www.youtube.com/watch?v=k5JiiI1HlTg ，RSS 播放数 84；说明写 “Pick leaves by hand, dry and sort them, and sell tea to spirits. Recruit animal helpers, build conveyors...”。Steam 5773860：BURG ENTERTAINMENT，Coming soon，Casual、Indie、Simulation。
   - 【假设】预告展示从手工到传送带自动化的变化。
   - 【待验证】画面内容。
5. Wrap It Up
   - 【事实】GameTrailers 标题 “Wrap It Up - Official Announcement Trailer”，链接 https://www.youtube.com/watch?v=vDuf1zVh_dI ，RSS 播放数 3647；说明写 “Players start in a humble garage and work their way towards running a professional wrapping business”。Steam 5696490：AlterEyes，June 2027，Casual、Indie、Simulation。
   - 【假设】解压操作与店铺成长能在预告中连起来。
   - 【待验证】画面内容。
6. Steel Bounty
   - 【事实】GameTrailers 标题 “Steel Bounty - Official Early Access Release Date Teaser Trailer”，链接 https://www.youtube.com/watch?v=SfXwY8kCljA ，RSS 播放数 2159；说明写 “Between deployments, you'll recruit and train pilots, manage the company's finances, and refit your machines for the next fight.”。Steam 1574290：Apoc / MicroProse Software，Jan 12, 2027，Action、Indie、RPG、Simulation、Strategy、Early Access。
   - 【假设】预告在战斗与经营画面之间有清楚切换。
   - 【待验证】经营部分占比与画面内容。
7. DRUDGE
   - 【事实】Splattercatgaming 标题 “A Zombie Bunker Survival Sandbox With a LOT To Love! - DRUDGE”，链接 https://www.youtube.com/watch?v=r4T8XFwIB9g ，RSS 播放数 16921；说明写 “wake up in a zombie infested bunker and follow orders or else”。Steam 1776790：Writegg，Jan 15, 2026；短述写 “Your life is quotas: sorting waste, growing food, and expeditions into lower levels with zombies.”。
   - 【假设】配额与项圈惩罚构成清楚的生存压力。
   - 【待验证】画面内容与受众适配。
8. The Signal: Stranded on Sirenis
   - 【事实】GameTrailers 标题 “The Signal: Stranded on Sirenis - Official Early Access Release Date Trailer”，链接 https://www.youtube.com/watch?v=WaRkHbWWSYQ ，RSS 播放数 1445；说明写 “story-driven survival-crafting game... A voice promises to help you survive, build and explore.”。Steam 1830110：Goose Byte，Feb 4, 2027，Adventure、Indie、Simulation、Early Access。
   - 【假设】预告能看清生存与建造画面。
   - 【待验证】建造系统内容与剧情占比。
- 未入选
  - 【事实】Call of Dragons “Winter of Wonders Festival - Update Preview 1.0.56 | Call of Dragons”（https://www.youtube.com/watch?v=v35LxXjCMMw ）：说明写介绍 2026 年 12 月 23 日上线的新内容，章节为 New Events、Improved Gameplay Features、Season System Improvements、Combat Experience Improvements。
  - 【事实】SayGames “Shipping Store Simulator 2037 - Delivering Christmas | DLC teaser.”（https://www.youtube.com/watch?v=0TsUI2StD0k ）：免费 DLC 预告。
  - 【事实】Nookrium “Underground Domed City Survival - Citadrill”（https://www.youtube.com/watch?v=OCAhUlR-6vU ）：同一产品 12-01 已报。
  - 【事实】Last War 频道 “Chapter:04 - Christmas 2026”（https://www.youtube.com/watch?v=WIJ00c9UYwc ）：圣诞剧情短片。
  - 【事实】Rise of Kingdoms “Witness the full battle in 55 seconds!”（https://www.youtube.com/watch?v=cn2TOaYS71M ）：说明只有社媒链接。
  - 【事实】quill18 “Peasant Powered Portugal - 1.4 Rio Salado - Ep 33”（https://www.youtube.com/watch?v=1YnaRWOMM1U ）：说明为频道套话。
  - 【事实】GameTrailers “Sonance - Official Announcement Trailer”（https://www.youtube.com/watch?v=iLbvo8jQlb0 ）：弹幕射击 deckbuilding JRPG。
  - 【事实】Retromation “The BEST Puzzle Roguelike is Better in Co-op | Mosa Lina”（https://www.youtube.com/watch?v=o-l4fluQ4Ls ）：解谜 roguelike。

## 配置版本

- filter_rules.yaml version 0.2，SHA256 9280490b54f3200cddb0622ee3f7f224ed8ae03fadf66199a53e016f114fd4da
- sources.yaml version 0.4，SHA256 a11456c217cf618da96340d31d043fa99b4cb5d9efc83b2a4f9239b058806b09
- video_sources_v1.md，SHA256 90ca42796139e86b9f5056e9bb5a5a1ea468b62799794a8bbf3af6d1417f41b0
- video_sources_scan_rules_v1.md，SHA256 d27dc1f89cb6367827043f5158e038ccd2e0125974951c70aff476620252d58c
- FORMAT_v3.md，SHA256 65d05f3329dc1f7658954b362a02b3b16328ff47b29e426ef292e1a6800c5731
