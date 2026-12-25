# 信息源完整清单 · CREATIVE_VALUE_REVIEW_20261214

生成：2026-12-14 Asia/Shanghai（Jarvis 打包给 Codex 评审用）
范围：FunPlus 业务侧（K1/K2/孵化）；不含个人选题台/副业。

## 计数摘要

- 采集源类：**22**
- 视频原型频道/公开页：**52**
- 创作者清单：**42**
- 竞品观察名单：**41**
- 说明：创作者与视频源有重叠；按出处文件分别列出。

## A. 采集源类

| 名称 | 类型 | 状态 | 用途 | 出处 |
|---|---|---|---|---|
| video_sources pointer | 清单指针 | 在用 | 日报主扫清单指向 video_sources_v1.md | SLG_INTEL/config/sources.yaml |
| competitor_watchlist_v1 | 竞品观察名单 | 在用 | 竞品/对照名单 | AI_APP_LANDSCAPE/competitor_watchlist_v1.csv |
| creator_sources_v1 | 创作者清单 | 在用(P0免登录档) | 创作者频道；采集优先视频 | AI_APP_LANDSCAPE/creator_sources_v1.csv |
| video_prototype | 采集源类 | 试用 | 日报主源。清单见上方 video_sources。要可点开的视频或试玩，每条必须带链接并核验能打开。只把近 90 天有更新的源当日常扫描；久未更新的保留在清单里防重复误核，不作日更。Steam/IGN 等综合频道必须再按放置/经营/策略/生存/试玩广告筛。Last War、Age of Apes、Puzzles & Survival 可收视频但不得写成官方。Deconstructor of Fun 仍在 creators_disabled，不拿来凑视频原型条数。新频道须核真实存在，不编。 | SLG_INTEL/config/sources.yaml |
| creator_play | 采集源类 | 试用 | YouTube RSS / X / 已核频道；优先收带视频的新玩法和素材钩子，不把纯文字行业通稿凑进日报。Bilibili P0 能公开读就读。 | SLG_INTEL/config/sources.yaml |
| store_public | 采集源类 | 试用 | 日报只收商店预告片或能当灵感的新玩法展示；版本号/活动变更攒到周一周报，按公司与产品归类。 | SLG_INTEL/config/sources.yaml |
| steam_public | 采集源类 | 试用 | 公开页预告与实玩，聚焦放置/经营/策略/可迁到孵化或 K2 的玩法；读不到就标缺口，不编。Steam Next Fest 当前只有 2027-02 预告页、没有可扫 Demo 列表，在开展前不要当日常源。 | SLG_INTEL/config/sources.yaml |
| sensortower_public | 采集源类 | 试用 | 公开博客/榜单；结论进周报。若有可看的素材或试玩案例，可单条进日报。 | SLG_INTEL/config/sources.yaml |
| x_public | 采集源类 | 试用 | 账号清单仍待补；有可看视频或素材再进日报。 | SLG_INTEL/config/sources.yaml |
| industry_news | 采集源类 | 试用 | RSS 列表待补，不编；纯通稿不进日报。 | SLG_INTEL/config/sources.yaml |
| github | 采集源类 | 停用 | GitHub 宽搜停用（POSITIONING_v1 A） | SLG_INTEL/config/sources.yaml |
| feishu_internal | 采集源类 | 试用 | 只读已有定期材料；飞书结论进周报引用，不重抓。群名未齐的维持缺口。 | SLG_INTEL/config/sources.yaml |
| datalens_creative | 采集源类 | 试用 | 每周；周报引用结论。 | SLG_INTEL/config/sources.yaml |
| ad_library_public | 采集源类 | 试用 | 能抓到带视频的在投素材就进日报；抓不了改手动并标缺口，不编。飞书已有的周盘点只引用不重抓。试玩广告合集频道仍缺，优先走 Google Ads Transparency 落地页（已能打开）；Meta Ad Library 本机 403、TikTok 广告库检索未读到，先标缺口。 | SLG_INTEL/config/sources.yaml |
| TapTap 安卓预约榜 | 创作者(disabled) | 停用 | https://www.taptap.cn/top/reserve | SLG_INTEL/config/sources.yaml#creators_disabled |
| Apk Gaming | 创作者(disabled) | 停用 | YouTube UCkeDo2NpXfi-PW3Kw2O745w | SLG_INTEL/config/sources.yaml#creators_disabled |
| Deconstructor of Fun | 创作者(disabled) | 停用 | YouTube UCbJdp9rI3sDhVzKKZkWDZuw | SLG_INTEL/config/sources.yaml#creators_disabled |
| adclaw-cli sensortower | 采集源类(P1) | 未开/停用 | P1 未开；付费 Sensor Tower | SLG_INTEL/config/sources.yaml 注释 |
| 小红书 | 采集源类(P1) | 未开/停用 | P1 未开 | SLG_INTEL/config/sources.yaml 注释 |
| UX Insights | 采集源类(P1) | 未开/停用 | P1 未开 | SLG_INTEL/config/sources.yaml 注释 |
| agg / AppGrowing AGG CLI | 采集源类(P1) | 未开/停用 | P1 未开；须浩洋同意后访问 Mac | SLG_INTEL/config/sources.yaml 注释 |
| own_perf | 采集源类(P1) | 未开/停用 | P1 未开；自有投放表现 | SLG_INTEL/config/sources.yaml 注释 |

## B. 视频原型清单

| 名称 | 类型 | 状态 | 分区 | URL | 出处 |
|---|---|---|---|---|---|
| GamingonPhone | 手游新闻/评测/活动 YouTube | 已核验(在清单) | ① SLG / 4X / 生存手游实玩与评测 | https://www.youtube.com/@GamingonPhone | SLG_INTEL/config/video_sources_v1.md |
| Deconstructor of Fun | 手游商业化/品类拆解 YouTube | 已核验(在清单) | ① SLG / 4X / 生存手游实玩与评测 | https://www.youtube.com/@DeconstructorofFun | SLG_INTEL/config/video_sources_v1.md |
| Liftoff Mobile | 移动广告/买量与 GameRefinery 行业 YouTube | 已核验(在清单) | ① SLG / 4X / 生存手游实玩与评测 | https://www.youtube.com/@LiftoffMobile | SLG_INTEL/config/video_sources_v1.md |
| quill18 | 4X / 大战略实况 YouTube | 已核验(在清单) | ① SLG / 4X / 生存手游实玩与评测 | https://www.youtube.com/@quill18 | SLG_INTEL/config/video_sources_v1.md |
| Sensor Tower | 行业数据官方 YouTube | 已核验(在清单) | ① SLG / 4X / 生存手游实玩与评测 | https://www.youtube.com/@SensorTower | SLG_INTEL/config/video_sources_v1.md |
| PartyElite | 策略 / 模拟 / 城建选品 YouTube | 已核验(在清单) | ① SLG / 4X / 生存手游实玩与评测 | https://www.youtube.com/@PartyElite | SLG_INTEL/config/video_sources_v1.md |
| DasTactic | 策略游戏实况与对谈 YouTube | 已核验(在清单) | ① SLG / 4X / 生存手游实玩与评测 | https://www.youtube.com/@DasTactic | SLG_INTEL/config/video_sources_v1.md |
| TouchArcade | iOS/Android 上手评测 YouTube | 已核验(在清单) | ① SLG / 4X / 生存手游实玩与评测 | https://www.youtube.com/@toucharcade | SLG_INTEL/config/video_sources_v1.md |
| PocketGamerbiz | 手游行业会谈 YouTube | 已核验(在清单) | ① SLG / 4X / 生存手游实玩与评测 | https://www.youtube.com/@PocketGamerBiz | SLG_INTEL/config/video_sources_v1.md |
| Whiteout Survival | 竞品官方 YouTube（Century Games / WOS） | 已核验(在清单) | ② 发行商 / 竞品官方 YouTube | https://www.youtube.com/@WhiteoutSurvivalOfficial | SLG_INTEL/config/video_sources_v1.md |
| Rise of Kingdoms | 竞品官方 YouTube（Lilith / RoK） | 已核验(在清单) | ② 发行商 / 竞品官方 YouTube | https://www.youtube.com/@RiseofKingdoms | SLG_INTEL/config/video_sources_v1.md |
| Call of Dragons | 竞品官方 YouTube（Farlight / CoD） | 已核验(在清单) | ② 发行商 / 竞品官方 YouTube | https://www.youtube.com/channel/UCMTqr8lzoTFO_NtPURyPThw | SLG_INTEL/config/video_sources_v1.md |
| State of Survival | FunPlus 产品官方 YouTube | 已核验(在清单) | ② 发行商 / 竞品官方 YouTube | https://www.youtube.com/@StateofSurvivalOfficial | SLG_INTEL/config/video_sources_v1.md |
| Tiles Survive! | FunPlus 产品官方 YouTube | 已核验(在清单) | ② 发行商 / 竞品官方 YouTube | https://www.youtube.com/@TilesSurvive | SLG_INTEL/config/video_sources_v1.md |
| FunPlus | 公司官方 YouTube | 已核验(在清单) | ② 发行商 / 竞品官方 YouTube | https://www.youtube.com/user/FunPlusChannel | SLG_INTEL/config/video_sources_v1.md |
| Age of Apes | 竞品频道（Tap4fun / AoA）【待验证官方身份】 | 已核验(在清单) | ② 发行商 / 竞品官方 YouTube | https://www.youtube.com/@AgeofApes | SLG_INTEL/config/video_sources_v1.md |
| Last War:Survival Game | 竞品频道（First Fun / Last War）【待验证官方身份】 | 已核验(在清单) | ② 发行商 / 竞品官方 YouTube | https://www.youtube.com/@LastWarSurvival | SLG_INTEL/config/video_sources_v1.md |
| Puzzles & Survival | 竞品频道【待验证官方身份】 | 已核验(在清单) | ② 发行商 / 竞品官方 YouTube | https://www.youtube.com/@PuzzlesandSurvival | SLG_INTEL/config/video_sources_v1.md |
| Lilith Games | 发行商官方 YouTube | 已核验(在清单) | ② 发行商 / 竞品官方 YouTube | https://www.youtube.com/@LilithGamesOfficial | SLG_INTEL/config/video_sources_v1.md |
| Age of Empires Mobile | Lilith 关联产品官方 YouTube | 已核验(在清单) | ② 发行商 / 竞品官方 YouTube | https://www.youtube.com/@ageofempiresmobile | SLG_INTEL/config/video_sources_v1.md |
| Warpath | Lilith 关联产品官方 YouTube | 已核验(在清单) | ② 发行商 / 竞品官方 YouTube | https://www.youtube.com/channel/UCHX2nNL33q24VrJdGFwjTgw | SLG_INTEL/config/video_sources_v1.md |
| SayGames | 休闲发行商官方 YouTube | 已核验(在清单) | ③ 休闲 / 混合休闲新品与试玩广告相关 | https://www.youtube.com/@saygames-official | SLG_INTEL/config/video_sources_v1.md |
| Supersonic from Unity | 超休闲/买量发行官方 YouTube | 已核验(在清单) | ③ 休闲 / 混合休闲新品与试玩广告相关 | https://www.youtube.com/@SupersonicStudios | SLG_INTEL/config/video_sources_v1.md |
| Miniclip | 休闲发行商官方 YouTube | 已核验(在清单) | ③ 休闲 / 混合休闲新品与试玩广告相关 | https://www.youtube.com/@Miniclip | SLG_INTEL/config/video_sources_v1.md |
| Kwalee | 休闲发行商官方 YouTube | 已核验(在清单) | ③ 休闲 / 混合休闲新品与试玩广告相关 | https://www.youtube.com/@KwaleeGames | SLG_INTEL/config/video_sources_v1.md |
| Homa Games | 休闲发行商官方 YouTube | 已核验(在清单) | ③ 休闲 / 混合休闲新品与试玩广告相关 | https://www.youtube.com/@HomaGames | SLG_INTEL/config/video_sources_v1.md |
| Voodoo Games | 休闲发行商官方 YouTube | 已核验(在清单) | ③ 休闲 / 混合休闲新品与试玩广告相关 | https://www.youtube.com/channel/UCZess0Iz0brAvpbHq8LZydQ | SLG_INTEL/config/video_sources_v1.md |
| Google Play | 商店官方 YouTube（新品与功能预告） | 已核验(在清单) | ③ 休闲 / 混合休闲新品与试玩广告相关 | https://www.youtube.com/@GooglePlay | SLG_INTEL/config/video_sources_v1.md |
| Steam | Steam 官方 YouTube | 已核验(在清单) | ④ Steam 预告类 | https://www.youtube.com/@Steam | SLG_INTEL/config/video_sources_v1.md |
| IGN | 预告/实机新闻 YouTube | 已核验(在清单) | ④ Steam 预告类 | https://www.youtube.com/@IGN | SLG_INTEL/config/video_sources_v1.md |
| GameTrailers | 预告合集 YouTube | 已核验(在清单) | ④ Steam 预告类 | https://www.youtube.com/@GameTrailers | SLG_INTEL/config/video_sources_v1.md |
| GameSpot | 预告/新闻 YouTube | 已核验(在清单) | ④ Steam 预告类 | https://www.youtube.com/@GameSpot | SLG_INTEL/config/video_sources_v1.md |
| PC Gamer | PC / Steam 新闻 YouTube | 已核验(在清单) | ④ Steam 预告类 | https://www.youtube.com/@PCGamer | SLG_INTEL/config/video_sources_v1.md |
| Splattercatgaming | Steam 独立/生存首玩 YouTube | 已核验(在清单) | ④ Steam 预告类 | https://www.youtube.com/@SplattercatGaming | SLG_INTEL/config/video_sources_v1.md |
| Retromation | Steam 策略/城建/肉鸽试玩 YouTube | 已核验(在清单) | ④ Steam 预告类 | https://www.youtube.com/@Retromation | SLG_INTEL/config/video_sources_v1.md |
| Wanderbots | Steam 独立/策略/类幸存者试玩 YouTube | 已核验(在清单) | ④ Steam 预告类 | https://www.youtube.com/@Wanderbots | SLG_INTEL/config/video_sources_v1.md |
| Nookrium | Steam 独立/城建/新品节 Demo 试玩 YouTube | 已核验(在清单) | ④ Steam 预告类 | https://www.youtube.com/@Nookrium | SLG_INTEL/config/video_sources_v1.md |
| Steam Next Fest | Steam 官方新品节公开页 | 已核验(在清单) | ④ Steam 预告类 | https://store.steampowered.com/sale/nextfest | SLG_INTEL/config/video_sources_v1.md |
| Google Ads Transparency Center | 公开广告库 | 已核验(在清单) | ⑤ 公开广告库入口 | https://adstransparency.google.com/ | SLG_INTEL/config/video_sources_v1.md |
| Meta Ad Library | 公开广告库 | 已核验(在清单) | ⑤ 公开广告库入口 | https://www.facebook.com/ads/library | SLG_INTEL/config/video_sources_v1.md |
| TikTok Commercial Content Library | 公开广告库 | 已核验(在清单) | ⑤ 公开广告库入口 | https://library.tiktok.com/ads | SLG_INTEL/config/video_sources_v1.md |
| https://www.youtube.com/@PocketGamer | 频道名 Laihen，最近一条 2008-06-17 | 已核验(在清单) | 同名占用或易误用（不要当官方源） | 占用，不是 Pocket Gamer | SLG_INTEL/config/video_sources_v1.md |
| https://www.youtube.com/@CenturyGames 与 /c/CenturyGames | 最近一条 2016 无关内容 | 已核验(在清单) | 同名占用或易误用（不要当官方源） | 不能当点点官方 | SLG_INTEL/config/video_sources_v1.md |
| https://www.youtube.com/@Kingshot | 频道名 Brandon，feed 空 | 已核验(在清单) | 同名占用或易误用（不要当官方源） | 占用 | SLG_INTEL/config/video_sources_v1.md |
| https://www.youtube.com/@FirstFun、@FUNFLY | 2013 旧机评 / 与游戏无关的 “Iman” | 已核验(在清单) | 同名占用或易误用（不要当官方源） | 占用，不是 First Fun | SLG_INTEL/config/video_sources_v1.md |
| https://www.youtube.com/@LilithGames、@Lilith | 2011 无关片 / 美发账号 | 已核验(在清单) | 同名占用或易误用（不要当官方源） | 占用 | SLG_INTEL/config/video_sources_v1.md |
| https://www.youtube.com/@37Games、@37GAMES | 俄语个人账号 | 已核验(在清单) | 同名占用或易误用（不要当官方源） | 占用 | SLG_INTEL/config/video_sources_v1.md |
| https://www.youtube.com/@IGG、@IGGCOM、@IGGOfficial | 个人空频、不明站点或 2011 年旧片 | 已核验(在清单) | 同名占用或易误用（不要当官方源） | 不能当 IGG 现行官方 | SLG_INTEL/config/video_sources_v1.md |
| https://www.youtube.com/@VoodooGames、@SayGames、@Supersonic、@Habby、@CrazyLabs | 音乐/个人/日常/硬件等内容 | 已核验(在清单) | 同名占用或易误用（不要当官方源） | 占用或主体对不上 | SLG_INTEL/config/video_sources_v1.md |
| https://www.youtube.com/@FunplusOfficial | 近条为无关 shorts | 已核验(在清单) | 同名占用或易误用（不要当官方源） | 不是 FunPlus 公司频道 | SLG_INTEL/config/video_sources_v1.md |
| https://www.youtube.com/@Lordrush | 2006 年个人演唱 | 已核验(在清单) | 同名占用或易误用（不要当官方源） | 占用 | SLG_INTEL/config/video_sources_v1.md |
| https://www.youtube.com/@Goodgame | 近条为暗黑类内容，不是 Goodgame Studios | 已核验(在清单) | 同名占用或易误用（不要当官方源） | 占用 | SLG_INTEL/config/video_sources_v1.md |

## C. 创作者清单

| 平台 | 名称 | 优先级 | 核验状态 | 覆盖内容 | URL | 出处 |
|---|---|---|---|---|---|---|
| YouTube | TouchArcade | P0 | 已直连核验（curl 频道页） | iOS/Android 新手游评测、上手试玩 | https://www.youtube.com/@toucharcade | AI_APP_LANDSCAPE/creator_sources_v1.csv |
| YouTube | DroidCrunch | P0 | 已直连核验（curl 频道页） | Android 新手游盘点/Top 榜单 | https://www.youtube.com/@Droidcrunch | AI_APP_LANDSCAPE/creator_sources_v1.csv |
| YouTube | Apk Gaming | P0 | 已直连核验（curl 频道页） | 新手游上线/测试版试玩合集 | https://www.youtube.com/@ApkGaming | AI_APP_LANDSCAPE/creator_sources_v1.csv |
| YouTube | Deconstructor of Fun | P0 | 已直连核验（curl 频道页） | 手游商业化/LiveOps/品类拆解（含 SLG/4X） | https://www.youtube.com/@DeconstructorofFun | AI_APP_LANDSCAPE/creator_sources_v1.csv |
| YouTube | Liftoff Mobile | P0 | 已直连核验（curl 频道页） | 移动广告/买量创意与行业报告（GameRefinery 母公司） | https://www.youtube.com/@LiftoffMobile | AI_APP_LANDSCAPE/creator_sources_v1.csv |
| YouTube | Splattercatgaming | P1 | 已直连核验（curl 频道页） | Steam 独立/策略新游首玩，"Indie Game Spotlight" | https://www.youtube.com/@SplattercatGaming | AI_APP_LANDSCAPE/creator_sources_v1.csv |
| YouTube | Retromation | P1 | 已直连核验（curl 频道页） | Steam 策略/城建/肉鸽新游与 Demo | https://www.youtube.com/@Retromation | AI_APP_LANDSCAPE/creator_sources_v1.csv |
| YouTube | Wanderbots | P1 | 已直连核验（curl 频道页） | Steam 独立/策略/类幸存者新游试玩 | https://www.youtube.com/@Wanderbots | AI_APP_LANDSCAPE/creator_sources_v1.csv |
| YouTube | Nookrium | P1 | 已直连核验（curl 频道页） | Steam 独立新游、新品节 Demo 试玩 | https://www.youtube.com/@Nookrium | AI_APP_LANDSCAPE/creator_sources_v1.csv |
| YouTube | Aliensrock | P1 | 已直连核验（curl 频道页） | 独立解谜/策略/肉鸽新游 | https://www.youtube.com/@Aliensrock | AI_APP_LANDSCAPE/creator_sources_v1.csv |
| YouTube | quill18 | P1 | 已直连核验（curl 频道页） | 4X/大战略/策略游戏实况与首玩 | https://www.youtube.com/@quill18 | AI_APP_LANDSCAPE/creator_sources_v1.csv |
| Twitch | SplattercatGaming | P1 | 已核验（账号存在+粉丝数） | 独立/策略新游直播首玩 | https://www.twitch.tv/splattercatgaming | AI_APP_LANDSCAPE/creator_sources_v1.csv |
| Twitch | Retromation | P1 | 已核验（账号存在+粉丝数） | 策略/城建新游直播 | https://www.twitch.tv/retromation | AI_APP_LANDSCAPE/creator_sources_v1.csv |
| Twitch | aliensrock | P1 | 已核验（账号存在+粉丝数） | 独立/解谜新游直播 | https://www.twitch.tv/aliensrock | AI_APP_LANDSCAPE/creator_sources_v1.csv |
| Twitch | Olexa | P1 | 已核验（账号存在+粉丝数） | Steam 独立/策略新游直播首玩 | https://www.twitch.tv/olexa | AI_APP_LANDSCAPE/creator_sources_v1.csv |
| TikTok | hearthside | P1 | 未直连核验（搜索结果显示确切 handle） | 手游/独立游戏短评（如 Mini Metro） | https://www.tiktok.com/@hearthsidegames | AI_APP_LANDSCAPE/creator_sources_v1.csv |
| TikTok | Game Này Hay Nha!!! | P1 | 未直连核验（搜索结果显示确切 handle） | 新手游短评（越南语） | https://www.tiktok.com/@gamemobilehay.com | AI_APP_LANDSCAPE/creator_sources_v1.csv |
| TikTok | cozyarigames | P1 | 未直连核验（搜索结果显示确切 handle） | Steam 独立/休闲经营新游短视频 | https://www.tiktok.com/@cozyarigames | AI_APP_LANDSCAPE/creator_sources_v1.csv |
| Reddit | r/iosgaming | P0 | 未直连核验（reddit 对本机 403；搜索结果确认） | iOS 新游推荐/上线讨论 | https://www.reddit.com/r/iosgaming/ | AI_APP_LANDSCAPE/creator_sources_v1.csv |
| Reddit | r/AndroidGaming | P0 | 未直连核验（reddit 对本机 403；搜索结果确认） | Android 新游推荐/上线讨论 | https://www.reddit.com/r/AndroidGaming/ | AI_APP_LANDSCAPE/creator_sources_v1.csv |
| Reddit | r/incremental_games | P1 | 未直连核验（reddit 对本机 403；搜索结果确认） | 放置/增量游戏新作、开发者反馈 | https://www.reddit.com/r/incremental_games/ | AI_APP_LANDSCAPE/creator_sources_v1.csv |
| Reddit | r/4Xgaming | P1 | 未直连核验（reddit 对本机 403；搜索结果确认） | 4X 策略游戏新作讨论 | https://www.reddit.com/r/4Xgaming/ | AI_APP_LANDSCAPE/creator_sources_v1.csv |
| Reddit | r/StrategyGames | P1 | 未直连核验（reddit 对本机 403；搜索结果确认） | 策略游戏新作/推荐 | https://www.reddit.com/r/StrategyGames/ | AI_APP_LANDSCAPE/creator_sources_v1.csv |
| X | Pocket Gamer | P0 | 已核验（X user lookup） | 手游新闻/评测/新游上线 | https://x.com/PocketGamer | AI_APP_LANDSCAPE/creator_sources_v1.csv |
| X | TouchArcade | P0 | 已核验（X user lookup） | 手游新闻/评测 | https://x.com/toucharcade | AI_APP_LANDSCAPE/creator_sources_v1.csv |
| X | Pocket Tactics | P1 | 已核验（X user lookup） | 手游/策略新闻与攻略 | https://x.com/PocketTactics | AI_APP_LANDSCAPE/creator_sources_v1.csv |
| X | mobilegamer.biz | P0 | 已核验（X user lookup） | 手游行业新闻（发行/买量/榜单） | https://x.com/mobilegamerbiz | AI_APP_LANDSCAPE/creator_sources_v1.csv |
| X | Sensor Tower | P0 | 已核验（X user lookup） | 手游下载/收入/广告投放数据洞察 | https://x.com/SensorTower | AI_APP_LANDSCAPE/creator_sources_v1.csv |
| X | GameRefinery, a Liftoff Company | P0 | 已核验（X user lookup） | 手游品类与 LiveOps/特性拆解（SLG 常见） | https://x.com/GameRefinery | AI_APP_LANDSCAPE/creator_sources_v1.csv |
| X | Naavik | P1 | 已核验（X user lookup） | 游戏商业研究/品类分析 | https://x.com/naavik_co | AI_APP_LANDSCAPE/creator_sources_v1.csv |
| Bilibili | SLG军师玖月 | P0 | 已直连核验（card API） | SLG 手游老玩家，新 SLG 评测/配将 | https://space.bilibili.com/573537649 | AI_APP_LANDSCAPE/creator_sources_v1.csv |
| Bilibili | SLG伯约 | P0 | 已直连核验（card API） | SLG 配将/新 SLG 内测体验（九牧之野、王道天下等） | https://space.bilibili.com/1149746904 | AI_APP_LANDSCAPE/creator_sources_v1.csv |
| Bilibili | 谜之声 | P1 | 已直连核验（card API） | Steam 独立新游/新品节 Demo/类幸存者试玩实况 | https://space.bilibili.com/673816 | AI_APP_LANDSCAPE/creator_sources_v1.csv |
| Bilibili | 仓了个鼠 | P1 | 已直连核验（card API） | Steam 模拟经营新游/新品节试玩、月报 | https://space.bilibili.com/2014399 | AI_APP_LANDSCAPE/creator_sources_v1.csv |
| 抖音 | 战局观察员 | P1 | 未直连核验（搜索结果显示账号名+sec_uid） | 新游首发/手游推荐 | https://www.douyin.com/user/MS4wLjABAAAAM8XC2-5Qc4lz82tnBDWMt9ifX0ZRDcHc2_RoLVb-Ra4 | AI_APP_LANDSCAPE/creator_sources_v1.csv |
| 抖音 | 小杨游戏日记 | P1 | 未直连核验（搜索结果显示账号名+sec_uid） | 手游推荐/测评 | https://www.douyin.com/user/MS4wLjABAAAAkdth5QDyTYampyYt7kUqv-NzL7rIuXfj3eYIzN0wlyI | AI_APP_LANDSCAPE/creator_sources_v1.csv |
| 小红书 | 小木游戏情报 | P1 | 未直连核验（搜索结果） | 游戏情报、试玩资讯 | https://www.xiaohongshu.com/user/profile/68b323400000000018032de5 | AI_APP_LANDSCAPE/creator_sources_v1.csv |
| 小红书 | 鱼哥游戏测评 | P1 | 未直连核验（仅第三方 KOL 档案，profile URL 未获得） | 手游测评 |  | AI_APP_LANDSCAPE/creator_sources_v1.csv |
| TapTap | TapTap 安卓热门榜 | P1 | 已直连核验（curl 200，标题匹配） | 国内手游热门榜，追新游起量 | https://www.taptap.cn/top/download | AI_APP_LANDSCAPE/creator_sources_v1.csv |
| TapTap | TapTap 安卓预约榜 | P0 | 已直连核验（curl 200，标题匹配） | 待上线新游预约热度（含 SLG 新品） | https://www.taptap.cn/top/reserve | AI_APP_LANDSCAPE/creator_sources_v1.csv |
| TapTap | TapTap 安卓热卖榜 | P1 | 已直连核验（curl 200，标题匹配） | 付费/买断手游榜 | https://www.taptap.cn/top/sell | AI_APP_LANDSCAPE/creator_sources_v1.csv |
| TapTap | TapTap Global 热门榜 | P1 | 已直连核验（curl 200，标题匹配） | 海外 TapTap 热门榜 | https://www.taptap.io/top/download | AI_APP_LANDSCAPE/creator_sources_v1.csv |

## D. 竞品观察名单

| 分区 | 产品名 | SLG判定 | 入选理由 | 出处 |
|---|---|---|---|---|
| 监测清单 | Whiteout Survival | SLG | 头部：KOA 周报全球 9 月收入 $79,830,006，竞品池第 1 | AI_APP_LANDSCAPE/competitor_watchlist_v1.csv |
| 监测清单 | Kingshot | SLG | 头部：KOA 周报全球 9 月收入 $66,195,549；10-27 周盘点新发素材 343 条（在投） | AI_APP_LANDSCAPE/competitor_watchlist_v1.csv |
| 监测清单 | Last War: Survival | SLG | 头部：KOA 周报全球 9 月收入 $44,612,800 | AI_APP_LANDSCAPE/competitor_watchlist_v1.csv |
| 监测清单 | Rise of Kingdoms | SLG | 在 KOA 周报竞品池内（收入分布游戏列表）；参考库 K2 竞品原型 | AI_APP_LANDSCAPE/competitor_watchlist_v1.csv |
| 监测清单 | Call of Dragons | SLG | 在 KOA 周报竞品池内；参考库 K2 竞品原型；K1 守城素材参考（AGG k1-016） | AI_APP_LANDSCAPE/competitor_watchlist_v1.csv |
| 监测清单 | Age of Apes | SLG | 在 KOA 周报竞品池内；记录量级 50,000,000+（Play 档位） | AI_APP_LANDSCAPE/competitor_watchlist_v1.csv |
| 监测清单 | War Day: Survival（即 LW2） | SLG | 在测：江娱 26.9 首测、跑酷射击微创新（发行+产品）；话题群记「LW 团队另一拨人做的 LW2，还没大面积上」 | AI_APP_LANDSCAPE/competitor_watchlist_v1.csv |
| 监测清单 | Last Z: Survival Shooter | SLG | 头部：KOA 周报全球 9 月收入 $29,116,458；日历节点 GL、高关注 | AI_APP_LANDSCAPE/competitor_watchlist_v1.csv |
| 监测清单 | Total Battle: War Strategy | SLG | 头部：全球 9 月收入 $19,245,968（日历和 ST 抓取都没有这款的 GP 包名） | AI_APP_LANDSCAPE/competitor_watchlist_v1.csv |
| 监测清单 | Last Asylum: Plague | SLG | 头部：全球 9 月收入 $18,561,401；Q3 摇杆经营头部原型；日历 GL、高关注 | AI_APP_LANDSCAPE/competitor_watchlist_v1.csv |
| 监测清单 | Evony | SLG | 头部：全球 9 月收入 $18,251,604 | AI_APP_LANDSCAPE/competitor_watchlist_v1.csv |
| 监测清单 | Puzzles & Survival | SLG | 头部：全球 9 月收入 $13,378,896（日历和 ST 抓取都没有这款的 GP 包名） | AI_APP_LANDSCAPE/competitor_watchlist_v1.csv |
| 监测清单 | Dark War: Survival | SLG | 头部：全球 9 月收入 $11,546,668；10-27 周盘点新发素材 144 条（在投） | AI_APP_LANDSCAPE/competitor_watchlist_v1.csv |
| 监测清单 | Lordrush（点点） | SLG | 26.8 周流水破 $1M；写实版 Kingshot；日历 GL | AI_APP_LANDSCAPE/competitor_watchlist_v1.csv |
| 监测清单 | Top Lords（江娱） | SLG | 26.8 周流水破 $1M；跑酷射击微创新带头；日历当前节点 GL | AI_APP_LANDSCAPE/competitor_watchlist_v1.csv |
| 监测清单 | Top Force: Commander（点点） | SLG | 26.9 周流水破 $1M；日历 GL | AI_APP_LANDSCAPE/competitor_watchlist_v1.csv |
| 监测清单 | Z Route: Redemption（三七） | SLG | 26.8 周流水破 $1M；日历 GL | AI_APP_LANDSCAPE/competitor_watchlist_v1.csv |
| 监测清单 | Wild Water World / 疯狂水世界（益世界） | SLG | KOA 周报竞品池内；出海版 9 月起量；日历 GL、高关注 | AI_APP_LANDSCAPE/competitor_watchlist_v1.csv |
| 监测清单 | Frontier War（江娱） | SLG | 在测：26.9 三测；日历节点 测试 | AI_APP_LANDSCAPE/competitor_watchlist_v1.csv |
| 监测清单 | Top Survivors（江娱） | SLG | 在测：26.9 首测；日历 测试、高关注 | AI_APP_LANDSCAPE/competitor_watchlist_v1.csv |
| 监测清单 | Last Human: Final Stand（江娱） | SLG | 在测转 SL：26.8 首测；日历记录节点 SL（10-22），欧美 T1 和印度在投 | AI_APP_LANDSCAPE/competitor_watchlist_v1.csv |
| 监测清单 | Hope Under Fire（三七） | SLG | 在测：26.9 首测；Last Asylum-like；日历高关注 | AI_APP_LANDSCAPE/competitor_watchlist_v1.csv |
| 监测清单 | Survival Refuge（三七） | SLG | 在测：26.8 首测；日历 测试 | AI_APP_LANDSCAPE/competitor_watchlist_v1.csv |
| 监测清单 | Rush of Kings（三七） | SLG | 在测：26.8 首测；日历 测试 | AI_APP_LANDSCAPE/competitor_watchlist_v1.csv |
| 监测清单 | Sheriff Wars（Tap4fun） | SLG | 在测：Q3 摇杆经营拓展案例（警局题材）；日历 测试 | AI_APP_LANDSCAPE/competitor_watchlist_v1.csv |
| 监测清单 | Tiny War: Survival Express（IGG） | SLG | 在测：UX 评级中，测试期改版；日历 测试（记录日期 2025-03-07，节点较旧） | AI_APP_LANDSCAPE/competitor_watchlist_v1.csv |
| 监测清单 | Quarantine: Sporefall（IGG） | SLG | 在测：罗夏推荐关注，测试期素材；日历 测试 | AI_APP_LANDSCAPE/competitor_watchlist_v1.csv |
| 监测清单 | Empire: Titans & Dragons（Goodgame） | SLG | 在测：9 月起印度小测，日历节点 SL（11-02）；UX 评级低 | AI_APP_LANDSCAPE/competitor_watchlist_v1.csv |
| 监测清单 | Last Stronghold: Idle Survival | 【待判】 | 末日基地建造+守尸潮；原型库「保留」；ST 近 90 天 1.98M（照抄 S13） | AI_APP_LANDSCAPE/competitor_watchlist_v1.csv |
| 监测清单 | Fight For America: Country War | 【待判】 | 带部队推进、扩张控制区；ST Android 近 90 天约 0.72M 下载、约 $2.80M 营收（照抄 S50） | AI_APP_LANDSCAPE/competitor_watchlist_v1.csv |
| 自家对照组 | Tiles Survive! | 自家·对照组，待浩洋定 | KOA 周报竞品池和素材参考都列了它；包名前缀 com.funplus | AI_APP_LANDSCAPE/competitor_watchlist_v1.csv |
| 超额移出（待判） | Survivor Base - Zombie Siege | 【待判】 | 营地建造+哨塔+尸潮防守；记录量级 1,000,000+（待验证） | AI_APP_LANDSCAPE/competitor_watchlist_v1.csv |
| 超额移出（待判） | Vampirio: Defend & Survive | 【待判】 | 白天建堡垒墙塔、夜间幸存者式防守；记录量级 100,000+ | AI_APP_LANDSCAPE/competitor_watchlist_v1.csv |
| 超额移出（待判） | Kingdom Survivors | 【待判】 | 幸存者走位+王国建筑扩展混合；记录量级 10,000+ | AI_APP_LANDSCAPE/competitor_watchlist_v1.csv |
| 超额移出（待判） | Kingland - Castle Adventure | 【待判】 | 英雄+城建手游，K2 范围激活参考；记录：GP 2025-10 约 5.6 万下载，之后逐月下滑，2026-09 只有 436（量已衰退） | AI_APP_LANDSCAPE/competitor_watchlist_v1.csv |
| 超额移出（待判） | Lost Prison - Shelter Survival | 【待判】 | 监狱据点建造+防守+探索；ST 近 90 天约 0.53M（照抄 S37） | AI_APP_LANDSCAPE/competitor_watchlist_v1.csv |
| 超额移出（待判） | Rail Nation（Travian Games） | 【待判】 | 记录机制标签「多人同服 SLG｜铁路经营」；GP 1M+（照抄 F8）；NEO 侧产品策划结论为「舍弃」 | AI_APP_LANDSCAPE/competitor_watchlist_v1.csv |
| 候选区 | Crownrise（江娱） |  | 26.9 二测 | AI_APP_LANDSCAPE/competitor_watchlist_v1.csv |
| 候选区 | Last Strike: Zombie Survival（点点） |  | 26.9 首测 | AI_APP_LANDSCAPE/competitor_watchlist_v1.csv |
| 候选区 | Top War: Battle Game |  | KOA 周报竞品池内；周盘点「继续跑酷加数字门加射击」 | AI_APP_LANDSCAPE/competitor_watchlist_v1.csv |
| 候选区 | Foundation: Galactic Frontier |  | KOA 周报竞品池内 | AI_APP_LANDSCAPE/competitor_watchlist_v1.csv |

## E. 状态口径

- 在用：当前日报/周报实际依赖。
- 试用(trial)：sources.yaml enabled: trial。
- 停用/未开：enabled false、creators_disabled、或 P1。
- 已核验(在清单)：video_sources_v1.md 主表；日扫规则见 video_sources_scan_rules_v1.md。

## F. 原文副本

- path=/workspace/tasks/CREATIVE_VALUE_REVIEW_20261214/inputs/sources/sources.yaml sha256=a11456c217cf618da96340d31d043fa99b4cb5d9efc83b2a4f9239b058806b09 bytes=3814 from=/workspace/tasks/SLG_INTEL/config/sources.yaml
- path=/workspace/tasks/CREATIVE_VALUE_REVIEW_20261214/inputs/rules/filter_rules.yaml sha256=9280490b54f3200cddb0622ee3f7f224ed8ae03fadf66199a53e016f114fd4da bytes=2341 from=/workspace/tasks/SLG_INTEL/config/filter_rules.yaml
- path=/workspace/tasks/CREATIVE_VALUE_REVIEW_20261214/inputs/sources/video_sources_v1.md sha256=90ca42796139e86b9f5056e9bb5a5a1ea468b62799794a8bbf3af6d1417f41b0 bytes=29697 from=/workspace/tasks/SLG_INTEL/config/video_sources_v1.md
- path=/workspace/tasks/CREATIVE_VALUE_REVIEW_20261214/inputs/sources/video_sources_scan_rules_v1.md sha256=d27dc1f89cb6367827043f5158e038ccd2e0125974951c70aff476620252d58c bytes=1660 from=/workspace/tasks/SLG_INTEL/config/video_sources_scan_rules_v1.md
- path=/workspace/tasks/CREATIVE_VALUE_REVIEW_20261214/inputs/rules/FORMAT_v3.md sha256=65d05f3329dc1f7658954b362a02b3b16328ff47b29e426ef292e1a6800c5731 bytes=4249 from=/workspace/tasks/SLG_INTEL/FORMAT_v3.md
- path=/workspace/tasks/CREATIVE_VALUE_REVIEW_20261214/inputs/rules/POSITIONING_v1.1.md sha256=f19317bae8253bb3a85a686ddca79e2af65334447a8d58e643155f37f6b63013 bytes=1181 from=/workspace/tasks/SLG_INTEL/POSITIONING_v1.1.md
- path=/workspace/tasks/CREATIVE_VALUE_REVIEW_20261214/inputs/rules/SLG_INTEL_TASK.md sha256=2a96f3dc28524256795373b8f69e5ae6c792feb3f0e57634492850cedc4e80c7 bytes=69490 from=/workspace/tasks/SLG_INTEL/TASK.md
- path=/workspace/tasks/CREATIVE_VALUE_REVIEW_20261214/inputs/rules/K2_REF_LIBRARY_TASK.md sha256=901a6a3efc68d50866e7434ee0028b08ab887e27dce1c7486388745572f56d61 bytes=85535 from=/workspace/tasks/K2_REF_LIBRARY/TASK.md
- path=/workspace/tasks/CREATIVE_VALUE_REVIEW_20261214/inputs/rules/PLAN_v8_scope_20261111.md sha256=e905554510e506dab3c10fcf14bbd3f0b1b5620e8fa287bb2b0259a0f4348d15 bytes=3013 from=/workspace/tasks/K2_REF_LIBRARY/PLAN_v8_scope_20261111.md
- path=/workspace/tasks/CREATIVE_VALUE_REVIEW_20261214/inputs/sources/competitor_watchlist_v1.csv sha256=2e316d585716ab83aac8446f3763d3678e0b44347fa0cfc8f7c50be178e48a27 bytes=29596 from=/workspace/tasks/AI_APP_LANDSCAPE/competitor_watchlist_v1.csv
- path=/workspace/tasks/CREATIVE_VALUE_REVIEW_20261214/inputs/sources/competitor_watchlist_v1.md sha256=12d9b7911a53c319fad40839776cd60a184e72747b557f4933dea990d5e5c874 bytes=35312 from=/workspace/tasks/AI_APP_LANDSCAPE/competitor_watchlist_v1.md
- path=/workspace/tasks/CREATIVE_VALUE_REVIEW_20261214/inputs/sources/creator_sources_v1.csv sha256=0f85811b60126883688955a1cf91a8baac9600145c288d93dd335805afda97a7 bytes=14144 from=/workspace/tasks/AI_APP_LANDSCAPE/creator_sources_v1.csv
- path=/workspace/tasks/CREATIVE_VALUE_REVIEW_20261214/inputs/sources/creator_sources_v1.md sha256=1174c8bef958b16f70c4a812fbc840fec5792fa75585b9039ec8830ede5ff953 bytes=16936 from=/workspace/tasks/AI_APP_LANDSCAPE/creator_sources_v1.md
- path=/workspace/tasks/CREATIVE_VALUE_REVIEW_20261214/inputs/creatives/PUBLISH_STATUS_v8_3_19.md sha256=9cc733dd968720376517d869f47209a65d2c8c52df87806ef09d7dca3512bf9f bytes=751 from=/workspace/tasks/K2_REF_LIBRARY/v8_3_19/PUBLISH_STATUS.md
- path=/workspace/tasks/CREATIVE_VALUE_REVIEW_20261214/inputs/creatives/INGEST_LOG_v8_3_19.md sha256=8a66ac60a4337478ffd159b0464baf6f84449b23393e6b5467dd6382648cbf4c bytes=16510 from=/workspace/tasks/K2_REF_LIBRARY/v8_3_19/INGEST_LOG.md
- path=/workspace/tasks/CREATIVE_VALUE_REVIEW_20261214/inputs/creatives/k2_ref_library_v8_3_19.html sha256=a67f440066ad314932962b911038c0677def83e4ebfbd387f770416e8bf8397c bytes=1659696 from=/workspace/tasks/K2_REF_LIBRARY/v8_3_19/k2_ref_library_v8_3_19.html
- path=/workspace/tasks/CREATIVE_VALUE_REVIEW_20261214/inputs/creatives/deployed_v14_hit_1280.json sha256=478c7c4d3e60eab00909f71ee85655a9f66cd516ce0bd04ae913ea12d563a21e bytes=7959 from=/workspace/tasks/K2_REF_LIBRARY/v8_3_19/deployed_v14_hit_1280.json
