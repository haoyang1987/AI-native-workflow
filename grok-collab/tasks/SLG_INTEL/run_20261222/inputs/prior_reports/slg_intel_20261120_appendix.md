## 五维分数与分级

评分按 filter_rules.yaml v0.2：D1 有启发、D2 能拿来做、D3 有可看视频或试玩、D4 贴近课题、D5 海外语境，各 0–2。S 为合计≥8 且 D2=2、D3=2。

对象｜源｜D1–D5 与合计｜级｜是否进正文｜是否视频原型
Antopolis｜Nookrium / YouTube｜2,2,2,2,2 合计 10｜S｜是｜是
Blacksmith Master｜GameTrailers / YouTube｜2,2,2,2,2 合计 10｜S｜是｜是
Stay Human!｜GameTrailers / YouTube｜2,2,2,2,2 合计 10｜S｜是｜是
Demon Spore｜Splattercatgaming / YouTube｜2,2,2,2,2 合计 10｜S｜是｜是
ShipShaper｜GameTrailers / YouTube｜2,2,2,2,2 合计 10｜S｜是｜是
Slay the Spire 2 合作实玩（Wanderbots）｜Wanderbots / YouTube｜1,2,2,2,2 合计 9｜S｜是｜是
Warpath Behind the Battlefield EP.01｜Warpath 产品频道 / YouTube｜1,1,2,2,2 合计 8｜S｜否（访谈为主，写不出可复刻的画面用法，不进正文）｜是（已验链，不作正文原型凑数）
Demon Spore 以外同窗口未用条目见下：Fool Night（动画预告，非游戏）、Dead by Daylight 外观系列、GTA 6 攻略、quill18 葡国战役第 15 集（说明未给出可迁移新钩子）、Retromation 同场 StS2 合作、Cardaire 卡牌 RPG、PocketGamerbiz 三场会谈（背景_only）｜各源｜—｜C 或不评分｜否｜否或背景

## 抓取统计

采集在 box 上完成（公司 PC BJQJPC-0853 本机代理 127.0.0.1 拒绝连接，管理脚本 17 源均为 0 条；Codex 抓取/成稿亦因同一网络问题未能落盘）。box 侧 EXIT_fetch 为 PASS：17 源、标准条目 59、视频原型候选 12、GP 相对 11-19 变化 7 款。正文另从 GameTrailers 窗口补入 1 条《ShipShaper》（官方说明属于造舰经营+对战，oEmbed HTTP 200；采集脚本关键词未写入 jsonl）。

源｜采集数｜入报数｜拒收或未采｜状态
video_prototype｜15（jsonl；另人工核验补 1 条 ShipShaper）｜6｜GTA / 动画与电影预告 / 外观预告 / 说明不足的长系列实玩 / 背景会谈不进正文；试玩广告合集仍缺｜部分成功（Kingshot feed 空；Deconstructor of Fun 停用不抓）
creator_play｜0｜0｜12 项错误（停用源、Reddit SSL 超时、公开页无可靠发布时间、B 站风控）｜缺口或未采
store_public｜44｜0（纯商店变更按规则不进日报，留周报）｜Total Battle / Puzzles & Survival GP 包名待补；部分 iOS SSL 失败；Rush of Kings GP 404｜部分成功；7 款 GP 相对昨日有可比字段变化
steam_public｜0｜0｜无窗口内可独立新视频｜缺口或未采
sensortower_public｜0｜0｜周五不采榜单；博客无窗口内可看案例｜缺口或未采
ad_library_public｜0｜0｜Google Ads Transparency HTTP 429，检索未完成；Meta / TikTok 维持缺口｜缺口或未采
x_public / industry_news｜0｜0｜账号清单、RSS 列表待补｜未采
github｜0｜0｜停用不抓｜未采
feishu_internal｜0｜0｜不重抓；inbox 自 11-16 无新条目｜未采
datalens_creative / sensortower / xiaohongshu / agg / ux_insights / own_perf｜0｜0｜登录态源未采｜未采
steam_next_fest｜0｜0｜开展前不当日常源｜未采

视频原型：自动候选 12 条（jsonl 中 is_video_proto=true 且非 background），正文入选 5 条 + 人工补核 1 条，共 6 条。

## 未采到的源

- 试玩广告合集频道：维持缺口；优先走的 Google Ads Transparency 本轮落地页访问返回 429，检索未完成，不写成已能抓广告。
- Meta Ad Library、TikTok 广告库检索：维持缺口。
- Steam Next Fest：开展前不当日常源（仅有 2027-02 预告页）。
- Kingshot 官方 RSS：feed 仍为空。
- creator_play 的 X / Reddit / 部分行业站公开页，以及 B 站两个账号（风控 / 412）。
- 登录态源：Datalens、adclaw Sensor Tower、小红书、AGG、UX Insights、own_perf。
- x_public 账号清单待补；industry_news RSS 列表待补；github 停用。
- 公司 PC 本机抓取：因代理连接被拒绝，不能作为本轮有效采集；以 box 重跑结果为准。

## 用到的 UX 理论清单条目

用到：4（按机制如何产生可看体验来写用法）、11（附录把事实 / 假设 / 待验证分开）、16（每条正文都写出可执行的「能怎么用」）。

未用原因：1–3、5 需要产品侧任务或完整循环证据，本轮只有视频说明，不据此写玩家动机或付费点；6–8、10 本轮正文不引用下载量、评论估算或买量判断；9 单条灵感只核了可打开的视频和官方说明，未做多源交叉证明产品成立，故不写三角验证结论；12 日报不是成功率评估，未列失败对照；13–14 无评论样本或跨地区对比；15 未实机体验前 30 分钟，只核验链接和 RSS 说明，故机制细部不写死。

## 原文摘录

事实 / 假设 / 待验证分开。数字只抄来源原值。0 编造。链接均已经 YouTube oEmbed HTTP 200 核验（ShipShaper 于成稿前复验）。

【事实】Nookrium《Antopolis》说明原文要点：Found a colony, dig a nest, and raise an empire of ants in a giant's back garden；pheromone trails, brood and castes, foraging, and three-way war；Survive a whole backyard food chain of spiders, birds, frogs, and rival ant colonies。链接 https://www.youtube.com/watch?v=_tSS-gBxW7E ，发布 2026-11-19T23:00:15+08:00。源：该频道 RSS。

【事实】GameTrailers《Blacksmith Master》1.0 预告说明：medieval management game；manage your own medieval smithy... from mining ores and gems to designing and selling finished products；Forge everything from weapons and armor to tools and cooking utensils；version 1.0 is out now on Steam, GOG, Epic Games Store, and Xbox on PC。链接 https://www.youtube.com/watch?v=_iURwzoHcy0 ，发布 2026-11-20T02:00:28+08:00。源：GameTrailers RSS。

【事实】GameTrailers《Stay Human!》说明：chaotic co-op ambulance simulator set during a zombie apocalypse；every call is a race through a city crawling with zombies；Take a corner too hard? Your teammate doing CPR won't thank you；Hit the antidote injector? You might speed up the bitten patient's transformation instead。链接 https://www.youtube.com/watch?v=QXkpP9fmTZM ，发布 2026-11-19T22:00:21+08:00。源：GameTrailers RSS。

【事实】Splattercatgaming《Demon Spore》说明：you're a scientist trapped in a derelict facility rapidly being overrun by a monstrous flesh beast；标题写明 The Thing inspired lab escape roguelike。链接 https://www.youtube.com/watch?v=58znGq1vcu4 ，发布 2026-11-20T03:22:19+08:00。源：该频道 RSS。

【事实】GameTrailers《ShipShaper》多人更新预告说明：standalone creative shipbuilding sandbox；Multiplayer update... design their own vessels, put them through their paces and put them to the test against friends。链接 https://www.youtube.com/watch?v=IRecHv80Lxc ，发布 2026-11-19T23:37:53+08:00。源：GameTrailers RSS；oEmbed 标题 ShipShaper - Multiplayer Launch Trailer。采集脚本未写入当日 jsonl，成稿时按官方说明判定属于经营/策略并补入。

【事实】Wanderbots《Slay the Spire 2》合作实玩标题为 Stacking INFINITE SADNESS To Make My Friends Invincible!；说明写 The iconic roguelike deckbuilder returns. Craft a unique deck, encounter bizarre creatures, and discover relics of immense power，并点出与 Retromation 等合作。链接 https://www.youtube.com/watch?v=G1CdQai3ZpQ ，发布 2026-11-19T22:00:17+08:00。源：该频道 RSS。

【事实】Fool Night 的 IGN 预告说明写明 all episodes start streaming... only on Netflix，是动画而非游戏，不进正文。GTA 6 攻略按扫描规则不用于凑数。Dead by Daylight 本条是外观系列预告。PocketGamerbiz 三条标 background_only，不拿来凑视频原型。

【事实】商店相对 11-19 同平台 GP 基线，7 款有可比字段变化（留周一周报，不进正文）：Age of Apes（whats_new）、Last Asylum: Plague（version 1.0.117→1.0.118，updated_on 2026-11-16→2026-11-18）、Top Lords（江娱）（version 1.0.45→1.0.46，whats_new 改为 War Engine System，updated_on 2026-11-11→2026-11-19）、Z Route: Redemption（三七）（version 1.42.06→1.43.02）、Hope Under Fire（三七）（updated_on 2026-11-18→2026-11-19）、Survival Refuge（三七）（updated_on 见待验证）、Tiles Survive!（version 2.6.400→2.6.500，whats_new，updated_on 2026-11-03→2026-11-16）。来源：Google Play 公开页快照，对照 run_20261119 store_public jsonl。

【待验证】Survival Refuge（三七）GP 基线比对里 updated_on 由 2026-11-10 变为 2026-11-09，日期回退，可能是页面字段不稳定，不以“产品回退更新”下结论。

【假设】正文里的用法是改编建议，不是已经在我方产品里验证过的效果；片中具体操作是否与说明一致，仍待创意策划看片确认。

【待验证】公司 PC 代理（127.0.0.1）拒绝连接是否会持续影响工作日早晨的 Codex 与采集；本轮不把它写成已恢复。

## 配置版本

- filter_rules.yaml version 0.2，SHA256 9280490b54f3200cddb0622ee3f7f224ed8ae03fadf66199a53e016f114fd4da
- sources.yaml version 0.4，SHA256 a11456c217cf618da96340d31d043fa99b4cb5d9efc83b2a4f9239b058806b09
- video_sources_v1.md SHA256 90ca42796139e86b9f5056e9bb5a5a1ea468b62799794a8bbf3af6d1417f41b0
- video_sources_scan_rules_v1.md SHA256 d27dc1f89cb6367827043f5158e038ccd2e0125974951c70aff476620252d58c
- FORMAT_v3.md SHA256 65d05f3329dc1f7658954b362a02b3b16328ff47b29e426ef292e1a6800c5731
- RULES_AGENTS_S6.md SHA256 ac7c36606c686e387781e4172856a05ae994f8951ba5cc0839d444365c8a196b（按 2026-11-19 21:17 更新后的 AGENTS §6 重摘）
- 交件时对任务卡目录下上述 config 与 FORMAT 复算，与上列全长小写一致。
