# SLG_INTEL 日报附录 · 2026-12-11

## 五维分数与分级

评分按 filter_rules.yaml v0.2：D1 有启发、D2 能拿来做、D3 有可看视频或试玩、D4 贴近课题、D5 海外语境，各 0–2。写得出「我们能怎么用」且 D3=2 才进正文。同对象去重：GameTrailers《CitaDrill》发售预告在 12-01（Wanderbots 实玩）已报同一对象，12-08 已按同对象去重；quill18《Blue Prince》Day 6 延续 12-07、12-09、12-10 的拒收（解谜，无放置、经营、策略或生存证据）；quill18《Peasant Powered Portugal》Ep 28 延续 12-02、12-07、12-09 的系列续集处理。

| 对象 | 源 | D1–D5 与合计 | 级 | 是否进正文 | 是否视频原型 |
|---|---|---|---|---|---|
| Toxic Frontier（试玩版） | video_prototype / GameTrailers | 2+2+2+2+2=10 | S | 是（条1） | 是 |
| The Great Tribes | video_prototype / Nookrium | 2+2+2+2+2=10 | S | 是（条2） | 是 |
| Frostpunk 2: The Surge | video_prototype / IGN | 1+2+2+1+2=8 | S | 是（条3） | 是 |
| The Adventurers | video_prototype / Nookrium | 1+2+2+1+2=8 | S | 是（条4） | 是 |
| CitaDrill | video_prototype / GameTrailers | — | C | 否（12-01 已报同一对象，7 天外仍按已报对象去重，不重复进正文） | 是 |
| TankRat | video_prototype / Splattercatgaming | — | C | 否（Steam 题材标签为 Action、Adventure；说明以载具战斗、拆解敌人残骸升级机体为主，写不出可迁移的放置、经营或策略循环） | 是 |
| Caves of Qud: Diaspora | video_prototype / Retromation | — | C | 否（沙盒肉鸽 RPG 扩展，说明为 Let's Try 系列套话加支持者名单，未写出新的经营或策略循环） | 是 |
| Something is Wrong with the Library | video_prototype / Wanderbots | — | C | 否（叙事向整理模拟，按杜威分类上架图书，不属于放置、经营、策略或生存） | 是 |
| quill18 Blue Prince Day 6 | video_prototype / quill18 | — | C | 否（12-07、12-09、12-10 已拒收：解谜，无放置、经营、策略或生存证据） | 是 |
| quill18 Peasant Powered Portugal Ep 28 | video_prototype / quill18 | — | C | 否（长线续集，说明为频道套话，未写出新机制） | 是 |
| Minecraft x Shrek DLC（IGN、GameTrailers 各一条） | video_prototype / 综合频道 | — | C | 否（皮肤与角色装扮联动，不是玩法原型） | 是 |
| 10 Million Pixels | video_prototype / IGN | — | C | 否（弹球穿过像素海找金色像素的物理小游戏，说明未给出可迁移的策略循环） | 否 |
| PocketGamerbiz 两条讲座（AI 面板、游戏金融） | video_prototype / PocketGamerbiz | — | C | 否（只作行业背景，不拿来凑视频原型条数） | 否 |
| IGN / GameSpot / PC Gamer / GameTrailers 其余窗口内条目 | video_prototype / 综合频道 | — | C | 否（电影、赛车、恐怖、动作、格斗、派对或 VR 展，没有放置、经营、策略或生存的可写循环，不拿来凑数） | 否 |
| 监测清单纯商店变更 | store_public | — | C | 否（按规则攒入周报） | 否 |

## 抓取统计

阶段 A 在 box 上用既有管理脚本完成（EXIT_fetch PASS，session slg20261211_fetch，2026-12-11T07:01:12+08:00，路径 run_20261211/EXIT_fetch.json，sha256 a09dfd73f0909d06317d8c119c6e0e8642610483cdad2ac658c8ddfdf0a7fc6e）。标准条目 60；视频主源保留 15 条窗口内新视频；抓取汇总写视频原型候选 13 条（含 PocketGamerbiz 两条背景讲座，阶段 A 备注写不计候选，两处口径不一致，本附录按 13 条列出并在上表注明其背景属性）。GP 相对 12-10 同平台基线标记 changed 7 款。抓取按 codex-dispatch skill「能用现成脚本完成的，不另开模型会话」走 box 脚本，与 11-20 至 12-10 回退路径相同；成稿由 UX 在 box 按 FORMAT_v3 完成，不伪称 Codex EXIT_write。父端抽查：EXIT 中 7 项证据 SHA 与文件实算一致；候选 6 条 YouTube 链接阶段 B 再核 oEmbed 均为 HTTP 200，标题与阶段 A 一致；正文 4 款的 Steam appdetails 阶段 B 均为 HTTP 200。

视频窗口：published_at 严格晚于 2026-12-10T07:04:29+08:00（12-10 日报落盘时间）。视频原型候选 13、正文入选 4（均为可参考视频原型）。

| 源 | 采集数 | 入报数 | 拒收或未用 | 状态或失败原因 |
|---|---:|---:|---|---|
| video_prototype | 15 | 4 | 已报对象 CitaDrill、解谜续集 Blue Prince、系列续集 Portugal、联动皮肤 Minecraft x Shrek、动作载具 TankRat、肉鸽 RPG Caves of Qud、整理模拟 Library、PocketGamerbiz 背景讲座，见上表 | 部分成功；Deconstructor of Fun 停用不抓；Kingshot RSS 为空；25 个日常源完成 RSS 扫描 |
| creator_play | 0 | 0 | — | 缺口或未采（停用源 + 公开页未取得可靠时间与可验视频；Bilibili SLG军师玖月 code=-799 风控、SLG伯约 HTTP 412；Reddit r/iosgaming、r/AndroidGaming SSL 握手中断） |
| store_public | 45 | 0（纯变更进周报） | 见下节商店说明 | 部分成功；Total Battle、Puzzles & Survival GP 包名待补；Survival Refuge、Rush of Kings GP HTTP 404 |
| steam_public | 0 | 0 | 阶段 A 未核到可独立入库的窗口内新视频 | 阶段 A 已检查 TankRat（1637460）、The Adventurers（3062500）、Caves of Qud（333640）、The Great Tribes（3529930）、Something is Wrong with the Library（3971340）、Caves of Qud: Diaspora（5249200）的 Steam 公开页；阶段 B 另读 Toxic Frontier（2285020）和 Frostpunk 2: The Surge（4124760）的公开 appdetails |
| sensortower_public | 0 | 0 | — | 公开博客未核到窗口内可观看的素材或试玩案例，标缺口（源状态原文写「周五不采周报榜单数字」，今日是周五） |
| ad_library_public | 0 | 0 | — | Google Ads Transparency 落地页可开、检索未完成，标缺口；Meta / TikTok 维持缺口 |
| x_public | 0 | 0 | — | 账号清单待补 |
| industry_news | 0 | 0 | — | RSS 列表待补 |
| github | 0 | 0 | — | 停用不抓 |
| feishu_internal | 0 | 0 | — | 不重抓；飞书群未接入；inbox 最新为 jarvis_fyi_20261203.md，其后无新转条目 |
| 登录态源（datalens_creative、sensortower、xiaohongshu、agg、ux_insights、own_perf） | 0 | 0 | — | 未采 |
| steam_next_fest | 0 | 0 | — | 开展前不当日常源（仅有 2027-02 预告页） |

## 未采到的源

- Kingshot：RSS feed 为空，最近视频未核到。
- 试玩广告合集频道仍缺；Google Ads Transparency 落地页可开、检索未完成，标缺口。
- Meta Ad Library、TikTok 广告库：维持缺口，不写成已能抓。
- creator_play 的公开页未取得含可靠发布时间与可验视频的帖子；Bilibili SLG军师玖月 code=-799、SLG伯约 HTTP 412；Reddit r/iosgaming、r/AndroidGaming SSL 握手中断。
- x_public 账号清单待补；industry_news RSS 列表待补。
- 登录态源（Datalens、adclaw Sensor Tower、小红书、AGG、UX Insights、own_perf）未采。
- Steam Next Fest：开展前不当日常源（仅有 2027-02 预告页）。
- TouchArcade、Homa、Voodoo、Lilith 公司频道、Kwalee、FunPlus 公司频道、Supersonic、Whiteout Survival 官方只防重复，不作日更供片。Last War、Age of Apes、Puzzles & Survival 的官方身份不作已证实表述。

商店说明：今日商店条目的 baseline_ref 均为 20261210（昨日 run 的 store jsonl）。脚本汇总开头写「相对 12-07」、商店节写「匹配 12-09」，均为脚本残留文字，附录按 baseline_ref 以 12-10 基线表述。GP 同平台基线 changed 7 款（只供周报，不进日报正文）：Last War: Survival updated_on 由 2026-12-08 变为 2026-12-09；Last Asylum: Plague version 由 1.0.125 变为 1.0.129；Top Lords（江娱）version 由 1.0.48 变为 1.0.49，更新说明改为自定义群聊与私聊发图；Top Force: Commander（点点）version 由 3.5.4 变为 3.5.5；Frontier War（江娱）updated_on 由 2026-12-04 变为 2026-12-10；Sheriff Wars（Tap4fun）updated_on 由 2026-11-07 变为 2026-12-10；Empire: Titans & Dragons（Goodgame）updated_on 由 2026-12-09 变为 2026-12-10。另有 App Store 条目相对 12-10 基线有版本变化，例如 Last War: Survival 1.0.372→1.0.373、Total Battle: War Strategy 350.4.6769→351.0.7156、Puzzles & Survival 4.0.245→4.0.246、Top Lords 1.0.48→1.0.49、Z Route: Redemption 1.45.01→1.46.01。以上均留给周一周报归类。

## 用到的 UX 理论清单条目

用到：(4) 用机制说明对应何种可见体验；(9) 正文各条已用频道说明加已读的 Steam 公开 appdetails 作第二来源，仍不是完整三角验证；(11) 事实、假设、待验证分开；(14) 统一用 12-10 07:04:29 之后至今日抓取时刻的窗口，商店基线为 12-10；(16) 每条正文都写出可交给谁的下一步，拍板栏均为「不需要」。

未用原因：本交件是灵感日报，不是单款深拆或销量估计。(1)(2)(3)(5) 需要实机和玩家任务深拆；(6)(7)(8) 未采用新的下载或评论估数；(10) 不把未跑通产品的预告当素材方案；(12) 未另列失败对照样本；(13) 未使用评论区样本；(15) 未实机前 30 分钟，正文已写「画面是否足够清楚，仍待看片确认」。

## 原文摘录

事实 / 假设 / 待验证分开。数字只抄来源原值。阶段 B 再核 YouTube oEmbed 均为 HTTP 200。

- Toxic Frontier
  - 【事实】GameTrailers 标题为 Toxic Frontier - Official Demo Trailer；RSS 说明写 Learn about the story and take a look at gameplay from Toxic Frontier in this trailer for the upcoming card-based survival roguelike strategy game. Toxic Frontier will be available on PC. A demo is out now on Steam. 以及 In this roguelike city-builder, deploy cards across a hex grid to expand your colony and purify the land, buying another day of survival in the noxious wastes. 链接 https://www.youtube.com/watch?v=_vQEjDQWORw ，oEmbed HTTP 200（阶段 B 再核，sha256 d5de370ad7c899df8573cef04365c2a0f0ed902fc5b0c8df25fb3f76b853a754），RSS 显示观看次数 224，发布时间 2026-12-11T06:22:37+08:00。阶段 B 检索 Steam 公开 storesearch 命中 2285020 Toxic Frontier，读取 appdetails（sha256 942ba4cd557902925384f6c4581b12a9259a050bc3bf887474d06636d92fb752）：developers 为 Mint Gate Games，publishers 为 Meteorbyte Studios，release_date 为 Q1 2027，coming_soon 为 true；介绍写 Engage in nuclear fusion between card and tile, creating game-changing combo effects. Features 列出 +40 unique cards to unlock and collect、4 game modes with 2 different story endings。
  - 【假设】试玩版预告能看清卡牌落到六角格和地块融合。
  - 【待验证】画面是否足够清楚；发售时间以 Steam 当时状态为准。

- The Great Tribes
  - 【事实】Nookrium 标题为 Build a civilization from a nomadic tribe - The Great Tribe (2027) #gaming；RSS 说明给出 Steam 页 https://store.steampowered.com/app/3529930/The_Great_Tribes/ 。链接 https://www.youtube.com/watch?v=8S8_Hx7WNQ4 ，oEmbed HTTP 200（阶段 B 再核，sha256 363b46b261b30ddb904e2155b2116c3fa3f580849a3903c46773132ef04eb2ef），RSS 显示观看次数 1578，发布时间 2026-12-10T08:02:41+08:00。阶段 A 读取 Steam 公开 appdetails（sha256 17dd08b8df61edf96c2bfebcc7680ae74c04a8150345fb87c0260b207aaba686）：developers、publishers 均为 Ladik Games，release_date 为 Dec 15, 2027，coming_soon 为 true；short_description 为 Blending the best of classic and modern 4X strategy! Lead humanity from nomadic tribes to space conquest. Shape the land, mix cultures, and forge your own laws. 介绍写 utilizing large-scale terraforming，以及 manage individual districts and even specific buildings，开局 six race types based on the starting biome。
  - 【假设】实玩能看清从部落起步到城市扩建的阶段推进。
  - 【待验证】YouTube 标题写 The Great Tribe，Steam 名称为 The Great Tribes；画面是否足够清楚。

- Frostpunk 2: The Surge
  - 【事实】IGN 标题为 Frostpunk 2: The Surge - Official Overview Trailer；RSS 说明写 Get a behind-the-scenes look at how the upcoming expansion, The Surge, will expand the world of Frostpunk 2. 以及 featuring distinct endings, a Tesla Generator, and a shared system of governance in which you and the leaders of two new factions must work together to shape the future. 链接 https://www.youtube.com/watch?v=ReYu_XdYDW0 ，oEmbed HTTP 200（阶段 B 再核，sha256 f025c94dc48379ae5f49ae1924b2935b0b7ed6ea0241877168a010c7e41380f6），RSS 显示观看次数 24594，发布时间 2026-12-11T04:00:19+08:00。阶段 B 检索 Steam 公开 storesearch 命中 4124760 Frostpunk 2: The Surge，读取 appdetails（sha256 9085e73a076d308301d1271f9f8f31d8f2af71f6f7376f967b9134baaf03478a）：developers、publishers 均为 11 bit studios，release_date 为 Dec 14, 2026，coming_soon 为 true；介绍写 Whiteout Wind turbines harness deadly storms as a renewable resource, turning nature’s greatest threat into a strategic advantage that can be harvested and stored.
  - 【假设】概览预告里能看到电网和风暴能源的画面。
  - 【待验证】说明自称 behind-the-scenes，是否以实机玩法画面为主；画面是否足够清楚。

- The Adventurers
  - 【事实】Nookrium 标题为 The Adventurers - Open World Mercenary Company Sandbox；RSS 说明写 The Adventurers is a turn-based tactical RPG where every decision shapes your legacy. Lead your party of heroes in an open world filled with random events that affect your story. 并给出 Steam 页 https://store.steampowered.com/app/3062500/The_Adventurers/ 。链接 https://www.youtube.com/watch?v=Ys3ZyW1rH9Q ，oEmbed HTTP 200（阶段 B 再核，sha256 9bea1af9d6c2cf00698a409f2da4c941b7cacc94ef84814f214d472c928d882e），RSS 显示观看次数 8716，发布时间 2026-12-10T23:02:19+08:00。阶段 A 读取 Steam 公开 appdetails（sha256 98d69920bf6ade0d42ff5f096e73b0b04f82a3a9fa24f96da512c65498727a19）：developers、publishers 均为 Eternal Vigilance Entertainment，release_date 为 Aug 31, 2026，coming_soon 为 false；题材标签为 Indie、RPG、Simulation、Strategy。
  - 【假设】实玩能看清接任务、随机事件和回合制战斗的衔接。
  - 【待验证】它偏回合制战术 RPG，对 SLG 的可迁移度；画面是否足够清楚。

## 配置版本

- filter_rules.yaml version 0.2，SHA256 9280490b54f3200cddb0622ee3f7f224ed8ae03fadf66199a53e016f114fd4da（交件时实算，与冻结值一致，本轮未改）
- sources.yaml version 0.4，SHA256 a11456c217cf618da96340d31d043fa99b4cb5d9efc83b2a4f9239b058806b09（交件时实算，与冻结值一致，本轮未改；FORMAT_v3 仍写 version 0.3，此处以文件头版本为准）
- video_sources_v1.md SHA256 90ca42796139e86b9f5056e9bb5a5a1ea468b62799794a8bbf3af6d1417f41b0
- video_sources_scan_rules_v1.md SHA256 d27dc1f89cb6367827043f5158e038ccd2e0125974951c70aff476620252d58c
- FORMAT_v3.md SHA256 65d05f3329dc1f7658954b362a02b3b16328ff47b29e426ef292e1a6800c5731
