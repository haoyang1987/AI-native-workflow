# SLG_INTEL 日报附录 · 2026-12-21

## 五维分数与分级

评分按 filter_rules.yaml v0.2：D1 有启发、D2 能拿来做、D3 有可看视频或试玩、D4 贴近课题、D5 海外语境，各 0–2。写得出「我们能怎么用」且 D3=2 才进正文。同对象去重：《Here Comes the Horde》11-18 已报、《Heroes of Might and Magic 3 Remake》11-23 已报、《Legendum》11-25 已报，本次为新视频，不重复进正文；quill18《Blue Prince》《Probably Stolen》《Peasant Powered Portugal》延续此前按系列续集处理的口径。

| 对象 | 源 | D1–D5 与合计 | 级 | 是否进正文 | 是否视频原型 |
|---|---|---|---|---|---|
| Age of Empires Mobile · Chaos Rift | video_prototype / Age of Empires Mobile | 2+2+2+2+2=10 | S | 是（条1） | 是 |
| Gladiator Command | video_prototype / Splattercatgaming | 2+2+2+1+2=9 | S | 是（条2） | 是 |
| Primordial Empire | video_prototype / GameTrailers | 2+2+2+1+2=9 | S | 是（条3） | 是 |
| Worldkampf '72 | video_prototype / DasTactic | 2+2+2+2+2=10 | S | 是（条4） | 是 |
| Dogwash | video_prototype / GameTrailers | 1+2+2+1+2=8 | S | 是（条5） | 是 |
| Mycelarium | video_prototype / Wanderbots | 1+2+2+1+2=8 | S | 是（条6） | 是 |
| Legends of the Round Table 大更新 | video_prototype / Nookrium | 1+1+2+2+2=8 | S | 是（条7，只作中世纪美术风格参照） | 是 |
| Here Comes the Horde | video_prototype / Wanderbots | 1+1+2+1+2=7 | A | 否（11-18 已报同对象，本次为新视频） | 是 |
| Symphony of War in 2026 | video_prototype / Nookrium | 1+1+2+1+2=7 | A | 否（2022 年发售的回合制战棋，非新作，留作备选） | 是 |
| Second Front · Regio Esercito DLC | video_prototype / GameTrailers | 1+1+2+1+2=7 | A | 否（二战回合制战术 DLC 预告，题材离课题较远，留作备选） | 是 |
| Hollow City | video_prototype / Splattercatgaming | 0+1+2+1+2=6 | A | 否（俯视角撤离射击，生存占比低，偏动作） | 是 |
| Rise of Kingdoms · Imagine starting a civil war… | video_prototype / Rise of Kingdoms | — | C | 否（说明为空的剧情短片，未写出玩法） | 是 |
| Rise of Kingdoms · Governors of the Year 2026 | video_prototype / Rise of Kingdoms | — | C | 否（社区投票活动，非玩法展示） | 是 |
| Age of Empires Mobile · Aurora Heavens Theme | video_prototype / Age of Empires Mobile | — | C | 否（城堡与部队皮肤主题展示，非玩法） | 是 |
| PartyElite / DasTactic Steam 冬季促销盘点 | video_prototype | — | C | 否（促销盘点，不是单款玩法展示） | 是 |
| quill18 Blue Prince Day 14–16、Probably Stolen Stream 7、Peasant Powered Portugal Ep 32 | video_prototype / quill18 | — | C | 否（系列续集） | 是 |
| Splattercatgaming Legendum | video_prototype / Splattercatgaming | — | C | 否（11-25 已报同对象） | 是 |
| Heroes of Might and Magic 3 Remake · Tower Faction | video_prototype / GameTrailers | — | C | 否（11-23 已报同对象） | 是 |
| Retromation Fame or Folly、Dream Team Supreme、Blockstein | video_prototype / Retromation | — | C | 否（roguelike 卡牌、合作卡牌构筑、俄罗斯方块 roguelike，非目标品类） | 是 |
| Wanderbots Forbidden Solitaire | video_prototype / Wanderbots | — | C | 否（恐怖向纸牌游戏，非目标品类） | 是 |
| Nookrium Trollheim Gnomes、A Turkey Walks into a Bar... | video_prototype / Nookrium | — | C | 否（生存建造 RPG、说明未写出玩法，非目标品类或信息不足） | 是 |
| PocketGamerbiz 年度趋势播客 | video_prototype / PocketGamerbiz | — | — | 否（只作背景，不凑视频原型条数） | 否 |
| 监测清单纯商店变更 | store_public | — | C | 否（按规则攒入周一周报） | 否 |

## 抓取统计

阶段 A 在 box 上用既有管理脚本完成（EXIT_fetch PASS，session slg20261221_fetch，2026-12-21T05:58:33+08:00，路径 run_20261221/EXIT_fetch.json，sha256 见配置版本节）。标准条目 75；视频主源保留 30 条窗口内新视频，抓取汇总写视频原型候选 29 条。抓取沿用 11-20 至 12-18 的 box 既有脚本回退路径，本次未交公司 PC Codex（例程文字要求交公司 PC Codex，与近期实际执行路径不一致，记此差异）；成稿由 UX 在 box 按 FORMAT_v3 完成，不伪称 Codex EXIT_write。父端抽查：EXIT 中 7 项证据 SHA 与文件实算一致；阶段 B 对正文 7 条 YouTube 链接核 oEmbed 均为 HTTP 200，watch 页均 HTTP 200、可播放状态 OK；正文涉及的 6 个 Steam 页（3845450、3450780、4753740、5591260、5181520、2387040）均 HTTP 200。

视频窗口：published_at 严格晚于 2026-12-18T07:12:24+08:00（12-18 日报 reports/ 落盘时间）。视频主源核 38 个频道：25 个日常源完成 RSS 扫描；8 个指定频道仅防重复核时；Age of Apes、Puzzles & Survival、Miniclip 超过 90 天未更新，不作日常扫描；Deconstructor of Fun 停用不抓；Kingshot RSS 为空。近 90 天判定线为 2026-09-22。视频原型候选 29，正文入选 7（均为可参考视频原型）。

| 源 | 采集数 | 入报数 | 拒收或未用 | 状态或失败原因 |
|---|---:|---:|---|---|
| video_prototype | 30 | 7 | 系列续集、背景播客、促销盘点、皮肤与社区活动、已报对象、非目标品类与备选，见上表 | 部分成功；Deconstructor of Fun 停用不抓；Kingshot RSS 为空 |
| creator_play | 0 | 0 | — | 缺口或未采；停用源不抓；Bilibili SLG军师玖月 HTTP 412，SLG伯约风控 code=-799；Reddit r/iosgaming、r/AndroidGaming SSL 握手超时；Pocket Gamer、TouchArcade 等公开页未取得可靠时间与可验视频 |
| store_public | 45 | 0（纯变更进周报） | 见下节商店说明 | 部分成功；Total Battle、Puzzles & Survival GP 包名待补；Survival Refuge、Rush of Kings GP HTTP 404；商店展示视频 2 个均为窗口前旧片 |
| steam_public | 0 | 0 | 阶段 A 未核到可独立入库的窗口内新视频 | Steam app 1086940 重定向循环；阶段 B 另读正文相关 Steam 公开 appdetails |
| sensortower_public | 0 | 0 | — | 公开博客未核到窗口内可观看的素材或试玩案例，标缺口（源状态原文写「周五不采周报榜单数字」，今日是周一，该字样为脚本残留） |
| ad_library_public | 0 | 0 | — | Google Ads Transparency 公开访问失败，HTTP 429，检索未完成，标缺口；Meta / TikTok 维持缺口 |
| x_public | 0 | 0 | — | 账号清单待补 |
| industry_news | 0 | 0 | — | RSS 列表待补 |
| github | 0 | 0 | — | 停用不抓 |
| feishu_internal | 0 | 0 | — | 不重抓；飞书群未接入；inbox 无 12-11 之后新增 |
| 登录态源（datalens_creative、sensortower、xiaohongshu、agg、ux_insights、own_perf） | 0 | 0 | — | 未采 |
| steam_next_fest | 0 | 0 | — | 开展前不当日常源（仅有 2027-02 预告页） |

## 未采到的源

- Kingshot：RSS feed 为空，最近视频未核到。
- 试玩广告合集频道仍缺；Google Ads Transparency 今日公开访问返回 HTTP 429，检索未完成，标缺口。
- Meta Ad Library、TikTok 广告库：维持缺口，不写成已能抓。
- creator_play 的公开页未取得含可靠发布时间与可验视频的帖子；Bilibili 两个账号 HTTP 412 或风控；Reddit 两个版块 SSL 握手超时。
- steam_public：Steam app 1086940 重定向循环；未核到窗口内新视频。
- x_public 账号清单待补；industry_news RSS 列表待补。
- 登录态源（Datalens、adclaw Sensor Tower、小红书、AGG、UX Insights、own_perf）未采。
- Steam Next Fest：开展前不当日常源（仅有 2027-02 预告页）。
- TouchArcade、Homa、Voodoo、Lilith 公司频道、Kwalee、FunPlus 公司频道、Supersonic、Whiteout Survival 官方只防重复，不作日更供片。Last War、Age of Apes、Puzzles & Survival 的官方身份不作已证实表述。Age of Empires Mobile、Rise of Kingdoms 条目来自同名 YouTube 频道，正文只写频道名，不另作官方身份判断。Deconstructor of Fun 停用不抓；PocketGamerbiz 只作背景，今日窗口内有其播客 1 条，不计视频原型。

商店说明：今日商店条目的 baseline_ref 均为 20261218。脚本汇总开头写「相对 12-07」，为脚本残留文字，附录按 baseline_ref 以 12-18 基线表述。脚本汇总写 GP 相对基线变化 9 款；今日商店记录中 changed 共 14 条（含 App Store），只供今日周报，明细见周报附录。以上不进日报正文。

## 用到的 UX 理论清单条目

用到：(4) 用机制说明对应何种可见体验；(9) 条 2–7 均用频道说明加已读的 Steam 公开 appdetails 作第二来源；(11) 事实、假设、待验证分开；(14) 统一用 12-18 07:12:24 之后至今日抓取时刻的窗口，商店基线为 12-18；(16) 每条正文都写出可交给谁的下一步，拍板栏均为「不需要」。

未用原因：本交件是灵感日报，不是单款深拆或销量估计。(1)(2)(3)(5) 需要实机和玩家任务深拆；(6)(7)(8) 未采用新的下载或评论估数；(10) 不把未跑通产品的预告当素材方案；(12) 未另列失败对照样本；(13) 未使用评论区样本；(15) 未实机前 30 分钟，正文已写「画面内容仍待看片确认」。条 1 只有频道说明一个来源，未满足 (9) 的第二来源，已在正文标明待看片确认。

## 原文摘录

事实 / 假设 / 待验证分开。数字只抄来源原值。原始文件在 run_20261221/work/raw/，RSS 说明在 work/raw/video_prototype/20261221/ 的频道 XML，阶段 B 复核文件在 work/raw/stage_b/。

- Age of Empires Mobile · Chaos Rift
  - 【事实】Age of Empires Mobile 频道，https://www.youtube.com/watch?v=qbXfgAhEFZc ，发布时间 2026-12-20T19:00:25+08:00，RSS 播放数 1770。说明原文：“we've prepared a tutorial video to guide you through the basics, including the event process and rules, ways to earn points, how to upgrade the Resonance system, as well as a sneak peek of the event rewards in advance!” “Preview Period: Dec 23 – Dec 24” “Battle Period: Dec 25 – Dec 27”。
  - 【待验证】教程片画面与模式玩法；频道官方身份不作另行判断。
- Gladiator Command
  - 【事实】Splattercatgaming，https://www.youtube.com/watch?v=VuAA8mlyOB0 ，发布时间 2026-12-19T04:44:06+08:00，RSS 播放数 69244。说明原文：“a game where you'll lead a ludus from the wreckage into the future through brutal and relentless combat!”
  - 【事实】Steam 3845450：“Build a legendary gladiator school in ancient Rome. Recruit and develop unique fighters, manage the business behind the bloodshed and watch your decisions tested in brutal real-time arena combat.”
- Primordial Empire
  - 【事实】GameTrailers，https://www.youtube.com/watch?v=6nfsfgEE4mI ，发布时间 2026-12-19T06:46:52+08:00，RSS 播放数 20928。说明原文：“Build a microscopic empire in Primordial Empire!” “Cultivate ecosystems starting from basic stem cells, and evolve your plants and microorganisms into an intricate web of life.”
  - 【事实】Steam 3450780：开发商 Marc A. Züst (Feisty Cyst)，发行商 Slug Disco，Coming soon。
- Worldkampf '72
  - 【事实】DasTactic，https://www.youtube.com/watch?v=DMCoMdtN1So ，发布时间 2026-12-20T15:32:28+08:00，RSS 播放数 5684。说明原文：“Starting with a small territory, you develop individual tiles, manage resource production, research technologies, trade commodities and build combined-arms forces featuring infantry, artillery and giant mechanised walkers.” “Expansion brings its own challenges, with administrative overextension, taxation, military upkeep and population unrest all influencing the stability of your realm.”
  - 【事实】Steam 4753740：开发商和发行商 Ubben Ubben Studios，发售日期 Nov 5, 2026。
- Dogwash
  - 【事实】GameTrailers，https://www.youtube.com/watch?v=vRTZnlu-pSg ，发布时间 2026-12-19T02:40:25+08:00，RSS 播放数 3898。说明原文：“start treating your clients with a single sponge and upgrade to a fully automated dog spa.” “Dogwash will be available on PC in Q1 2027.”
  - 【事实】Steam 5591260：开发商和发行商 Poppy Labs，发售日期 2027。
- Mycelarium
  - 【事实】Wanderbots，https://www.youtube.com/watch?v=v1aiPCq_cls ，发布时间 2026-12-19T05:07:19+08:00，RSS 播放数 21649。说明原文：“Guide your mycelium toward hidden resources, unlock new mushroom abilities, and build a thriving colony in a living forest. Active exploration meets light incremental progression.”
  - 【事实】Steam 5181520：开发商和发行商 PLAN KAPKAN，发售日期 Nov 3, 2026。
- Legends of the Round Table
  - 【事实】Nookrium，https://www.youtube.com/watch?v=7deyr0k2jZQ ，发布时间 2026-12-20T23:15:16+08:00，RSS 播放数 3863。说明原文：“Plunge into a colorful world inspired by medieval art, tales and music.”
  - 【事实】Steam 2387040：开发商和发行商 Artifice Studio，发售日期 Mar 31, 2026。
  - 【待验证】本次大更新的具体内容，标题只写 “Big Update”。

## 配置版本

- filter_rules.yaml version 0.2，SHA256 9280490b54f3200cddb0622ee3f7f224ed8ae03fadf66199a53e016f114fd4da
- sources.yaml version 0.4，SHA256 a11456c217cf618da96340d31d043fa99b4cb5d9efc83b2a4f9239b058806b09
- video_sources_v1.md SHA256 90ca42796139e86b9f5056e9bb5a5a1ea468b62799794a8bbf3af6d1417f41b0
- video_sources_scan_rules_v1.md SHA256 d27dc1f89cb6367827043f5158e038ccd2e0125974951c70aff476620252d58c
- FORMAT_v3.md SHA256 65d05f3329dc1f7658954b362a02b3b16328ff47b29e426ef292e1a6800c5731
- EXIT_fetch.json SHA256 603540c18d4afebbae13eddff0b516eb08803cd16ce3286b8434707a9833a1b6
- 交件时上述 SHA 均对任务卡目录实算，与 inputs 副本一致。
