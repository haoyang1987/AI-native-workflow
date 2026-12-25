# SLG_INTEL 日报附录 · 2026-11-24

## 五维分数与分级

评分按 filter_rules.yaml v0.2：D1 有启发、D2 能拿来做、D3 有可看视频或试玩、D4 贴近课题、D5 海外语境，各 0–2。写得出「我们能怎么用」且 D3=2 才进正文。同对象 7 天内合并：《Australia Did It》在 11-18 已报守列车包装，今日 Retromation 新片标题为单位合成，不进正文充数；《Worms: Galactic Tactics》在 11-23 已报玩法总览，今日 IGN 与 GameTrailers 的 Smart Gun 预告合并为同一对象，不进正文。

| 对象 | 源 | D1–D5 与合计 | 级 | 是否进正文 | 是否视频原型 |
|---|---|---|---|---|---|
| Thveit | video_prototype / Nookrium | 2+2+2+2+2=10 | S | 是（条1） | 是 |
| Exodus Core | video_prototype / Splattercatgaming | 2+2+2+2+2=10 | S | 是（条2） | 是 |
| Hadean Tactics | video_prototype / GameTrailers | 2+2+2+2+2=10 | S | 是（条3） | 是 |
| Foxhole Engines of War | video_prototype / GameTrailers | 1+2+2+2+2=9 | S | 是（条4） | 是 |
| Surviving Mars: Relaunched | video_prototype / quill18 | 2+2+2+2+2=10 | S | 是（条5） | 是 |
| Workers & Resources: Soviet Republic Space Program | video_prototype / GameTrailers | 2+2+2+2+2=10 | S | 是（条6） | 是 |
| Farmer's Dynasty 2 | video_prototype / GameTrailers | 1+2+2+1+2=8 | S | 是（条7） | 是 |
| Call of Dragons 新英雄/神器/战宠预告 | video_prototype / Call of Dragons | 1+2+2+2+2=9 | S | 是（条8） | 是 |
| Australia Did It（单位合成新片） | video_prototype / Retromation | — | C | 否（7 天内同对象，11-18 已报；新片标题留作附录） | 是 |
| Worms: Galactic Tactics Smart Gun | video_prototype / IGN（同对象另有 GameTrailers） | — | C | 否（7 天内同对象，11-23 已报玩法总览） | 是 |
| Warhammer 40,000: Dawn of War 4 Commander Edition | video_prototype / IGN | — | C | 否（预告说明以版本捆绑和抢先体验为主，写不出具体机制用法） | 是 |
| Descent of Lunaris | video_prototype / Wanderbots | 1+0+2+1+2=6（D2=0，降 C） | C | 否（科幻地牢爬塔，写不出更具体的课题用法） | 是 |
| Rise of Kingdoms Pass 4 | video_prototype / Rise of Kingdoms | — | C | 否（无视频说明，标题只写通行证开战，写不出具体用法） | 是 |
| Peasant Powered Portugal Ep 19 | video_prototype / quill18 | — | C | 否（长线大策略系列续集，写不出新的课题用法） | 是 |
| 监测清单纯商店变更 8 款 | store_public | — | C | 否（按规则攒入周报） | 否 |

## 抓取统计

阶段 A 在 box 上用与公司 PC 相同的管理脚本完成（EXIT_fetch PASS，session slg20261124_fetch，2026-11-24T07:09:21+08:00）。标准条目 61，视频原型候选 15，GP 相对 11-23 可比变化 8 款。本轮 ListMachines 显示公司 PC BJQJPC-0853 为 disconnected，未派 Codex；成稿由 UX 在 box 按 FORMAT_v3 完成，不伪称 EXIT_write。

| 源 | 采集数 | 入报数 | 拒收或未用 | 状态或失败原因 |
|---|---:|---:|---|---|
| video_prototype | 15 | 8 | 其余窗口内条目未入正文，或为 7 天去重/口径不符 | 部分成功；Deconstructor of Fun 停用不抓；Kingshot RSS 为空；25 个日常源完成扫描，8 个频道仅防重复 |
| creator_play | 0 | 0 | — | 缺口或未采（停用源 + 公开页未取得可靠时间与可验视频；Bilibili 风控 -799，Reddit 404/429） |
| store_public | 46 | 0（纯变更进周报） | 8 款 GP 可比变化全部留给周报 | 部分成功；Total Battle、Puzzles & Survival GP 包名待补；Rush of Kings GP 404 |
| steam_public | 0 | 0 | — | 未核到可独立入库的窗口内新视频；已有 YouTube 实玩不重复计数 |
| sensortower_public | 0 | 0 | — | 公开博客未核到窗口内可观看素材；脚本汇总误留「周五」字样，实际今日是周二，结果仍为 0 条 |
| ad_library_public | 0 | 0 | — | Google Ads Transparency 落地页可开、检索未完成，标缺口；Meta / TikTok 维持缺口 |
| x_public | 0 | 0 | — | 账号清单待补 |
| industry_news | 0 | 0 | — | RSS 列表待补 |
| github | 0 | 0 | — | 停用不抓 |
| feishu_internal | 0 | 0 | — | 不重抓；飞书群未接入；inbox 自 11-16 后再无新转条目，本轮未改写飞书结论 |
| 登录态源（datalens_creative、sensortower、xiaohongshu、agg、ux_insights、own_perf） | 0 | 0 | — | 未采 |
| steam_next_fest | 0 | 0 | — | 开展前不当日常源（仅有 2027-02 预告页） |

视频原型候选 15 条，正文入选 8 条（均为已核 oEmbed HTTP 200 的 YouTube 实玩或预告）。父端抽查：正文 8 条链接再次请求 YouTube oEmbed，均返回 HTTP 200 且 type=video。

## 未采到的源

- Kingshot：RSS feed 为空，最近视频未核到。
- 试玩广告合集频道仍缺；Google Ads Transparency 落地页可开，检索未完成。
- Meta Ad Library、TikTok 广告库：维持缺口，不写成已能抓。
- creator_play 的 X / 博客公开页未取得含可靠发布时间与可验视频的帖子；Bilibili 风控；Reddit 404/429。
- x_public 账号清单待补；industry_news RSS 列表待补。
- 登录态源（Datalens、adclaw Sensor Tower、小红书、AGG、UX Insights、own_perf）未采。
- Steam Next Fest：开展前不当日常源（仅有 2027-02 预告页）。
- 飞书群未接入，不重抓。
- TouchArcade、Homa、Voodoo、Lilith、Kwalee、FunPlus、Supersonic、Whiteout Survival 官方只作防重复核时，不指望供新片。
- Deconstructor of Fun、Apk Gaming、TapTap 安卓预约榜、github 停用不抓。
- 抓取汇总有一处仍写「早于 2026-08-25」，本轮日常扫描判定线以 ACTIVE 常量 2026-08-26T00:00:00+08:00 及扫描表为准。

## 用到的 UX 理论清单条目

用到：(4) 用机制说明对应何种可见体验；(11) 事实、假设、待验证分开；(14) 统一用 11-23 06:11 之后至今日的窗口，并沿用 11-23 商店基线；(16) 每条正文都写出可交给谁的下一步。

未用原因：本交件是公开视频与商店扫描，不是单款深拆或销量估计。(1)(2)(3)(5) 需要实机和玩家任务深拆；(6)(7)(8) 本轮没有采用新的下载或评论估数；(9) 多数条目目前只有频道说明/预告文案与可打开链接，未形成第二条独立来源；(10) 先不把未跑通产品的预当素材方案；(12) 已把 7 天内同对象、地牢爬塔和空说明预告排除，但未另列失败对照样本；(13) 未使用评论区样本；(15) 未实机前 30 分钟，机制细节以已抓说明为准，画面仍待创意策划看片。

## 原文摘录

事实 / 假设 / 待验证分开。0 编造。未下载、未观看视频文件；「看到了什么」只依据频道标题、RSS/预告说明和已核 oEmbed。

1. Thveit  
   - 事实：Nookrium 标题为 “Norse Folklore Settlement Builder - Thveit”；说明写 cozy Norse settlement builder，changing seasons, ancient beliefs, and folklore creatures shape the fate of your settlements；Guide your settlers, manage resources, and grow a thriving community as humans and mythical beings learn to live side by side。链接 https://www.youtube.com/watch?v=JA5DzWzEKvc ，oEmbed HTTP 200。Steam 页由说明给出：https://store.steampowered.com/app/3924780/Thveit/  
   - 假设：季节和民俗事件可以拍成聚落外观或危机的可见变化。  
   - 待验证：实玩画面是否真把这三类条件分开表现；创意策划看片后确认。

2. Exodus Core  
   - 事实：Splattercatgaming 标题为 “A New Post Apocalyptic Heavy Mech Strategy RPG! - Exodus Core”；说明写 lead a team of mech pilots into an alien apocalypse to reclaim the surface of the world，并给 Steam 页 https://store.steampowered.com/app/3692020/Exodus_Core/ 。链接 https://www.youtube.com/watch?v=D92mJRMevCY ，oEmbed HTTP 200。  
   - 假设：“编队”和“夺回地表”能在同一条可见链条里被看懂。  
   - 待验证：实玩是否展示夺回区域的结果，而非只展示机甲战斗。

3. Hadean Tactics  
   - 事实：GameTrailers 标题为 “Hadean Tactics - Official Nintendo Switch Launch Trailer”；说明写 roguelike deckbuilding game fused with autobattler elements，Use your cards to influence the actions of your units and help your Hero defeat the Six Wings of Hell，并写 Take a look at gameplay from Hadean Tactics in this trailer。链接 https://www.youtube.com/watch?v=bRSFR6qBJPo ，oEmbed HTTP 200。说明还写 Switch 发售日为 2026-11-25，Steam 已上线。  
   - 假设：出牌和单位行动变化可以放到同一机位里对照。  
   - 待验证：预告里的实机是否足够看清单张牌与行动的对应关系。

4. Foxhole Engines of War  
   - 事实：GameTrailers 标题为 “Foxhole - Official Engines of War Release Date Trailer”；说明写 MMO strategy wargame，Engines of War update implements new weapons, vehicles, and equipment to engage the enemy in all-out warfare，更新将于 12 月 7 日在 Steam 上线。链接 https://www.youtube.com/watch?v=XALWJO5Vw00 ，oEmbed HTTP 200。  
   - 假设：新载具和装备会在预告里被表现为进入战场后的结果。  
   - 待验证：预告是否真展示载具/装备参战，而不是只报更新名单；未在说明中出现的后勤细节不得当作已核实机制。

5. Surviving Mars: Relaunched  
   - 事实：quill18 标题为 “EARTH SUCKS! Let's go to Mars! - Surviving Mars: Relaunched [All DLC] - Stream 4”；说明写 The community voted ... and we're playing Surviving Mars: Relaunched! -- No mods, all DLC. -- Playing as Terraforming Initiative / Agronomist / Green Mars Coalition: Let's Make Mars Green Again!。链接 https://www.youtube.com/watch?v=FtBW6_mnw4Q ，oEmbed HTTP 200。  
   - 假设：改造火星会表现为地表或殖民地变绿。  
   - 待验证：第 4 场直播的实际画面是否把改造结果讲清楚；不能把整场直播当成已完成的机制拆解。

6. Workers & Resources Space Program  
   - 事实：GameTrailers 标题为 “Workers & Resources: Soviet Republic - Official Space Program Launch Trailer”；说明写 Space Program DLC is available now，lets you spread socialism to space in this strategy city-builder game，以及 build a soviet republic ... city builder with intricate production chains and a fully simulated global economy。链接 https://www.youtube.com/watch?v=Totf7b-nKw8 ，oEmbed HTTP 200。  
   - 假设：太空计划可以被预告表现成从地面产线长出来的新目标。  
   - 待验证：预告是否真把产线与太空目标接在同一条可见链条上。

7. Farmer's Dynasty 2  
   - 事实：GameTrailers 标题为 “Farmer's Dynasty 2 - Official Version 1.0 Release Date Trailer”；说明写 farming simulation RPG，Players will ensure the future of the family by raising animals, tending to the cattle, and establishing a dynasty for generations to come，发售日 2027-01-10。链接 https://www.youtube.com/watch?v=zh2NAtWm1qI ，oEmbed HTTP 200。  
   - 假设：“照料牲口”能被拍成家族延续的可见结果。  
   - 待验证：预告是否展示世代变化，而不是只有农庄日常。

8. Call of Dragons 新预告  
   - 事实：官方频道标题为 “Unveil the power of Bromgar, Feng I, the Earthshaker artifact, and the Sabershark war pet!”；RSS 无更详细说明。链接 https://www.youtube.com/watch?v=A3z51eJMrCI ，oEmbed HTTP 200。  
   - 假设：同一支预告会把上述四个对象的能力分开讲清。  
   - 待验证：画面是否真按对象拆开，能力细节未知，不根据标题补写技能。

补充（未进正文）：  
- Australia Did It 今日新片标题 “Unit Merging Tactics Roguelike | Australia Did It”，链接 https://www.youtube.com/watch?v=fYxtKfbqeuU ，oEmbed 已核；说明仍指向 Steam 页 Australia Did It EndoftheWorld Railway Defense Business。因 11-18 已报同对象，7 天内不进正文。  
- 商店 8 款 GP 可比变化（War Day: Survival、Last Z: Survival Shooter、Evony、Lordrush、Frontier War、Hope Under Fire、Survival Refuge、Quarantine: Sporefall）只记入周报，不进今日正文。原始摘录见 `run_20261124/work/fetch_summary.md` 与 `work/raw/`。

## 配置版本

- filter_rules.yaml version 0.2，SHA256 9280490b54f3200cddb0622ee3f7f224ed8ae03fadf66199a53e016f114fd4da
- sources.yaml version 0.4，SHA256 a11456c217cf618da96340d31d043fa99b4cb5d9efc83b2a4f9239b058806b09
- video_sources_v1.md SHA256 90ca42796139e86b9f5056e9bb5a5a1ea468b62799794a8bbf3af6d1417f41b0
- video_sources_scan_rules_v1.md SHA256 d27dc1f89cb6367827043f5158e038ccd2e0125974951c70aff476620252d58c
- FORMAT_v3.md SHA256 65d05f3329dc1f7658954b362a02b3b16328ff47b29e426ef292e1a6800c5731
- POSITIONING_v1.1.md SHA256 f19317bae8253bb3a85a686ddca79e2af65334447a8d58e643155f37f6b63013
- RULES_AGENTS_S6.md SHA256 ac7c36606c686e387781e4172856a05ae994f8951ba5cc0839d444365c8a196b
- 交件时对任务卡目录下上述文件复算，与上列全长小写一致。
