# SLG_INTEL 日报附录 · 2026-11-25

## 五维分数与分级

评分按 filter_rules.yaml v0.2：D1 有启发、D2 能拿来做、D3 有可看视频或试玩、D4 贴近课题、D5 海外语境，各 0–2。写得出「我们能怎么用」且 D3=2 才进正文。同对象 7 天内合并：Call of Dragons 1.0.55 / Autumnal Abundance 更新预告与 11-24 已报的新英雄、神器和战宠同属一次更新，不进正文；IGN 与 GameTrailers 的《Monster Hunter Outlanders》Stylia 技能总览为同一官方预告，合并为一条，正文只保留 IGN 链接。

| 对象 | 源 | D1–D5 与合计 | 级 | 是否进正文 | 是否视频原型 |
|---|---|---|---|---|---|
| Comrade, Secrets Escape | video_prototype / Splattercatgaming | 2+2+2+2+2=10 | S | 是（条1） | 是 |
| Legendum | video_prototype / Wanderbots | 2+2+2+2+2=10 | S | 是（条2） | 是 |
| Monster Hunter Outlanders Stylia | video_prototype / IGN（同对象另有 GameTrailers） | 2+2+2+2+2=10 | S | 是（条3） | 是 |
| Gallean | video_prototype / Nookrium | 1+2+2+1+2=8 | S | 是（条4） | 是 |
| Rise of Kingdoms Dark Descent 主城主题 | video_prototype / Rise of Kingdoms | 1+2+2+2+2=9 | S | 是（条5） | 是 |
| All Army Attack（Retromation 开局新片） | video_prototype / Retromation | 1+2+2+2+2=9 | S | 是（条6） | 是 |
| Call of Dragons Autumnal Abundance 1.0.55 | video_prototype / Call of Dragons | — | C | 否（7 天内同对象，11-24 已报新英雄/神器/战宠） | 是 |
| Monster Hunter Outlanders Stylia（GameTrailers） | video_prototype / GameTrailers | — | C | 否（与 IGN 同一官方预告，已合并） | 是 |
| 监测清单纯商店变更 5 款 | store_public | — | C | 否（按规则攒入周报） | 否 |

## 抓取统计

阶段 A 在 box 上用既有管理脚本完成（EXIT_fetch PASS，session slg20261125_fetch，2026-11-25T07:05:35+08:00）。标准条目 53，视频原型候选 8，GP 相对 11-24 可比变化 5 款。公司 PC BJQJPC-0853 本轮 ListMachines 为 connected；抓取按 skill「能用现成脚本完成的，不另开模型会话」走 box 脚本。成稿由 UX 在 box 按 FORMAT_v3 完成，不伪称 EXIT_write。

| 源 | 采集数 | 入报数 | 拒收或未用 | 状态或失败原因 |
|---|---:|---:|---|---|
| video_prototype | 8 | 6 | Call of Dragons 7 天同对象、GameTrailers 与 IGN 合并 | 部分成功；Deconstructor of Fun 停用不抓；Kingshot RSS 为空；25 个日常源完成扫描，8 个频道仅防重复 |
| creator_play | 0 | 0 | — | 缺口或未采（停用源 + 公开页未取得可靠时间与可验视频；Bilibili 风控 -799；Reddit SSL 握手超时） |
| store_public | 45 | 0（纯变更进周报） | 5 款 GP 可比变化全部留给周报 | 部分成功；Total Battle、Puzzles & Survival GP 包名待补；Puzzles & Survival iOS 握手超时；Rush of Kings GP 404 |
| steam_public | 0 | 0 | — | 未核到可独立入库的窗口内新视频；已有 YouTube 实玩不重复计数；本轮对说明中的 Steam app 4220070 / 4128840 / 4512440 分别遇到 502、超时、502，页内细节未核 |
| sensortower_public | 0 | 0 | — | 公开博客未核到窗口内可观看素材；脚本汇总仍误留「周五」字样，实际今日是周三，结果仍为 0 条 |
| ad_library_public | 0 | 0 | — | Google Ads Transparency 本轮公开访问失败（HTTP 429），检索未完成，标缺口；Meta / TikTok 维持缺口 |
| x_public | 0 | 0 | — | 账号清单待补 |
| industry_news | 0 | 0 | — | RSS 列表待补 |
| github | 0 | 0 | — | 停用不抓 |
| feishu_internal | 0 | 0 | — | 不重抓；飞书群未接入；inbox 自 11-16 后再无新转条目，本轮未改写飞书结论 |
| 登录态源（datalens_creative、sensortower、xiaohongshu、agg、ux_insights、own_perf） | 0 | 0 | — | 未采 |
| steam_next_fest | 0 | 0 | — | 开展前不当日常源（仅有 2027-02 预告页） |

视频原型候选 8 条，正文入选 6 条（均为已核 oEmbed HTTP 200 的 YouTube 实玩或预告）。父端抽查：正文 6 条及附录 2 条合并/去重链接再次请求 YouTube oEmbed，均返回 HTTP 200 且 type=video。

## 未采到的源

- Kingshot：RSS feed 为空，最近视频未核到。
- 试玩广告合集频道仍缺；Google Ads Transparency 本轮公开访问失败（HTTP 429），检索未完成。
- Meta Ad Library、TikTok 广告库：维持缺口，不写成已能抓。
- creator_play 的 X / 博客公开页未取得含可靠发布时间与可验视频的帖子；Bilibili 风控；Reddit SSL 握手超时。
- x_public 账号清单待补；industry_news RSS 列表待补。
- 登录态源（Datalens、adclaw Sensor Tower、小红书、AGG、UX Insights、own_perf）未采。
- Steam Next Fest：开展前不当日常源（仅有 2027-02 预告页）。
- 飞书群未接入，不重抓。
- TouchArcade、Homa、Voodoo、Lilith、Kwalee、FunPlus、Supersonic、Whiteout Survival 官方只作防重复核时，不指望供新片。
- Deconstructor of Fun、Apk Gaming、TapTap 安卓预约榜、github 停用不抓。
- 抓取汇总有一处仍写「早于 2026-08-25」，本轮日常扫描判定线以 ACTIVE 常量 2026-08-27T00:00:00+08:00 及扫描表为准。
- 本轮 Steam 公开页：app 4220070（Comrade, Secrets Escape）HTTP 502，app 4128840（All Army Attack）超时，app 4512440（Legendum）HTTP 502；正文只引用视频说明中的 Steam 链接指向，不把未打开的商店页写成已核实。

## 用到的 UX 理论清单条目

用到：(4) 用机制说明对应何种可见体验；(11) 事实、假设、待验证分开；(14) 统一用 11-24 07:14 之后至今日的窗口，并沿用 11-24 商店基线；(16) 每条正文都写出可交给谁的下一步。

未用原因：本交件是公开视频与商店扫描，不是单款深拆或销量估计。(1)(2)(3)(5) 需要实机和玩家任务深拆；(6)(7)(8) 本轮没有采用新的下载或评论估数；(9) 多数条目目前只有频道说明/预告文案与可打开链接，未形成第二条独立来源（Steam 页本轮也未打开）；(10) 先不把未跑通产品的预当素材方案；(12) 已把 7 天内同对象和同预告合并排除，但未另列失败对照样本；(13) 未使用评论区样本；(15) 未实机前 30 分钟，机制细节以已抓说明为准，画面仍待创意策划看片。

## 原文摘录

事实 / 假设 / 待验证分开。0 编造。未下载、未观看视频文件；「看到了什么」只依据频道标题、RSS/预告说明和已核 oEmbed。

1. Comrade, Secrets Escape  
   - 事实：Splattercatgaming 标题为 “New Zombie Horde Defense That Has Me Hooked! - Comrade, Secrets Escape!”；说明写 Let's Play Comrade, Secrets Escape and check out a game where you'll defend Mother Russia from endless hordes of bathwaterless zombies，并给 Steam 页 https://store.steampowered.com/app/4220070/Comrade_Secrets_Escape/ 。链接 https://www.youtube.com/watch?v=wKxNeDAYzdM ，oEmbed HTTP 200，RSS 显示观看次数 15838。本轮 Steam 公开页 HTTP 502。  
   - 假设：“守据点”和“尸潮涌来”能在开局被看成同一条可见链条。  
   - 待验证：实玩是否展示据点被突破或守住的结果；Steam 页内容待页面可打开后再核。

2. Legendum  
   - 事实：Wanderbots 标题为 “This Might Be THE BEST Incremental Life Sim I've Ever Played! - Legendum [Demo]”；说明写 Try Legendum: https://store.steampowered.com/app/4512440/Legendum/ ，以及 Start as a nobody and become a legend before old age claims you in this incremental RPG. Fight hordes in idle combat, plan your days, and train your skills. Grow your soul and unravel a dark plot across generations. Every life reshapes the world, and one will finish what the rest began。链接 https://www.youtube.com/watch?v=FmwA-IdpX-w ，oEmbed HTTP 200，RSS 显示观看次数 14704。本轮 Steam 公开页超时。  
   - 假设：一世收束和下一代开局可以被拍成可见的人生循环。  
   - 待验证：Demo 实玩是否真把“年老收束→下一代变化”表现出来；Steam 页内容待页面可打开后再核。

3. Monster Hunter Outlanders Stylia  
   - 事实：IGN 标题为 “Monster Hunter Outlanders - Official Stylia Skill Overview Trailer”；说明写 open-world survival mobile action monster-hunting game developed by TiMi Studio Group，Players can get a look at Stylia's abilities, including her Rapid Fire ice bow basic attack, Waltz skill, Swan Step skill, and more. Freeze the battlefield as Stylia in Monster Hunter Outlanders on November 27 for iOS and Android。链接 https://www.youtube.com/watch?v=8pDUZMKHqdE ，oEmbed HTTP 200，RSS 显示观看次数 26980。GameTrailers 同标题预告 https://www.youtube.com/watch?v=D6v2ivX-qlo ，oEmbed HTTP 200，说明与 IGN 一致，已合并。  
   - 假设：预告会按技能把动作和战场效果分开讲清。  
   - 待验证：画面是否足够让观众区分 Waltz 与 Swan Step；说明未点名的其他技能不补写。

4. Gallean  
   - 事实：Nookrium 标题为 “Free Fantasy Empire Strategy Game - Gallean”；说明写 Gallean is an open-source Disciples 2 remake with all campaigns and scenarios, 4K assets, hotseat multiplayer and full localization，并给官网 https://gallean.org/ 。链接 https://www.youtube.com/watch?v=FCAAaZufgqA ，oEmbed HTTP 200，RSS 显示观看次数 7414。本轮未另核官网打开结果。  
   - 假设：实玩能看出部队交战和战役推进的结构，可作画面对照。  
   - 待验证：是否适合移动 SLG 素材表达；不得把《Disciples 2》重制机制写成我方已有功能；官网细节待核。

5. Rise of Kingdoms Dark Descent 主城主题  
   - 事实：官方频道标题为 “December Zenith of Power: Dark Descent City Theme”；说明写 December's Zenith of Power is here! Compete for the new city theme: Dark Descent!；Attribute: Cavalry Health +20%；Exclusive city theme effect available via exchange only；Top 1-5 win an animated avatar frame; Top 6-50 win a static avatar frame。链接 https://www.youtube.com/watch?v=hj7jAV3QcwY ，oEmbed HTTP 200，RSS 显示观看次数 5571。百分比与名次奖励均抄自该说明。  
   - 假设：预告会把竞赛、主城外观和奖励放在一起讲清。  
   - 待验证：画面是否真展示主城主题外观变化；未写明的玩法细节不得补写。

6. All Army Attack  
   - 事实：Retromation 标题为 “New Army Building Autobattler Roguelike | All Army Attack”；说明写 Play All Army Attack - https://store.steampowered.com/app/4128840/All_Army_Attack/ ，并写 The Let's Try series is a way to preview / review games in order to get my first impressions through the first moments of gameplay。链接 https://www.youtube.com/watch?v=IGX8c8husmw ，oEmbed HTTP 200，RSS 显示观看次数 10554。同作已在 11-16 日报以另一链接出现。本轮 Steam 公开页超时。  
   - 假设：开局几分钟能把组军和自动战斗结果接在同一条可见链条上，且比 11-16 已报片源更清楚。  
   - 待验证：是否只是重复已报机制；Steam 页内容待页面可打开后再核。

补充（未进正文）：  
- Call of Dragons 今日新片标题 “Autumnal Abundance - Update Preview 1.0.55 | Call of Dragons”，链接 https://www.youtube.com/watch?v=CD_y9DJP78Y ，oEmbed HTTP 200，RSS 显示观看次数 4880。说明写将介绍 2026-11-25 更新内容，并列出时间戳：00:39 New Events；01:20 New Heroes, Artifacts, and War Pets；02:20 Improved Gameplay Features；02:59 Season System Improvements；03:26 Combat Experience Improvements。画面来自测试服，细节以正式更新为准。因 11-24 已报同一次更新中的新英雄、神器和战宠，7 天内不进正文。  
- 商店 5 款 GP 可比变化（Z Route: Redemption 版本 1.43.02→1.43.07；Top Survivors 更新日期 2026-11-20→2026-11-24；Last Human: Final Stand 版本 2.50.17→2.50.18、更新日期 2026-11-13→2026-11-20；Survival Refuge 更新说明 Fix bugs→fix bugs、更新日期 2026-11-17→2026-11-23；Last Stronghold: Idle Survival 更新日期 2026-11-21→2026-11-25）只记入周报，不进今日正文。数字抄自商店基线对比表。原始摘录见 `run_20261125/work/fetch_summary.md` 与 `work/raw/`。

## 配置版本

- filter_rules.yaml version 0.2，SHA256 9280490b54f3200cddb0622ee3f7f224ed8ae03fadf66199a53e016f114fd4da
- sources.yaml version 0.4，SHA256 a11456c217cf618da96340d31d043fa99b4cb5d9efc83b2a4f9239b058806b09
- video_sources_v1.md SHA256 90ca42796139e86b9f5056e9bb5a5a1ea468b62799794a8bbf3af6d1417f41b0
- video_sources_scan_rules_v1.md SHA256 d27dc1f89cb6367827043f5158e038ccd2e0125974951c70aff476620252d58c
- FORMAT_v3.md SHA256 65d05f3329dc1f7658954b362a02b3b16328ff47b29e426ef292e1a6800c5731
- POSITIONING_v1.1.md SHA256 f19317bae8253bb3a85a686ddca79e2af65334447a8d58e643155f37f6b63013
- RULES_AGENTS_S6.md SHA256 ac7c36606c686e387781e4172856a05ae994f8951ba5cc0839d444365c8a196b
- 交件时对任务卡目录下上述文件复算，与上列全长小写一致。
