# SLG_INTEL 日报附录 · 2026-12-10

## 五维分数与分级

评分按 filter_rules.yaml v0.2：D1 有启发、D2 能拿来做、D3 有可看视频或试玩、D4 贴近课题、D5 海外语境，各 0–2。写得出「我们能怎么用」且 D3=2 才进正文。同对象去重：Nookrium《Colonials》在 12-04 已报同一对象；quill18《Blue Prince》Day 5 延续 12-07、12-09 的拒收（解谜，无放置、经营、策略或生存证据）；quill18《Surviving Mars!》Machine Utopia 扩展 Stream 1 延续 11-17、11-24、12-01 的系列续集处理。

| 对象 | 源 | D1–D5 与合计 | 级 | 是否进正文 | 是否视频原型 |
|---|---|---|---|---|---|
| A Million Orcs | video_prototype / Splattercatgaming | 2+2+2+2+2=10 | S | 是（条1） | 是 |
| Oddguard（试玩版） | video_prototype / Wanderbots | 2+2+2+2+2=10 | S | 是（条2） | 是 |
| Hopfall | video_prototype / Retromation | 1+2+2+1+2=8 | S | 是（条3） | 是 |
| Victory Banner | video_prototype / GameTrailers | 2+2+2+1+2=9 | S | 是（条4） | 是 |
| Wartales - Expansion: Knights of Fardensa | video_prototype / GameTrailers | — | C | 否（扩展说明以贵族家族站队、调查谋杀和骑士试炼等剧情选择为主，写不出可见玩法循环） | 是 |
| Star Trek Voyager - Across the Unknown：Year of Hell DLC | video_prototype / GameTrailers | — | C | 否（说明只写独立小战役把 Voyager 置于生存考验，以及敌人能把你从历史中抹去，没有可写的玩法循环） | 是 |
| Nookrium Colonials | video_prototype / Nookrium | — | C | 否（12-04 已报同一对象，7 天外仍按已报对象去重，不重复进正文） | 是 |
| quill18 Surviving Mars! Machine Utopia 扩展 Stream 1 | video_prototype / quill18 | — | C | 否（11-17、11-24、12-01 已按系列续集处理；说明为频道套话，未写出新机制） | 是 |
| quill18 Blue Prince Day 5 | video_prototype / quill18 | — | C | 否（12-07、12-09 已拒收：解谜，无放置、经营、策略或生存证据） | 是 |
| DroidCrunch Aircall AI Voice Agent Review | creator_play / DroidCrunch | — | C | 否（AI 语音客服测评，不是游戏玩法或素材原型） | 否 |
| IGN / GameSpot / PC Gamer / GameTrailers 其余窗口内条目 | video_prototype / 综合频道 | — | C | 否（电影、GTA、动作、格斗、侦探、节奏、隐藏物件或新闻短片，没有放置、经营、策略或生存的可写循环，不拿来凑数） | 否 |
| 监测清单纯商店变更 | store_public | — | C | 否（按规则攒入周报） | 否 |

## 抓取统计

阶段 A 在 box 上用既有管理脚本完成（EXIT_fetch PASS，session slg20261210_fetch，2026-12-10T07:01:39+08:00，路径 run_20261210/EXIT_fetch.json，sha256 352c95612b46cc548c59dde3ca7effbfd570f4042a1c2bbafea17da0840162d3）。标准条目 56；视频主源保留 9 条窗口内新视频，另有 creator_play 1 条；抓取汇总写视频原型候选 10 条。GP 相对 12-09 同平台基线标记 changed 13 款。抓取按 codex-dispatch skill「能用现成脚本完成的，不另开模型会话」走 box 脚本，与 11-20 至 12-09 回退路径相同；成稿由 UX 在 box 按 FORMAT_v3 完成，不伪称 Codex EXIT_write。父端抽查：EXIT 中 7 项证据 SHA 与文件实算一致；正文 4 条 YouTube 链接阶段 B 再核 oEmbed 均为 HTTP 200，标题与阶段 A 一致；4 个 Steam 商店页阶段 B 再核均为 HTTP 200。

视频窗口：published_at 严格晚于 2026-12-09T07:09:54+08:00（12-09 日报落盘时间）。视频原型候选 10、正文入选 4（均为可参考视频原型）。

| 源 | 采集数 | 入报数 | 拒收或未用 | 状态或失败原因 |
|---|---:|---:|---|---|
| video_prototype | 9 | 4 | 已报对象 Colonials、系列续集 Surviving Mars、解谜续集 Blue Prince、剧情向扩展 Wartales 与 Voyager，以及综合频道无题材证据条目，见上表 | 部分成功；Deconstructor of Fun 停用不抓；Kingshot RSS 为空 |
| creator_play | 1 | 0 | DroidCrunch AI 语音客服测评 | 部分成功（停用源 + 公开页未取得可靠时间与可验视频；Bilibili HTTP 412；Reddit SSL 握手超时） |
| store_public | 46 | 0（纯变更进周报） | 见下节商店说明 | 部分成功；Total Battle、Puzzles & Survival GP 包名待补；Rush of Kings GP HTTP 404；Last Asylum 商店视频连接中断 |
| steam_public | 0 | 0 | 阶段 A 未核到可独立入库的窗口内新视频 | 阶段 A 已检查 Hopfall（3456640）、A Million Orcs（5144820）、Oddguard（5338980）、Colonials（5501070）的 Steam 公开页；阶段 B 另读 Victory Banner（3581910）和 Wartales - Expansion: Knights of Fardensa（5473430）的公开 appdetails |
| sensortower_public | 0 | 0 | — | 公开博客未核到窗口内可观看的素材或试玩案例，标缺口。源状态原文写「周五不采周报榜单数字」，今日是周四，该句是脚本残留，不以它作结论 |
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
- creator_play 的公开页未取得含可靠发布时间与可验视频的帖子；Bilibili（SLG军师玖月、SLG伯约）HTTP 412；Reddit r/iosgaming、r/AndroidGaming SSL 握手超时。
- x_public 账号清单待补；industry_news RSS 列表待补。
- 登录态源（Datalens、adclaw Sensor Tower、小红书、AGG、UX Insights、own_perf）未采。
- Steam Next Fest：开展前不当日常源（仅有 2027-02 预告页）。
- TouchArcade、Homa、Voodoo、Lilith 公司频道、Kwalee、FunPlus 公司频道、Supersonic、Whiteout Survival 官方只防重复，不作日更供片。Last War、Age of Apes、Puzzles & Survival 的官方身份不作已证实表述。

商店相对 12-09 同平台 GP 基线标记 changed 13 款（只供周报，不进日报正文）。脚本汇总开头写「相对 12-07」，基线文件是 run_20261209 的 store jsonl，附录按 12-09 基线表述。其中多数只有 updated_on 比基线晚一天、版本号未变，待验证是否为日期展示差异，不写成已证实更新：Whiteout Survival、Call of Dragons、Evony、Dark War: Survival（GP）、Lordrush（点点）、Wild Water World / 疯狂水世界（益世界）、Sheriff Wars（Tap4fun）、Fight For America: Country War、Tiles Survive!。更新日期跨多天的：Z Route: Redemption（三七）updated_on 由 2026-12-02 变为 2026-12-08；Quarantine: Sporefall（IGG）由 2026-11-12 变为 2026-12-08；Empire: Titans & Dragons（Goodgame）由 2026-12-01 变为 2026-12-09。Last War: Survival（GP）的 whats_new 由账号 passkey 说明变为修复 Murphy 技能 [Hold the Line] 描述的说明，原文写 The actual effect remains unchanged.，updated_on 由 2026-12-02 变为 2026-12-08。Dark War: Survival（App Store）version 由 1.250.673 变为 1.250.674，updated_on 由 2026-11-30 变为 2026-12-08。以上均留给周一周报归类。

## 用到的 UX 理论清单条目

用到：(4) 用机制说明对应何种可见体验；(9) 正文各条已用频道说明加已读的 Steam 公开 appdetails 作第二来源，仍不是完整三角验证；(11) 事实、假设、待验证分开；(14) 统一用 12-09 07:09:54 之后至今日抓取时刻的窗口，并沿用 12-09 商店基线；(16) 每条正文都写出可交给谁的下一步，拍板栏均为「不需要」。

未用原因：本交件是灵感日报，不是单款深拆或销量估计。(1)(2)(3)(5) 需要实机和玩家任务深拆；(6)(7)(8) 未采用新的下载或评论估数；(10) 不把未跑通产品的预告当素材方案；(12) 未另列失败对照样本；(13) 未使用评论区样本；(15) 未实机前 30 分钟，正文已写「画面是否足够清楚，仍待看片确认」。

## 原文摘录

事实 / 假设 / 待验证分开。数字只抄来源原值。阶段 B 再核 YouTube oEmbed 均为 HTTP 200。

- A Million Orcs
  - 【事实】Splattercatgaming 标题为 A Fantastic Mix of Fresh Ideas In One Castle Building Strategy Game! - A Million Orcs；RSS 说明写 A Million Orcs gameplay with Splat! Let's Play A Million Orcs and check out a game that combines Stronghold, They Are Billions, and Sir We Have An Orc Problem into a sprawling strategy campaign! 并给出 Steam 页 https://store.steampowered.com/app/5144820/A_Million_Orcs/ 。链接 https://www.youtube.com/watch?v=6HV6TXt_RlI ，oEmbed HTTP 200（阶段 B 再核，sha256 04f508c1b40844c4d98ea45070745f7ecdf2b77abb78595372e44c0b5294f49b），RSS 显示观看次数 16238，发布时间 2026-12-10T03:44:36+08:00。阶段 A 读取 Steam 公开 appdetails（sha256 5c7770a1b8dfa68b49503a6edae6ca21feefcaa92b76649b8d878869738334b8）：developers、publishers 均为 JD Interactive，release_date 为 Coming soon，coming_soon 为 true；short_description 为 Tower defense on a massive scale: a million orcs march on your keep. Wall in your town, run your economy, build towers, dig traps and recruit troops. Then sound the horn and put your defenses to the test. Use god powers to step into the battle yourself. 商店介绍另写 From afar the horde covers the whole land, up close every orc carries its own weapon. Each one is simulated on its own. 以及 When a general leads it, he reacts to your defense.
  - 【假设】实玩能看清建设阶段和吹号后的兽人潮防守。
  - 【待验证】画面是否足够清楚；发售时间以 Steam 当时状态为准。

- Oddguard
  - 【事实】Wanderbots 标题为 This New Kingdom Rush-Inspired Roguelike Gets Everything Right! - Oddguard [Demo]；RSS 说明写 Oddguard is a roguelite tower defence game about turning the choices you’re given into a build that can survive the next wave. Choose your starting towers, expand across a hex-based map and combine tower specialisations, relics and upgrades to hold back the horde. 并给出 Steam 页 https://store.steampowered.com/app/5338980/Oddguard/ 。链接 https://www.youtube.com/watch?v=39bvuVhRf4g ，oEmbed HTTP 200（阶段 B 再核，sha256 86041887d217993237b9df63bd1a88f458f5a88bc3c121edb4678b55380031eb），RSS 显示观看次数 4921，发布时间 2026-12-10T02:32:50+08:00。阶段 A 读取 Steam 公开 appdetails（sha256 19d5fc029e9db5473b817f97b845ffa42e681362eaebb5e915b239e25cb152a0）：developers、publishers 均为 Sloth Games，release_date 为 Jan 29, 2027，coming_soon 为 true；介绍写 Merging is not a new mechanic but in Oddguard it can be used to strengthen your towers during combat, it can also help you reposition your firepower.
  - 【假设】试玩实玩能看清六角格扩张和战斗中合并塔。
  - 【待验证】画面是否足够清楚；发售时间以 Steam 当时状态为准。

- Hopfall
  - 【事实】Retromation 标题为 Train Frogs to Fight | Hopfall；RSS 说明给出 Steam 页 https://store.steampowered.com/app/3456640/Hopfall/ ，并写 The Let's Try series is a way to preview / review games in order to get my first impressions through the first moments of gameplay. 链接 https://www.youtube.com/watch?v=jyKb8q4VGbE ，oEmbed HTTP 200（阶段 B 再核，sha256 a2ec0c861b4fe32f7bf41cbcdbfe1c37893c094daf68a7c0c11eb64ff2227e4c），RSS 显示观看次数 11235，发布时间 2026-12-10T00:00:11+08:00。阶段 A 读取 Steam 公开 appdetails（sha256 e0ca063d357212071afb4fff5cc8070a4eb3644c773af0421fcbf85cd5884949）：developers、publishers 均为 Classical Frog，release_date 为 Mar 31, 2027，coming_soon 为 true；short_description 为 Build your team in this froguelite autobattler. Tame corrupted frogs, equip them with powerful items, and discover team synergies to overcome mysterious enemies. 介绍列出 3 unique frog heroes、100+ items、50+ tamable frogs、100+ combat encounters, including 3 bosses、3 biomes。
  - 【假设】首玩能看清部署、自动开打和打赢后收入腐化青蛙。
  - 【待验证】Let's Try 前段是否展示驯服环节；画面是否足够清楚。

- Victory Banner
  - 【事实】GameTrailers 标题为 Victory Banner - Official Early Access Release Date Trailer；RSS 说明写 Watch the Early Access Release Date Trailer for Victory Banner, a historical WW2 action real-time strategy game developed by Peresvet. Players will take the fight to the front lines to make key decisions, place soldiers and vehicles in key choke points, and do what it takes to reign victorious. Victory Banner is launching into Early Access on January 19, 2027, for PC (Steam). 链接 https://www.youtube.com/watch?v=NJEstUwjG7Q ，oEmbed HTTP 200（阶段 B 再核，sha256 af349be07c0fca7e7d03471a44e78ac490b51748883a5602af78347e1d05f4ff），RSS 显示观看次数 3029，发布时间 2026-12-10T03:06:18+08:00。阶段 B 检索 Steam 公开 storesearch 命中 3581910 Victory Banner，读取 appdetails（sha256 1d622ae2a3ebb79e773363da16ac6e3375994090f447f5444ac475720ef7c3b5）：developers 为 Peresvet，publishers 为 HeroCraft PC，release_date 为 Coming soon，coming_soon 为 true；short_description 为 Immerse yourself in the atmosphere of World War II in this real-time historical strategy game. Command a frontline company, make critical strategic decisions, and take direct control of any soldier or vehicle. Every decision comes at a price. 介绍写 Instant switching between strategic (RTS) view and third-person direct control，以及 Plan and build defensive fortifications before combat: trenches, bunkers, sandbag barriers, and minefields.
  - 【假设】预告能看清鸟瞰 RTS 视角和第三人称直接操控的切换。
  - 【待验证】YouTube 说明写抢先体验 January 19, 2027，Steam appdetails 发售日期写 Coming soon，二者不一致，待验证；画面是否足够清楚。

## 配置版本

- filter_rules.yaml version 0.2，SHA256 9280490b54f3200cddb0622ee3f7f224ed8ae03fadf66199a53e016f114fd4da（交件时实算，与冻结值一致，本轮未改）
- sources.yaml version 0.4，SHA256 a11456c217cf618da96340d31d043fa99b4cb5d9efc83b2a4f9239b058806b09（交件时实算，与冻结值一致，本轮未改；FORMAT_v3 仍写 version 0.3，此处以文件头版本为准）
- video_sources_v1.md SHA256 90ca42796139e86b9f5056e9bb5a5a1ea468b62799794a8bbf3af6d1417f41b0
- video_sources_scan_rules_v1.md SHA256 d27dc1f89cb6367827043f5158e038ccd2e0125974951c70aff476620252d58c
- FORMAT_v3.md SHA256 65d05f3329dc1f7658954b362a02b3b16328ff47b29e426ef292e1a6800c5731
