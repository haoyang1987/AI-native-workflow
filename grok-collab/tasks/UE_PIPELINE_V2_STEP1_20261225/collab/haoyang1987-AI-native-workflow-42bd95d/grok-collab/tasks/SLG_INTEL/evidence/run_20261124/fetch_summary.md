# SLG_INTEL 2026-11-24 阶段 A：抓取汇总

本地生成时间：2026-11-24T07:09:21+08:00；session：`slg20261124_fetch`；hop=1，无转派。
按规则处理 17 个源；标准条目共 61 条。视频主源保留 15 条窗口内新视频，其中视频原型候选 15 条；PocketGamerbiz 背景访谈及 RoK 赛事祝贺片均不计候选。
商店覆盖 31 款：29 个 GP 页面、18 个 iOS 条目，共 46 条商店记录；相对 11-23 的同平台 GP 基线，8 款有可比字段变化。

抓取校验：PASS，共 478 项检查；证据为 `work/fetch_validation.json`。PASS 只表示阶段 A 按规则处理完毕；源级缺口仍如实列在下表。

## 每源采集数、状态与原因

| 源 | 采集数 | 状态 | 失败、未采或降级原因 |
|---|---:|---|---|
| video_prototype | 15 | 部分成功 | Deconstructor of Fun：停用不抓；Kingshot：RSS feed 为空，最近视频未核到，标缺口；25 个日常源完成 RSS 扫描，8 个频道仅防重复核时 |
| creator_play | 0 | 缺口或未采 | Apk Gaming：停用不抓；Deconstructor of Fun：停用不抓；r/iosgaming：HTTP Error 404: Not Found；r/AndroidGaming：HTTP Error 429: Too Many Requests；Pocket Gamer：公开页未取得含可靠发布时间和可验视频的帖子；不以落地页充数；TouchArcade：公开页未取得含可靠发布时间和可验视频的帖子；不以落地页充数；mobilegamer.biz：公开页未取得含可靠发布时间和可验视频的帖子；不以落地页充数；Sensor Tower：公开页未取得含可靠发布时间和可验视频的帖子；不以落地页充数；GameRefinery, a Liftoff Company：公开页未取得含可靠发布时间和可验视频的帖子；不以落地页充数；SLG军师玖月：公开投稿接口风控，code=-799，请求过于频繁，请稍后再试；SLG伯约：公开投稿接口风控，code=-799，请求过于频繁，请稍后再试；TapTap 安卓预约榜：停用不抓 |
| store_public | 46 | 部分成功 | Total Battle: War Strategy GP：清单 GP 包名/链接待补，不猜包名、不探测其他包；Puzzles & Survival GP：清单 GP 包名/链接待补，不猜包名、不探测其他包；Rush of Kings（三七） GP：HTTP Error 404: Not Found；未展示的版本或评分保持 null，见逐款覆盖台账 |
| steam_public | 0 | 缺口或未采 | 公开页及预告元数据已检查，未核到可独立入库的窗口内新视频；已有 YouTube 实玩保留在 video_prototype，不重复计数 |
| sensortower_public | 0 | 缺口或未采 | 周五不采周报榜单数字；公开博客未核到窗口内可观看的素材/试玩案例，标缺口 |
| ad_library_public | 0 | 缺口或未采 | Google Ads Transparency：落地页可开、检索未完成，标缺口；Meta Ad Library：维持缺口，不写成已能抓；TikTok 广告库：维持缺口，不写成已能抓 |
| x_public | 0 | 缺口或未采 | 账号清单待补 |
| industry_news | 0 | 缺口或未采 | RSS 列表待补 |
| github | 0 | 缺口或未采 | 停用不抓 |
| feishu_internal | 0 | 缺口或未采 | 不重抓；inbox\jarvis_fyi_20261116.md 可供筛选补充，不改写飞书结论；飞书群未接入 |
| datalens_creative | 0 | 缺口或未采 | 登录态源未采 |
| sensortower | 0 | 缺口或未采 | 登录态源未采 |
| xiaohongshu | 0 | 缺口或未采 | 登录态源未采 |
| agg | 0 | 缺口或未采 | 登录态源未采 |
| ux_insights | 0 | 缺口或未采 | 登录态源未采 |
| own_perf | 0 | 缺口或未采 | 登录态源未采 |
| steam_next_fest | 0 | 缺口或未采 | 开展前不当日常源（仅有 2027-02 预告页） |

## 视频窗口、去重与候选

只接收 `published_at > 2026-11-23T06:11:00+08:00` 且不晚于抓取时刻的视频或博主条目。以已用清单、prior_reports 中的视频 URL 和昨日 raw 的视频条目规范化去重；creator_play 再对今日 video_prototype 去重。商店快照不受视频窗口限制，必须完整保留供周报。
所有入库的视频链接均由 YouTube oEmbed 返回 HTTP 200、视频标题和可嵌入 iframe；未下载视频。候选指能打开且元数据相关的待筛视频，画面内容及能否写入日报由阶段 B 继续核看。
综合频道按放置、经营、策略、生存、试玩广告筛选。复核时排除 GameSpot 的“Strategist”角色短片；该角色名不能证明是策略玩法。未用 GTA、WoW 等无明确题材证据的通稿或预告补数。

| 来源频道 | 原文标题 | 发布时间（+08:00） | 已核链接 |
|---|---|---|---|
| quill18 | EARTH SUCKS! Let's go to Mars! - Surviving Mars: Relaunched [All DLC] - Stream 4 | 2026-11-24T01:55:45+08:00 | [视频](https://www.youtube.com/watch?v=FtBW6_mnw4Q) |
| quill18 | Peasant Powered Portugal - 1.4 Rio Salado -  Ep 19 | 2026-11-23T20:41:30+08:00 | [视频](https://www.youtube.com/watch?v=_e9CA8r2LmE) |
| Rise of Kingdoms | Pass 4 opens and the battle is here!  #riseofkingdoms #fyp | 2026-11-23T23:45:36+08:00 | [视频](https://www.youtube.com/watch?v=309Pv47W9UM) |
| Call of Dragons | Unveil the power of Bromgar, Feng I, the Earthshaker artifact, and the Sabershark war pet! | 2026-11-23T18:00:19+08:00 | [视频](https://www.youtube.com/watch?v=A3z51eJMrCI) |
| IGN | Worms: Galactic Tactics - Official Weapon of the Week: Smart Gun Trailer | 2026-11-24T01:56:00+08:00 | [视频](https://www.youtube.com/watch?v=nIlPEcBkV60) |
| IGN | Warhammer 40,000: Dawn of War 4 - Official Commander Edition Trailer | 2026-11-24T00:00:27+08:00 | [视频](https://www.youtube.com/watch?v=HRbGSVtz0B4) |
| GameTrailers | Farmer's Dynasty 2 - Official Version 1.0 Release Date Trailer | 2026-11-24T03:23:50+08:00 | [视频](https://www.youtube.com/watch?v=zh2NAtWm1qI) |
| GameTrailers | Hadean Tactics - Official Nintendo Switch Launch Trailer | 2026-11-24T03:10:20+08:00 | [视频](https://www.youtube.com/watch?v=bRSFR6qBJPo) |
| GameTrailers | Foxhole - Official Engines of War Release Date Trailer | 2026-11-24T02:07:17+08:00 | [视频](https://www.youtube.com/watch?v=XALWJO5Vw00) |
| GameTrailers | Workers & Resources: Soviet Republic - Official Space Program Launch Trailer | 2026-11-24T02:00:10+08:00 | [视频](https://www.youtube.com/watch?v=Totf7b-nKw8) |
| GameTrailers | Worms: Galactic Tactics - Official Weapon of the Week: Smart Gun Trailer | 2026-11-24T01:57:57+08:00 | [视频](https://www.youtube.com/watch?v=y-w_ykn_t5o) |
| Splattercatgaming | A New Post Apocalyptic Heavy Mech Strategy RPG! - Exodus Core | 2026-11-24T03:21:13+08:00 | [视频](https://www.youtube.com/watch?v=D92mJRMevCY) |
| Retromation | Unit Merging Tactics Roguelike ／ Australia Did It | 2026-11-24T00:17:50+08:00 | [视频](https://www.youtube.com/watch?v=fYxtKfbqeuU) |
| Wanderbots | The Best Upcoming Sci-Fi Dungeon Crawler! - Descent of Lunaris | 2026-11-23T22:00:00+08:00 | [视频](https://www.youtube.com/watch?v=w1e_gB1dxTE) |
| Nookrium | Norse Folklore Settlement Builder - Thveit | 2026-11-23T22:00:25+08:00 | [视频](https://www.youtube.com/watch?v=JA5DzWzEKvc) |

商店共发现并验开 2 个展示视频链接，均为窗口之前的旧片；其 URL、oEmbed、公开发布时间留在对应 app_update 的 `metrics.store_trailers_checked`，不以旧片补新条目。
视频明细与原文：`work/raw/video_prototype/20261124.jsonl`、`20261124.candidates.json` 及日期子目录中的 RSS/oEmbed。

## 近 90 天日常扫描源

判定线：最近一条 `published_at >= 2026-08-26T00:00:00+08:00`。本轮核完 38 个清单/缺口频道状态：37 个不同 RSS 已读取，Deconstructor of Fun 停用不发请求；其中 25 个源纳入日常扫描。RSS 为各源公开返回的最近条目，未登录、未拉私有历史。

| 源 | 本轮 RSS 最近一条 | 窗口内条数 | 保留数 |
|---|---|---:|---:|
| GamingonPhone | 2026-10-29T09:41:22+08:00 | 0 | 0 |
| Liftoff Mobile | 2026-11-05T22:06:53+08:00 | 0 | 0 |
| quill18 | 2026-11-24T01:55:45+08:00 | 2 | 2 |
| Sensor Tower | 2026-10-23T00:33:17+08:00 | 0 | 0 |
| PartyElite | 2026-10-02T04:28:01+08:00 | 0 | 0 |
| DasTactic | 2026-11-22T15:29:54+08:00 | 0 | 0 |
| PocketGamerbiz | 2026-11-22T21:20:23+08:00 | 0 | 0 |
| Rise of Kingdoms | 2026-11-23T23:45:36+08:00 | 1 | 1 |
| Call of Dragons | 2026-11-23T18:00:19+08:00 | 1 | 1 |
| State of Survival | 2026-10-21T18:39:37+08:00 | 0 | 0 |
| Tiles Survive! | 2026-11-11T19:50:52+08:00 | 0 | 0 |
| Last War:Survival Game | 2026-11-10T18:33:33+08:00 | 0 | 0 |
| Age of Empires Mobile | 2026-11-22T21:00:37+08:00 | 0 | 0 |
| Warpath | 2026-11-19T17:07:25+08:00 | 0 | 0 |
| SayGames | 2026-11-18T20:04:25+08:00 | 0 | 0 |
| Google Play | 2026-11-24T01:00:03+08:00 | 1 | 0 |
| Steam | 2026-11-24T02:17:41+08:00 | 1 | 0 |
| IGN | 2026-11-24T06:29:51+08:00 | 15 | 2 |
| GameTrailers | 2026-11-24T05:07:27+08:00 | 15 | 5 |
| GameSpot | 2026-11-24T05:29:15+08:00 | 1 | 0 |
| PC Gamer | 2026-11-24T02:00:33+08:00 | 2 | 0 |
| Splattercatgaming | 2026-11-24T03:21:13+08:00 | 1 | 1 |
| Retromation | 2026-11-24T00:17:50+08:00 | 1 | 1 |
| Wanderbots | 2026-11-23T22:00:00+08:00 | 1 | 1 |
| Nookrium | 2026-11-23T22:00:25+08:00 | 1 | 1 |

## 防重复、非日更源

以下八个源只核 RSS 最近条目，不写旧视频充数，即使其偶有内容也不作为本轮日更供片。

| 源 | 本轮 RSS 最近一条 | 状态 |
|---|---|---|
| TouchArcade | 2023-09-27T21:19:46+08:00 | 防重复、非日更 |
| Whiteout Survival | 2026-11-17T20:43:31+08:00 | 防重复、非日更 |
| FunPlus | 2026-02-04T17:23:43+08:00 | 防重复、非日更 |
| Lilith Games | 2023-05-10T12:01:12+08:00 | 防重复、非日更 |
| Supersonic from Unity | 2026-02-15T19:57:58+08:00 | 防重复、非日更 |
| Kwalee | 2024-11-13T17:00:18+08:00 | 防重复、非日更 |
| Homa Games | 2022-07-29T23:00:13+08:00 | 防重复、非日更 |
| Voodoo Games | 2019-01-10T23:52:26+08:00 | 防重复、非日更 |

另有 Age of Apes、Puzzles & Survival、Miniclip 的最近一条早于 2026-08-25，本轮不纳入日常扫描。Last War、Age of Apes、Puzzles & Survival 的官方身份不作已证实表述。Kingshot RSS 仍为空，保留缺口。

## 商店与昨日基线的变化

同平台、同包名匹配 11-23 的 28 个 GP 基线。可比较的版本号、更新说明、更新日期中任一不同即 `changed=true`，共 8 款；缺失字段列入 `comparison_unavailable_fields`，不把 null 与已知值的差别当成已证实更新。纯版本变化只供周报归类。

| 产品 | 变化字段 | 11-23 | 本轮 |
|---|---|---|---|
| War Day: Survival（即 LW2） | whats_new, updated_on | {"whats_new": "New version 1.0.11 1906", "updated_on": "2026-11-13"} | {"whats_new": "1909 (1.0.12)", "updated_on": "2026-11-20"} |
| Last Z: Survival Shooter | version, updated_on | {"version": "1.250.733", "updated_on": "2026-11-14"} | {"version": "1.250.734", "updated_on": "2026-11-21"} |
| Evony | updated_on | {"updated_on": "2026-11-18"} | {"updated_on": "2026-11-23"} |
| Lordrush（点点） | whats_new, updated_on | {"whats_new": "[New Content]\n1. Secured Alliance Gathering Node:\nA new feature that provides a safe resource gathering location for alliance members. \n2. Lord Gear and Lord Charm Material Exchange:\nLords can exchange excess materials in the Gear interface for Gear and Charm-related items. Make good use of resources and boost your power! (Becomes available when empires reach a certain progress).", "updated_on": "2026-10-15"} | {"whats_new": "[New Content]\n1. The chat system has been fully upgraded for a richer social experience:\n(1) Added voting to group chats.\n(2) Added group chat ownership transfer.\n(3) Added approval feature for group chat invitations.\n(4) Added group chat notices.\n(5) When chatting with Lords from other Empires, their Empire number will now appear before their name.", "updated_on": "2026-11-17"} |
| Frontier War（江娱） | updated_on | {"updated_on": "2026-11-17"} | {"updated_on": "2026-11-23"} |
| Hope Under Fire（三七） | updated_on | {"updated_on": "2026-11-20"} | {"updated_on": "2026-11-23"} |
| Survival Refuge（三七） | updated_on | {"updated_on": "2026-11-10"} | {"updated_on": "2026-11-17"} |
| Quarantine: Sporefall（IGG） | updated_on | {"updated_on": "2026-11-10"} | {"updated_on": "2026-11-13"} |

iOS 补抓 18 条，无 11-23 同平台基线者，已标 `baseline_missing=true`；按更新日期落在 2026-11-23 至 2026-11-24 的回退口径，有 0 款标记 changed。这些不是同源基线对比结论，不并入上述 GP 的 8 款。
iOS 日期回退命中：无。
GP 缺口：Total Battle: War Strategy、Puzzles & Survival 在清单中的包名及链接待补，未猜包名；两款已用给定 iOS 链接补抓。
部分 GP 页面不公开版本号或评分，保留 null 和 unavailable_fields；未用 iOS 版本号冒充 GP 版本号。稀疏与普通两种 GP 公开数据结构都已解析，并与页面可见更新日期核对。
31 款逐款覆盖台账：`work/raw/store_public/20261124.coverage.json`；HTML 快照：`work/snap/store/`（与 raw 副本 SHA 一致）。

## 缺口与交接边界

视频源：Kingshot feed 为空；专门的试玩广告合集频道仍缺，本轮未扩造频道或链接。
creator_play：P0 YouTube RSS 已处理，TouchArcade 只防重复；X 公开页未取得可验视频与可靠发布时间，Bilibili 风控，Reddit 未取得可用新视频。各账号原因见本源 `.error` 和 `.scan.json`。
停用对象：TapTap 安卓预约榜、Apk Gaming、Deconstructor of Fun 及 github 均停用不抓，没有相应请求或内容入库。
Steam：从本轮新视频原文取得并检查 16 个 Steam 应用公开页、预告元数据及近期新闻；未核到窗口内可独立新增的视频，已有 YouTube 实玩不重复计数。Steam Next Fest 未请求，只写“开展前不当日常源（仅有 2027-02 预告页）”。
Sensor Tower：只试公开博客入口及其前六篇文章，未核到符合窗口的可观看素材案例；周一可把公开页上的大盘或博客结论留给周报引用，未读到就标缺口，不要为日报凑榜单数字。
Google Ads Transparency：落地页可开；URL 关键词访问仍未取得可验证的广告检索结果，检索未完成，标缺口。Meta/TikTok 检索维持缺口，本轮未请求、未声称已能抓广告。
x_public 账号清单待补；industry_news RSS 列表待补。飞书不重抓、不读群；指定 inbox 补充仅作后续筛选入口，本阶段未读取，也未改写飞书结论。
Datalens、adclaw Sensor Tower、小红书、AGG、UX Insights、own_perf 均为“登录态源未采”；没有登录、借用登录态、下载视频、发送消息、上传或发布。

本阶段只交付抓取及缺口，不写日报或周报。标准条目、源脚本和校验证据均在今日 RD；inputs 与昨日 run 未作为写入目标。
冻结输入实算 SHA 及去重文件清单见 `work/input_hashes.json`；EXIT evidence 由 Python hashlib 对实际文件逐项计算。
