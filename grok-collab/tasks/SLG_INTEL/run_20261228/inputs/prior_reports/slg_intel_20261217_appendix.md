# SLG_INTEL 日报附录 · 2026-12-17

## 五维分数与分级

评分按 filter_rules.yaml v0.2：D1 有启发、D2 能拿来做、D3 有可看视频或试玩、D4 贴近课题、D5 海外语境，各 0–2。写得出「我们能怎么用」且 D3=2 才进正文。同对象去重：State of Survival 官方频道《Escape The Fog! State of Survival x Dead by Daylight》是 12-15 日报条 2 已报联动的续片，不重复进正文；Retromation《End of End》与 12-15 附录已处理的 Wanderbots《End of End》为同一游戏，不重复；quill18《Blue Prince》Day 13 延续 12-07 起的解谜续集拒收；quill18《Probably Stolen》Stream 6 为 11-26 起已报系列的续集。

| 对象 | 源 | D1–D5 与合计 | 级 | 是否进正文 | 是否视频原型 |
|---|---|---|---|---|---|
| Rise of Kingdoms：Cleopatra VII Prime 统帅解读 | video_prototype / Rise of Kingdoms 频道 | 2+2+2+2+2=10 | S | 是（条1） | 是 |
| Tiny Harbor | video_prototype / GameTrailers | 2+2+2+1+2=9 | S | 是（条2） | 是 |
| Rolls and Dungeons | video_prototype / GameTrailers | 2+2+2+1+2=9 | S | 是（条3） | 是 |
| TerraTech Legion | video_prototype / Wanderbots | 1+2+2+1+2=8 | S | 是（条4） | 是 |
| Fakutori | video_prototype / GameTrailers | 1+2+2+1+2=8 | S | 是（条5） | 是 |
| Pachinko RPG — Tower Defense | video_prototype / SayGames | 2+2+2+1+2=9 | S | 是（条6） | 是 |
| Tiles Survive! 互动剧集 Episode 1 | video_prototype / Tiles Survive! 频道 | 1+2+2+1+2=8 | S | 是（条7） | 是 |
| Mercenary Brotherhood | video_prototype / Nookrium | 1+1+2+1+2=7 | A | 否（回合制战术佣兵公司，与 12-11 日报条 4《The Adventurers》角度相近，留作备选） | 是 |
| My KeyCap — ASMR Clicker | video_prototype / SayGames | 1+1+2+0+2=6 | A | 否（键盘组装与放置点击，12-14 周报已在休闲监控转述中出现；玩法新意一般，留作备选） | 是 |
| Distant Worlds 2 | video_prototype / DasTactic | 1+1+2+1+2=7 | A | 否（太空 4X，说明为频道套话，未写出新的可见机制，留作备选） | 是 |
| Rise of Kingdoms：Who are you pairing with Caesar? | video_prototype / Rise of Kingdoms 频道 | 1+1+2+2+2=8 | S | 否（说明为空的互动短片，围绕 Caesar 搭配提问，与条 1 同属统帅话题，留作备选） | 是 |
| State of Survival x Dead by Daylight：Escape The Fog! | video_prototype / State of Survival 频道 | — | C | 否（12-15 日报已报同一联动，续片） | 是 |
| Call of Dragons：Lords of the Year 2026 | video_prototype / Call of Dragons 频道 | — | C | 否（创作者年度投票活动片，无玩法内容） | 是 |
| End of End | video_prototype / Retromation | — | B | 否（12-15 附录已处理的同对象） | 是 |
| quill18 Blue Prince Day 13 | video_prototype / quill18 | — | C | 否（12-07 起已拒收：解谜续集） | 是 |
| quill18 Probably Stolen Stream 6 | video_prototype / quill18 | — | C | 否（系列续集） | 是 |
| Path Layers — Color Puzzle | video_prototype / SayGames | — | C | 否（纯解谜，无可迁移的放置、经营、策略或生存点） | 是 |
| Kill Fee | video_prototype / Splattercatgaming | 0+1+2+0+2=5 | B | 否（赛博朋克佣兵动作 RPG，写不出放置、经营或策略循环） | 是 |
| A Sector Darkly | video_prototype / Nookrium | 0+1+2+0+2=5 | B | 否（开放世界太空沙盒，说明为空，未写出可迁移点） | 是 |
| 监测清单纯商店变更 | store_public | — | C | 否（按规则攒入周一周报） | 否 |

## 抓取统计

阶段 A 在 box 上用既有管理脚本完成（EXIT_fetch PASS，session slg20261217_fetch，2026-12-17T06:59:18+08:00，路径 run_20261217/EXIT_fetch.json，sha256 204a521cbc27d36f99c09469a42fefc8cc3224bc83e4445959d8503c8fe80fe9）。标准条目 64；视频主源保留 19 条窗口内新视频；抓取汇总写视频原型候选 19 条。GP 标记 changed 5 款。抓取沿用 11-20 至 12-16 的 box 既有脚本回退路径（BRIEF 沿用昨日写法，记为 codex-dispatch skill 既有口径「能用现成脚本完成的，不另开模型会话」），未交公司 PC Codex；成稿由 UX 在 box 按 FORMAT_v3 完成，不伪称 Codex EXIT_write。父端抽查：EXIT 中 7 项证据 SHA 与文件实算一致；阶段 B 对 13 条候选 YouTube 链接再核 oEmbed 均为 HTTP 200，标题与频道和阶段 A 一致，watch 页均为 HTTP 200 且含可播放状态；正文涉及的 Steam appdetails（4921500、4383030、3596700、1459800）与 Pachinko RPG Google Play 页阶段 B 均为 HTTP 200。

视频窗口：published_at 严格晚于 2026-12-16T07:08:23+08:00（12-16 日报 reports/ 落盘时间）。视频原型候选 19、正文入选 7（均为可参考视频原型）。

| 源 | 采集数 | 入报数 | 拒收或未用 | 状态或失败原因 |
|---|---:|---:|---|---|
| video_prototype | 19 | 7 | 续片、续集、同对象已处理、活动片、解谜、非目标品类与备选，见上表 | 部分成功；Deconstructor of Fun 停用不抓；Kingshot RSS 为空；25 个日常源完成 RSS 扫描，8 个频道仅防重复核时 |
| creator_play | 0 | 0 | — | 缺口或未采；停用源不抓；Bilibili SLG军师玖月、SLG伯约公开投稿接口风控 code=-799；Reddit r/iosgaming、r/AndroidGaming SSL 握手中断；Pocket Gamer、TouchArcade 等公开页未取得可靠时间与可验视频 |
| store_public | 45 | 0（纯变更进周报） | 见下节商店说明 | 部分成功；Total Battle、Puzzles & Survival GP 包名待补；Survival Refuge、Rush of Kings GP HTTP 404；商店展示视频 2 个均为窗口前旧片 |
| steam_public | 0 | 0 | 阶段 A 未核到可独立入库的窗口内新视频 | 阶段 B 另读正文及备选相关 Steam 公开 appdetails |
| sensortower_public | 0 | 0 | — | 公开博客未核到窗口内可观看的素材或试玩案例，标缺口（源状态原文写「周五不采周报榜单数字」，今日是周四，该字样为脚本残留） |
| ad_library_public | 0 | 0 | — | Google Ads Transparency 落地页可开、检索未完成，标缺口；Meta / TikTok 维持缺口 |
| x_public | 0 | 0 | — | 账号清单待补 |
| industry_news | 0 | 0 | — | RSS 列表待补 |
| github | 0 | 0 | — | 停用不抓 |
| feishu_internal | 0 | 0 | — | 不重抓；飞书群未接入；inbox 无 12-11 之后新增 |
| 登录态源（datalens_creative、sensortower、xiaohongshu、agg、ux_insights、own_perf） | 0 | 0 | — | 未采 |
| steam_next_fest | 0 | 0 | — | 开展前不当日常源（仅有 2027-02 预告页） |

## 未采到的源

- Kingshot：RSS feed 为空，最近视频未核到。
- 试玩广告合集频道仍缺；Google Ads Transparency 落地页可开、检索未完成，标缺口。
- Meta Ad Library、TikTok 广告库：维持缺口，不写成已能抓。
- creator_play 的公开页未取得含可靠发布时间与可验视频的帖子；Bilibili 两个账号风控 code=-799；Reddit 两个版块 SSL 握手中断。
- x_public 账号清单待补；industry_news RSS 列表待补。
- 登录态源（Datalens、adclaw Sensor Tower、小红书、AGG、UX Insights、own_perf）未采。
- Steam Next Fest：开展前不当日常源（仅有 2027-02 预告页）。
- TouchArcade、Homa、Voodoo、Lilith 公司频道、Kwalee、FunPlus 公司频道、Supersonic、Whiteout Survival 官方只防重复，不作日更供片。Last War、Age of Apes、Puzzles & Survival 的官方身份不作已证实表述。Rise of Kingdoms、State of Survival、Call of Dragons、Tiles Survive! 条目来自同名 YouTube 频道，正文只写频道名，不另作官方身份判断。Deconstructor of Fun 停用不抓；PocketGamerbiz 只作背景，今日窗口内无其条目。

商店说明：今日商店条目的 baseline_ref 均为 20261216。脚本汇总开头写「相对 12-07」、商店节写「匹配 12-09 的 27 个 GP 基线」，均为脚本残留文字，附录按 baseline_ref 以 12-16 基线表述。GP 同平台基线 changed 5 款（只供周一周报）：Last War:Survival Game updated_on 由 2026-12-09 变为 2026-12-15；Age of Apes whats_new 与 updated_on 变化，updated_on 由 2026-11-30 变为 2026-12-16；Evony: The King's Return updated_on 由 2026-12-14 变为 2026-12-16；Z Route: Redemption updated_on 由 2026-12-08 变为 2026-12-15（version 仍为 1.46.01）；Fight For America: Country War version 由 3.46.0 变为 3.46.2。App Store changed 2 款：Last War:Survival version 由 1.0.373 变为 1.0.374、updated_on 由 2026-12-09 变为 2026-12-16；Evony version 由 5.40.1 变为 5.41.0、updated_on 由 2026-12-04 变为 2026-12-16。以上均为商店记录原值对比，不进日报正文。

## 用到的 UX 理论清单条目

用到：(4) 用机制说明对应何种可见体验；(9) 条 2–6 已用频道说明加已读的 Steam 公开 appdetails 或 Google Play 页作第二来源，条 1、条 7 只有频道说明，未形成第二来源；(11) 事实、假设、待验证分开；(14) 统一用 12-16 07:08:23 之后至今日抓取时刻的窗口，商店基线为 12-16；(16) 每条正文都写出可交给谁的下一步，拍板栏均为「不需要」。

未用原因：本交件是灵感日报，不是单款深拆或销量估计。(1)(2)(3)(5) 需要实机和玩家任务深拆；(6)(7)(8) 未采用新的下载或评论估数；(10) 不把未跑通产品的预告当素材方案；(12) 未另列失败对照样本；(13) 未使用评论区样本；(15) 未实机前 30 分钟，正文已写「画面是否足够清楚，仍待看片确认」或「画面内容仍待看片确认」。

## 原文摘录

事实 / 假设 / 待验证分开。数字只抄来源原值。阶段 B 再核 YouTube oEmbed 均为 HTTP 200。原始文件在 run_20261217/work/raw/，RSS 说明在 work/raw/video_prototype/20261217/，阶段 B 复核文件在 work/raw/stage_b/。

- Cleopatra VII Prime 统帅解读
  - 【事实】Rise of Kingdoms 频道，https://www.youtube.com/watch?v=18r6sbYbkpM ，发布时间 2026-12-16T19:00:35+08:00，RSS 播放数 2659。说明原文：“we break down her core kit, the usage scenarios, and the pairings that have the highest consensus.” “All analysis is based on creator insights and community feedback. Commander's true performance will only become clear after KVK combat begins.”
  - 【待验证】画面是否展示实战演示。
- Tiny Harbor
  - 【事实】GameTrailers，https://www.youtube.com/watch?v=Rzn4zDy1Jr4 ，发布时间 2026-12-17T06:15:52+08:00，RSS 播放数 127。说明原文：“an upcoming cozy idle management game. In Tiny Harbor, build and automate your own fishing harbor.” “Run things by hand in full screen mode or let your harbor grow in the background while you work and study in desktop mode.” “will be available on Steam, Nintendo Switch, and Nintendo Switch 2 on January 14, 2027.”
  - 【事实】Steam 4921500：开发商 Galago Group，发行商 EdCorp，发售日期 Jan 14, 2027，coming soon 为 true。
  - 【待验证】预告画面内容。
- Rolls and Dungeons
  - 【事实】GameTrailers，https://www.youtube.com/watch?v=3DvbdQI3-us ，发布时间 2026-12-17T00:00:29+08:00，RSS 播放数 5293。说明原文：“an upcoming incremental game about casinos and dungeons” “Lead a party of four adventurers through a dungeon that is also a casino. Farm monsters, spin the slot machine and spend your loot on a huge upgrade tree. On all 9 floors” “Rolls and Dungeons is available now on PC via Steam.”
  - 【事实】Steam 4383030：开发商 Blessed Heartland，发行商 Andgo Games，发售日期 Nov 12, 2026。短述写“spin the slot machine in combat to defeat monsters and bosses”；介绍段写“At the heart of combat is your Battle Slot Machine.”
  - 【待验证】标题“Announcement Trailer”与已发售日期的关系；预告画面内容。
- TerraTech Legion
  - 【事实】Wanderbots，https://www.youtube.com/watch?v=0VV1b17opSY ，发布时间 2026-12-17T05:19:49+08:00，RSS 播放数 650。说明原文：“Build the ultimate battle vehicle and rage against the machines in a chaotic Bullet Heaven Builder. Master a deep, block-based vehicle-building system”。说明含 Steam 链接 https://store.steampowered.com/app/3596700/TerraTech_Legion/ 。
  - 【事实】Steam 3596700：开发商 Payload Studios，发行商 Mythwright，发售日期 Apr 30, 2026。介绍：“With 200+ blocks across weapons, propulsion and utility”。
  - 【待验证】实玩画面是否把拼装成长拍清楚。
- Fakutori
  - 【事实】GameTrailers，https://www.youtube.com/watch?v=9llxWkJw-WI ，发布时间 2026-12-17T02:00:29+08:00，RSS 播放数 2092。说明原文：“Fakutori is available now on Steam.” “Start with the four building blocks of everything: Fire, Water, Earth and Air.” “There are over 100 elements hiding in here, each with its own recipe and its own quirks.”
  - 【事实】Steam 1459800：开发商 Antoine Latour，发行商 Mythwright，发售日期 Dec 16, 2026。
  - 【待验证】预告画面内容。
- Pachinko RPG — Tower Defense
  - 【事实】SayGames，https://www.youtube.com/watch?v=oXri3E4_vH4 ，发布时间 2026-12-16T17:13:34+08:00，RSS 播放数 138。说明原文：“combining pachinko mechanics with tower defense strategy. Move your hero at the top, find the angle, and unleash a ball shooter barrage through enemy lines.”
  - 【事实】Google Play com.game.pachinkorpg：Updated on Dec 16, 2026；og:description “Bounce, blast, and crush zombie hordes in epic pachinko tower defense!”
  - 【待验证】宣传片画面内容。
- Tiles Survive! 互动剧集 Episode 1
  - 【事实】Tiles Survive! 频道，https://www.youtube.com/watch?v=viMcdguAb9E ，发布时间 2026-12-16T17:25:42+08:00，RSS 播放数 40。说明原文：“Welcome to Episode 1 of our new interactive series, where YOU decide what happens next!” “Vote A or B in the comments, or come up with your own plot twist!” “You have until December 16 to make your voice heard!”
  - 【待验证】投票截止 December 16 与发布时间的关系；视频是否为游戏内画面或剧情动画。
- 未入选
  - 【事实】Mercenary Brotherhood（Nookrium，https://www.youtube.com/watch?v=tN0nePu9Xio ）：说明写回合制战术 RPG、组建佣兵公司；Steam 4633680 开发商和发行商 SC Strategy Games，发售日期 Oct 30, 2026，题材 RPG、Strategy、Early Access。
  - 【事实】My KeyCap（SayGames，https://www.youtube.com/watch?v=dU2Z27FGalY ）：说明写机械键盘定制与放置点击结合；Google Play com.playstrom.keycap Updated on Dec 1, 2026。
  - 【事实】Escape The Fog!（State of Survival 频道，https://www.youtube.com/watch?v=EUFIIs67rtg ）：说明写“Enter the wasteland and face The Fog on December 18.”
  - 【事实】Lords of the Year 2026（Call of Dragons 频道，https://www.youtube.com/watch?v=8OagXfzz0QE ）：创作者投票活动。
  - 【事实】Who are you pairing with Caesar?（Rise of Kingdoms 频道，https://www.youtube.com/watch?v=n72_zrxFzkg ）：说明为空。
  - 【事实】Distant Worlds 2（DasTactic，https://www.youtube.com/watch?v=q5W_5aEX53I ）：说明为频道套话。

## 配置版本

- filter_rules.yaml version 0.2，SHA256 9280490b54f3200cddb0622ee3f7f224ed8ae03fadf66199a53e016f114fd4da
- sources.yaml version 0.4，SHA256 a11456c217cf618da96340d31d043fa99b4cb5d9efc83b2a4f9239b058806b09
- video_sources_v1.md SHA256 90ca42796139e86b9f5056e9bb5a5a1ea468b62799794a8bbf3af6d1417f41b0
- video_sources_scan_rules_v1.md SHA256 d27dc1f89cb6367827043f5158e038ccd2e0125974951c70aff476620252d58c
- FORMAT_v3.md SHA256 65d05f3329dc1f7658954b362a02b3b16328ff47b29e426ef292e1a6800c5731
