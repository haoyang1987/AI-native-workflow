# SLG_INTEL 日报附录 · 2026-12-24

## 五维分数与分级

评分按 filter_rules.yaml v0.2：D1 有启发、D2 能拿来做、D3 有可看视频或试玩、D4 贴近课题、D5 海外语境，各 0–2。写得出「我们能怎么用」且 D3=2 才进正文。同对象去重：Splattercatgaming《DIG IN》与 12-18 已报的 Dig In 为同一产品（Steam 2152500）；SayGames《Boom Busters: Island Battles》与 12-03 已报为同一产品，今日是另一条视频。

| 对象 | 源 | D1–D5 与合计 | 级 | 是否进正文 | 是否视频原型 |
|---|---|---|---|---|---|
| Inkhaven 公布预告 | video_prototype / GameTrailers | 2+2+2+2+2=10 | S | 是（条1） | 是 |
| Shop Crush 更新玩法预告 | GameTrailers（阶段 A 题材筛未保留，阶段 B 复核补入） | 2+2+2+1+2=9 | S | 是（条2） | 是 |
| Christmas Gingerbread Cookie Shop 合作更新预告 | GameTrailers（阶段 A 题材筛未保留，阶段 B 复核补入） | 1+2+2+1+2=8 | S | 是（条3） | 是 |
| Element TD 3 实玩 | video_prototype / Retromation | 1+2+2+1+2=8 | S | 是（条4） | 是 |
| Gate Guard Simulator 发售日预告 | GameTrailers / IGN（阶段 A 题材筛未保留，阶段 B 复核补入） | 1+2+2+2+2=9 | S | 是（条5） | 是 |
| Winter Whiskers 评价预告 | GameTrailers（阶段 A 题材筛未保留，阶段 B 复核补入） | 1+2+2+1+2=8 | S | 是（条6） | 是 |
| DIG IN 实玩 | video_prototype / Splattercatgaming | — | — | 否（同一产品 12-18 已报） | 是 |
| Boom Busters: Island Battles | video_prototype / SayGames | — | — | 否（同一产品 12-03 已报） | 是 |
| Indie Loop 10（含 Wild Wild Eden、Trollheim: Gnomes） | video_prototype / IGN | — | C | 否（Wild Wild Eden 12-23 已报；Trollheim 此前按信息不足或非目标处理；合集不单列新对象） | 是 |
| Warhounds Xbox 发售预告 | video_prototype / GameTrailers | 1+1+2+1+2=7 | A | 否（回合制小队战术，基地经营在任务之间；相对正文 6 条，轻度经营表达更弱，留作备选） | 是 |
| AfterZero: The Last Drive 玩法预告 | video_prototype / GameTrailers | 1+1+2+1+2=7 | A | 否（剧情向生存驾驶，说明以驾车、搜刮和载具升级为主，经营循环不清楚） | 是 |
| Mythical Whalers 实玩 | video_prototype / Nookrium | 1+1+2+1+2=7 | A | 否（航海肉鸽加回合战斗，船员成长有经营成分，但主体是探索和战斗） | 是 |
| WonderPaws 封闭测试预告 | GameTrailers（阶段 A 未保留） | 0+1+2+0+2=5 | C | 否（多人生活模拟，说明未写出可对照的经营循环） | 是 |
| quill18 Probably Stolen Stream 8 | video_prototype / quill18 | — | — | 否（同一产品 11-26 已报店主经营，长线续集） | 是 |
| quill18 Peasant Powered Portugal Ep 34 | video_prototype / quill18 | — | — | 否（长线系列续集，说明仍是频道套话） | 是 |
| quill18 BLUE PRINCE Day 17 | video_prototype / quill18 | — | C | 否（此前已按解谜、无放置/经营/策略/生存证据处理的续集） | 是 |
| PartyElite Steam 冬季促销盘点 | video_prototype / PartyElite | — | C | 否（促销导购，非单款玩法展示） | 是 |
| Wanderbots A Short Quest 试玩 | video_prototype / Wanderbots | — | C | 否（第一人称短篇 RPG，11-19 附录已按机制不足处理） | 是 |
| PocketGamerbiz 访谈 | video_prototype / PocketGamerbiz | — | — | 否（只作背景） | 否 |
| 监测清单纯商店变更 | store_public | — | C | 否（按规则攒入周一周报） | 否 |
| inbox Jarvis 转交 | inbox/ | — | — | 否（12-21 之后无新增转交，不改写飞书结论） | 否 |

## 抓取统计

阶段 A 在 box 上用既有管理脚本完成（EXIT_fetch PASS，session slg20261224_fetch，2026-12-24T07:01:43+08:00，路径 run_20261224/EXIT_fetch.json，sha256 5ee789643168d164745e2a85526d8277af8c7030d2664394693b3387708b8f70）。标准条目 59；视频主源保留 14 条窗口内新视频，抓取汇总写视频原型候选 13 条。抓取沿用 11-20 至 12-23 的 box 既有脚本回退路径，未交公司 PC Codex；成稿由 UX 在 box 按 FORMAT_v3 完成，不伪称 Codex EXIT_write。

父端抽查：EXIT 中 7 项证据 SHA 与文件实算一致。阶段 B 对正文及备选相关 YouTube 链接核 oEmbed 均为 HTTP 200，标题与频道一致；同批 watch 页均 HTTP 200，页面可播放状态均为 OK。正文涉及的 6 个 Steam appdetails（5805480、2961120、5655280、4018120、4111570、4484810）均为 HTTP 200，对应 Steam 商店页也均 HTTP 200。阶段 B 证据存 run_20261224/work/stageB/。

视频窗口：published_at 严格晚于 2026-12-23T07:05:40+08:00（12-23 日报 reports/ 落盘时间）。视频主源扫描 38 个频道状态：25 个完成日常 RSS 扫描；指定防重复频道仅核时；Age of Apes、Puzzles & Survival、Miniclip 超过 90 天未更新，不作日常扫描；Kingshot RSS 为空；Deconstructor of Fun 停用不抓。阶段 A 视频原型候选 13，阶段 B 复核后正文入选 6（均为可参考视频原型；其中 4 条由阶段 B 从综合频道窗口内被题材词筛掉的条目补入）。

| 源 | 采集数 | 入报数 | 拒收或未用 | 状态或失败原因 |
|---|---:|---:|---|---|
| video_prototype | 14 | 6（含阶段 B 补入 4） | 已报对象、续集、促销盘点、背景访谈、玩法信息不足、非目标品类与备选，见上表 | 部分成功；Kingshot RSS 为空；Deconstructor of Fun 停用不抓 |
| creator_play | 0 | 0 | — | 缺口或未采；停用源不抓；Bilibili SLG军师玖月 HTTP 412，SLG伯约接口风控 code=-799；Reddit r/iosgaming 连接被关闭，r/AndroidGaming SSL 握手超时；Pocket Gamer、TouchArcade 等公开页未取得可靠时间与可验视频 |
| store_public | 45 | 0（纯变更进周报） | 见下节商店说明 | 部分成功；Total Battle、Puzzles & Survival GP 包名待补；Survival Refuge、Rush of Kings GP HTTP 404；商店展示视频 2 个已验开，均为窗口前旧片 |
| steam_public | 0 | 0 | 未核到可独立入库的窗口内新视频 | 部分 Steam app 页 HTTP 302 重定向循环（1611910、1184050）；阶段 B 另读正文相关 Steam 公开 appdetails |
| sensortower_public | 0 | 0 | — | 公开博客未核到窗口内可观看的素材或试玩案例，标缺口（源状态原文写「周五不采周报榜单数字」，为脚本残留文字，今日是周四） |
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
- creator_play 的公开页未取得含可靠发布时间与可验视频的帖子；Bilibili 两个账号分别为 HTTP 412 与接口风控；Reddit 两个版块分别为连接关闭与 SSL 握手超时。
- Steam 部分 app 页 HTTP 302 重定向循环（1611910、1184050）。
- x_public 账号清单待补；industry_news RSS 列表待补。
- 登录态源（Datalens、adclaw Sensor Tower、小红书、AGG、UX Insights、own_perf）未采。
- Steam Next Fest：开展前不当日常源（仅有 2027-02 预告页）。
- TouchArcade、Homa、Voodoo、Lilith 公司频道、Kwalee、FunPlus 公司频道、Supersonic、Whiteout Survival 官方只防重复，不作日更供片。Last War、Age of Apes、Puzzles & Survival 的官方身份不作已证实表述。Deconstructor of Fun 停用不抓；PocketGamerbiz 只作背景。

商店说明：今日商店条目的 baseline_ref 均为 20261223。脚本汇总开头写「相对 12-07」，为脚本残留文字，附录按 baseline_ref 以 12-23 基线表述。相对 12-23 基线 changed：Google Play 7 款、App Store 2 款（只供周一周报）：Google Play 为 Last War:Survival Game、Call of Dragons、Age of Apes、War Day: Survival、Dark War Survival、Z Route: Redemption、Last Human: Final Stand；App Store 为 Last Asylum: Plague、Top Force: Commander。以上不进日报正文。

## 用到的 UX 理论清单条目

用到：(4) 用机制说明对应何种可见体验；(9) 正文各条用频道说明加已读的 Steam 公开 appdetails 作第二来源；(11) 事实、假设、待验证分开，正文把看片确认写成待验证；(14) 统一用 12-23 07:05:40 之后至今日抓取时刻的窗口，商店基线为 12-23；(16) 每条正文都写出可交给谁的下一步，拍板栏均为「不需要」。

未用原因：本交件是灵感日报，不是单款深拆或销量估计。(1)(2)(3)(5) 需要实机和玩家任务深拆；(6) 今日未引用下载估算；(7)(8) 未采用下载或评论估数；(10) 不把未跑通产品的预告当素材方案；(12) 未另列失败对照样本；(13) 未使用评论区样本；(15) 未实机前 30 分钟，正文已写「仍待看片确认」。

## 原文摘录

1. Inkhaven
   - 【事实】GameTrailers “Inkhaven - Official Announcement Trailer”（https://www.youtube.com/watch?v=2BkqtcK6aKk）：说明写 upcoming cozy city builder on an old parchment map. Ink in buildings and draw roads.
   - 【事实】Steam 5805480：Ink in buildings and draw roads；Food, wood and stone roll along your roads into the city.
   - 【待验证】画线建造在预告画面里是否清楚。
2. Shop Crush
   - 【事实】GameTrailers “Shop Crush - Official Updated Gameplay Trailer”（https://www.youtube.com/watch?v=HmhwPYU-k7U）：shop-owner simulator and visual novel；Stock a wide variety of goods, haggle with shoppers, and manage your reputation.
   - 【事实】Steam 2961120：Set the prices, bargain with clients.
3. Christmas Gingerbread Cookie Shop
   - 【事实】GameTrailers 合作更新预告（https://www.youtube.com/watch?v=vyTzikjUjiU）：Bake every cookie with love, ice them as beautifully as you can.
   - 【事实】Steam 5655280：Open the shop, serve the regulars, pack their orders and count your earnings at the end of the day.
4. Element TD 3
   - 【事实】Retromation 实玩（https://www.youtube.com/watch?v=kI-_HXFb4a8）：标题写 New Sequel to the BEST Tower Defense Game。
   - 【事实】Steam 4018120：six elements to combine that create 47 towers；adds heroes。
5. Gate Guard Simulator
   - 【事实】GameTrailers 发售日预告（https://www.youtube.com/watch?v=gSbwqAnbONo）：job simulator；root out these malcontents before they can enter your stronghold.
   - 【事实】Steam 4111570：Inspect seals, expose smugglers and reveal witches. You decide who enters and who’s turned away.
   - 【假设】中世纪门口检查可作为轻度互动素材对照，不是 SLG 核心玩法。验证方法：创意策划看片。
6. Winter Whiskers
   - 【事实】GameTrailers 评价预告（https://www.youtube.com/watch?v=NfiJcfoxeRo）：Vacuum up snow, turn it into steam, and power the town.
   - 【事实】Steam 4484810：cozy cleaning sim focused on clearing snow, fixing steam networks, and reconnecting a seaside town.

## 配置版本

- filter_rules.yaml version 0.2，SHA256 9280490b54f3200cddb0622ee3f7f224ed8ae03fadf66199a53e016f114fd4da
- sources.yaml version 0.4，SHA256 a11456c217cf618da96340d31d043fa99b4cb5d9efc83b2a4f9239b058806b09
- video_sources_v1.md，SHA256 90ca42796139e86b9f5056e9bb5a5a1ea468b62799794a8bbf3af6d1417f41b0
- video_sources_scan_rules_v1.md，SHA256 d27dc1f89cb6367827043f5158e038ccd2e0125974951c70aff476620252d58c
- FORMAT_v3.md，SHA256 65d05f3329dc1f7658954b362a02b3b16328ff47b29e426ef292e1a6800c5731
