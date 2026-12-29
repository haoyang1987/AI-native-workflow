# SLG_INTEL 日报附录 · 2026-12-01

## 五维分数与分级

评分按 filter_rules.yaml v0.2：D1 有启发、D2 能拿来做、D3 有可看视频或试玩、D4 贴近课题、D5 海外语境，各 0–2。写得出「我们能怎么用」且 D3=2 才进正文。同对象 7 天内合并：《Attack of the Astrals》在 11-27 已报“移动即攻击”，11-30 已作为同对象再次合并；《Surviving Mars: Relaunched》在 11-17、11-24 已报改造火星/殖民地变绿，今日为同一对象的系列续集 Stream 5，不进正文充数。

| 对象 | 源 | D1–D5 与合计 | 级 | 是否进正文 | 是否视频原型 |
|---|---|---|---|---|---|
| CitaDrill | video_prototype / Wanderbots | 2+2+2+2+2=10 | S | 是（条1） | 是 |
| Warhammer 40,000: Dawn of War 4 | video_prototype / IGN | 2+2+2+1+2=9 | S | 是（条2） | 是 |
| Necesse（Worlds Refined 更新预告） | video_prototype / GameTrailers | 2+2+2+1+2=9 | S | 是（条3） | 是 |
| Warmonger | video_prototype / Nookrium | 1+2+2+1+2=8 | S | 是（条4） | 是 |
| Attack of the Astrals（法术连射实玩） | video_prototype / Retromation | — | C | 否（7 天内同对象，11-27 已报移动即攻击，11-30 已合并新角色/发售实玩） | 是 |
| Surviving Mars: Relaunched（Stream 5） | video_prototype / quill18 | — | C | 否（11-17、11-24 已报同一对象；今日为系列续集 Stream 5，说明仍写改造火星/Green Mars，不重复展开） | 是 |
| PocketGamerbiz 一期节目 | video_prototype / PocketGamerbiz | — | C | 否（按规则只作背景，不计视频原型候选） | 否 |
| 综合频道其余窗口内预告（GTA 6、Subnautica 2、inZOI、Rayman、WoW、The Division Resurgence 等） | video_prototype / IGN、GameTrailers、PC Gamer | — | C | 否（综合频道无明确放置、经营、策略或生存证据，不拿来凑数；PC Gamer 的 Dawn of War 4 评测与 IGN 官方预告同对象，不单列） | 是（部分已核链，未建立题材证据） |
| 监测清单纯商店变更 3 款 | store_public | — | C | 否（按规则攒入周报） | 否 |

## 抓取统计

阶段 A 在 box 上用既有管理脚本完成（EXIT_fetch PASS，session slg20261201_fetch，2026-12-01T07:02:24+08:00）。标准条目 52，视频主源保留 7 条、视频原型候选 6 条，GP 相对 11-30 同平台基线可比变化 3 款。公司 PC BJQJPC-0853 本轮 ListMachines 为 connected；抓取按 skill「能用现成脚本完成的，不另开模型会话」走 box 脚本。成稿由 UX 在 box 按 FORMAT_v3 完成，不伪称 EXIT_write。父端抽查：EXIT 中「抓取汇总」SHA 与文件实算一致（b4bc92d89931958c46d5bf3f531fcb1e8b5071895397b44da62dc7cd1872e0ad）；正文 4 条 YouTube oEmbed 均再核 HTTP 200。

视频原型候选 6、正文入选 4；不够 6 条已在正文开头写明缺口。

| 源 | 采集数 | 入报数 | 拒收或未用 | 状态或失败原因 |
|---|---:|---:|---|---|
| video_prototype | 7 | 4 | 7 天去重、系列续集、综合频道无题材证据、背景节目等，见上表 | 部分成功；Deconstructor of Fun 停用不抓；Kingshot RSS 为空；25 个日常源完成扫描，8 个频道仅防重复 |
| creator_play | 0 | 0 | — | 缺口或未采（停用源 + 公开页未取得可靠时间与可验视频；Bilibili「SLG军师玖月」风控 code=-799，「SLG伯约」HTTP 412；Reddit 两个版 SSL 握手超时） |
| store_public | 45 | 0（纯变更进周报） | GP 可比变化 3 款全部留给周报 | 部分成功；Total Battle、Puzzles & Survival GP 包名待补；Rush of Kings GP 404；Kingshot GP 本轮未读到商店应用数据 ds:5，不把 HTTP 200 当采集成功 |
| steam_public | 0 | 0 | 阶段 A 从新视频原文只核到 2 个 Steam 应用（CitaDrill 3465440、Attack of the Astrals 3991790），均未把未核发布时间的旧预告写成今日新片 | 未核到可独立入库的窗口内新视频；已有 YouTube 实玩不重复计数。阶段 B 另按游戏名检索并读取 Dawn of War IV（2272360）与 Necesse（1169040）的公开 appdetails，供正文引用 |
| sensortower_public | 0 | 0 | — | 公开博客未核到窗口内可观看的素材或试玩案例，标缺口。脚本状态里误留「周五不采周报榜单数字」，今日是周二，不以该句作结论 |
| ad_library_public | 0 | 0 | — | Google Ads Transparency 公开访问失败，HTTP 429，检索未完成，标缺口；Meta / TikTok 维持缺口 |
| x_public | 0 | 0 | — | 账号清单待补 |
| industry_news | 0 | 0 | — | RSS 列表待补 |
| github | 0 | 0 | — | 停用不抓 |
| feishu_internal | 0 | 0 | — | 不重抓；飞书群未接入；inbox 最新仍为 jarvis_fyi_20261126.md，本轮只作筛选补充、未改写飞书结论 |
| 登录态源（datalens_creative、sensortower、xiaohongshu、agg、ux_insights、own_perf） | 0 | 0 | — | 未采 |
| steam_next_fest | 0 | 0 | — | 开展前不当日常源（仅有 2027-02 预告页） |

## 未采到的源

- Kingshot：RSS feed 为空，最近视频未核到；GP 页本轮未读到商店应用数据 ds:5，不把 HTTP 200 当采集成功。
- 试玩广告合集频道仍缺；Google Ads Transparency 公开访问失败（HTTP 429），检索未完成，标缺口。
- Meta Ad Library、TikTok 广告库：维持缺口，不写成已能抓。
- creator_play 的公开页未取得含可靠发布时间与可验视频的帖子；Bilibili「SLG军师玖月」风控 code=-799，「SLG伯约」HTTP 412；Reddit 两个版 SSL 握手超时。
- x_public 账号清单待补；industry_news RSS 列表待补。
- 登录态源（Datalens、adclaw Sensor Tower、小红书、AGG、UX Insights、own_perf）未采。
- Steam Next Fest：开展前不当日常源（仅有 2027-02 预告页）。
- 飞书群未接入，不重抓。inbox 最新仍为 jarvis_fyi_20261126.md，不改写飞书结论，也不把未打开的文档或录屏写成已核验视频原型。
- TouchArcade、Homa、Voodoo、Lilith、Kwalee、FunPlus、Supersonic、Whiteout Survival 官方只作防重复核时，不指望供新片。
- Deconstructor of Fun、Apk Gaming、TapTap 安卓预约榜、github 停用不抓。
- 脚本汇总商店节仍写「同平台、同包名匹配 11-25 的 27 个 GP 基线」，与本轮脚本实际 baseline_ref=20261130 不符，不引用该句；今日 3 款变化以 11-30 基线字段和 jsonl 为准。
- 脚本汇总仍写 Age of Apes、Puzzles & Survival、Miniclip「最近一条早于 2026-08-26」；本轮日常扫描判定线已改为 2026-09-02T00:00:00+08:00，不以该旧日期作结论。Last War、Age of Apes、Puzzles & Survival 的官方身份不作已证实表述。
- 脚本汇总仍写「从本轮新视频原文取得并检查 16 个 Steam 应用」；本轮 steam_public 状态为 steam_apps_checked=2，不以 16 作结论。
- Sensor Tower 公开博客本轮未核到窗口内可观看素材，不为日报凑榜单数字。

商店相对 11-30 同平台 GP 基线的 3 款变化（只供周报，不进日报正文）：Age of Apes 的 updated_on 由 2026-11-18 变为 2026-11-30（版本号本轮未展示，不把 null 当成版本变化）；Dark War: Survival 的 updated_on 由 2026-11-27 变为 2026-11-30（版本仍为 1.250.672，更新说明仍为修复与体验优化）；Last Human: Final Stand（江娱）的 version 由 2.50.18 变为 2.50.19，updated_on 由 2026-11-20 变为 2026-11-26。

## 用到的 UX 理论清单条目

用到：(4) 用机制说明对应何种可见体验；(11) 事实、假设、待验证分开；(14) 统一用 11-30 06:11 之后至今日的窗口，并沿用 11-30 商店基线；(16) 每条正文都写出可交给谁的下一步。

未用原因：本交件是公开视频与商店扫描，不是单款深拆或销量估计。(1)(2)(3)(5) 需要实机和玩家任务深拆；(6)(7)(8) 本轮没有采用新的下载或评论估数；(9) 条 1–4 已用频道说明加已读的 Steam 公开 appdetails 或已打开的试玩页作第二来源，仍不是完整三角验证；(10) 先不把未跑通产品的预告当素材方案；(12) 已排除无明确题材证据的综合频道条目，但未另列失败对照样本；(13) 未使用评论区样本；(15) 未实机前 30 分钟，机制细节以已抓说明和已读的商店公开元数据为准，画面仍待创意策划看片。

## 原文摘录

事实 / 假设 / 待验证分开。0 编造。未下载、未观看视频文件；「看到了什么」依据频道标题、RSS 说明、已核 oEmbed，以及本轮实际读取的 Steam 公开 appdetails 或已打开的试玩页。观看次数抄自对应 RSS，不当作热度结论。

1. CitaDrill
   - 事实：Wanderbots 标题为 “The Freshest Citybuilder Roguelike I've Played In Years! - Citadrill”；RSS 说明写 Get Citadrill: https://store.steampowered.com/app/3465440/CitaDrill/ 并几乎原文引用商店短述 Captain a giant drill-city in this roguelite citybuilder. Dig deep into an infested planet, collect resources, expand your city under the dome, upgrade your drill, and protect yourself against waves of fearsome creatures together with your mettle and paw-some cat crew。链接 https://www.youtube.com/watch?v=R8zMp6v9K8Y ，oEmbed HTTP 200，RSS 显示观看次数 5560，发布时间 2026-12-01T01:25:01+08:00。本轮读取 Steam 公开 appdetails https://store.steampowered.com/app/3465440/CitaDrill/ ：Name 为 CitaDrill，Developer 为 Studio Moka，Publisher 为 CobraTekku Games，Release Date 为 Dec 3, 2026（coming_soon 为 true）；short_description 与频道说明一致；genres 含 Action、Adventure、Indie、Strategy。此前日报未出现该作。
   - 假设：实玩能把“钻头往下挖”“穹顶里的城变大”和“挡住一波生物”看成同一套循环。
   - 待验证：画面是否足够让观众同时指出城市在变大和威胁在靠近；发售日期仍为 Dec 3, 2026 coming soon，需以 Steam 当时状态为准。

2. Warhammer 40,000: Dawn of War 4
   - 事实：IGN 标题为 “Warhammer 40,000: Dawn of War 4 - Official Launch Trailer”；RSS 说明写 Don't miss the Launch Trailer for Warhammer 40,000: Dawn of War 4, an action real-time strategy game developed by KING Art. Players will command warring factions across over 70 campaign missions, multiplayer modes, and more to engage in the ultimate war across varying locations. Rise up and tactically reign supreme in Warhammer 40,000: Dawn of War 4, launching on December 3 with the game being available now with the Commander Edition for PC (Steam)。链接 https://www.youtube.com/watch?v=VLw2AKk3vZk ，oEmbed HTTP 200，RSS 显示观看次数 50418，发布时间 2026-12-01T00:20:28+08:00。阶段 B 按游戏名检索 Steam 公开接口（storesearch HTTP 200）后读取 appdetails https://store.steampowered.com/app/2272360/ ：Name 为 Warhammer 40,000: Dawn of War IV，Developer 为 KING Art，Publisher 为 Deep Silver，Release Date 为 Dec 3, 2026（coming_soon 为 true）；short_description 写 Return to the RTS series’ roots with deeply satisfying strategy gameplay. Take command of four unique Warhammer 40,000 factions, including the Adeptus Mechanicus in their series debut! Fight through 70+ epic campaign missions, as well as the replayable Last Stand, Skirmish and multiplayer modes。genres 含 Action、Strategy。此前日报未出现该作。
   - 假设：官方发售预告能让观众看懂阵营指挥、战役规模和多种对战模式。
   - 待验证：画面是否足够清楚；IGN 说明写 Commander Edition 已可在 Steam 获取，但本轮读取的 appdetails 仍为 coming_soon Dec 3, 2026，是否已经可买需以 Steam 当时状态为准。商店名用 IV、预告标题用 4，视为同一作品的不同写法。

3. Necesse（Worlds Refined）
   - 事实：GameTrailers 标题为 “Necesse - Official Worlds Refined Update Trailer”；RSS 说明写 Check out the Worlds Refined Update Trailer for Necesse, an open-world action-adventure survival crafting game developed by Fair Games ApS. Players can now access new content with the latest update, including world generation, settler romance, incursions, and more. The Worlds Refined Update for Necesse is available now for PC (Steam)。链接 https://www.youtube.com/watch?v=COQWxSqQnyg ，oEmbed HTTP 200，RSS 显示观看次数 277，发布时间 2026-12-01T06:12:48+08:00。阶段 B 按游戏名检索后读取 Steam 公开 appdetails https://store.steampowered.com/app/1169040/Necesse/ ：Developer 为 Fair Games ApS，Publisher 为 Fair Games ApS 与 Fireshine Games，Release Date 为 Oct 16, 2025；short_description 写 Build, quest, and conquer across an infinite procedurally generated world. Play alone or with friends as you establish a settlement and explore deep dungeons, fight monsters and bosses, mine rare ores, craft magical equipment, recruit specialists for your colony, and more!。genres 含 Action、Adventure、Indie、RPG。此前日报未出现该作。
   - 假设：更新预告能把“定居点变化 / 定居者关系 / 入侵”单独看清楚。
   - 待验证：预告画面是否真的展示了定居者恋情和入侵，而不是只在说明里点名；更新内容以官方说明和 Steam 当时状态为准。

4. Warmonger
   - 事实：Nookrium 标题为 “Fantasy Army Strategy War Game - Warmonger”；RSS 说明写 Warmonger—a free, turn-based tabletop-style fantasy wargame with a hex-grid and roguelike campaign—directly in your browser，并给出 Play Warmonger here: https://playwarmonger.com/ 。链接 https://www.youtube.com/watch?v=I3L0E5-wdx0 ，oEmbed HTTP 200，RSS 显示观看次数 10649，发布时间 2026-11-30T22:02:23+08:00。本轮打开 https://playwarmonger.com/ ，HTTP 200，页面标题为 Warmonger: A Roguelike Wargame of Steel and Ruin。Steam storesearch 返回的同名或近名作品（如 WARMONGER:45、Warmonger: Sins of the Naga 等）与该浏览器游戏不能对应，未当作本条商店页。此前日报未出现该作。
   - 假设：实玩能让观众看懂六角格站位和肉鸽战役在往前推。
   - 待验证：页面实际可玩性和实玩画面是否足够清楚；开发或发行主体未见商店页，不编造公司名。

未入正文但需记录：

- Attack of the Astrals：Retromation 标题 “Slinging Spells Like a Gatling Gun | Attack of the Astrals”，链接 https://www.youtube.com/watch?v=YaVW_uJtqS4 ，oEmbed HTTP 200，RSS 观看次数 5067，说明含 Steam 页 https://store.steampowered.com/app/3991790/Attack_of_the_Astrals/ 。11-27、11-30 已报同一对象，今日只作去重记录。
- Surviving Mars: Relaunched Stream 5：quill18 标题 “EARTH SUCKS! Let's go to Mars! - Surviving Mars: Relaunched [All DLC] - Stream 5”，链接 https://www.youtube.com/watch?v=pXCH0mCfMKI ，oEmbed HTTP 200，RSS 观看次数 4594；说明写 Playing as Terraforming Initiative / Agronomist / Green Mars Coalition: Let's Make Mars Green Again!。11-17、11-24 已报同一对象，今日只作系列续集记录。
- PocketGamerbiz：标题 “How D2C adds value and builds relationships with players | Danhua Wu from Xsolla”，链接 https://www.youtube.com/watch?v=iDCQxLCkk8c ，按规则只作背景。

## 配置版本

- filter_rules.yaml version 0.2，SHA256 9280490b54f3200cddb0622ee3f7f224ed8ae03fadf66199a53e016f114fd4da
- sources.yaml version 0.4，SHA256 a11456c217cf618da96340d31d043fa99b4cb5d9efc83b2a4f9239b058806b09
- video_sources_v1.md SHA256 90ca42796139e86b9f5056e9bb5a5a1ea468b62799794a8bbf3af6d1417f41b0
- video_sources_scan_rules_v1.md SHA256 d27dc1f89cb6367827043f5158e038ccd2e0125974951c70aff476620252d58c
- FORMAT_v3.md SHA256 65d05f3329dc1f7658954b362a02b3b16328ff47b29e426ef292e1a6800c5731
- 上述 SHA 均在交件时对 /workspace/tasks/SLG_INTEL/config 与 FORMAT_v3.md 实算，与 inputs 副本一致。
