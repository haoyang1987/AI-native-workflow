# SLG_INTEL 日报附录 · 2026-12-18

## 五维分数与分级

评分按 filter_rules.yaml v0.2：D1 有启发、D2 能拿来做、D3 有可看视频或试玩、D4 贴近课题、D5 海外语境，各 0–2。写得出「我们能怎么用」且 D3=2 才进正文。同对象去重：《Rise of the Merchants》IGN 与 GameTrailers 同日发布同名预告，合并为条 1；quill18《Peasant Powered Portugal》Ep 31 延续 11 月起多次按长线大策略系列续集处理的口径，不进正文。

| 对象 | 源 | D1–D5 与合计 | 级 | 是否进正文 | 是否视频原型 |
|---|---|---|---|---|---|
| Rise of the Merchants 内容更新预告 | video_prototype / IGN（GameTrailers 同名预告合并） | 2+2+2+2+2=10 | S | 是（条1） | 是 |
| Airship 2: Kingdoms Ablaze | video_prototype / GameTrailers | 2+2+2+1+2=9 | S | 是（条2） | 是 |
| Dig In | video_prototype / GameTrailers | 2+2+2+1+2=9 | S | 是（条3） | 是 |
| Malignus | video_prototype / DasTactic（阶段 A 仅留原始 RSS，阶段 B 复核补入） | 2+2+2+1+2=9 | S | 是（条4） | 是 |
| Star Trek: Outposts Unknown 2.0 | video_prototype / GameTrailers | 1+2+2+1+2=8 | S | 是（条5） | 是 |
| Find The Needle | video_prototype / GameTrailers | 1+2+2+1+2=8 | S | 是（条6） | 是 |
| Postponed: Game Dev Management Roguelite | video_prototype / Retromation | 1+2+2+1+2=8 | S | 是（条7） | 是 |
| Coinflict | video_prototype / GameTrailers | 1+1+2+1+2=7 | A | 否（回合制 roguelite，金币即生命、下注控制命中，机制有新意但偏 JRPG 战斗，留作备选） | 是 |
| The Vile Dungeon of Cairnmoor | video_prototype / Nookrium | 1+1+2+1+2=7 | A | 否（回合制地牢 roguelite，花金币投资小镇；地牢爬行占比高，留作备选） | 是 |
| Goobies 2 | video_prototype / Wanderbots | 1+1+2+0+2=6 | A | 否（合作 bullet heaven roguelite 射击，割草构筑，留作备选） | 是 |
| Greed & Darkness | video_prototype / Splattercatgaming | 0+1+2+0+2=5 | B | 否（地牢爬行 RPG，说明只写深入 grimdark 地牢、村庄命运在此一举，未写出可迁移的经营或策略循环） | 是 |
| Cordura | video_prototype / GameTrailers | 0+1+2+0+2=5 | B | 否（4 人合作心理恐怖，试玩反应预告，非目标品类） | 是 |
| No, I'm Not a Human：The Moonshine Update | video_prototype / GameTrailers | 0+1+2+0+2=5 | B | 否（夜间生存辨认访客，恐怖向更新预告，非目标品类） | 是 |
| Escape Simulator 太空博物馆合作密室 | video_prototype / Retromation | — | C | 否（第一人称解谜，无可迁移的放置、经营、策略或生存点） | 是 |
| The Best Deals of the Steam Winter Sale | video_prototype / Nookrium | — | C | 否（冬季促销盘点，不是单款玩法展示） | 是 |
| quill18 Peasant Powered Portugal Ep 31 | video_prototype / quill18 | — | C | 否（长线大策略系列续集，说明为频道套话） | 是 |
| PocketGamerbiz 访谈 | video_prototype / PocketGamerbiz | — | — | 否（只作背景，不凑视频原型条数） | 否 |
| DroidCrunch WordPress 建站教程 | creator_play / DroidCrunch | — | C | 否（与游戏无关） | 否 |
| 监测清单纯商店变更 | store_public | — | C | 否（按规则攒入周一周报） | 否 |

## 抓取统计

阶段 A 在 box 上用既有管理脚本完成（EXIT_fetch PASS，session slg20261218_fetch，2026-12-18T07:10:47+08:00，路径 run_20261218/EXIT_fetch.json，sha256 5a55293b242c13b1992570c27fb21220d15550da841511614f3594c62da0d7a0）。标准条目 63；视频主源保留 17 条窗口内新视频，抓取汇总写视频原型候选 17 条。抓取沿用 11-20 至 12-17 的 box 既有脚本回退路径（BRIEF 沿用昨日写法，记为 codex-dispatch skill 既有口径「能用现成脚本完成的，不另开模型会话」），未交公司 PC Codex；成稿由 UX 在 box 按 FORMAT_v3 完成，不伪称 Codex EXIT_write。父端抽查：EXIT 中 7 项证据 SHA 与文件实算一致；阶段 B 对 13 条候选 YouTube 链接核 oEmbed 均为 HTTP 200，标题与频道和阶段 A 一致；Malignus 的 watch 页 HTTP 200、可播放状态 OK、频道 DasTactic；正文涉及的 7 个 Steam appdetails（5031210、4262710、2152500、4672030、3469910、5160800、4434700）均为 HTTP 200。

视频窗口：published_at 严格晚于 2026-12-17T07:01:51+08:00（12-17 日报 reports/ 落盘时间）。视频主源扫描 38 个频道：25 个日常源完成 RSS 扫描；8 个指定频道仅防重复核时；Age of Apes、Puzzles & Survival、Miniclip 超过 90 天未更新，不作日常扫描；Deconstructor of Fun 停用不抓；Kingshot RSS 为空。视频原型候选 17（另有 Malignus 经阶段 B 复核补入），正文入选 7（均为可参考视频原型）。

| 源 | 采集数 | 入报数 | 拒收或未用 | 状态或失败原因 |
|---|---:|---:|---|---|
| video_prototype | 17 | 7（含合并的 GameTrailers 同名预告） | 系列续集、背景访谈、促销盘点、非目标品类与备选，见上表 | 部分成功；Deconstructor of Fun 停用不抓；Kingshot RSS 为空 |
| creator_play | 1 | 0 | DroidCrunch WordPress 建站教程，与游戏无关 | 缺口或未采；停用源不抓；Bilibili SLG军师玖月、SLG伯约公开投稿接口风控 code=-799；Reddit r/iosgaming、r/AndroidGaming SSL 握手中断；Pocket Gamer、TouchArcade 等公开页未取得可靠时间与可验视频 |
| store_public | 45 | 0（纯变更进周报） | 见下节商店说明 | 部分成功；Total Battle、Puzzles & Survival GP 包名待补；Survival Refuge、Rush of Kings GP HTTP 404；商店展示视频 2 个均为窗口前旧片 |
| steam_public | 0 | 0 | 阶段 A 未核到可独立入库的窗口内新视频 | Steam app 1606340 SSL 握手中断；阶段 B 另读正文及备选相关 Steam 公开 appdetails |
| sensortower_public | 0 | 0 | — | 公开博客未核到窗口内可观看的素材或试玩案例，标缺口（源状态原文写「周五不采周报榜单数字」，今日是周五） |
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
- creator_play 的公开页未取得含可靠发布时间与可验视频的帖子；Bilibili 两个账号风控 code=-799；Reddit 两个版块 SSL 握手中断。
- steam_public：Steam app 1606340 SSL 握手中断；未核到窗口内新视频。
- x_public 账号清单待补；industry_news RSS 列表待补。
- 登录态源（Datalens、adclaw Sensor Tower、小红书、AGG、UX Insights、own_perf）未采。
- Steam Next Fest：开展前不当日常源（仅有 2027-02 预告页）。
- TouchArcade、Homa、Voodoo、Lilith 公司频道、Kwalee、FunPlus 公司频道、Supersonic、Whiteout Survival 官方只防重复，不作日更供片。Last War、Age of Apes、Puzzles & Survival 的官方身份不作已证实表述。Deconstructor of Fun 停用不抓；PocketGamerbiz 只作背景，今日窗口内有其访谈 1 条，不计视频原型。

商店说明：今日商店条目的 baseline_ref 均为 20261217。脚本汇总开头写「相对 12-07」、商店节写「匹配 12-09 的 27 个 GP 基线」，均为脚本残留文字，附录按 baseline_ref 以 12-17 基线表述。GP 同平台基线 changed 9 款、App Store changed 2 款（只供周一周报），按商店记录原值对比：Google Play War Day: Survival updated_on 由 2026-12-14 变为 2026-12-17；Last Asylum: Plague version 由 1.0.129 变为 1.0.131、updated_on 由 2026-12-09 变为 2026-12-17；Dark War Survival version 由 1.250.674 变为 1.250.675；Top Lords version 由 1.0.49 变为 1.0.50、updated_on 由 2026-12-09 变为 2026-12-16；Top Force version 由 3.5.5 变为 3.5.6、updated_on 变为 2026-12-17；Z Route: Redemption version 由 1.46.01 变为 1.47.01；Frontier War updated_on 由 2026-12-11 变为 2026-12-17；Last Human: Final Stand version 由 2.50.22 变为 2.50.23、updated_on 变为 2026-12-16；Tiles Survive! version 由 2.6.600 变为 2.6.700。App Store：Top Lords version 由 1.0.49 变为 1.0.50、updated_on 由 2026-12-10 变为 2026-12-17；Tiles Survive! version 由 2.6.600 变为 2.6.700、updated_on 变为 2026-12-17。以上不进日报正文。

## 用到的 UX 理论清单条目

用到：(4) 用机制说明对应何种可见体验；(9) 条 1–7 均用频道说明加已读的 Steam 公开 appdetails 作第二来源；(11) 事实、假设、待验证分开；(14) 统一用 12-17 07:01:51 之后至今日抓取时刻的窗口，商店基线为 12-17；(16) 每条正文都写出可交给谁的下一步，拍板栏均为「不需要」。

未用原因：本交件是灵感日报，不是单款深拆或销量估计。(1)(2)(3)(5) 需要实机和玩家任务深拆；(6)(7)(8) 未采用新的下载或评论估数；(10) 不把未跑通产品的预告当素材方案；(12) 未另列失败对照样本；(13) 未使用评论区样本；(15) 未实机前 30 分钟，正文已写「画面内容仍待看片确认」。

## 原文摘录

事实 / 假设 / 待验证分开。数字只抄来源原值。阶段 B YouTube oEmbed 均为 HTTP 200。原始文件在 run_20261218/work/raw/，RSS 说明在 work/raw/video_prototype/20261218.candidates.json，阶段 B 复核文件在 work/raw/stage_b/。

- Rise of the Merchants
  - 【事实】IGN，https://www.youtube.com/watch?v=XgQmMNWkIJM ，发布时间 2026-12-18T02:00:26+08:00，RSS 播放数 18734；GameTrailers，https://www.youtube.com/watch?v=kbFdPqIMuzI ，发布时间 2026-12-18T02:00:39+08:00，RSS 播放数 2576。说明原文：“the medieval city-building, economic, political, and trade simulation set in a persistent online world. The new trailer showcases that the content update brings seasons, master workshops, hidden paths and trade routes, a coat of arms editor, and new quests.” “the new content update is out today, December 17, 2026.”
  - 【事实】Steam 5031210：开发商 Black Duke Games，发行商 Black Duke Games、Three River Games (3RG)，发售日期 Oct 29, 2026。
  - 【待验证】预告画面内容。
- Airship 2: Kingdoms Ablaze
  - 【事实】GameTrailers，https://www.youtube.com/watch?v=XWbNbpJaJM8 ，发布时间 2026-12-18T02:39:41+08:00，RSS 播放数 2386。说明原文：“an upcoming open-world sandbox strategy sim game.” “take the helm of your own flagship in real-time aerial battles, build trade and industrial networks and earn back your name in this skypunk fleet-command adventure where rival powers clash for control of the skies.”
  - 【事实】Steam 4262710：开发商 Revolution Industry，发行商 Light Up Games，发售日期 To be announced，coming soon 为 true。
  - 【待验证】预告画面内容。
- Dig In
  - 【事实】GameTrailers，https://www.youtube.com/watch?v=TjKMzXmAxdA ，发布时间 2026-12-18T04:30:57+08:00，RSS 播放数 1151。说明原文：“a WW1 trench warfare colony sim where you build an evolving trench network with layered defenses, manage soldiers under pressure while holding a fragile sector of the front in real-time tactical battles.” “An open playtest is out on Steam today (December 17) until December 27, 2026.”
  - 【事实】Steam 2152500：开发商 Vitar Games，发行商 Light Up Games，发售日期 To be announced，coming soon 为 true。
  - 【待验证】预告画面内容。
- Malignus
  - 【事实】DasTactic，https://www.youtube.com/watch?v=yTPmlO9eDdo ，发布时间 2026-12-18T01:07:05+08:00，RSS 播放数 1374。说明原文：“Malignus combines the dungeon-building gameplay of Dungeon Keeper with the character-driven colony simulation of RimWorld.” “Send your minions into the overworld to raid settlements for treasure, then defend your growing hoard against increasingly dangerous adventuring parties.”
  - 【事实】Steam 4672030：开发商和发行商 Mossbomb，发售日期 Nov 18, 2026。短述：“A dungeon colony sim where you play the dungeon itself”。
  - 【待验证】实玩画面是否把攻守转换拍清楚。
- Star Trek: Outposts Unknown
  - 【事实】GameTrailers，https://www.youtube.com/watch?v=48tzBpLCPB4 ，发布时间 2026-12-18T03:17:34+08:00，RSS 播放数 1940。说明原文：“bringing new modes: Sandbox & Challenge Mode, advanced logistics tools: drones & site-to-site transporters”。 “narrative-driven outpost builder”。
  - 【事实】Steam 3469910：开发商 Magic Fuel Games，发行商 Playstack，发售日期 Oct 20, 2026。
  - 【待验证】预告画面内容。
- Find The Needle
  - 【事实】GameTrailers，https://www.youtube.com/watch?v=3E5DZQUxxpQ ，发布时间 2026-12-18T04:33:38+08:00，RSS 播放数 889。说明原文：“find 24 needles in a haystack the size of a mountain. Dig by hand, sell the hay, then build a whole factory around the pile: belts, excavators, robot arms and machines that turn hay into paper, plastic and carbon fibre.”
  - 【事实】Steam 5160800：开发商和发行商 Needless Games，发售日期 Nov 6, 2026。
  - 【待验证】预告画面内容。
- Postponed
  - 【事实】Retromation，https://www.youtube.com/watch?v=pdX2JgA_F8c ，发布时间 2026-12-18T00:00:37+08:00，RSS 播放数 8788。说明含 Steam 链接 https://store.steampowered.com/app/4434700/Postponed_Game_Dev_Management_Roguelite/ 。
  - 【事实】Steam 4434700：开发商 Filip Krzyzynski、Christine Koniou，发行商 Pixel Soup，发售日期 Dec 15, 2026。短述：“Run your own game dev studio in this fast-paced arcade roguelite. Every week brings a new project: assign tasks to your team, finish them to get paid, then spend the money on upgrades, train your employees and unlock new characters.”
  - 【待验证】试玩画面内容。
- 未入选
  - 【事实】Coinflict（GameTrailers，https://www.youtube.com/watch?v=ocS7UCrSt-c ）：说明写回合制 roguelite，金币即生命；Steam 4938940 开发商和发行商 Quirkitt!，发售日期 To be announced。
  - 【事实】The Vile Dungeon of Cairnmoor（Nookrium，https://www.youtube.com/watch?v=Hf7Ft-UpxeE ）：说明写回合制动作 RPG roguelite，花金币投资小镇；Steam 5654650 发售日期 Jan 12, 2027。
  - 【事实】Goobies 2（Wanderbots，https://www.youtube.com/watch?v=AjLQiniP6D8 ）：说明写合作 roguelite 射击；Steam 3565090 发售日期 Nov 27, 2026。
  - 【事实】Greed & Darkness（Splattercatgaming，https://www.youtube.com/watch?v=CFGpRYWSu74 ）：说明写深入 grimdark 地牢。
  - 【事实】Cordura（GameTrailers，https://www.youtube.com/watch?v=r82OPLOE9LE ）：4 人合作心理恐怖。
  - 【事实】No, I'm Not a Human（GameTrailers，https://www.youtube.com/watch?v=VT3hBOBGkk8 ）：更新预告。
  - 【事实】quill18 Peasant Powered Portugal Ep 31（https://www.youtube.com/watch?v=50c483PmeBs ）：说明为频道套话。

## 配置版本

- filter_rules.yaml version 0.2，SHA256 9280490b54f3200cddb0622ee3f7f224ed8ae03fadf66199a53e016f114fd4da
- sources.yaml version 0.4，SHA256 a11456c217cf618da96340d31d043fa99b4cb5d9efc83b2a4f9239b058806b09
- video_sources_v1.md SHA256 90ca42796139e86b9f5056e9bb5a5a1ea468b62799794a8bbf3af6d1417f41b0
- video_sources_scan_rules_v1.md SHA256 d27dc1f89cb6367827043f5158e038ccd2e0125974951c70aff476620252d58c
- FORMAT_v3.md SHA256 65d05f3329dc1f7658954b362a02b3b16328ff47b29e426ef292e1a6800c5731
