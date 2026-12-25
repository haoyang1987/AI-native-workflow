# SLG_INTEL 日报附录 · 2026-12-23

## 五维分数与分级

评分按 filter_rules.yaml v0.2：D1 有启发、D2 能拿来做、D3 有可看视频或试玩、D4 贴近课题、D5 海外语境，各 0–2。写得出「我们能怎么用」且 D3=2 才进正文。同对象去重：Retromation《Probably Stolen》与 11-26 已报的店主经营为同一产品，此前多日按已报对象处理，不进正文。

| 对象 | 源 | D1–D5 与合计 | 级 | 是否进正文 | 是否视频原型 |
|---|---|---|---|---|---|
| My Million Dollars Beer Plan 公布预告 | video_prototype / GameTrailers | 2+2+2+1+2=9 | S | 是（条1） | 是 |
| They Were Here First 实玩 | video_prototype / Splattercatgaming | 2+2+2+1+2=9 | S | 是（条2） | 是 |
| Wild Wild Eden 赞助短片 | IGN（阶段 A 题材筛未保留，阶段 B 复核补入） | 1+2+2+1+2=8 | S | 是（条3） | 是 |
| Warlords of Archaios 实玩 | video_prototype / Nookrium | 1+2+2+2+2=9 | S | 是（条4） | 是 |
| PrayPal 赞助实玩 | video_prototype / Wanderbots | 1+2+2+1+2=8 | S | 是（条5） | 是 |
| Probably Stolen 店主模拟实玩 | video_prototype / Retromation | — | — | 否（同一产品 11-26 已报） | 是 |
| NARUTO CARD GAME 新公开预告 | video_prototype / IGN、GameTrailers（同一预告两条上传） | 0+1+2+1+2=6 | A | 否（说明只有一句“策略卡牌”，未写出可判断的玩法内容，留作备选） | 是 |
| Unfrost 实机预告 | video_prototype / GameTrailers | — | C | 否（南极合作恐怖 FPS，阶段 A 关键词命中“生存”，非目标品类） | 是 |
| Rise of Kingdoms 剧情短片 The wildly ambitious queen | video_prototype / Rise of Kingdoms | — | C | 否（剧情短片，说明为空，非玩法展示） | 是 |
| Trollheim: Gnomes 赞助短片 | IGN | — | C | 否（说明为空，12-21 附录已按信息不足处理同一产品） | 是 |
| Nookrium Steam 冬季促销盘点 | video_prototype / Nookrium | — | C | 否（促销导购，非单款玩法展示） | 是 |
| GameTrailers / IGN / GameSpot / PC Gamer 其余窗口内条目 | video_prototype | — | C | 否（联动、皮肤、电影、幕后、年度盘点等非目标品类） | 是 |
| FunPlus 2026 Wrapped | FunPlus 公司频道 | — | — | 否（公司频道只防重复；年度回顾，非玩法展示） | 否 |
| PocketGamerbiz 访谈 | video_prototype / PocketGamerbiz | — | — | 否（只作背景） | 否 |
| 监测清单纯商店变更 | store_public | — | C | 否（按规则攒入周一周报） | 否 |
| inbox Jarvis 转交 | inbox/ | — | — | 否（12-21 之后无新增转交；12-18 至 12-21 转交为文字转述，12-22 已处理，不改写飞书结论） | 否 |

## 抓取统计

阶段 A 在 box 上用既有管理脚本完成（EXIT_fetch PASS，session slg20261223_fetch，2026-12-23T07:02:51+08:00，路径 run_20261223/EXIT_fetch.json，sha256 c9a2848b8dbe9df3b49f663ff3d6603da038434b0db48da81594816318e1f212）。标准条目 56；视频主源保留 11 条窗口内新视频，抓取汇总写视频原型候选 10 条。抓取沿用 11-20 至 12-22 的 box 既有脚本回退路径，未交公司 PC Codex；成稿由 UX 在 box 按 FORMAT_v3 完成，不伪称 Codex EXIT_write。

父端抽查：EXIT 中 7 项证据 SHA 与文件实算一致。阶段 B 对正文及备选 11 条 YouTube 链接核 oEmbed 均为 HTTP 200，标题与频道一致；同批 watch 页均 HTTP 200，页面可播放状态均为 OK。正文涉及的 5 个 Steam appdetails（5767510、5260220、2478130、5043380、4655620）均为 HTTP 200，对应 Steam 商店页也均 HTTP 200。阶段 B 证据存 run_20261223/work/stageB/。

视频窗口：published_at 严格晚于 2026-12-22T07:11:15+08:00（12-22 日报 reports/ 落盘时间）。视频主源扫描 38 个频道状态：25 个完成 RSS 扫描；8 个指定频道仅防重复核时；Age of Apes、Puzzles & Survival、Miniclip 超过 90 天未更新，不作日常扫描；Kingshot RSS 为空；Deconstructor of Fun 停用不抓。阶段 A 视频原型候选 10，阶段 B 复核后正文入选 5（均为可参考视频原型；含阶段 B 从 IGN 窗口内条目补入的 Wild Wild Eden 1 条）。

| 源 | 采集数 | 入报数 | 拒收或未用 | 状态或失败原因 |
|---|---:|---:|---|---|
| video_prototype | 11 | 5（含阶段 B 补入 1） | 已报对象、促销盘点、剧情短片、玩法信息不足、非目标品类与备选，见上表 | 部分成功；Kingshot RSS 为空；Deconstructor of Fun 停用不抓 |
| creator_play | 0 | 0 | — | 缺口或未采；停用源不抓；Bilibili SLG军师玖月、SLG伯约 HTTP 412；Reddit r/iosgaming、r/AndroidGaming SSL 握手超时；Pocket Gamer、TouchArcade 等公开页未取得可靠时间与可验视频 |
| store_public | 45 | 0（纯变更进周报） | 见下节商店说明 | 部分成功；Total Battle、Puzzles & Survival GP 包名待补；Survival Refuge、Rush of Kings GP HTTP 404；商店展示视频 2 个已验开，均为窗口前旧片 |
| steam_public | 0 | 0 | 未核到可独立入库的窗口内新视频 | 部分 Steam app 页 HTTP 302 重定向循环（379430、1184370、323190）；阶段 B 另读正文相关 Steam 公开 appdetails |
| sensortower_public | 0 | 0 | — | 公开博客未核到窗口内可观看的素材或试玩案例，标缺口（源状态原文写「周五不采周报榜单数字」，为脚本残留文字，今日是周三） |
| ad_library_public | 0 | 0 | — | Google Ads Transparency 落地页可开、检索未完成，标缺口；Meta / TikTok 维持缺口 |
| x_public | 0 | 0 | — | 账号清单待补 |
| industry_news | 0 | 0 | — | RSS 列表待补 |
| github | 0 | 0 | — | 停用不抓 |
| feishu_internal | 0 | 0 | — | 不重抓；飞书群未接入；inbox 无 12-21 之后新增转交 |
| 登录态源（datalens_creative、sensortower、xiaohongshu、agg、ux_insights、own_perf） | 0 | 0 | — | 未采 |
| steam_next_fest | 0 | 0 | — | 开展前不当日常源（仅有 2027-02 预告页） |

## 未采到的源

- Kingshot：RSS feed 为空，最近视频未核到。
- 试玩广告合集频道仍缺；Google Ads Transparency 落地页可开，检索未完成，标缺口。
- Meta Ad Library、TikTok 广告库：维持缺口，不写成已能抓。
- creator_play 的公开页未取得含可靠发布时间与可验视频的帖子；Bilibili 两个账号 HTTP 412；Reddit 两个版块 SSL 握手超时。
- Steam 部分 app 页 HTTP 302 重定向循环（379430、1184370、323190）。
- x_public 账号清单待补；industry_news RSS 列表待补。
- 登录态源（Datalens、adclaw Sensor Tower、小红书、AGG、UX Insights、own_perf）未采。
- Steam Next Fest：开展前不当日常源（仅有 2027-02 预告页）。
- TouchArcade、Homa、Voodoo、Lilith 公司频道、Kwalee、FunPlus 公司频道、Supersonic、Whiteout Survival 官方只防重复，不作日更供片。Last War、Age of Apes、Puzzles & Survival 的官方身份不作已证实表述。Deconstructor of Fun 停用不抓；PocketGamerbiz 只作背景。

商店说明：今日商店条目的 baseline_ref 均为 20261222。脚本汇总开头写「相对 12-07」，为脚本残留文字，附录按 baseline_ref 以 12-22 基线表述。相对 12-22 基线 changed：Google Play 12 款、App Store 3 款（只供周一周报）：Google Play 为 Call of Dragons、Age of Apes、Last Z: Survival Shooter、Last Asylum: Plague、Evony、Z Route: Redemption、Wild Water World、Quarantine: Sporefall、Empire: Titans & Dragons、Last Stronghold: Idle Survival、Fight For America: Country War、Tiles Survive!；App Store 为 Last Z: Survival Shooter、Dark War:Survival、Lordrush。以上不进日报正文。

## 用到的 UX 理论清单条目

用到：(4) 用机制说明对应何种可见体验；(9) 条 1、2、4、5 用频道说明加已读的 Steam 公开 appdetails 作第二来源，条 3 频道说明为空，以标题加 Steam 公开 appdetails 互证；(11) 事实、假设、待验证分开；(14) 统一用 12-22 07:11:15 之后至今日抓取时刻的窗口，商店基线为 12-22；(16) 每条正文都写出可交给谁的下一步，拍板栏均为「不需要」。

未用原因：本交件是灵感日报，不是单款深拆或销量估计。(1)(2)(3)(5) 需要实机和玩家任务深拆；(6) 今日未引用下载估算；(7)(8) 未采用下载或评论估数；(10) 不把未跑通产品的预告当素材方案；(12) 未另列失败对照样本；(13) 未使用评论区样本；(15) 未实机前 30 分钟，正文已写「仍待看片确认」。

## 原文摘录

- 进正文
  - 【事实】GameTrailers “My Million Dollars Beer Plan - Official Announcement Trailer”（https://www.youtube.com/watch?v=8IYWdwscUac ）：“an upcoming incremental co-op simulator game. In My Million Dollars Beer Plan, you can team up with up to 4 players, open bottles, discover prizes, upgrade your equipment and automate everything.”
  - 【事实】Steam 5767510：“Unlock robots, drones and automated systems to speed up your progress.”开发商 North Ruins，Jan 29, 2027。
  - 【事实】Splattercatgaming “A New Last Stand Roguelite With Absolute HORDES of Enemies! - They Were Here First”（https://www.youtube.com/watch?v=qTZu283hekI ）。Steam 5260220：“Face a tide of creatures in this incremental horde survivor FPS. You are a robot sent to strip a planet. Power the Extractor, upgrade your chassis, and expand your arsenal.”
  - 【事实】IGN “Tame, ride and care for the monsters in your family in Wild Wild Eden #sponsored”（https://www.youtube.com/watch?v=w1p8nMLTmCM ）：watch 页说明为空。Steam 2478130：“an open-world survival crafting game where monsters are family.”
  - 【事实】Nookrium “Warcraft 3 meets Age of Mythology - Warlords of Archaios”（https://www.youtube.com/watch?v=O7zqRyV0wqY ）：“Build your base, equip your warlords, and conquer camps.”
  - 【事实】Wanderbots “I Recruited An Army Of Demon Worshippers To Become Employee Of The Month! - PrayPal [Sponsored]”（https://www.youtube.com/watch?v=e98hSuE0cjs ）：“a roguelike deckbuilder where you play as an overworked god, build divine Authority decks, and squeeze faith out of mortals to survive your next performance review.”
  - 【假设】以上各条对 K1/K2/NEO/孵化的对应关系是按说明和商店介绍作出的判断，未经看片。
  - 【待验证】各条画面是否清楚呈现所述机制，需创意策划或产品策划看片确认。
- 未入选
  - 【事实】Retromation “Fantastic Shady Shopkeeping Simulator | Probably Stolen”（https://www.youtube.com/watch?v=HSZV-fUAL4M ）：同一产品 11-26 已报。
  - 【事实】IGN / GameTrailers “NARUTO CARD GAME - Official New Reveal Trailer”（https://www.youtube.com/watch?v=nyH5upWp5-c 、https://www.youtube.com/watch?v=oqa4uTGFOsg ）：“The strategic card game where Ninjutsu and mind games clash!”
  - 【事实】GameTrailers “Unfrost - Official Gameplay Trailer”（https://www.youtube.com/watch?v=lARQvePKizg ）：“co-op Antarctic horror FPS”。
  - 【事实】Rise of Kingdoms “The wildly ambitious queen #riseofkingdoms #storytime”（https://www.youtube.com/watch?v=VLS_B5fQ7C8 ）：说明为空。
  - 【事实】IGN “Explore a Nordic inspired forest as a tiny gnome in Trollheim: Gnomes #sponsored”（https://www.youtube.com/watch?v=7cnWFqm4x18 ）：说明为空。
  - 【事实】Nookrium “The Ultimate Steam Sale Guide for the Cheapest Deals”（https://www.youtube.com/watch?v=9pUoCFv3LK8 ）：促销导购。
  - 【事实】PocketGamerbiz “Our game didn't work. Then Blizzard trusted us with Overwatch 2”（https://www.youtube.com/watch?v=m9MFmgyRN_s ）：只作背景。

## 配置版本

- filter_rules.yaml version 0.2，SHA256 9280490b54f3200cddb0622ee3f7f224ed8ae03fadf66199a53e016f114fd4da
- sources.yaml version 0.4，SHA256 a11456c217cf618da96340d31d043fa99b4cb5d9efc83b2a4f9239b058806b09
- video_sources_v1.md，SHA256 90ca42796139e86b9f5056e9bb5a5a1ea468b62799794a8bbf3af6d1417f41b0
- video_sources_scan_rules_v1.md，SHA256 d27dc1f89cb6367827043f5158e038ccd2e0125974951c70aff476620252d58c
- FORMAT_v3.md，SHA256 65d05f3329dc1f7658954b362a02b3b16328ff47b29e426ef292e1a6800c5731
