# SLG_INTEL 已核验视频源清单 v1

生成：2026-11-13 22:05 Asia/Shanghai  
依据：浩洋 11-13 要求日报多收「可参考视频原型」；现有 P0 YouTube 常为 0 条，需扩一份已核验存在的视频源。  
本清单**不修改** `config/sources.yaml`、`config/filter_rules.yaml`（归 Jarvis 管）。

## 方法（事实）

- YouTube：先 `curl` 频道页，用 canonical / `externalId` 取 `channel_id`；再实际请求 `https://www.youtube.com/feeds/videos.xml?channel_id=<id>`，记录 feed 里最近一条的发布时间和标题。RSS 读不到或 feed 为空，标「未核验/缺口」，不编日期和标题。
- 非频道入口（Steam 新品节、公开广告库）：`curl` 公开页，记录 HTTP 状态和页题；打不开就标未核验。
- 大量 `@handle` 已被无关账号占用（见文末「同名占用」）。只收录本轮能对上主体、且 RSS 或公开页读到内容的源。官方身份若不是商店页或官网挂出的，单独标【待验证官方身份】，不把频道名当成已证实的官方背书。
- 时间一律换算为 Asia/Shanghai。核验窗口：2026-11-13 21:50–22:05 Asia/Shanghai。

## 与已有清单的关系

已读：`config/sources.yaml` v0.3、`FORMAT_v3.md`、`POSITIONING_v1.md` / v1.1、`/workspace/tasks/AI_APP_LANDSCAPE/creator_sources_v1.md`、`competitor_watchlist_v1.md`。

- `creator_sources_v1` 已有 11 个 YouTube 频道。本清单**复用其中仍适合当视频原型源的**，并在本轮重核 RSS；在备注里标明「已见于 creator_sources_v1」。
- 其中 **Apk Gaming**、**DroidCrunch** 频道仍在、RSS 能读，但近条已偏离手游评测（分别为 Overwatch 2 攻略、Linux 认证广告），不列入主表，避免日报误采。二者以及 `sources.yaml` 里 `creators_disabled` 的 Apk Gaming / Deconstructor of Fun，本清单都不改配置。
- `creator_sources_v1` 已写明的缺口「专门做 SLG 买量广告合集的频道未找到可核验对象」，本轮仍未找到，见下。

## 计数

| 口径 | 数量 |
|---|---|
| 已核验源（RSS 读到最近一条，或公开页本机打开） | **39** |
| 其中 YouTube 频道 | 37 |
| 其中非频道公开页 | 2（Steam Next Fest、Google Ads Transparency） |
| 未核验 / 部分核验（列入缺口，不计入 39） | **7**（Meta Ad Library 本机 403；TikTok 广告库落地页 200 但检索结果未读到；Kingshot 官方频道 feed 为空；另有 4 类主体缺口见下） |
| 目标区间 | 25–40 个已核验源 |

按类分布（已核验 39）：① 实玩与评测 9；② 发行商/竞品官方 12；③ 休闲/试玩广告相关 7；④ Steam 预告类 10；⑤ 公开广告库 1。

---

## ① SLG / 4X / 生存手游实玩与评测

| 名称 | 类型 | URL | RSS/抓取方式 | channel_id | 最近更新（Asia/Shanghai） | 相关课题 | 核验时间 | 备注 |
|---|---|---|---|---|---|---|---|---|
| GamingonPhone | 手游新闻/评测/活动 YouTube | https://www.youtube.com/@GamingonPhone | YouTube RSS：https://www.youtube.com/feeds/videos.xml?channel_id=UC-7Hp0sgV1TCHuhvseTBClw | UC-7Hp0sgV1TCHuhvseTBClw | 2026-10-29 09:41；[The Mobile Premiere & The GamingonPhone Awards 2026 \| Official Livestream](https://www.youtube.com/watch?v=r3EjD2FnwHY) | 孵化、K2（新手游实玩与盘点） | 2026-11-13 21:50–22:05 Asia/Shanghai | 本轮新核。近条是颁奖直播，日报需再筛带实玩/预告的条目。 |
| Deconstructor of Fun | 手游商业化/品类拆解 YouTube | https://www.youtube.com/@DeconstructorofFun | YouTube RSS：https://www.youtube.com/feeds/videos.xml?channel_id=UCbJdp9rI3sDhVzKKZkWDZuw | UCbJdp9rI3sDhVzKKZkWDZuw | 2026-11-13 02:23；[Will Players Ever Accept AI-Made Games?](https://www.youtube.com/watch?v=eNhCv6D0k7I) | K1/K2/NEO/孵化（行业拆解，非直接玩法片） | 同上 | 已见于 creator_sources_v1；`sources.yaml` 现为 creators_disabled，本清单只记录可订阅性，不改配置。近条是行业讨论，入日报前要确认是否带可看的玩法/素材。 |
| Liftoff Mobile | 移动广告/买量与 GameRefinery 行业 YouTube | https://www.youtube.com/@LiftoffMobile | YouTube RSS：https://www.youtube.com/feeds/videos.xml?channel_id=UC1FKIraohbFSDlOnSHpVRzg | UC1FKIraohbFSDlOnSHpVRzg | 2026-11-05 22:06；[GameRefinery MCP: Mobile Game Intelligence Meets AI \| Spotlight Shorts](https://www.youtube.com/watch?v=bQ0xLcxy5_8) | 全课题（买量与品类情报） | 同上 | 已见于 creator_sources_v1。GameRefinery 独立 `@GameRefinery` 本轮 404，相关视频在此频道。 |
| quill18 | 4X / 大战略实况 YouTube | https://www.youtube.com/@quill18 | YouTube RSS：https://www.youtube.com/feeds/videos.xml?channel_id=UCbx1TZgxfIauUZyPuBzEwZg | UCbx1TZgxfIauUZyPuBzEwZg | 2026-11-13 01:29；[Peasant Powered Portugal - 1.4 Rio Salado -  Ep 11](https://www.youtube.com/watch?v=-OLZXqL236A) | K2、孵化（偏端游 4X，作策略深度对照） | 同上 | 已见于 creator_sources_v1（P1）。近条是端游 4X 实况，不是手游 SLG。 |
| Sensor Tower | 行业数据官方 YouTube | https://www.youtube.com/@SensorTower | YouTube RSS：https://www.youtube.com/feeds/videos.xml?channel_id=UCdShI9sodY2vdljk_LCg-Jw | UCdShI9sodY2vdljk_LCg-Jw | 2026-10-23 00:33；[You down with MCP? You need to be!](https://www.youtube.com/watch?v=escIxmXOhyo) | 全课题（行业，弱于玩法原型） | 同上 | 本轮新核为视频源。近条偏产品功能，日报只收其中带素材/试玩案例的条目。data.ai 旧频道仍在，最近一条停在 2024-03-13，不单列。 |
| PartyElite | 策略 / 模拟 / 城建选品 YouTube | https://www.youtube.com/@PartyElite | YouTube RSS：https://www.youtube.com/feeds/videos.xml?channel_id=UCg3BiSs8eBE9hA9EWYTgtAg | UCg3BiSs8eBE9hA9EWYTgtAg | 2026-10-02 04:28；[STEAM AUTUMN SALE 2026 - Eight Strategy Selections (Plus Sim, Management & City-Building Games)](https://www.youtube.com/watch?v=imZt9Ursh2E) | 孵化、K2（Steam 策略与城建原型） | 同上 | 本轮新核。 |
| DasTactic | 策略游戏实况与对谈 YouTube | https://www.youtube.com/@DasTactic | YouTube RSS：https://www.youtube.com/feeds/videos.xml?channel_id=UCHJM-Vd74Egk1xvGp4BHWBA | UCHJM-Vd74Egk1xvGp4BHWBA | 2026-11-12 16:02；[A Cosy Little Chat about Strategy Games ft. BATTLEMODE ChatTactic 2026 ep07](https://www.youtube.com/watch?v=XJyGrV0Yvd0) | 孵化、K2（策略玩法，偏端游） | 同上 | 本轮新核。近条是对谈，日报需再筛实玩/预告。 |
| TouchArcade | iOS/Android 上手评测 YouTube | https://www.youtube.com/@toucharcade | YouTube RSS：https://www.youtube.com/feeds/videos.xml?channel_id=UCNjmA24vcpwOGd44IG9PLWA | UCNjmA24vcpwOGd44IG9PLWA | 2023-09-27 21:19；[Tokyo Game Show 2023: Hands-On with 'Bar Island'](https://www.youtube.com/watch?v=QaQY1VsvLYE) | 孵化、K2（理论上的新手游上手，但已久未更新） | 同上 | 已见于 creator_sources_v1（P0）。**已核验存在，但最近一条停在 2023-09，不能指望给日报供新片。** |
| PocketGamerbiz | 手游行业会谈 YouTube | https://www.youtube.com/@PocketGamerBiz | YouTube RSS：https://www.youtube.com/feeds/videos.xml?channel_id=UCIQ3KtupJCawXGMyTqpADXg | UCIQ3KtupJCawXGMyTqpADXg | 2026-11-12 20:02；[Session: State Of Mobile Gaming: App Visibility & Reputation Edition. Crisis Or Not?](https://www.youtube.com/watch?v=HoHh3khnQMs) | 全课题（行业，不是实玩原型） | 同上 | 本轮新核。浩洋口径：X 上 Pocket Gamer 一类文字通稿不要拿来凑日报；此频道是会谈视频，同样不能当「可参考视频原型」凑数，只作背景。`@PocketGamer` 已被无关账号占用，见文末。 |

---

## ② 发行商 / 竞品官方 YouTube

竞品范围对照 `competitor_watchlist_v1`（Century Games / WOS 与 Kingshot、First Fun·Last War、Lilith、FunPlus 自家与竞品、Tap4fun、37 等）。37、IGG、Evony、Last Z、War Day、Kingshot、Century Games 公司频道等本轮未核到可用近片，见缺口。

| 名称 | 类型 | URL | RSS/抓取方式 | channel_id | 最近更新（Asia/Shanghai） | 相关课题 | 核验时间 | 备注 |
|---|---|---|---|---|---|---|---|---|
| Whiteout Survival | 竞品官方 YouTube（Century Games / WOS） | https://www.youtube.com/@WhiteoutSurvivalOfficial | YouTube RSS：https://www.youtube.com/feeds/videos.xml?channel_id=UCQ-xcZY4J45Z9vCZ_A3LGCw | UCQ-xcZY4J45Z9vCZ_A3LGCw | 2026-07-12 20:00；[Winter Siege｜Sneak Peek \| Whiteout Survival](https://www.youtube.com/watch?v=kpgDVuLdDY4) | K2（头部生存 SLG 竞品） | 2026-11-13 21:50–22:05 Asia/Shanghai | **官方已证实**：本轮打开的 Google Play 页（`com.gof.global`，页名 Whiteout Survival，开发者 Century Games PTE. LTD.）写明 YouTube 为该频道。近条已逾约 4 个月，更新偏慢。 |
| Rise of Kingdoms | 竞品官方 YouTube（Lilith / RoK） | https://www.youtube.com/@RiseofKingdoms | YouTube RSS：https://www.youtube.com/feeds/videos.xml?channel_id=UC7fU_pfnhSBM1RkBz-pJoHA | UC7fU_pfnhSBM1RkBz-pJoHA | 2026-11-13 19:00；[Selim I Pre-Launch Intel: Mechanics, Pairings, and MORE! \| Commander Community Intel](https://www.youtube.com/watch?v=enicZYCAJ0E) | K2（经典 4X/SLG 竞品） | 同上 | **官方已证实**：Lilith 官网 playriseofkingdoms.com 社交区挂出同一 channel_id。更新活跃。 |
| Call of Dragons | 竞品官方 YouTube（Farlight / CoD） | https://www.youtube.com/channel/UCMTqr8lzoTFO_NtPURyPThw | YouTube RSS：https://www.youtube.com/feeds/videos.xml?channel_id=UCMTqr8lzoTFO_NtPURyPThw | UCMTqr8lzoTFO_NtPURyPThw | 2026-11-09 17:08；[[NVR!] vs [RFF] \| 2026 ROWL S2 Final Round 1](https://www.youtube.com/watch?v=jVlrq_GrmwE) | K2（幻世界 SLG 竞品） | 同上 | **官方已证实**：本轮打开的 Google Play 页（`com.farlightgames.samo.gp`，页名 Call of Dragons）挂出该频道。近条是赛事，日报需再筛预告/玩法片。`@CallofDragons`、`@CallOfDragonsOfficial` 不是这个主频道（前者近条停在 2022，后者 feed 为空）。 |
| State of Survival | FunPlus 产品官方 YouTube | https://www.youtube.com/@StateofSurvivalOfficial | YouTube RSS：https://www.youtube.com/feeds/videos.xml?channel_id=UCVSyGzN8MqTfZ9W3pHC5Htg | UCVSyGzN8MqTfZ9W3pHC5Htg | 2026-10-21 18:39；[S26 Season Story 1 - Would you save him… or pull the trigger?](https://www.youtube.com/shorts/Huf603ZnIkI) | K2（自家同类生存 SLG） | 同上 | **官方已证实**：funplus.com/games/state-of-survival/ 挂出该频道。 |
| Tiles Survive! | FunPlus 产品官方 YouTube | https://www.youtube.com/@TilesSurvive | YouTube RSS：https://www.youtube.com/feeds/videos.xml?channel_id=UCyPpK33bi1Brq6Jv_bgB7Qg | UCyPpK33bi1Brq6Jv_bgB7Qg | 2026-11-11 19:50；[Halloween Fan Art 🎃 Tiles Survive!](https://www.youtube.com/shorts/GK7KmtEM7wY) | K2（watchlist 里的自家对照组） | 同上 | **官方已证实**：funplus.com/games/tiles-survive/ 挂出该频道。近条是粉丝图，不一定能当玩法原型。 |
| FunPlus | 公司官方 YouTube | https://www.youtube.com/user/FunPlusChannel | YouTube RSS：https://www.youtube.com/feeds/videos.xml?channel_id=UCXwqKcsEvjE9IMWXHYy7LAQ | UCXwqKcsEvjE9IMWXHYy7LAQ | 2026-02-04 17:23；[Fun+ People -  Neil, Localization Specialist at FunPlus](https://www.youtube.com/watch?v=gVa-3L023sA) | K2 / 全课题（公司频道，近条偏人文） | 同上 | **官方已证实**：FunPlus 产品页挂出 `user/FunPlusChannel`。近条不是游戏预告，翻历史才可能有片。`@FunPlus` / `@FunPlusGames` 本轮 404。 |
| Age of Apes | 竞品频道（Tap4fun / AoA）【待验证官方身份】 | https://www.youtube.com/@AgeofApes | YouTube RSS：https://www.youtube.com/feeds/videos.xml?channel_id=UC57guYej8gBkmYPYcnTQVqA | UC57guYej8gBkmYPYcnTQVqA | 2026-08-07 20:00；[Age of Apes - Who Doesn't Love Banana!](https://www.youtube.com/shorts/kxSw0nQV8mA) | K2（watchlist 竞品） | 同上 | 频道名与近条像产品宣传。但本轮打开的 Google Play 页（`com.tap4fun.ape.gplay`）挂的是旧作频道 [Invasion Game](https://www.youtube.com/c/InvasionGameofficial)（channel_id `UCHIju4i-FVD5LyfiZU-5zrw`，最近一条 2021-03-10），**不能据此把 @AgeofApes 写成已证实官方**。 |
| Last War:Survival Game | 竞品频道（First Fun / Last War）【待验证官方身份】 | https://www.youtube.com/@LastWarSurvival | YouTube RSS：https://www.youtube.com/feeds/videos.xml?channel_id=UCHqCw7exz7jGSKF5HSF5OMA | UCHqCw7exz7jGSKF5HSF5OMA | 2026-11-10 18:33；[⚔️ Season 7 Combat Plans 【official】](https://www.youtube.com/shorts/b64I5B-rikc) | K2（头部生存 SLG 竞品） | 同上 | 频道名与产品页名一致，近条标题带 official。但本轮打开的 Google Play 页（`com.fun.lastwar.gp`）和 firstfun.com **都未挂 YouTube 链接**，官方身份待验证。另有多个同名/近名频道，不可混用（见文末）。 |
| Puzzles & Survival | 竞品频道【待验证官方身份】 | https://www.youtube.com/@PuzzlesandSurvival | YouTube RSS：https://www.youtube.com/feeds/videos.xml?channel_id=UCS6qjqRhC12wHQij99dv1dg | UCS6qjqRhC12wHQij99dv1dg | 2026-07-28 11:57；[Official Music Video \| Thrill of LOVE](https://www.youtube.com/watch?v=vd-wZNYtCiQ) | K2（watchlist 竞品） | 同上 | 频道名一致，近条自称 Official。本轮未在商店页核到该 YouTube 链接（watchlist 里此款 GP 链接本就待补，试探包名 `com.gm99.pns` 返回 404）。 |
| Lilith Games | 发行商官方 YouTube | https://www.youtube.com/@LilithGamesOfficial | YouTube RSS：https://www.youtube.com/feeds/videos.xml?channel_id=UCzkA-br3p_FgleCTXmgyv6A | UCzkA-br3p_FgleCTXmgyv6A | 2023-05-10 12:01；[Players Without Borders — Around the World on Lilith Games' 10th Anniversary](https://www.youtube.com/watch?v=hyBXwzE17QE) | K2（Lilith 厂级，久未更新） | 同上 | 频道名与周年片像官方，但**已停更约 3 年**。日常仍应以 RoK / Warpath / AoE Mobile 产品频道为主。`@LilithGames` 已被无关账号占用。 |
| Age of Empires Mobile | Lilith 关联产品官方 YouTube | https://www.youtube.com/@ageofempiresmobile | YouTube RSS：https://www.youtube.com/feeds/videos.xml?channel_id=UCiIuY7RvwmaJKZh0XGkc2sw | UCiIuY7RvwmaJKZh0XGkc2sw | 2026-10-29 19:00；[Age of Empires Mobile \| Game Assets \| Ravenous Pumpkin Citadel Theme & Nightshade Parade Troop Theme](https://www.youtube.com/watch?v=xGAdq11yGA8) | K2（同厂 4X/策略，非 RoK 本体） | 同上 | 本轮打开的 RoK Google Play 页挂出该频道。 |
| Warpath | Lilith 关联产品官方 YouTube | https://www.youtube.com/channel/UCHX2nNL33q24VrJdGFwjTgw | YouTube RSS：https://www.youtube.com/feeds/videos.xml?channel_id=UCHX2nNL33q24VrJdGFwjTgw | UCHX2nNL33q24VrJdGFwjTgw | 2026-11-10 17:03；[Patch Preview Version 14.6 \| New Conquest: Texas, Officer Swap & More!](https://www.youtube.com/watch?v=ucKk1OeqpHc) | K2（同厂战争 SLG） | 同上 | 本轮打开的 RoK Google Play 页挂出该频道；频道现名 Warpath。不在 watchlist 30 款内，作同厂对照。 |

---

## ③ 休闲 / 混合休闲新品与试玩广告相关

| 名称 | 类型 | URL | RSS/抓取方式 | channel_id | 最近更新（Asia/Shanghai） | 相关课题 | 核验时间 | 备注 |
|---|---|---|---|---|---|---|---|---|
| SayGames | 休闲发行商官方 YouTube | https://www.youtube.com/@saygames-official | YouTube RSS：https://www.youtube.com/feeds/videos.xml?channel_id=UCJo0CXvyymBSy-QmsKm5g4w | UCJo0CXvyymBSy-QmsKm5g4w | 2026-10-20 03:00；[Ring Master: Rotate Circles](https://www.youtube.com/watch?v=T9nebR94nsA) | 孵化（混合休闲新品与试玩形态） | 2026-11-13 21:50–22:05 Asia/Shanghai | 本轮新核。`@SayGames` 已被无关账号占用，须用 `@saygames-official`。 |
| Supersonic from Unity | 超休闲/买量发行官方 YouTube | https://www.youtube.com/@SupersonicStudios | YouTube RSS：https://www.youtube.com/feeds/videos.xml?channel_id=UC8GQmIY3Bb4HbFHBbm3z0eA | UC8GQmIY3Bb4HbFHBbm3z0eA | 2026-02-15 19:57；[Supersonic x Girls on Games: Breaking down the success of Pixel Flow](https://www.youtube.com/watch?v=zigq8FrH_nw) | 孵化、NEO（超休闲爆款拆解；近条提到 Pixel Flow） | 同上 | 本轮新核。`@Supersonic` 是无关账号，不可用。近条已逾约 9 个月。 |
| Miniclip | 休闲发行商官方 YouTube | https://www.youtube.com/@Miniclip | YouTube RSS：https://www.youtube.com/feeds/videos.xml?channel_id=UCL9g_Pm-CkwgBfVuPThzIUw | UCL9g_Pm-CkwgBfVuPThzIUw | 2026-06-25 20:59；[Motorsport Manager 2 PC Teaser!](https://www.youtube.com/watch?v=faniqfW6ZAw) | 孵化（休闲/管理新品预告） | 同上 | 本轮新核。近条是端游预告。 |
| Kwalee | 休闲发行商官方 YouTube | https://www.youtube.com/@KwaleeGames | YouTube RSS：https://www.youtube.com/feeds/videos.xml?channel_id=UCXschivfV9P9uoZDBsctxyA | UCXschivfV9P9uoZDBsctxyA | 2024-11-13 17:00；[In Sink \| Official Launch Date Trailer](https://www.youtube.com/watch?v=LIJc5A3c6S0) | 孵化 | 同上 | 本轮新核。**最近一条停在 2024-11**，更新偏慢。`@Kwalee` / `@KwaleeOfficial` 404。 |
| Homa Games | 休闲发行商官方 YouTube | https://www.youtube.com/@HomaGames | YouTube RSS：https://www.youtube.com/feeds/videos.xml?channel_id=UCuJedok6iKCcJGVINI-dUVg | UCuJedok6iKCcJGVINI-dUVg | 2022-07-29 23:00；[Hyper Casual Game Jam Winners! Favourite Prototypes & Prize Announcement](https://www.youtube.com/watch?v=1yAF8VOlxyw) | 孵化（超休闲原型，但已久未更新） | 同上 | 本轮新核。**最近一条停在 2022-07**，不能指望给日报供新片。 |
| Voodoo Games | 休闲发行商官方 YouTube | https://www.youtube.com/channel/UCZess0Iz0brAvpbHq8LZydQ | YouTube RSS：https://www.youtube.com/feeds/videos.xml?channel_id=UCZess0Iz0brAvpbHq8LZydQ | UCZess0Iz0brAvpbHq8LZydQ | 2019-01-10 23:52；[Voodoo: Helix Jump \| 3 Levels in a row!!](https://www.youtube.com/watch?v=covIG1Zr43c) | 孵化（理论上的超休闲官方，但已停更） | 同上 | 本轮按 channel_id 核到频道名 Voodoo Games 且 RSS 可读。**最近一条停在 2019-01**。`@Voodoo` 404，`@VoodooGames` 是 2012 年音乐账号，不可用。 |
| Google Play | 商店官方 YouTube（新品与功能预告） | https://www.youtube.com/@GooglePlay | YouTube RSS：https://www.youtube.com/feeds/videos.xml?channel_id=UCrRK02_CbvPEPrDYMQ1l49w | UCrRK02_CbvPEPrDYMQ1l49w | 2026-11-12 03:44；[Take your game from screen to screen](https://www.youtube.com/watch?v=54OV9gzx-jA) | 孵化、K2（商店官方里偶尔有新游/试玩向内容） | 同上 | 本轮新核。频道很杂，日报必须再筛游戏预告/试玩，不能整频道照收。 |

---

## ④ Steam 预告类

| 名称 | 类型 | URL | RSS/抓取方式 | channel_id | 最近更新（Asia/Shanghai） | 相关课题 | 核验时间 | 备注 |
|---|---|---|---|---|---|---|---|---|
| Steam | Steam 官方 YouTube | https://www.youtube.com/@Steam | YouTube RSS：https://www.youtube.com/feeds/videos.xml?channel_id=UChmZ6QbxgHlmX3ISIHxIpQQ | UChmZ6QbxgHlmX3ISIHxIpQQ | 2026-10-27 01:08；[Steam Scream V   2026 Trailer](https://www.youtube.com/watch?v=p8Ycromg5pc) | 孵化（Steam 预告与活动片，筛选放置/经营/策略） | 2026-11-13 21:50–22:05 Asia/Shanghai | 本轮新核。`@SteamOfficial` 存在但 RSS 无条目，不用那个号。`@valvesoftware` 404。 |
| IGN | 预告/实机新闻 YouTube | https://www.youtube.com/@IGN | YouTube RSS：https://www.youtube.com/feeds/videos.xml?channel_id=UCKy1dAqELo0zrOtPkf0eTMw | UCKy1dAqELo0zrOtPkf0eTMw | 2026-11-13 20:47；[Metaphor: ReFantazio - Official Villain Trailer](https://www.youtube.com/watch?v=GTjZcAroZZA) | 孵化、K2（预告为主，需筛选与策略/生存/经营相关的） | 同上 | 本轮新核。量大，必须按课题筛。 |
| GameTrailers | 预告合集 YouTube | https://www.youtube.com/@GameTrailers | YouTube RSS：https://www.youtube.com/feeds/videos.xml?channel_id=UCJx5KP-pCUmL9eZUv-mIcNw | UCJx5KP-pCUmL9eZUv-mIcNw | 2026-11-13 20:47；[Metaphor: ReFantazio - Official Villain Trailer](https://www.youtube.com/watch?v=7cZ1117WaRc) | 孵化、K2（预告） | 同上 | 本轮新核。与 IGN 近条标题相同、发布时间接近，但是**不同** video id，当作独立频道。 |
| GameSpot | 预告/新闻 YouTube | https://www.youtube.com/@GameSpot | YouTube RSS：https://www.youtube.com/feeds/videos.xml?channel_id=UCbu2SsF-Or3Rsn3NxqODImw | UCbu2SsF-Or3Rsn3NxqODImw | 2026-11-13 06:00；[Grand Theft Auto VI (GTA 6) Everything To Know](https://www.youtube.com/watch?v=aMlb_46db8o) | 孵化（预告/新闻，需强筛选） | 同上 | 本轮新核。 |
| PC Gamer | PC / Steam 新闻 YouTube | https://www.youtube.com/@PCGamer | YouTube RSS：https://www.youtube.com/feeds/videos.xml?channel_id=UCgaPRP68bbyHnfkPhWWBrNw | UCgaPRP68bbyHnfkPhWWBrNw | 2026-11-13 08:30；[Ejector seats in GTA? You must be joking \| Modding GTA 5 into GTA 6](https://www.youtube.com/shorts/2hy8VH6Sqow) | 孵化（需强筛选） | 同上 | 本轮新核。近条与课题无关，频道仍可作为 Steam/PC 预告扫描源。 |
| Splattercatgaming | Steam 独立/生存首玩 YouTube | https://www.youtube.com/@SplattercatGaming | YouTube RSS：https://www.youtube.com/feeds/videos.xml?channel_id=UC8nZUXCwCTffxthKLtOp6ng | UC8nZUXCwCTffxthKLtOp6ng | 2026-11-13 03:20；[A New Wild West Wilderness Survival Sandbox With Potential! - Westlanders](https://www.youtube.com/watch?v=IPSvz186MHU) | 孵化（Steam 生存/沙盒原型） | 同上 | 已见于 creator_sources_v1（P1）。更新活跃。 |
| Retromation | Steam 策略/城建/肉鸽试玩 YouTube | https://www.youtube.com/@Retromation | YouTube RSS：https://www.youtube.com/feeds/videos.xml?channel_id=UC4Xj6emHTXnKHUq8btUuN6A | UC4Xj6emHTXnKHUq8btUuN6A | 2026-11-13 00:00；[Put Together Ripped Up Cards for Broken Combos \| Near Mint](https://www.youtube.com/watch?v=RDk5AQWCkvk) | 孵化（Steam 策略/肉鸽） | 同上 | 已见于 creator_sources_v1（P1）。 |
| Wanderbots | Steam 独立/策略/类幸存者试玩 YouTube | https://www.youtube.com/@Wanderbots | YouTube RSS：https://www.youtube.com/feeds/videos.xml?channel_id=UC2wac-sRkNMPSFEnaOHCL3g | UC2wac-sRkNMPSFEnaOHCL3g | 2026-11-13 05:17；[2025's BEST ROGUELITE Just Got A HUGE DLC! - BALL x PIT](https://www.youtube.com/watch?v=JYMPPN4ALGM) | 孵化 | 同上 | 已见于 creator_sources_v1（P1）。 |
| Nookrium | Steam 独立/城建/新品节 Demo 试玩 YouTube | https://www.youtube.com/@Nookrium | YouTube RSS：https://www.youtube.com/feeds/videos.xml?channel_id=UCwX8RD5ivBjTm1QHIv7fm_Q | UCwX8RD5ivBjTm1QHIv7fm_Q | 2026-11-13 05:49；[Ancient City-Building - Theos: Cities of Myth #sponsored #citybuilder](https://www.youtube.com/shorts/mJNcmhWbITY) | 孵化、K2（城建原型） | 同上 | 已见于 creator_sources_v1（P1）。 |
| Steam Next Fest | Steam 官方新品节公开页 | https://store.steampowered.com/sale/nextfest | 公开页抓取（免登录可看页头；参与活动或愿望单才要登录） | — | 本机打开时页题为「Steam Next Fest: February 2027 Edition - Coming Soon」（下届尚未开始） | 孵化（Demo/预告集中窗口，活动期才有新片） | 同上 | HTTP 200。不是 YouTube 频道。2026-11-13 这一天只有「2027 年 2 月将举办」的预告页，**当前没有可扫的 Demo 列表**。页头有 Steam Sign in，属站点通用导航，打开该预告页本身未要求登录。 |

---

## ⑤ 公开广告库入口

| 名称 | 类型 | URL | RSS/抓取方式 | channel_id | 最近更新 | 相关课题 | 核验时间 | 是否需登录 / 核验结论 |
|---|---|---|---|---|---|---|---|---|
| Google Ads Transparency Center | 公开广告库 | https://adstransparency.google.com/ | 公开页抓取；无 RSS。能抓到带视频的在投素材再进日报 | — | 本机 2026-11-13 打开落地页，HTTP 200，页面含 “Ads Transparency” | K2 / 孵化（在投资材与试玩广告） | 2026-11-13 21:50–22:05 Asia/Shanghai | **已核验打开落地页。** 页头有 Google 账号「Sign in」按钮（`accounts.google.com/ServiceLogin?continue=https://adstransparency.google.com/`），属站点通用导航；本轮在未登录状态下已拉到完整落地页。具体检索、按广告主筛游戏素材是否还要登录，待浏览器再走一遍，本清单不声称已经完成检索。 |
| Meta Ad Library | 公开广告库 | https://www.facebook.com/ads/library | 公开页抓取；无 RSS | — | 未读到 | K2 / 孵化（在投资材） | 同上 | **未核验/缺口。** 本机多次 `curl` 均 HTTP 403，只返回标题为 Ad Library 的短页（481 字节），未能打开检索界面。是否必须 Facebook 登录、以及浏览器能否免登录搜索，本轮都没有验证，不编造。 |
| TikTok Commercial Content Library | 公开广告库 | https://library.tiktok.com/ads | 公开页抓取；无 RSS。页面为前端渲染 | — | 落地页 HTTP 200，但可见正文几乎为空，检索结果未读到 | 孵化 / K2（短视频在投资材） | 同上 | **部分核验/缺口。** 入口能通，但本机看不到检索结果，也无法判断检索是否必须登录（HTML 里有登录静态资源，不足以下结论）。待浏览器核验。 |

---

## 未核验 / 明显缺口

下列不计入上面的 39。采集时不要把缺口源写成已有更新。

1. **专门做手游试玩广告 / SLG 买量素材合集的频道**：按 `@PlayableAds`、`@MobileGameAds`、`@BestPlayableAds`、`@PlayableFactory`、`@LunaPlayable` 等去核，结果是无关账号、feed 为空或 404。与 `creator_sources_v1` 同一缺口，本轮仍未补上。日报若要收试玩广告，现阶段更应走 Google Ads Transparency（已能打开落地页）和（待浏览器核验的）Meta / TikTok 广告库，而不是指望某个合集频道。
2. **Kingshot 官方频道**：`https://www.youtube.com/@KingshotOfficial` 存在，频道名 Kingshot，channel_id `UCYSPQ7MYC-WZeVewg4OgA3g`，但 RSS feed **没有条目**，最近视频未核到。Century Games 的 Kingshot 商店页本轮也未挂独立 YouTube（页上出现的是 WOS 官方和一条已 404 的 Livetopia 链接）。**标缺口。**
3. **Century Games 公司频道**：`https://www.youtube.com/c/CenturyGames` 与 `@CenturyGames` 指向 `UCBxLlm9ud171iSX0pkhlEjg`，最近一条是 2016-02-24 的无关内容（标题 PORNAKE VREA FF），**不能当作点点官方**。centurygames.com 本轮也未提取到可用的官方 YouTube。WOS 请用上面已证实的产品频道。
4. **First Fun / 37GAMES / IGG / Evony / Last Z / War Day / Lordrush / Goodgame Studios 官方频道**：本轮按常见 handle 去核，多为 404、feed 为空，或同名占用（见下）。这些 watchlist 竞品的官方视频源仍缺。
5. **CrazyLabs、Habby、Lion Studios 官方频道**：handle 404 或被无关账号占用，未核到可用官方源。
6. **Pocket Gamer 实玩频道**：`@PocketGamer` 实际是 2008 年停更的无关账号 Laihen，不是 Pocket Gamer。未找到可用的实玩向官方频道；只有上面的 PocketGamerbiz 行业会谈频道。
7. **Meta Ad Library、TikTok 广告库检索**：见⑤。另：UX Insights 站、Bilibili 手游实玩 UP 主本清单未做新核（creator_sources_v1 已记 B 站风控与 UX 站 SSO 问题）。

## 同名占用或易误用（不要当官方源）

本轮实际打开后确认**不是**目标主体，或不能当官方。以后扩源时不要直接采这些 URL：

| 试过的 URL | 实际读到 | 结论 |
|---|---|---|
| https://www.youtube.com/@PocketGamer | 频道名 Laihen，最近一条 2008-06-17 | 占用，不是 Pocket Gamer |
| https://www.youtube.com/@CenturyGames 与 /c/CenturyGames | 最近一条 2016 无关内容 | 不能当点点官方 |
| https://www.youtube.com/@Kingshot | 频道名 Brandon，feed 空 | 占用 |
| https://www.youtube.com/@FirstFun、@FUNFLY | 2013 旧机评 / 与游戏无关的 “Iman” | 占用，不是 First Fun |
| https://www.youtube.com/@LilithGames、@Lilith | 2011 无关片 / 美发账号 | 占用 |
| https://www.youtube.com/@37Games、@37GAMES | 俄语个人账号 | 占用 |
| https://www.youtube.com/@IGG、@IGGCOM、@IGGOfficial | 个人空频、不明站点或 2011 年旧片 | 不能当 IGG 现行官方 |
| https://www.youtube.com/@VoodooGames、@SayGames、@Supersonic、@Habby、@CrazyLabs | 音乐/个人/日常/硬件等内容 | 占用或主体对不上 |
| https://www.youtube.com/@LastWarOfficial 等近名频道、https://www.youtube.com/channel/UCEcbaGphPJByhn9SIQovuBA | 名称接近 Last War，但商店/官网未挂；后者近条是 ads vs gameplay 剪辑 | 未证实官方，不要和 `@LastWarSurvival` 混用 |
| https://www.youtube.com/@FunplusOfficial | 近条为无关 shorts | 不是 FunPlus 公司频道 |
| https://www.youtube.com/@Lordrush | 2006 年个人演唱 | 占用 |
| https://www.youtube.com/@Goodgame | 近条为暗黑类内容，不是 Goodgame Studios | 占用 |

## 使用注意（给 11-16 日报）

- 已核验「频道存在且能读到近条」≠ 近条一定能当日报「可参考视频原型」。Steam/IGN 等综合频道必须再按放置、经营、策略、生存、试玩广告来筛，并核验单条链接能打开。
- TouchArcade、Homa Games、Voodoo Games、Lilith Games 公司频道、Kwalee 已久未更新，保留是为了避免以后重复误核，不应当作日更来源。
- 本清单只解决「去哪找、这些源是否真实存在」。是否写入 `sources.yaml` 仍由 Jarvis 定。
