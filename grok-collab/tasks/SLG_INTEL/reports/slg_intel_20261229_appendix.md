# SLG_INTEL 日报附录 · 2026-12-29

## 五维分数与分级

依次评有启发、能拿来做、有可看视频或试玩、贴近课题、海外语境，每维 0–2 分。13 个对象均有具体用途且通过媒介核验。S 级要求总分至少 8，且 D2、D3 都是 2。达到 S 级后仍按参考动作是否不同、与课题的关系及视频优先取舍。D5 依据英语频道或 Steam 美区入口。商业表现没有纳入评分。

| 对象 | 源 | D1–D5 与合计 | 级 | 是否进正文 | 是否视频原型 |
|---|---|---|---|---|---|
| One More Voyage | YouTube / Nookrium | 2+2+2+2+2=10 | S | 是 · 1 | 是 · 视频 |
| Growback | Steam / Whipbyte | 2+2+2+2+2=10 | S | 是 · 2 | 是 · 试玩 |
| Porta Westfalica: A Roman Tower Defense | YouTube / GameTrailers | 1+2+2+2+2=9 | S | 是 · 3 | 是 · 视频 |
| Rob a Dragon | Steam / AnotherBuild | 2+2+2+2+2=10 | S | 是 · 4 | 是 · 试玩 |
| Wall World Strategy | YouTube / GameTrailers | 1+2+2+2+2=9 | S | 是 · 5 | 是 · 视频 |
| Synergy Keep | Steam / Wizard Grael Studio | 1+2+2+2+2=9 | S | 是 · 6 | 是 · 试玩 |
| Company of Heroes - Definitive Edition | YouTube / IGN | 1+2+2+1+2=8 | S | 是 · 7 | 是 · 视频 |
| There Be Treasure | YouTube / GameTrailers | 1+2+2+1+2=8 | S | 是 · 8 | 是 · 视频 |
| BLOCKWERK | Steam / NilsD | 1+2+2+2+2=9 | S | 否 · 备选，手工改自动与近期的工厂经营参考接近 | 是 · 试玩 |
| Double Again（翻倍召唤师） | Steam / mewrollgames | 1+2+2+1+2=8 | S | 否 · 备选，当次召唤收手的取舍与条 2、4 部分重叠 | 是 · 试玩 |
| Chroma: Tidy Up The Paint Store! | Steam / Blue Door Games | 1+2+2+1+2=8 | S | 否 · 备选，整理货架的反馈主要适合轻度收集 | 是 · 试玩 |
| Icon Hero | Steam / 南城工作室 | 1+2+2+1+2=8 | S | 否 · 备选，阵型和装备也属战前选择，优先留条 6 的兵种与建筑协同 | 是 · 试玩 |
| Hamstrr: Run & Roam | Steam / Gnova Studio | 1+2+2+1+2=8 | S | 否 · 备选，同机接续养成的价值主要在试玩转正式版 | 是 · 试玩 |

正文取 5 条视频和 3 款试玩。条 3 关注同一座塔先选谁，条 5 关注整场守城能否从经营中独立出来，两条参考的决策不同。条 2、4、6 的试玩则分别让策划动手比较收获代价、停手时机和战前编队。其余 5 款的证据与可用范围见“原文摘录”。

## 抓取统计

据 `runner.log`，阶段 A 抓取由公司 PC BJQJPC-0853 的 Codex `gpt-6.2-sol max` 执行，阶段 B 成稿由同一台公司 PC 的 Codex `gpt-6.2-astra max` 执行，两阶段均为 default。07:38:25，runner 将阶段 A 复验记为 PASS，首次核验的差异是父端授权补入的成稿提示。阶段 B 另用 Python 重算 `EXIT_fetch.json` 列出的 186 项 SHA256，186 项一致。[运行日志](../runner.log) · [抓取回执](../EXIT_fetch.json) · [逐项复算](../work/stageB/fetch_sha_check.json)

下限为 2026-12-28T06:02:56+08:00，严格排除该时刻，上限为阶段 A 每条记录各自的抓取时刻。视频用频道 RSS 的 `published`，Steam 用独立试玩页与 Demo AppID 同节点的 `app_release_date`。标准源采集 07:03:54–07:05:21，补采试玩最晚 07:12:24。下文时间均为北京时间。[视频标准行](../work/raw/video_prototype/20261229.jsonl) · [试玩标准行](../work/supplement.jsonl) · [时间与去重核对](../work/stageB/selection_audit.json)

**逐源计数**　拒收或未入报按“标准采集＋补采－入报”计算，含留作备选、转周报及不合格的记录。频道初筛掉的内容和未能建立独立记录的页面不计入采集数。

| 源 | 标准采集数 | 补采数 | 入报数 | 拒收或未入报数 | 状态或原因 |
|---|---|---|---|---|---|
| video_prototype | 17 | 0 | 5 | 12 | 窗口内 35 条，初筛去 18 条。入库后 9 条题材、系列或对象不合，另 3 条缺可用播放状态。 |
| creator_play | 2 | 0 | 0 | 2 | DroidCrunch 两条内容是播客剪辑工具。P0 账号访问结果见下节。 |
| store_public | 45 | 0 | 0 | 45 | 31 款中 29 款至少有一端快照。Google Play 27 条，App Store 18 条。4 条字段差异另存周报备查。 |
| steam_public | 0 | 8 | 3 | 5 | 常规扫描核 4 个产品，未核到具有独立窗口发时的新片。另从按发行倒序的 Demo 首屏 50 条中复查 14 款，8 款确有新试玩，其余 6 款缺试玩自身精确发时。 |
| sensortower_public | 0 | 0 | 0 | 0 | 读 6 篇公开博客，未取得窗口内可看案例。 |
| ad_library_public | 0 | 0 | 0 | 0 | Google 广告透明度中心只取得入口页和关键词页，未取得具体广告。 |
| x_public | 0 | 0 | 0 | 0 | 独立源的账号清单待补。 |
| industry_news | 0 | 0 | 0 | 0 | RSS 清单待补。 |
| github | 0 | 0 | 0 | 0 | 宽搜停用。 |
| feishu_internal | 0 | 0 | 0 | 0 | 沿用父端转交，12-28 后无新增。 |
| datalens_creative | 0 | 0 | 0 | 0 | 登录态源未采。 |
| sensortower | 0 | 0 | 0 | 0 | 登录态源未采。 |
| xiaohongshu | 0 | 0 | 0 | 0 | 登录态源未采。 |
| agg | 0 | 0 | 0 | 0 | 登录态源未采。 |
| ux_insights | 0 | 0 | 0 | 0 | 登录态源未采。 |
| own_perf | 0 | 0 | 0 | 0 | 登录态源未采。 |
| steam_next_fest | 0 | 0 | 0 | 0 | 开展前仅有下期活动预告。 |
| 合计 | 64 | 8 | 8 | 64 | 其中 5 款通过验链的试玩保留为备选。 |

**原型候选**　标准视频 19 条（主源 17、博主 2），题材与对象复筛后 8 条进入验播，再加 8 款 Steam 试玩，共有 16 个待核原型。两端播放记录和 Steam 入口核验后有 13 个可用，其中 5 条视频、8 款试玩。最终入选 8 个。商店挂载的两条旧预告均未作为新片。4 条纯商店变化见[周一备查](../work/weekly_candidates_20261229.md)。

**两台机器的结果**　公司 PC 在阶段 A 核的 8 条 YouTube 观看页均返回 `LOGIN_REQUIRED`。父端 box 于 07:25:34 补核其中 6 条，5 条 `OK`，Ashford 仍为 `LOGIN_REQUIRED`。Keyboard Scav 和 Echoes of Mystralia 没有 box 记录，这 3 条均未入选。阶段 B 在公司 PC 于 07:41:30–07:41:32 重查入选的 5 条，oEmbed 与观看页均 HTTP 200，标题、频道、视频 ID 对得上，观看页播放器仍全部要求登录。5 条的 `OK` 均来自同 ID 的 box 记录，其 `publishDate`、`uploadDate` 与 RSS 精确到秒一致。核验覆盖页面与播放器状态，未观看影片画面。[父端既有补核](../work/parent_youtube_check.json) · [公司 PC 本轮逐链结果](../work/stageB/link_checks.json)

公司 PC 还重查了 8 个 Steam 试玩页及各自的 appdetails，均 HTTP 200。按试玩标题、Demo AppID、安装按钮目标、本体 ID 和精确发布秒值配对，入选的 3 款均有 Windows `Install Demo` 入口。试玩核到公开入口，未启动客户端。5 条入选视频另核同名产品的商店页，辅助核对产品和开发者说明。[试玩发现与排除台账](../work/supplement_scan.json) · [同名产品页复核](../work/stageB/product_pages.json)

| 正文对象 | 视频／试玩 ID | 公司 PC 阶段 B | 父端 box 07:25:34 |
|---|---|---|---|
| 1 · One More Voyage | `kUNqTrXci9U` | 07:41:32 · oEmbed 200，watch 200 / `LOGIN_REQUIRED` | watch 200 / `OK` |
| 2 · Growback | `5616850` | 07:41:31 · 试玩页 200，appdetails 200，安装 ID 相符 | 无此项 |
| 3 · Porta Westfalica: A Roman Tower Defense | `5AtCrCrmsUI` | 07:41:30 · oEmbed 200，watch 200 / `LOGIN_REQUIRED` | watch 200 / `OK` |
| 4 · Rob a Dragon | `5809290` | 07:41:32 · 试玩页 200，appdetails 200，安装 ID 相符 | 无此项 |
| 5 · Wall World Strategy | `aZj6uGWAxg0` | 07:41:30 · oEmbed 200，watch 200 / `LOGIN_REQUIRED` | watch 200 / `OK` |
| 6 · Synergy Keep | `5783880` | 07:41:31 · 试玩页 200，appdetails 200，安装 ID 相符 | 无此项 |
| 7 · Company of Heroes - Definitive Edition | `pixgMHbGWF8` | 07:41:30 · oEmbed 200，watch 200 / `LOGIN_REQUIRED` | watch 200 / `OK` |
| 8 · There Be Treasure | `9fjdUIpbHgw` | 07:41:30 · oEmbed 200，watch 200 / `LOGIN_REQUIRED` | watch 200 / `OK` |

**查重**　全量查 79 份历史报告、已列原型台账和 12-28 的 3 份原始基线。用 YouTube 视频 ID、Steam 试玩与本体 ID 对链，用产品全名、标点归一后的名称和系列别名查对象。近七日 12-22 至 12-28 共 10 份正文和附录，入选 8 条均无同产品命中。全历史仅《英雄连》命中系列名，11-26 报的是第三部《Operation Torch》战役，本次是初代决定版的总部自动补员。今日同一款《Zero Hour》跨两频道发片，合并后因缺少目标题材的具体玩法而剔除。昨日已记的《STRATEGOS》和 12-22 的《So Much Tea》也未重复计入。[查重明细](../work/stageB/selection_audit.json) · [阶段 A 逐条排除理由](../work/fetch_candidates.md)

**日扫频道**　按 2026-09-30 00:00 活跃线和清单例外，38 个频道状态中，25 个纳入日扫，8 个只防重，3 个低于活跃线，1 个空 RSS，1 个停用。实际发出 37 个 RSS 请求。下表“窗口内”是本次取得的 RSS 条目，完整性受频道返回上限约束。[逐频道扫描](../work/raw/video_prototype/20261229.scan.json)

| 日扫频道 | 窗口内 | 标准入库 | 入报 | 本轮结果 |
|---|---|---|---|---|
| GamingonPhone | 0 | 0 | 0 | 本窗无新片。 |
| Liftoff Mobile | 0 | 0 | 0 | 本窗无新片。 |
| quill18 | 1 | 1 | 0 | 同一连载续集。 |
| Sensor Tower | 0 | 0 | 0 | 本窗无新片。 |
| PartyElite | 0 | 0 | 0 | 本窗无新片。 |
| DasTactic | 1 | 0 | 0 | 近期附录已有 STRATEGOS。 |
| PocketGamerbiz | 0 | 0 | 0 | 仅作行业背景。 |
| Rise of Kingdoms | 1 | 1 | 0 | 节日短片，近七日同对象。 |
| Call of Dragons | 0 | 0 | 0 | 本窗无新片。 |
| State of Survival | 0 | 0 | 0 | 本窗无新片。 |
| Tiles Survive! | 0 | 0 | 0 | 本窗无新片。 |
| Last War:Survival Game | 0 | 0 | 0 | 本窗无新片，频道身份待核。 |
| Age of Empires Mobile | 0 | 0 | 0 | 本窗无新片。 |
| Warpath | 0 | 0 | 0 | 本窗无新片。 |
| SayGames | 0 | 0 | 0 | 本窗无新片。 |
| Google Play | 0 | 0 | 0 | 本窗无新片。 |
| Steam | 0 | 0 | 0 | 本窗无新片。 |
| IGN | 10 | 2 | 1 | 入选初代《英雄连》决定版。 |
| GameTrailers | 15 | 9 | 3 | 入选罗马塔防、核心防守、海岛寻宝。 |
| GameSpot | 2 | 0 | 0 | 综合题材复筛后无可用条目。 |
| PC Gamer | 1 | 0 | 0 | 综合题材复筛后无可用条目。 |
| Splattercatgaming | 1 | 1 | 0 | 动作 RPG 的说明未建立可迁移玩法。 |
| Retromation | 1 | 1 | 0 | 已记同产品的系列续集。 |
| Wanderbots | 1 | 1 | 0 | 本机要求登录，box 未覆盖。 |
| Nookrium | 1 | 1 | 1 | 入选星际远航实玩。 |

GameTrailers 的 15 条 RSS 最早只到 12-29 02:20:59。公开频道列表补查 30 条，15 条与 RSS 重合，另 15 条只有相对时间，亦有题材或重复问题，均未补作窗口内新片。[频道补查](../work/channel_window/review.json)

## 未采到的源

**渠道与接口**　按本轮实际返回记录。广告检索能打开入口页，仍缺素材详情和可回查的首发时间。飞书仅沿用 12-23 至 12-24 的转交，12-25 已归档，12-28 之后无新增。[广告检索记录](../work/raw/ad_library_public/20261229.attempts.json) · [阶段 A 源状态](../work/admin_fetch_results.json)

| 来源 | 缺口或状态 |
|---|---|
| Google Ads Transparency | 落地页和 Kingshot 关键词页均 HTTP 200，搜索未完成，未取得广告素材。 |
| Meta Ad Library | 检索结果缺失，沿用缺口。 |
| TikTok 广告库 | 检索结果缺失，沿用缺口。 |
| 手游试玩广告合集频道 | 专做此类素材的频道仍缺。清单中 PlayableAds、MobileGameAds、BestPlayableAds、PlayableFactory、LunaPlayable 等候选未核到可用 feed。 |
| Steam 常规页预告 | 有挂片，但缺符合窗口的影片独立发布时间。入选 Steam 链接均为另行核实的新试玩。 |
| Steam Next Fest | 目前只有 2027 年 2 月预告，开展前不作日常源。 |
| Sensor Tower 公开博客 | 6 篇均未取得符合窗口的可看玩法案例。 |
| X 独立公开源 | 账号清单待补。已有博主账号的本轮访问另见下表。 |
| industry_news | RSS 列表待补。 |
| GitHub 宽搜 | 停用。 |
| 飞书内部源 | 按父端转交接收，窗口内无新材料。 |
| Datalens 素材库 | 登录态源，本轮未采。 |
| Sensor Tower 登录源 | 登录态源，本轮未采。 |
| 小红书 | 登录态源，本轮未采。 |
| AGG | 登录态源，本轮未采。 |
| UX Insights | 登录态源，本轮未采。 |
| own_perf | 登录态源，本轮未采。 |

**视频清单**　前段是本次扫描台账，后段是扩清单仍不能确认的主体。后一类沿用清单的身份核验结论，本轮没有新的逐频道 HTTP 结果。[视频扫描台账](../work/raw/video_prototype/20261229.scan.json) · [扩展清单与同名账号说明](../inputs/video_sources_v1.md)

| 频道或主体 | 本轮状态／既有缺口 |
|---|---|
| Deconstructor of Fun | 停用，未请求。 |
| TouchArcade | 按指定清单仅核时间防重。 |
| Whiteout Survival | 按指定清单仅核时间防重。 |
| FunPlus | 按指定清单仅核时间防重。 |
| Age of Apes | 最近更新 2026-08-07，早于 90 天活跃线。频道官方身份待核。 |
| Puzzles & Survival | 最近更新 2026-07-28，早于 90 天活跃线。频道官方身份待核。 |
| Lilith Games | 按指定清单仅核时间防重。 |
| Supersonic from Unity | 按指定清单仅核时间防重。 |
| Miniclip | 最近更新 2026-06-25，早于 90 天活跃线。 |
| Kwalee | 按指定清单仅核时间防重。 |
| Homa Games | 按指定清单仅核时间防重。 |
| Voodoo Games | 按指定清单仅核时间防重。 |
| Kingshot | 频道存在，RSS 为空，最近一条视频未核到。 |
| Century Games 公司频道 | 同名账号与公司对不上，未核到可用公司频道。 |
| First Fun 公司频道 | 常见同名账号归属不符，可用官方源待核。 |
| 37GAMES 公司频道 | 同名账号无法确认归属。 |
| IGG 公司频道 | 候选账号归属待核。 |
| Evony 产品频道 | 清单仍缺可确认的官方视频源。 |
| Last Z 产品频道 | 清单仍缺可确认的官方视频源。 |
| War Day 产品频道 | 清单仍缺可确认的官方视频源。 |
| Lordrush 产品频道 | 同名账号归属不符。 |
| Goodgame Studios 公司频道 | 同名账号归属不符。 |
| CrazyLabs 公司频道 | 未核到可用官方源。 |
| Habby 公司频道 | 未核到可用官方源。 |
| Lion Studios 公司频道 | 未核到可用官方源。 |
| Pocket Gamer 实玩频道 | 同名账号归属不符。PocketGamerbiz 只保留作行业背景。 |

**博主清单**　42 个账号中 P0 为 15 个。下表列出未取到合格材料或未纳入本轮的账号。与视频主清单重合时按来源分列，主清单已有的同一条视频只计一次。DroidCrunch 的 2 条工具内容已计入抓取统计。[逐账号台账](../work/raw/creator_play/20261229.scan.json) · [P0 请求错误](../work/raw/creator_play/20261229.error)

| 平台及账号 | 结果或原因 |
|---|---|
| YouTube / TouchArcade | 只核时间防重。 |
| YouTube / Apk Gaming | 停用。 |
| YouTube / Deconstructor of Fun | 停用。 |
| YouTube / Liftoff Mobile | 复用视频源 RSS，窗口内无新片。 |
| YouTube / Splattercatgaming | P1，本轮博主源只采 P0。本频道另在视频主源日扫。 |
| YouTube / Retromation | P1，本轮博主源只采 P0。本频道另在视频主源日扫。 |
| YouTube / Wanderbots | P1，本轮博主源只采 P0。本频道另在视频主源日扫。 |
| YouTube / Nookrium | P1，本轮博主源只采 P0。本频道另在视频主源日扫。 |
| YouTube / Aliensrock | P1，本轮博主源只采 P0。 |
| YouTube / quill18 | P1，本轮博主源只采 P0。本频道另在视频主源日扫。 |
| Twitch / SplattercatGaming | P1，本轮博主源只采 P0。 |
| Twitch / Retromation | P1，本轮博主源只采 P0。 |
| Twitch / aliensrock | P1，本轮博主源只采 P0。 |
| Twitch / Olexa | P1，本轮博主源只采 P0。 |
| TikTok / hearthside | P1，本轮博主源只采 P0。 |
| TikTok / Game Này Hay Nha!!! | P1，本轮博主源只采 P0。 |
| TikTok / cozyarigames | P1，本轮博主源只采 P0。 |
| Reddit / r/iosgaming | HTTP 404。 |
| Reddit / r/AndroidGaming | HTTP 429。 |
| Reddit / r/incremental_games | P1，本轮博主源只采 P0。 |
| Reddit / r/4Xgaming | P1，本轮博主源只采 P0。 |
| Reddit / r/StrategyGames | P1，本轮博主源只采 P0。 |
| X / Pocket Gamer | 公开页未取得同时带可靠发布时间和可核视频的帖子。 |
| X / TouchArcade | 公开页未取得同时带可靠发布时间和可核视频的帖子。 |
| X / Pocket Tactics | P1，本轮博主源只采 P0。 |
| X / mobilegamer.biz | 公开页未取得同时带可靠发布时间和可核视频的帖子。 |
| X / Sensor Tower | 公开页未取得同时带可靠发布时间和可核视频的帖子。 |
| X / GameRefinery, a Liftoff Company | 公开页未取得同时带可靠发布时间和可核视频的帖子。 |
| X / Naavik | P1，本轮博主源只采 P0。 |
| Bilibili / SLG军师玖月 | 投稿接口 HTTP 412。 |
| Bilibili / SLG伯约 | 投稿接口已读，无入库条目。 |
| Bilibili / 谜之声 | P1，本轮博主源只采 P0。 |
| Bilibili / 仓了个鼠 | P1，本轮博主源只采 P0。 |
| 抖音 / 战局观察员 | P1，本轮博主源只采 P0。 |
| 抖音 / 小杨游戏日记 | P1，本轮博主源只采 P0。 |
| 小红书 / 小木游戏情报 | P1，本轮博主源只采 P0。 |
| 小红书 / 鱼哥游戏测评 | P1，本轮博主源只采 P0。 |
| TapTap / TapTap 安卓热门榜 | P1，本轮博主源只采 P0。 |
| TapTap / TapTap 安卓预约榜 | 停用。 |
| TapTap / TapTap 安卓热卖榜 | P1，本轮博主源只采 P0。 |
| TapTap / TapTap Global 热门榜 | P1，本轮博主源只采 P0。 |

**商店覆盖缺口**　表内仅列有端点缺失的产品。另核到的两条商店挂片早于窗口。逐款状态和本轮实际覆盖保存在[商店覆盖台账](../work/raw/store_public/20261229.coverage.json)。

| 产品 | Google Play | App Store |
|---|---|---|
| Call of Dragons | 已取得 | 清单缺链接 |
| War Day: Survival（即 LW2） | 已取得 | 清单缺链接 |
| Total Battle: War Strategy | 清单缺包名或链接 | 已取得 |
| Puzzles & Survival | 清单缺包名或链接 | 已取得 |
| Frontier War（江娱） | 已取得 | 清单缺链接 |
| Top Survivors（江娱） | 已取得 | 清单缺链接 |
| Last Human: Final Stand（江娱） | 已取得 | 清单缺链接 |
| Hope Under Fire（三七） | 已取得 | 清单缺链接 |
| Survival Refuge（三七） | HTTP 404 | 清单缺链接 |
| Rush of Kings（三七） | HTTP 404 | 清单缺链接 |
| Sheriff Wars（Tap4fun） | 已取得 | 清单缺链接 |
| Tiny War: Survival Express（IGG） | 已取得 | 清单缺链接 |
| Quarantine: Sporefall（IGG） | 已取得 | 清单缺链接 |
| Empire: Titans & Dragons（Goodgame） | 已取得 | 清单缺链接 |
| Fight For America: Country War | 已取得 | 清单缺链接 |

Steam 补采中，GuildLord: Fantasy Adventure Manager、Ozoboom、Cosmic disOrder、I Hate Sunflowers、Spreadsheet Tower Defense、Pirate Privateer 的入口只到本体页，试玩自身的精确发时缺失，六款均剔除。[按产品的取舍记录](../work/supplement_scan.json)

## 用到的 UX 理论清单条目

编号沿用冻结的[UX 理论清单](../inputs/UX_theory_checklist.md)。各条的事实、用途假设、验证方法和适用编号对照下一节。

| 编号 | 理论 | 使用情况 | 本轮依据或未用原因 |
|---|---|---|---|
| 1 | 用户任务理论 | 采用，作为假设 | 条 1、2、4 分别把任务写成“够不够到下一站”“眼前收获要不要换掉已有能力”“什么时候停手”。是否真是玩家关心的问题，待任务试读或试玩验证。 |
| 2 | 玩家类型 | 未用 | 没有玩家行为或访谈样本，无法把具体产品的受众判作某一类。 |
| 3 | 动机模型 | 未用 | 没有问卷或足够的选择记录，无法给策略、完成、发现等动机可靠排序。 |
| 4 | MDA | 采用，体验待验 | 条 2 的割线决定种子与嫁接，推动玩家权衡长期能力。条 4 的采集发声，使继续挖与停手产生取舍。预期的犹豫和紧张感均有待实玩。 |
| 5 | 核心循环拆解 | 未用 | 现有说明未覆盖 30 秒、5 分钟、1 天三层及其付费点，局部行动顺序不足以补全三层。 |
| 6 | 下载估算偏差 | 未用 | 本轮没有引用下载或收入估算，公开博客也未用于量级比较。 |
| 7 | 评论数代理 | 未用 | 没有使用评论数或经验倍数估销量。 |
| 8 | 买量与自然量 | 未用 | 未取得同期广告投放量和流量来源，无法归因自然增长。 |
| 9 | 三角验证 | 部分采用 | 条 1 用博主自行编列的跨局成长、跃迁章节与开发者说明互证主题。预告简介可能转述发行文案，试玩页与 appdetails 也可来自同一开发者。双端核验只支持链接身份和播放状态，玩法体验仍缺独立实机证据。 |
| 10 | 先产品后素材 | 未用 | 没有留存或规模证据，本轮只收可看、可试的玩法参考，未判素材已跑通。 |
| 11 | 事实／假设／待验证 | 采用 | 下节逐对象列出原文事实、对我方课题的假设和具体验证办法。 |
| 12 | 幸存者偏差 | 未用 | 采样按新片和新试玩，缺同品类同期失败或下滑产品的数据。本轮入选、落选都不能用来推断成功率。 |
| 13 | 样本偏差 | 采用 | 样本限英语 YouTube 频道和美国 Steam 试玩页，无法代表移动端买量用户，也未由评论推断大众偏好。 |
| 14 | 时间窗口 | 采用 | 统一以 12-28 06:02:56 之后至原始抓取时刻筛选。商店快照只在同端同地区比字段，旧产品说明只佐证玩法。没有做跨平台表现或节日效应比较。 |
| 15 | 实机体验优先 | 未用 | 本轮仅核公开资料和安装入口，未实玩 30 分钟，也没有据此声称画面、手感或规则可读性已经过体验验证。 |
| 16 | 可执行结论 | 采用 | 正文 8 条都给创意策划一项可执行的看片、试玩或方案试读任务，本轮均无需浩洋拍板。 |

## 原文摘录

以下时间取各视频或独立 Demo 的发布时刻。引用说明与可操作的公开入口，策划用途和需要验证的体验单列。开发者既有产品资料仅用于核对机制，发布时间不计作新条目。[视频产品说明](../work/stageB/video_product_sources.json) · [补充的开发者来源](../work/stageB/publisher_crosschecks.json)

**1 · One More Voyage**　Nookrium · 12-28 23:15:10

【事实】[Planet Exploring Turn Based Strategy - One More Voyage](https://www.youtube.com/watch?v=kUNqTrXci9U)。说明原文有“vital resources to make your next jump”、“points you can invest in permanent upgrades”。博主另列 03:38 “Meta progression”和 06:03 “Warping to new systems”两章，开发者也把跃迁燃料和跨航程升级分开说明。 [频道 RSS](../work/raw/video_prototype/20261229/UCwX8RD5ivBjTm1QHIv7fm_Q.xml) · [开发者商店页](https://store.steampowered.com/app/4567600/?l=english&cc=US)  
【假设】NEO 的铁路远行若把途中燃料和回程升级分别记账，玩家或许更容易说出为什么还想再出发。  
【待验证】用片中两个章节核对“本次航程里花掉什么”“下一趟还能留下什么”，再请试读者在列车方案上各指出一例。(1)(9)(11)(14)(16)

**2 · Growback**　Whipbyte · 12-29 01:29:05

【事实】[Growback Demo](https://store.steampowered.com/app/5616850/Growback_Demo/?l=english&cc=US)。说明原文有“1 seed and preserves the fused canopy graft”、“3 seeds but loses that graft”。两组原值来自草甸试玩的高割、低割说明，分别对应保留和失去嫁接。 [试玩原始说明](../work/supplement_evidence/5616850_details.json) · [独立试玩页时间与入口](../work/supplement_evidence/5616850_product.html)  
【假设】K1 或孵化中的采收如果同时改变眼前收成与已养成能力，选择可能比单看种子数量更有分量。  
【待验证】在试玩提示出现时让试读者先选一处割线，复述种子数和嫁接去留，再与说明逐项对照。(1)(4)(11)(14)(16)

**3 · Porta Westfalica: A Roman Tower Defense**　GameTrailers · 12-29 05:08:59

【事实】[Porta Westfalica: A Roman Tower Defense - Official Announcement Trailer](https://www.youtube.com/watch?v=5AtCrCrmsUI)。说明原文有“the nearest, strongest or fastest enemy”、“review incoming threats”。频道说明列出三种索敌优先级，亦允许波间查看下一轮来敌，开发者页有相应的索敌与波间准备说明。 [频道 RSS](../work/raw/video_prototype/20261229/UCJx5KP-pCUmL9eZUv-mIcNw.xml) · [开发者商店页](https://store.steampowered.com/app/5130340/?l=english&cc=US)  
【假设】在 K2 守点草案中，改变目标优先级可以给同一座塔安排不同任务。  
【待验证】用同一座塔、同一波远近和速度不同的虚构敌人比较两种指令，先记读者预测的首个目标，再对照规则。(11)(14)(16)

**4 · Rob a Dragon**　AnotherBuild · 12-28 18:08:26

【事实】[Rob a Dragon Demo](https://store.steampowered.com/app/5809290/Rob_a_Dragon_Demo/?l=english&cc=US)。说明原文有“Walking and digging on the hoard are noisy.”、“Make too much noise and the dragon stirs”。走动、挖金和惊动龙都有条目原文依据，提示是否有量表尚需实玩。 [试玩原始说明](../work/supplement_evidence/5809290_details.json) · [独立试玩页时间与入口](../work/supplement_evidence/5809290_product.html)  
【假设】K1 或孵化的龙穴采集可以直接用采集声响表示风险，玩家自己决定还要不要再挖。  
【待验证】请试玩者在第一次想停手时指出依据，记录是听到声响、看到龙动，还是始终没察觉风险。(1)(4)(11)(14)(16)

**5 · Wall World Strategy**　GameTrailers · 12-29 04:12:50

【事实】[Wall World Strategy - Official Tower Defense Mode Update Trailer](https://www.youtube.com/watch?v=aZj6uGWAxg0)。说明原文有“set aside colony management”、“defending the Core”。开发者 12-24 17:58:27 已发布塔防模式公告，写明可从主菜单进入。进入今日窗口的是这条新预告。游戏本体的商店说明只用于核对经营背景。 [频道 RSS](../work/raw/video_prototype/20261229/UCJx5KP-pCUmL9eZUv-mIcNw.xml) · [开发者商店页](https://store.steampowered.com/app/4218360/?l=english&cc=US) · [开发者公告原始记录](../work/stageB/publisher_crosschecks.json)  
【假设】K1 / K2 的守城草案若先固定保护对象，就有条件判断哪些经营指令可以留到战后。  
【待验证】给首次查看草案的人一张守城指令表，请其圈出当场必需的操作，并指出核心与来敌，再据回答删减开战前的说明。(11)(14)(16)

**6 · Synergy Keep**　Wizard Grael Studio · 12-29 02:57:33

【事实】[Synergy Keep Demo](https://store.steampowered.com/app/5783880/Synergy_Keep_Demo/?l=english&cc=US)。说明原文有“merge copies to rank them up”、“raise buildings before every auto battle”。试玩范围明确包含招兵、合兵升阶、协同与开战前建造。 [试玩原始说明](../work/supplement_evidence/5783880_details.json) · [独立试玩页时间与入口](../work/supplement_evidence/5783880_product.html)  
【假设】K2 的战前选择如果把合兵带来的升阶和建筑带来的协同分开提示，玩家或许能预判哪支队伍受益。  
【待验证】挑同一阵容的两种调整，请试读者分别预测受益单位，再用实际试玩反馈核对。(11)(14)(16)

**7 · Company of Heroes - Definitive Edition**　IGN · 12-29 00:20:22

【事实】[Company of Heroes - Definitive Edition -- Official Release Date Trailer](https://www.youtube.com/watch?v=pixgMHbGWF8)。说明原文有“Global Unit Control system”、“Auto-Reinforce from HQ”。开发者说明也写到总部范围内可自动补员。该片指向初代决定版，11-26 已报的第三部资料片是另一对象。 [频道 RSS](../work/raw/video_prototype/20261229/UCKy1dAqELo0zrOtPkf0eTMw.xml) · [开发者商店页](https://store.steampowered.com/app/4691270/?l=english&cc=US)  
【假设】K2 多队操作可以保留调度的主动权，把回到总部后的重复补员交给系统。  
【待验证】给读者一组小队指令，请其标出手动下令的位置和自动补员发生的位置，重点检查是否误以为所有地点都能补员。(11)(14)(16)

**8 · There Be Treasure**　GameTrailers · 12-29 06:06:40

【事实】[There Be Treasure - Official Announcement Trailer](https://www.youtube.com/watch?v=9fjdUIpbHgw)。说明原文有“an incremental destruction adventure game”、“scour a beach to locate treasure”。Longshot Studio 把产品标为主动操作的增量游戏，商店说明中有罗盘寻宝、挖掘、打开宝箱与运回船上，原文为 “Haul yer spoils to yer own boat's coffer.” [频道 RSS](../work/raw/video_prototype/20261229/UCJx5KP-pCUmL9eZUv-mIcNw.xml) · [开发者商店页](https://store.steampowered.com/app/5562850/?l=english&cc=US)  
【假设】孵化的寻宝经营若用船舱作为归集点，玩家可能更容易区分“看到宝物”和“完成入库”。  
【待验证】看片并按开发者说明画出一件宝物的去向，请试读者指出何时才算运回，逐一确认预告画面实际给了哪些提示。(11)(14)(16)

**未入正文的五款试玩**　均已核到独立试玩、精确发时与安装入口。下列用途供后续挑选，和正文取舍对应。

| 对象 · 来源 · 发布时间 | 原题、原文与出处 | 我方用途 | 验证办法 |
|---|---|---|---|
| BLOCKWERK · NilsD · 12-28 16:03:48 | 【事实】[BLOCKWERK Demo](https://store.steampowered.com/app/5925730/BLOCKWERK_Demo/?l=english&cc=US) · “belts to the smelter” · [原始说明](../work/supplement_evidence/5925730_details.json) | 【假设】可对照孵化的自动化经营如何替掉手工加工。 | 【待验证】跟一份矿料从开采到入库，记录机器接手了哪道工序。 (11)(14)(16) |
| Double Again · mewrollgames · 12-28 21:37:05 | 【事实】[翻倍召唤师 Demo](https://store.steampowered.com/app/5845450/%E7%BF%BB%E5%80%8D%E5%8F%AC%E5%94%A4%E5%B8%88_Demo/?l=english&cc=US) · “everything from this summon is gone” · [原始说明](../work/supplement_evidence/5845450_details.json) | 【假设】可用来解释 K2 单次召唤承担多大损失。 | 【待验证】请试读者分辨失败后失去的是本次召唤还是整支队伍。 (11)(14)(16) |
| Chroma: Tidy Up The Paint Store! · Blue Door Games · 12-29 01:14:03 | 【事实】[Chroma: Tidy Up The Paint Store! Demo](https://store.steampowered.com/app/5888490/Chroma_Tidy_Up_The_Paint_Store_Demo/?l=english&cc=US) · “Every row you finish lights up.” · [原始说明](../work/supplement_evidence/5888490_details.json) | 【假设】孵化的仓库整理可以用货堆缩小和货架点亮分别表示两种进度。 | 【待验证】请试玩者指出哪种反馈告诉自己“这一排已经完成”。 (11)(14)(16) |
| Icon Hero · 南城工作室 · 12-28 17:19:29 | 【事实】[Icon Hero Demo](https://store.steampowered.com/app/5434390/Icon_Hero_Demo/?l=english&cc=US) · “Choose your formation, plan each turn” · [原始说明](../work/supplement_evidence/5434390_details.json) | 【假设】可用于比较 K2 调阵与换装的选择是否容易区分。 | 【待验证】分别更换阵型和符石，记录回合开始前能否看出差别。 (11)(14)(16) |
| Hamstrr: Run & Roam · Gnova Studio · 12-29 01:19:06 | 【事实】[Hamstrr: Run & Roam Demo](https://store.steampowered.com/app/5893310/Hamstrr_Run_Roam_Demo/?l=english&cc=US) · “the full game picks up your demo hamster” · [原始说明](../work/supplement_evidence/5893310_details.json) | 【假设】可作为孵化类养成试玩衔接正式版的参考。 | 【待验证】先核同一电脑上是否能接续原有宠物，再判断接续提示是否清楚。 (11)(14)(16) |

## 配置版本

版本以本轮冻结输入为准。下列 SHA256 均由阶段 B 的 Python 直接读取文件字节计算，逐一与 BRIEF 的全长小写值核对。sources.yaml 使用当前 v0.4。[实算明细](../work/stageB/selection_audit.json)

| 文件 | 版本 | 实算 SHA256 |
|---|---|---|
| [filter_rules.yaml](../inputs/filter_rules.yaml) | v0.2 | `9280490b54f3200cddb0622ee3f7f224ed8ae03fadf66199a53e016f114fd4da` |
| [sources.yaml](../inputs/sources.yaml) | v0.4 | `a11456c217cf618da96340d31d043fa99b4cb5d9efc83b2a4f9239b058806b09` |
| [video_sources_v1.md](../inputs/video_sources_v1.md) | v1 | `90ca42796139e86b9f5056e9bb5a5a1ea468b62799794a8bbf3af6d1417f41b0` |
| [video_sources_scan_rules_v1.md](../inputs/video_sources_scan_rules_v1.md) | v1 | `d27dc1f89cb6367827043f5158e038ccd2e0125974951c70aff476620252d58c` |
| [FORMAT_v3.md](../inputs/FORMAT_v3.md) | v3 | `65d05f3329dc1f7658954b362a02b3b16328ff47b29e426ef292e1a6800c5731` |
