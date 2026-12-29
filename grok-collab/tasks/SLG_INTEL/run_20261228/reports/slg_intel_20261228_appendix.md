# SLG_INTEL 日报附录 · 2026-12-28

## 五维分数与分级

评分按 filter_rules.yaml v0.2：D1 有启发、D2 能拿来做、D3 有可看视频或试玩、D4 贴近课题、D5 海外语境，各 0–2。写得出「我们能怎么用」且 D3=2 才进正文。同对象去重：GameTrailers 与 IGN 的 Undead States of America 同题预告只留 GameTrailers 一条。

| 对象 | 源 | D1–D5 与合计 | 级 | 是否进正文 | 是否视频原型 |
|---|---|---|---|---|---|
| Resilient 殖民地实玩 | video_prototype / Nookrium | 2+2+2+2+2=10 | S | 是（条1） | 是 |
| Undead States of America 公布预告 | video_prototype / GameTrailers | 2+2+2+2+2=10 | S | 是（条2） | 是 |
| Macaronpolis 工厂经营实玩 | video_prototype / Nookrium | 1+2+2+2+2=9 | S | 是（条3；说明标注赞助） | 是 |
| Bravers 定档预告 | video_prototype / GameTrailers | 1+2+2+1+2=8 | S | 是（条4） | 是 |
| Metropolis 1998 城市建造实玩 | video_prototype / Nookrium | 1+2+2+2+2=9 | S | 是（条5；视频说明未写玩法，商店页补玩法） | 是 |
| Detonate It 拆除视频 | video_prototype / SayGames | 1+2+2+1+2=8 | S | 是（条6） | 是 |
| Shortcircuit 自动战斗实玩 | video_prototype / Wanderbots | 1+2+2+1+2=8 | S | 是（条7） | 是 |
| Undead States of America 同题预告 | video_prototype / IGN | — | — | 否（与条2同一对象） | 是 |
| Sys:Tan Restore 增量实玩 | video_prototype / Wanderbots | 1+1+2+1+2=7 | A | 否（超过正文取舍后未进；短增量解谜，优先级低于上面 7 条） | 是 |
| CUBEROG 公布预告 | video_prototype / GameTrailers | 1+1+2+1+2=7 | A | 否（立方体策略肉鸽，偏单局构筑） | 是 |
| Knucklebones 公布预告 | video_prototype / GameTrailers | 1+1+2+0+2=6 | B | 否（卡牌构筑肉鸽，不是放置/经营/生存主线） | 是 |
| Toxic Frontier 试玩预告 | video_prototype / IGN | — | — | 否（12-11 已报） | 是 |
| Inkhaven 公布预告 | video_prototype / IGN | — | — | 否（12-24 已报） | 是 |
| Cannon Keep 实玩 | video_prototype / Retromation | — | — | 否（12-03 已报） | 是 |
| Arknights: Endfield 开发者访谈 | video_prototype / IGN | — | C | 否（访谈，说明讲工厂反馈，不是可直接复刻的玩法片） | 否 |
| quill18 系列续集 | video_prototype / quill18 | — | — | 否（Blue Prince、Peasant Powered Portugal 续集） | 是 |
| Nookrium 年度盘点 | video_prototype / Nookrium | — | C | 否（年度盘点，不是单款原型） | 否 |
| DroidCrunch 软件评测 5 条 | creator_play / DroidCrunch | — | C | 否（AI 剪辑、销售工具、录制工具等软件评测，不拿来凑视频原型） | 否 |
| DasTactic STRATEGOS | video_prototype / DasTactic | — | — | 否（扫描判定为未见素材/试玩主题，仅保留原始 RSS，不补进正文） | 否 |
| 监测清单纯商店变更 | store_public | — | C | 否（按规则攒入周一周报） | 否 |
| inbox Jarvis 转交 | inbox/ | — | — | 否（有 12-23 至 12-24 转交，留给周报引用，不改写飞书结论） | 否 |

## 抓取统计

阶段 A 在 box 上用既有管理脚本完成（EXIT_fetch PASS，session slg20261228_fetch，2026-12-28T06:00:25+08:00，路径 run_20261228/EXIT_fetch.json，sha256 1ed00f52ef398d947a592341b60f0e6a1387d6547a406c8c12ce2943af89c062）。标准条目 77；视频主源保留 27 条窗口内新视频，抓取汇总写视频原型候选 32 条。抓取沿用 11-20 至 12-25 的 box 既有脚本回退路径，未交公司 PC Codex；成稿由 UX 在 box 按 FORMAT_v3 完成，不伪称 Codex EXIT_write。

父端抽查：EXIT 中 7 项证据 SHA 与文件实算一致。阶段 B 对正文 7 条及同题 IGN 链接核 oEmbed 均为 HTTP 200，标题与频道一致；同批 watch 页均 HTTP 200，页面可播放状态均为 OK。正文涉及的 Steam appdetails（4112270、5553680、3396350、1349460、2287430）均为 HTTP 200，对应 Steam 商店页也均 HTTP 200。Detonate It 的 Google Play 页 HTTP 200。Shortcircuit 的 itch.io 页 HTTP 200。阶段 B 证据存 run_20261228/work/stageB/。

视频窗口：published_at 严格晚于 2026-12-25T07:01:36+08:00（12-25 日报 reports/ 落盘时间）。视频主源扫描 38 个频道状态：25 个源纳入日常扫描；指定防重复频道仅核时；Age of Apes、Puzzles & Survival、Miniclip 超过 90 天未更新，不作日常扫描；Kingshot RSS 为空；Deconstructor of Fun 停用不抓。阶段 A 视频原型候选 32，阶段 B 复核后正文入选 7（均为可参考视频原型）。

| 源 | 采集数 | 入报数 | 拒收或未用 | 状态或失败原因 |
|---|---:|---:|---|---|
| video_prototype | 27 | 7 | 同题重复、已报对象、系列续集、访谈、年度盘点、非目标品类，见上表 | 部分成功；Kingshot RSS 为空；Deconstructor of Fun 停用不抓 |
| creator_play | 5 | 0 | DroidCrunch 软件评测不凑视频原型 | 部分成功；停用源不抓；Reddit 两个版块 SSL 握手超时；Pocket Gamer、TouchArcade 等公开页未取得可靠时间与可验视频；Bilibili SLG军师玖月、SLG伯约 HTTP 412 |
| store_public | 45 | 0（纯变更进周报） | 见下节商店说明 | 部分成功；Total Battle、Puzzles & Survival GP 包名待补；Survival Refuge、Rush of Kings GP HTTP 404；商店展示视频 2 个已验开，均为窗口前旧片 |
| steam_public | 0 | 0 | 未核到可独立入库的窗口内新视频 | 公开页及预告元数据已检查；阶段 B 另读正文相关 Steam 公开 appdetails |
| sensortower_public | 0 | 0 | — | 公开博客未核到窗口内可观看的素材或试玩案例，标缺口（源状态原文写「周五不采周报榜单数字」，今日是周一，该字样为脚本残留） |
| ad_library_public | 0 | 0 | — | Google Ads Transparency 落地页可开、检索未完成，标缺口；Meta / TikTok 维持缺口 |
| x_public | 0 | 0 | — | 账号清单待补 |
| industry_news | 0 | 0 | — | RSS 列表待补 |
| github | 0 | 0 | — | 停用不抓 |
| feishu_internal | 0 | 0 | — | 不重抓；飞书群未接入 |
| 登录态源（datalens_creative、sensortower、xiaohongshu、agg、ux_insights、own_perf） | 0 | 0 | — | 未采 |
| steam_next_fest | 0 | 0 | — | 开展前不当日常源（仅有 2027-02 预告页） |

## 未采到的源

- Kingshot：RSS feed 为空，最近视频未核到。
- 试玩广告合集频道仍缺；Google Ads Transparency 落地页可开，检索未完成，标缺口。
- Meta Ad Library、TikTok 广告库：维持缺口，不写成已能抓。
- creator_play 的公开页未取得含可靠发布时间与可验视频的帖子；Bilibili 两个账号 HTTP 412；Reddit 两个版块 SSL 握手超时。
- x_public 账号清单待补；industry_news RSS 列表待补。
- 登录态源（Datalens、adclaw Sensor Tower、小红书、AGG、UX Insights、own_perf）未采。
- Steam Next Fest：开展前不当日常源（仅有 2027-02 预告页）。
- TouchArcade、Homa、Voodoo、Lilith 公司频道、Kwalee、FunPlus 公司频道、Supersonic、Whiteout Survival 官方只防重复，不作日更供片。Last War、Age of Apes、Puzzles & Survival 的官方身份不作已证实表述。Deconstructor of Fun 停用不抓；PocketGamerbiz 只作背景。

商店说明：今日商店条目的 baseline_ref 均为 20261225。脚本汇总开头写「相对 12-07」，为脚本残留文字，附录按 baseline_ref 以 12-25 基线表述。相对 12-25 基线 changed 的条目只供周一周报，不进日报正文：App Store 为 Kingshot；Google Play 为 War Day: Survival、Last Asylum: Plague、Evony: The King's Return、Z Route: Redemption、Quarantine: Sporefall、Fight For America: Country War。抓取汇总写「GP 相对昨日变化 6 款」，与上述 Google Play 6 款一致；changed 记录合计 7 条，含 Kingshot App Store 1 条。

## 用到的 UX 理论清单条目

用到：(4) 用机制说明对应何种可见体验；(9) 正文各条用频道说明加已读的 Steam 公开 appdetails、Google Play 页或 itch.io 页作第二来源；条 5 视频说明未写玩法，以 Steam 页为玩法来源；(11) 事实、假设、待验证分开，正文把看片确认写成待验证；(14) 统一用 12-25 07:01:36 之后至今日抓取时刻的窗口，商店基线为 12-25；(16) 每条正文都写出可交给谁的下一步，拍板栏均为「不需要」。

未用原因：本交件是灵感日报，不是单款深拆或销量估计。(1)(2)(3)(5) 需要实机和玩家任务深拆；(6) 今日未把下载估算写成结论，Detonate It 页上的 100K+ 只是商店展示原值，未用于判断；(7)(8) 未采用下载或评论估数；(10) 不把未跑通产品的预告当素材方案；(12) 未另列失败对照样本；(13) 未使用评论区样本；(15) 未实机前 30 分钟，正文已写「仍待看片确认」。

## 原文摘录

1. Resilient
   - 【事实】Nookrium “Manor Lords meets The Apocalypse - Resilient”（https://www.youtube.com/watch?v=IFxRl6NlMZo）：Begin with a handful of survivors after a 17th-century zombie apocalypse and build a growing colony. Thrive by day, defend by night.
   - 【事实】Steam 4112270 短述与上句相同。开发商 CNRDEV。
   - 【待验证】白天生产和夜里防守在画面上是否分得清。
2. Undead States of America
   - 【事实】GameTrailers “Undead States of America - Official Announcement Trailer”（https://www.youtube.com/watch?v=zPoGuAs1dA4）：top-down zombie strategy game；loot houses, build bases, run supply trucks.
   - 【事实】Steam 5553680：A top-down strategy game set across the whole lower 48: loot real neighborhoods, build bases, run supply routes.
   - 【待验证】真实街道是否在预告画面里可辨认。
3. Macaronpolis
   - 【事实】Nookrium “Building a Cookie Factory Empire - Macaronpolis”（https://www.youtube.com/watch?v=v7McP_QRCU4）：Design your own 'all-in-one' macaron factory；Start from a small shop。说明写 Thank you Macaronpolis for sponsoring this video.
   - 【事实】Steam 3396350 短述与工厂经营描述一致。开发商 Lemiraum。
   - 【待验证】赞助片是否以工厂生产画面为主。
4. Bravers
   - 【事实】GameTrailers “Bravers - Official Release Date Trailer”（https://www.youtube.com/watch?v=4urE0ph0RNw）：build their own ship, recruit and manage a crew.
   - 【事实】Steam 1349460：Build your own ship, recruit a crew to man it.
   - 【待验证】造船过程在预告里是否看得懂。
5. Metropolis 1998
   - 【事实】Nookrium 标题 “Sim City meets The Sims in Metropolis 1998”（https://www.youtube.com/watch?v=Bga3ob6pKlI），说明未写玩法。
   - 【事实】Steam 2287430：A fresh, modern city builder；See inside buildings.
   - 【待验证】视频是否拍到建筑内部。
6. Detonate It
   - 【事实】SayGames “Detonate It - Destroy Puzzle”（https://www.youtube.com/watch?v=RXr2SAH_Djg）：place sticky charges, trigger the destruction of structures.
   - 【事实】Google Play com.playstrom.detonateit：页面标题 Detonate It - Destroy Puzzle；开发者 SayGames Ltd；Downloads 显示 100K+。
   - 【假设】短规则拆除可作为孵化侧轻度素材对照，不是 SLG 核心玩法。验证方法：创意策划看片。
7. Shortcircuit
   - 【事实】Wanderbots 标题含 Auto-Battle Roguelite（https://www.youtube.com/watch?v=M1Fbjd_qnas）：build a machine that should never work. Then flip the switch and watch daemons fry.
   - 【事实】itch.io：A roguelite engine-builder where you build a machine that should never work.
   - 【待验证】布置与自动战斗是否在画面上分成两段。

## 配置版本

- filter_rules.yaml version 0.2，SHA256 9280490b54f3200cddb0622ee3f7f224ed8ae03fadf66199a53e016f114fd4da
- sources.yaml version 0.4，SHA256 a11456c217cf618da96340d31d043fa99b4cb5d9efc83b2a4f9239b058806b09
- video_sources_v1.md，SHA256 90ca42796139e86b9f5056e9bb5a5a1ea468b62799794a8bbf3af6d1417f41b0
- video_sources_scan_rules_v1.md，SHA256 d27dc1f89cb6367827043f5158e038ccd2e0125974951c70aff476620252d58c
- FORMAT_v3.md，SHA256 65d05f3329dc1f7658954b362a02b3b16328ff47b29e426ef292e1a6800c5731
