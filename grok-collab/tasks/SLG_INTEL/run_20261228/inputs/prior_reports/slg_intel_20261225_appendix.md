# SLG_INTEL 日报附录 · 2026-12-25

## 五维分数与分级

评分按 filter_rules.yaml v0.2：D1 有启发、D2 能拿来做、D3 有可看视频或试玩、D4 贴近课题、D5 海外语境，各 0–2。写得出「我们能怎么用」且 D3=2 才进正文。同对象去重：IGN 与 GameTrailers 的 Martian Isolation 同题实玩只留 IGN 一条。

| 对象 | 源 | D1–D5 与合计 | 级 | 是否进正文 | 是否视频原型 |
|---|---|---|---|---|---|
| Martian Isolation 9 分钟实玩 | video_prototype / IGN | 2+2+2+2+2=10 | S | 是（条1） | 是 |
| Dwarf Fortress 闹鬼苔原开局实玩 | video_prototype / Nookrium | 1+2+2+2+2=9 | S | 是（条2） | 是 |
| Against the Storm 城镇建造视频 | video_prototype / Wanderbots | 1+2+2+2+2=9 | S | 是（条3；标题带促销语气，画面是否展示建造待看片） | 是 |
| Fit to Pop 数字解谜 | video_prototype / SayGames | 1+2+2+1+2=8 | S | 是（条4） | 是 |
| Martian Isolation 同题实玩 | video_prototype / GameTrailers | — | — | 否（与条1同一对象，说明相同） | 是 |
| Rise of Kingdoms SBER 冠军访谈 | video_prototype / Rise of Kingdoms | — | C | 否（访谈，说明未展示玩法） | 否 |
| Enlisted Frontline 更新预告 | video_prototype / GameTrailers | 0+1+2+0+2=5 | C | 否（在线军事射击，说明以大规模对战为主；题材词命中“经营”不足以证明经营玩法） | 是 |
| Path of Exile 2 新手盲玩 | video_prototype / Retromation | — | C | 否（动作角色扮演，非目标品类） | 是 |
| quill18 窗口内 1 条 | video_prototype / quill18 | — | — | 否（扫描台账记 duplicates=1，未保留） | 是 |
| 综合频道其余窗口内条目 | IGN / GameTrailers / GameSpot / PC Gamer | — | C | 否（恐怖、GTA、格斗嘉宾、动作肉鸽或年度盘点，未建立放置/经营/策略/生存/试玩广告关联） | 否 |
| 监测清单纯商店变更 | store_public | — | C | 否（按规则攒入周一周报） | 否 |
| inbox Jarvis 转交 | inbox/ | — | — | 否（12-21 之后无新增转交，不改写飞书结论） | 否 |

## 抓取统计

阶段 A 在 box 上用既有管理脚本完成（EXIT_fetch PASS，session slg20261225_fetch，2026-12-25T06:59:48+08:00，路径 run_20261225/EXIT_fetch.json，sha256 8e2694fbbbc17423bbbd8d7dd7ae8ec601fb46361cb253a4ef2cf3748e58798f）。标准条目 53；视频主源保留 8 条窗口内新视频，抓取汇总写视频原型候选 8 条。抓取沿用 11-20 至 12-24 的 box 既有脚本回退路径，未交公司 PC Codex；成稿由 UX 在 box 按 FORMAT_v3 完成，不伪称 Codex EXIT_write。

父端抽查：EXIT 中 7 项证据 SHA 与文件实算一致。阶段 B 对正文及同题相关 YouTube 链接核 oEmbed 均为 HTTP 200，标题与频道一致；同批 watch 页均 HTTP 200，页面可播放状态均为 OK。正文涉及的 3 个 Steam appdetails（5534570、975370、1336490）均为 HTTP 200，对应 Steam 商店页也均 HTTP 200。Fit to Pop 的 Google Play 页 HTTP 200。阶段 B 证据存 run_20261225/work/stageB/。

视频窗口：published_at 严格晚于 2026-12-24T07:04:31+08:00（12-24 日报 reports/ 落盘时间）。视频主源扫描 38 个频道状态：日常 RSS 扫描完成；指定防重复频道仅核时；Age of Apes、Puzzles & Survival、Miniclip 超过 90 天未更新，不作日常扫描；Kingshot RSS 为空；Deconstructor of Fun 停用不抓。阶段 A 视频原型候选 8，阶段 B 复核后正文入选 4（均为可参考视频原型）。

| 源 | 采集数 | 入报数 | 拒收或未用 | 状态或失败原因 |
|---|---:|---:|---|---|
| video_prototype | 8 | 4 | 同题重复、访谈、军事射击、动作角色扮演、综合频道非目标品类，见上表 | 部分成功；Kingshot RSS 为空；Deconstructor of Fun 停用不抓 |
| creator_play | 0 | 0 | — | 缺口或未采；停用源不抓；Bilibili SLG军师玖月、SLG伯约接口风控 code=-799；Reddit r/iosgaming、r/AndroidGaming SSL 握手超时；Pocket Gamer、TouchArcade 等公开页未取得可靠时间与可验视频 |
| store_public | 45 | 0（纯变更进周报） | 见下节商店说明 | 部分成功；Total Battle、Puzzles & Survival GP 包名待补；Survival Refuge、Rush of Kings GP HTTP 404；商店展示视频 2 个已验开，均为窗口前旧片 |
| steam_public | 0 | 0 | 未核到可独立入库的窗口内新视频 | 公开页及预告元数据已检查；阶段 B 另读正文相关 Steam 公开 appdetails |
| sensortower_public | 0 | 0 | — | 公开博客未核到窗口内可观看的素材或试玩案例，标缺口（源状态原文写「周五不采周报榜单数字」，今日是周五） |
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
- creator_play 的公开页未取得含可靠发布时间与可验视频的帖子；Bilibili 两个账号接口风控 code=-799；Reddit 两个版块 SSL 握手超时。
- x_public 账号清单待补；industry_news RSS 列表待补。
- 登录态源（Datalens、adclaw Sensor Tower、小红书、AGG、UX Insights、own_perf）未采。
- Steam Next Fest：开展前不当日常源（仅有 2027-02 预告页）。
- TouchArcade、Homa、Voodoo、Lilith 公司频道、Kwalee、FunPlus 公司频道、Supersonic、Whiteout Survival 官方只防重复，不作日更供片。Last War、Age of Apes、Puzzles & Survival 的官方身份不作已证实表述。Deconstructor of Fun 停用不抓；PocketGamerbiz 只作背景。

商店说明：今日商店条目的 baseline_ref 均为 20261224。相对 12-24 基线 changed 的条目只供周一周报，不进日报正文：App Store 为 Last War: Survival、Top Lords（江娱）、Z Route: Redemption（三七）；Google Play 为 Last Asylum: Plague、Dark War: Survival、Top Lords（江娱）、Z Route: Redemption（三七）、Top Survivors（江娱）。

## 用到的 UX 理论清单条目

用到：(4) 用机制说明对应何种可见体验；(9) 正文各条用频道说明加已读的 Steam 公开 appdetails 或 Google Play 页作第二来源；(11) 事实、假设、待验证分开，正文把看片确认写成待验证；(14) 统一用 12-24 07:04:31 之后至今日抓取时刻的窗口，商店基线为 12-24；(16) 每条正文都写出可交给谁的下一步，拍板栏均为「不需要」。

未用原因：本交件是灵感日报，不是单款深拆或销量估计。(1)(2)(3)(5) 需要实机和玩家任务深拆；(6) 今日未引用下载估算；(7)(8) 未采用下载或评论估数；(10) 不把未跑通产品的预告当素材方案；(12) 未另列失败对照样本；(13) 未使用评论区样本；(15) 未实机前 30 分钟，正文已写「仍待看片确认」。

## 原文摘录

1. Martian Isolation
   - 【事实】IGN “Martian Isolation - Official 9 Minutes of Gameplay”（https://www.youtube.com/watch?v=ZZ1U3SZfwdg）：single-player, first-person survival game set on Mars；Manage your oxygen, food, water, and power, keep the habitat running。
   - 【事实】Steam 5534570：Repair damaged equipment, manage essential resources, grow food, and keep your habitat running.
   - 【待验证】白天资源管理和夜间恐怖在画面上是否分得清。
2. Dwarf Fortress
   - 【事实】Nookrium “Dwarf Fortress: The Tiny Haunted Tundra Embark”（https://www.youtube.com/watch?v=ZUwn3h7bWjA）：Build a fortress and try to help your dwarves survive against a deeply generated world.
   - 【事实】Steam 975370：Build a fortress and try to help your dwarves survive against a deeply generated world.
   - 【待验证】标题中的 tiny、haunted、tundra 是否在画面中展示。
3. Against the Storm
   - 【事实】Wanderbots 标题 “The BEST Townbuilder Ever Made Has Never Been Cheaper! - Against The Storm”（https://www.youtube.com/watch?v=mlt29a5aGR4）。
   - 【事实】说明：Against The Storm is a roguelite city builder set in a fantasy world where it never stops raining.
   - 【事实】Steam 1336490：A dark fantasy city builder where you must rebuild civilization in the face of apocalyptic rains.
   - 【待验证】视频画面是建造过程还是促销口播。
4. Fit to Pop
   - 【事实】SayGames “Fit to Pop — Number Puzzle”（https://www.youtube.com/watch?v=F3J_Rh6V7Xg）：divide cells into neat rectangles according to numbered clues.
   - 【事实】Google Play com.playstrom.shikblock：Master clever shikaku logic puzzles by dividing grids into shapes.
   - 【假设】短规则解谜可作为孵化侧轻度素材对照，不是 SLG 核心玩法。验证方法：创意策划看片。

## 配置版本

- filter_rules.yaml version 0.2，SHA256 9280490b54f3200cddb0622ee3f7f224ed8ae03fadf66199a53e016f114fd4da
- sources.yaml version 0.4，SHA256 a11456c217cf618da96340d31d043fa99b4cb5d9efc83b2a4f9239b058806b09
- video_sources_v1.md，SHA256 90ca42796139e86b9f5056e9bb5a5a1ea468b62799794a8bbf3af6d1417f41b0
- video_sources_scan_rules_v1.md，SHA256 d27dc1f89cb6367827043f5158e038ccd2e0125974951c70aff476620252d58c
- FORMAT_v3.md，SHA256 65d05f3329dc1f7658954b362a02b3b16328ff47b29e426ef292e1a6800c5731
