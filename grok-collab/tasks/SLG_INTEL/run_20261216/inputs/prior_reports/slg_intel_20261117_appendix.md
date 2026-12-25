# SLG_INTEL 日报附录 · 2026-11-17

## 五维分数与分级

按 `inputs/filter_rules.yaml` v0.2 执行。D1 有启发、D2 能拿来做、D3 有可看视频或试玩、D4 贴近课题、D5 海外语境，各为 0–2；分数是本轮编辑判断，不是来源发布的产品评级或经营数据。D5=1 仅表示英文海外频道或商店语境，未据此推断海外买量效果；热度不单独决定 S。

先核启停、reject 与 topics，再评分、执行 actionable_gate、按作品聚簇和去重，最后按具体用法排序。下表对象均由已抓 YouTube 单条记录命中 `creator: YouTube`；预告另命中 `video_proto: trailer`，实玩依据标题、说明中的 gameplay、自动战斗或策略内容筛选。英文词按完整词意判断，不用 `ad`、`AI` 的任意子串凑话题。综合频道的合集、经营预告和生存动画已单独复核题材。

S=合计至少 8 且 D2=2、D3=2；A=6–7；B=4–5；C=低于 4，或 actionable_gate 未通过而直接降 C。D3 是媒介可访问性，不能单独证明其属于可参考视频原型；背景访谈和赛事祝贺片即使链接可开，也不计入原型数。入正文对象全部 D2=2，排序兼顾课题关联与用法的具体程度。

| 对象 | 源 | D1 / D2 / D3 / D4 / D5；合计 | 级 | 是否进正文 | 是否视频原型 |
|---|---|---|---|---|---|
| [Topdeck Automat](https://www.youtube.com/watch?v=iQ_dP5uLMhw) | video_prototype · Wanderbots；已抓 Steam 说明补证 | 2 / 2 / 2 / 2 / 1；9 | S | 是，正文 1 | 是，观看页已核 |
| [Clicky Islands](https://www.youtube.com/watch?v=nddYrxjBNYE) | video_prototype · GameTrailers | 1 / 2 / 2 / 2 / 1；8 | S | 是，正文 2 | 是，观看页已核 |
| [Dungeonbound](https://www.youtube.com/watch?v=kOMeDwrnw1I) | video_prototype · Wanderbots；已抓 Steam 说明限定模式 | 1 / 2 / 2 / 2 / 1；8 | S | 是，正文 3 | 是，观看页已核 |
| [Bannerlings](https://www.youtube.com/watch?v=QX69jucH1TE) | video_prototype · Retromation；已抓 Steam 说明补证 | 1 / 2 / 2 / 2 / 1；8 | S | 是，正文 4 | 是，观看页已核 |
| [Order of Battle: World War II](https://www.youtube.com/watch?v=LKHGGVZzYLI) | video_prototype · Nookrium；已抓 Steam 说明补证 | 1 / 2 / 2 / 2 / 1；8 | S | 是，正文 5 | 是，观看页已核 |
| [Surviving Mars: Relaunched](https://www.youtube.com/watch?v=bncci92YznI) | video_prototype · quill18 | 1 / 2 / 2 / 1 / 1；7 | A | 是，正文 6 | 是，观看页已核 |
| [Steam 自动战斗节合集](https://www.youtube.com/watch?v=5ZBH_sVLHZk) | video_prototype · Steam | 1 / 2 / 2 / 1 / 1；7 | A | 是，正文 7 | 是，观看页已核，整片只计一条 |
| [The Road of Dust and Sorrow](https://www.youtube.com/watch?v=yqBJR6jUlV4) | video_prototype · GameTrailers | 1 / 0 / 2 / 1 / 1；5 | C（gate 降级） | 否 | 否，仅保留候选核验记录 |
| [Embark 开发经历访谈](https://www.youtube.com/watch?v=6qvw1UoxEpE) | video_prototype · PocketGamerbiz | 0 / 0 / 2 / 0 / 1；3 | C | 否 | 否，背景访谈 |
| [RoK 赛事祝贺片](https://www.youtube.com/watch?v=L-5vUlZkz9I) | video_prototype · Rise of Kingdoms | 0 / 0 / 2 / 1 / 1；4 | C（gate 降级） | 否 | 否，未建立玩法参考点 |

《The Road of Dust and Sorrow》的现有说明只有母女求生的动画剧情，无法提炼有辨识度且有证据支撑的玩法或镜头改法，D2=0；访谈及赛事祝贺片同样没有可交付的具体改编用法。其余入选用法见正文，均交给明确岗位准备草案或对照页，不表示本轮已派单、立项或执行制作。

按 7 天同对象合并：YouTube 视频与对应 Steam 说明归到同一作品，Steam 自动战斗节整片按一个合集对象计数，不拆片中游戏扩充条数。同一频道不同作品分别评分。已逐一比对 `inputs/prior_reports/`、`inputs/already_listed_prototypes.txt` 和 `inputs/weekly_candidates_*.md`：正文作品及视频 ID 均无命中；尤其未重用 11-16 日报的 8 条作品及片源。TopN 目标 6–8、上限 8，本轮保留 7 条；可参考视频原型 7 条，无数量缺口。

## 抓取统计

采集数取各源 `work/raw/<源>/20261117.status.json` 的 `count`，并与对应 JSONL 行数核对；入报数与拒收数由本轮筛选逐条计数。“拒收”仅指未进今日日报正文，包括留给周一的快照，不表示删除 raw。停用源仅在下一节记载，不列入条目或以下统计行。阶段 A 汇总的标准条目为 57 条；本轮入报 7 条，未入报 50 条，来源与计数证据分别为 `work/fetch_summary.md`、各源 JSONL 及 `work/write_evidence/selection_audit.json`。

| 源 | 采集数 | 入报数 | 拒收数 | 状态或失败原因 |
|---|---:|---:|---:|---|
| video_prototype | 10 | 7 | 3 | 部分成功；候选 8 条，入选原型 7 条；动画剧情、背景访谈、赛事祝贺各未入报 |
| creator_play | 0 | 0 | 0 | 缺口或未采；公开帖子视频核验未完成、接口风控等，逐源见下一节 |
| store_public | 47 | 0 | 47 | 部分成功；商店快照、版本或活动说明留周一，新视频原型无入选 |
| steam_public | 0 | 0 | 0 | 已读公开页与预告元数据，但无独立入库的窗口内新视频；说明只补证已有 YouTube 对象 |
| sensortower_public | 0 | 0 | 0 | 公开博客未核到窗口内可观看素材案例；未采周报榜单 |
| ad_library_public | 0 | 0 | 0 | Google 检索未完成，Meta、TikTok 维持缺口 |
| x_public | 0 | 0 | 0 | 账号清单待补 |
| industry_news | 0 | 0 | 0 | RSS 列表待补 |
| feishu_internal | 0 | 0 | 0 | 未采；仅阅读本地 Jarvis 收件，不重抓飞书 |
| datalens_creative | 0 | 0 | 0 | 未采；登录态源 |
| sensortower | 0 | 0 | 0 | 未采；登录态源 |
| xiaohongshu | 0 | 0 | 0 | 未采；登录态源 |
| agg | 0 | 0 | 0 | 未采；登录态源 |
| ux_insights | 0 | 0 | 0 | 未采；登录态源 |
| own_perf | 0 | 0 | 0 | 未采；登录态源 |
| steam_next_fest | 0 | 0 | 0 | 未采；开展前不当日常源 |

【事实】视频窗口沿用阶段 A：发布时间晚于 `2026-11-16T06:41:00+08:00`，且不晚于各条抓取时间；近 90 天日常源判定线为 `2026-08-19T00:00:00+08:00`。`video_prototype` 状态记录的日常源为 25 个，指定防重复、非日更源为 8 个；这些是扫描口径，不是新增视频数。阶段 B 没有新增候选或重扫频道，仅核对已抓候选的观看链接。

【事实】阶段 A 视频原型候选 8 条，来自 `20261117.jsonl` 的 `metrics.is_video_proto`；阶段 B 轻量核验这 8 个观看页均返回 HTTP 200、相符视频 ID 与标题、`playabilityStatus.status=OK`，并带播放数据，最终 7 条入选。核验发生于机器时间 `2026-11-17T07:29:00.010349+08:00` 至 `2026-11-17T07:29:02.055339+08:00`（请求起始时间）；逐条证据见 `work/write_evidence/link_checks.json` 与同目录观看页快照。未下载视频、未登录、未声称已逐帧观看或完成实机体验；正文事实采用已抓视频说明和商店说明的归属表述。其余两条评分视频的 D3 依据阶段 A 留存的 oEmbed 200、标题及 iframe，均不计原型。

【事实】商店状态原值：覆盖 31 款，Google Play 成功 29 条、缺口 2 款，iOS 成功 18 条，合计 47 条；GP 同平台基线变化 5 款。iOS 的 18 条均缺同平台昨日基线，`baseline_missing=true`；其中 5 条仅由更新日期回退命中，不与 GP 的 5 款合并成新增趋势。来源：`work/raw/store_public/20261117.status.json`、`20261117.coverage.json`、`20261117.jsonl` 和 `work/fetch_summary.md`。商店核到的展示视频 2 个都是窗口前旧片，未用于补足日报。未搬用安装档、评分、下载估算或收入数字作效果判断。

## 未采到的源

以下状态均来自阶段 A 的 `.status.json`、`.error`、`.scan.json` 及 `work/fetch_summary.md`；阶段 B 未尝试补抓。

| 源或入口 | 本轮状态与缺口 |
|---|---|
| Kingshot 视频频道 | 缺口；RSS 为空，最近视频未核到，商店页可读不能替代视频 |
| 试玩广告合集频道 | 缺口；扩充后的源清单仍未核到专门合集频道 |
| Google Ads Transparency | 缺口；仅落地页可开，检索未完成，没有可入报广告 |
| Meta Ad Library | 缺口；本轮未请求、未取得素材，不写成已能抓 |
| TikTok 广告库 | 缺口；本轮未请求、未取得素材，不写成已能抓 |
| Steam 独立新视频 | 缺口；公开页和元数据已读，未核到窗口内可独立新增的预告或实玩 |
| Steam Next Fest | 未采；当前仅有 2027-02 预告页，开展前不当日常源 |
| r/iosgaming | 缺口；帖子内视频发布时间与链接核验未完成 |
| r/AndroidGaming | 缺口；HTTP 429 |
| Pocket Gamer | 缺口；公开页未取得含可靠发布时间和可验视频的帖子 |
| TouchArcade 公开帖子 | 缺口；未取得含可靠发布时间和可验视频的帖子 |
| mobilegamer.biz | 缺口；未取得含可靠发布时间和可验视频的帖子 |
| Sensor Tower 公开帖子与博客 | 缺口；未核到窗口内可观看素材或试玩案例，未采周报榜单 |
| GameRefinery, a Liftoff Company | 缺口；未取得含可靠发布时间和可验视频的帖子 |
| SLG军师玖月 | 缺口；公开投稿接口风控，`code=-799` |
| SLG伯约 | 缺口；HTTP 412 |
| x_public | 未采；账号清单待补 |
| industry_news | 未采；RSS 列表待补 |
| Total Battle: War Strategy · Google Play | 未采；清单包名与链接待补，未猜包名；给定 iOS 页已采 |
| Puzzles & Survival · Google Play | 未采；清单包名与链接待补，未猜包名；给定 iOS 页已采 |
| feishu_internal | 未采；不登录、不读群、不重抓；本地 Jarvis 收件不是本轮平台采集 |
| datalens_creative | 未采；登录态源 |
| sensortower | 未采；登录态源 |
| xiaohongshu | 未采；登录态源 |
| agg | 未采；登录态源 |
| ux_insights | 未采；登录态源，未打开内部详情 |
| own_perf | 未采；登录态源 |
| github | 未采；`enabled:false`，停用不抓，采集数 0，无内容条目 |
| TapTap 安卓预约榜 | 未采；`creators_disabled`，停用不抓，采集数 0，无内容条目 |
| Apk Gaming | 未采；`creators_disabled`，停用不抓，采集数 0，无内容条目 |
| Deconstructor of Fun | 未采；`creators_disabled`，停用不抓，采集数 0，不作为视频原型 |
| Aliensrock / aliensrock | 未采；creator_play 标记非 P0，本轮没有视频主源补入 |
| Olexa | 未采；非 P0 |
| hearthside | 未采；非 P0 |
| Game Này Hay Nha!!! | 未采；非 P0 |
| cozyarigames | 未采；非 P0 |
| r/incremental_games | 未采；非 P0 |
| r/4Xgaming | 未采；非 P0 |
| r/StrategyGames | 未采；非 P0 |
| Pocket Tactics | 未采；非 P0 |
| Naavik | 未采；非 P0 |
| 谜之声 | 未采；非 P0 |
| 仓了个鼠 | 未采；非 P0 |
| 战局观察员 | 未采；非 P0 |
| 小杨游戏日记 | 未采；非 P0 |
| 小木游戏情报 | 未采；非 P0 |
| 鱼哥游戏测评 | 未采；非 P0 |
| TapTap 安卓热门榜 | 未采；非 P0 |
| TapTap 安卓热卖榜 | 未采；非 P0 |
| TapTap Global 热门榜 | 未采；非 P0 |

TouchArcade、Homa、Voodoo、Lilith、Kwalee、FunPlus、Supersonic、Whiteout Survival 的频道只做防重复核时，不承担日更供片；Age of Apes、Puzzles & Survival、Miniclip 最近发布早于日常扫描判定线，不用旧片补数。Last War、Age of Apes、Puzzles & Survival 的频道身份不升级为“官方”。creator_play 中 Retromation、Wanderbots、Nookrium、quill18 等的非 P0 标记仅针对该支路，它们已由 video_prototype 扫描，未误记为整体未采。其余 RSS 正常但窗口内没有合格新片的源，不等同于抓取失败。

## 用到的 UX 理论清单条目

来源为 `inputs/UX_theory_checklist.md` v1。实际用于成稿的是 **4、11、13、14、16**；编号仅放附录。下表逐项说明应用或未用原因，重点核过 6、9、11、12 的证据边界。

| 编号 | 本轮处理 |
|---|---|
| 1 | 未用作玩家需求结论：没有访谈或玩家任务研究，正文只提改编用途 |
| 2 | 未用：没有足够证据判断玩家类型，不给产品贴“全都满足”标签 |
| 3 | 未用：未完成动机模型标注，不把主观爽感当玩家动机事实 |
| 4 | 使用：将点击、招募、合成、补给等机制，与生产交接、分工变化等动态相连；“掌控感、可理解性”只作为待验证体验假设 |
| 5 | 未完整使用：缺少实机过程、长期循环与付费点证据，不编 30 秒、5 分钟、1 天循环 |
| 6 | 已核查、不适用：没有引用下载或收入估算，不把模型量级当真实经营结果 |
| 7 | 未用：没有以评论数估销量 |
| 8 | 未用：没有投放量与自然量拆分，未称任何作品为自然爆款 |
| 9 | 已核查但未满足独立三角验证：视频说明与商店文案可能同源，页面可开也不证明玩法有效；只支持“来源如此描述”，不支持效果或市场结论 |
| 10 | 未满足产品成效前提：缺少量级、留存或回本证据；按本轮日报口径收录可用灵感，不把它们认定为已跑通或应放量的方向 |
| 11 | 使用：下节分列事实、假设、待验证；每个改编假设写出验证方法 |
| 12 | 已核查但未完成成败样本对照：raw 没有同口径失败或下滑样本，故不推断玩法成功率或趋势 |
| 13 | 使用：样本来自公开英文创作者与平台预告，偏内容创作与端游展示，不代表海外移动 SLG 用户总体 |
| 14 | 使用：保持阶段 A 视频窗口、平台与发布时间边界；不把 iOS 日期回退混作 GP 基线差异，不把旧游戏的新视频称为新品上线 |
| 15 | 未用作已完成验证：本轮没有亲玩前 30 分钟、录屏或逐帧核看，不把二手说明升级为实机结论 |
| 16 | 使用：正文每条都有具体产物、负责岗位和拍板字段，后续执行仍是建议 |

## 原文摘录

### 【事实】来源记载、片源与留存证据

以下原文均来自 RD 已抓数据；英语只保留原题与关键句，其余解释使用简体中文。视频标题、说明与商店文案是“该来源如何描述”的事实，不是 UX 实机验证结果。视频主记录统一位于 `work/raw/video_prototype/20261117.jsonl`，说明原文位于 `20261117.candidates.json` 及各记录 `raw_ref` 指向的 RSS XML；按以下视频 ID 可精确定位。

- **正文 1 · Topdeck Automat**：Wanderbots，原题 “Extremely Fresh Take On The Auto-Battle Roguelike Formula! - Topdeck Automat”；说明摘录 “The roguelike auto-battler where your deck prints itself!”、“Supply a brave worker droid with synergistic blueprints”。[蓝图实玩](https://www.youtube.com/watch?v=iQ_dP5uLMhw)。对应已抓 `work/raw/steam_public/20261117/4321920_appdetails.json` 的 `detailed_description` 也记载打印机器人随机输出卡牌和被动模块；两份文案可能同源，不当独立效果验证。
- **正文 2 · Clicky Islands**：GameTrailers，原题 “Clicky Islands - Official Launch Trailer”；说明摘录 “Players start by clicking to gather resources, then recruit workers to automate production and expand their islands.”。[经营预告](https://www.youtube.com/watch?v=nddYrxjBNYE)。同一说明还记载解锁建筑、提高生产效率和发展资源链；本轮未对联动 IP 或授权关系作判断。
- **正文 3 · Dungeonbound**：Wanderbots，原题 “Eating Swords To Become UNBELIEVABLY Broken - Dungeonbound”；说明摘录 “Death just sends you home with the loot. Merge gear, buy upgrades, descend again.”。[地牢实玩](https://www.youtube.com/watch?v=kOMeDwrnw1I)。`work/raw/steam_public/20261117/5200620_appdetails.json` 在 “The Long Haul” 下写 “You keep the loot, the levels and the upgrades, and go again.”，但 “The Climb” 写 “Lose your last heart and the build is destroyed.”；因此保留成长只按增量模式引用，未把视频标题里的夸张效果当测量结果。
- **正文 4 · Bannerlings**：Retromation，原题 “New Roguelike Army Building Autobattler | Bannerlings”；说明将 Let's Try 定义为初次上手预览。[组军实玩](https://www.youtube.com/watch?v=QX69jucH1TE)。`work/raw/steam_public/20261117/4613340_appdetails.json` 摘录 “Recruit Bannerlings, place them in formation, fuse them into stronger and specialized versions, and stack emblems to further upgrade them.”；这些机制表述归属于商店说明，未声称逐项在视频画面核见。
- **正文 5 · Order of Battle: World War II**：Nookrium，原题 “Free Hex Based Strategy Wargame - Order of Battle: World War 2”。[策略实玩](https://www.youtube.com/watch?v=LKHGGVZzYLI)。`work/raw/steam_public/20261117/312450_appdetails.json` 摘录 “a unique supply system also plays a key factor that directly affects the combat efficiency of the units.”，并记载切断补给与包围；不根据视频标题推断完整游戏所有内容免费。
- **正文 6 · Surviving Mars: Relaunched**：quill18，原题 “EARTH SUCKS! Let's go to Mars! - Surviving Mars: Relaunched [All DLC] - Stream 2”；说明摘录 “Playing as Terraforming Initiative / Agronomist / Green Mars Coalition: Let's Make Mars Green Again!”。[火星实玩](https://www.youtube.com/watch?v=bncci92YznI)。这仅证明本片说明中的选择与目标，不证明本片已完成绿化，也不证明修复设施就是其实际机制。
- **正文 7 · Steam 自动战斗节合集**：Steam，原题 “Steam Auto-Battler RPG Fest 2026: Official Trailer”；说明摘录 “Games where the combat is automated to free you up to do other stuff.”。[合集预告](https://www.youtube.com/watch?v=5ZBH_sVLHZk)。原说明时间码 `00:15 Gladiabots`、`00:27 Teamfight Manager`、`00:44 Mechabellum`；时间码直接照抄原值，不是本轮画面标注。此合集只计一个片源，不把片中游戏视为本轮新增独立视频。
- **未入报 · The Road of Dust and Sorrow**：GameTrailers，原题 “The Road of Dust and Sorrow - Official Animated Release Date Trailer”；说明摘录 “as a mother and daughter do what's necessary to survive a brutal world.”。[动画预告](https://www.youtube.com/watch?v=yqBJR6jUlV4)。现有材料是动画剧情简介，具体玩法和可迁移镜头缺少依据，gate 降 C。
- **未入报 · PocketGamerbiz 背景访谈**：原题 “Superstar Fireside Chat: 25 Years In Game Development - Interview With Embark’s Executive Producer.”。[访谈原片](https://www.youtube.com/watch?v=6qvw1UoxEpE)。说明为开发经历访谈，未给出可用于本轮课题的具体玩法或素材改法；不计视频原型。
- **未入报 · Rise of Kingdoms 赛事祝贺片**：原题 “Final moments of the Grand Prix 2026! Congratulations to SBER! #riseofkingdoms #gaming”（标签间空白按展示整理）；原说明为空。[赛事原片](https://www.youtube.com/watch?v=L-5vUlZkz9I)。raw 的 `candidate_exclusion_reason` 为“赛事祝贺短片，元数据未显示玩法展示；只作竞品发布备查”；不计视频原型。

【事实】以下商店变更仅留给周一周报，今天不据此编写市场趋势。原值逐项取 `work/raw/store_public/20261117.jsonl` 的 `metrics.baseline_values`、当前值及 `changed_fields`；昨日值沿用阶段 A 留存，本阶段未访问昨日 run。

| 对象与平台 | 来源所存昨日值 | 来源所存本轮值 | 处理 |
|---|---|---|---|
| Kingshot · GP | `updated_on=2026-10-30` | `updated_on=2026-11-13` | 只存日期差异，留周一 |
| Last Z: Survival Shooter · GP | `version=1.250.732`；`updated_on=2026-11-09` | `version=1.250.733`；`updated_on=2026-11-14` | 版本与日期差异，留周一 |
| Last Asylum: Plague · GP | `version=1.0.116`；`updated_on=2026-11-12` | `version=1.0.117`；`updated_on=2026-11-16` | 版本与日期差异，留周一 |
| Evony · GP | `updated_on=2026-11-14` | `updated_on=2026-11-16` | 只存日期差异，留周一 |
| Z Route: Redemption · GP | `version=1.42.01` | `version=1.42.06` | 只存版本差异，留周一 |

### 【假设】我方改编与验证方法

| 正文对象 | 改编假设，不是已验证效果 | 验证方法与交付责任 |
|---|---|---|
| Topdeck Automat | 蓝图→打印→攻击变化能让科技题材中的成长原因更易理解 | 创意策划与产品策划准备固定敌人和机位的前后分镜，UX 走查能否指出变化来自哪张蓝图 |
| Clicky Islands | 工人接手重复采集后，用新产线目标可继续保持经营选择 | 产品策划与素材制作画交接草图，UX 检查玩家能否找到自动化后的下一步操作 |
| Dungeonbound | 清楚展示失败后保留的收益，可能让再次进入有明确目的 | 产品策划与 UX 走查结算流程，要求区分保留、损失和下一次可用的装备；不推断留存提升 |
| Bannerlings | 合成后职责改变比单纯战力数字更容易解释阵容成长 | 产品策划与创意策划做同敌阵对照，UX 检查能否复述合成后该单位承担什么任务 |
| Order of Battle | 路线连通状态与单位反馈同步展示，可能让包围和补给更易理解 | 产品策划与 UX 做俯视对照图，检查能否指出路线变化及战斗差异的原因 |
| Surviving Mars | 将环境复苏设为经营回报，可能增强建设目标的可见性 | 创意策划与素材制作做同机位改编草图，走查能否把操作与场景结果对应；“修复设施”是我方草案，不是原作已核机制 |
| Steam 合集 | 比较不同自动战斗作品的决策位置，有助于避免原型只剩被动观看 | 产品策划与 UX 记录战前、战中、战后决策对照，为我方原型保留可解释的选择；具体作品差异仍待观看确认 |

### 【待验证】内容边界与周一待办

- 所有入选片源的可打开状态已核，但玩法细节仍以已抓说明为依据；视频画面、时序、可复刻程度、移动端适配和产品实际承接待产品策划或 UX 后续核看、实机验证。本轮没有下载、上传、制作、投放或给他人发消息。
- 没有这些方向的成熟队列、留存、回本或独立素材效果证据，不称为爆款、胜出方向或应扩大投入的结论；分镜可读性也不能替代后端承接验证。
- **Jarvis 飞书梳理转述，UX 未核实**：`inputs/jarvis_fyi_20261116.md` 中 Ashshot: Survival 的机制、评级与人员观点仍为转述；[飞书说明](https://funplus.feishu.cn/wiki/UY2mw91PgiDZzjkYvWKcmqd8nug)与[飞书录屏](https://funplus.feishu.cn/file/MfoRbTdDkouy5uxsOttc5o6Xn9g)本轮未访问、未观看，不计为已核验可播放视频原型，不进今日日报正文，留给周一引用核对。
- **Jarvis 飞书梳理转述，UX 未核实**：同份收件中的休闲监控、Castaway Clash、Lost Day: Survival 素材周报及孵化动态，仅保留原收件为周一待办，不重评、不改写结论；缺素材链接的条目不能转为视频原型。Lost Day 已在已列原型清单中，后续不得重复当作新增。
- `inputs/jarvis_fyi_20261113.md` 作为历史收件参考，未把其旧片或转述补入正文；其中主体归属疑点维持待验证，“造个英雄”维持链接待补。其转述统一适用“Jarvis 飞书梳理转述，UX 未核实”。
- 商店版本与日期差异、iOS 缺基线记录以及不具备已核视频的飞书收件，均仅在本附录注明留给周一周报；今日未生成周报文件。

## 配置版本

以下 SHA256 由 Python `hashlib.sha256` 对 RD 的 `inputs` 实际文件字节计算，均为全长小写，并与 `BRIEF.md` 核对一致。`FORMAT_v3.md` 内沿用的来源版本旧字样不覆盖本轮已冻结的 `sources.yaml` **v0.4**；输入文件未改动。

| 文件 | 实际版本 | SHA256 | 与 BRIEF |
|---|---|---|---|
| `inputs/filter_rules.yaml` | v0.2 | `9280490b54f3200cddb0622ee3f7f224ed8ae03fadf66199a53e016f114fd4da` | 一致 |
| `inputs/sources.yaml` | v0.4 | `a11456c217cf618da96340d31d043fa99b4cb5d9efc83b2a4f9239b058806b09` | 一致 |
| `inputs/video_sources_v1.md` | v1 | `90ca42796139e86b9f5056e9bb5a5a1ea468b62799794a8bbf3af6d1417f41b0` | 一致 |
| `inputs/video_sources_scan_rules_v1.md` | v1 | `d27dc1f89cb6367827043f5158e038ccd2e0125974951c70aff476620252d58c` | 一致 |
| `inputs/FORMAT_v3.md` | v3 | `65d05f3329dc1f7658954b362a02b3b16328ff47b29e426ef292e1a6800c5731` | 一致 |

定位采用 `inputs/POSITIONING_v1.1.md` v1.1；理论清单采用 `inputs/UX_theory_checklist.md` v1。只读文件交付前后字节核对记录见 `work/write_evidence/protected_hashes_before.json` 与 `reports/selfcheck_20261117.txt`；日报、附录和自检的实际文件 SHA 另写入 `EXIT_write.json`。
