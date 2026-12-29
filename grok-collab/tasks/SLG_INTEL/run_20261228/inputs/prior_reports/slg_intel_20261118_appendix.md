# SLG_INTEL 2026-11-18 日报附录

阶段 B 由 UX 在 box 成稿（公司 PC 上 Codex 终端通道连续两次失败，见文末「成稿说明」）。筛选依据阶段 A 已抓 raw、`fetch_summary.md`，以及 11-17 未推送成稿；链接在成稿时用 YouTube oEmbed 再次核验，均为 HTTP 200。未下载视频，未做实机或逐帧核看。

## 五维分数与分级

按 `inputs/filter_rules.yaml` v0.2 执行。D1 有启发、D2 能拿来做、D3 有可看视频或试玩、D4 贴近课题、D5 海外语境，各为 0–2；分数是本轮编辑判断，不是来源发布的产品评级或经营数据。D5=1 仅表示英文海外频道或商店语境，未据此推断海外买量效果。

S=合计至少 8 且 D2=2、D3=2；A=6–7；B=4–5；C=低于 4，或 actionable_gate 未通过而直接降 C。D3 只表示链接可打开，不能单独证明可作视频原型。PocketGamerbiz 背景访谈、RoK 赛事祝贺片即使可开，也不计入原型数。

| 对象 | 源 | D1 / D2 / D3 / D4 / D5；合计 | 级 | 是否进正文 | 是否视频原型 |
|---|---|---|---|---|---|
| [Here Comes the Horde](https://www.youtube.com/watch?v=QJLO8fgcTIc) | video_prototype · Splattercatgaming | 2 / 2 / 2 / 2 / 1；9 | S | 是，正文 1 | 是，oEmbed 已核 |
| [Australia Did It](https://www.youtube.com/watch?v=4J0MiEHapXU) | video_prototype · GameTrailers（IGN 同片聚类） | 2 / 2 / 2 / 2 / 1；9 | S | 是，正文 2 | 是，oEmbed 已核 |
| [Ore Means More!](https://www.youtube.com/watch?v=M1iX4AY53n4) | video_prototype · GameTrailers | 2 / 2 / 2 / 2 / 1；9 | S | 是，正文 3 | 是，oEmbed 已核 |
| [Cash & Ammo: Card Battle CCG](https://www.youtube.com/watch?v=GiU4_UC5HKc) | video_prototype · SayGames | 1 / 2 / 2 / 1 / 1；7 | A | 是，正文 4 | 是，oEmbed 已核 |
| [Deep Rock Galactic: Survivor](https://www.youtube.com/watch?v=L1VYEiBmL98) | video_prototype · Wanderbots | 1 / 2 / 2 / 2 / 1；8 | S | 是，正文 5 | 是，oEmbed 已核 |
| [Topdeck Automat](https://www.youtube.com/watch?v=iQ_dP5uLMhw) | video_prototype · Wanderbots；11-17 未推送补入 | 2 / 2 / 2 / 2 / 1；9 | S | 是，正文 6 | 是，oEmbed 已核 |
| [Bannerlings](https://www.youtube.com/watch?v=QX69jucH1TE) | video_prototype · Retromation；11-17 未推送补入 | 1 / 2 / 2 / 2 / 1；8 | S | 是，正文 7 | 是，oEmbed 已核 |
| [Clicky Islands](https://www.youtube.com/watch?v=nddYrxjBNYE) | 11-17 已核预告 + 今日 oEmbed 复核 | 1 / 2 / 2 / 2 / 1；8 | S | 是，正文 8 | 是，oEmbed 已核 |
| [Dungeonbound](https://www.youtube.com/watch?v=kOMeDwrnw1I) | video_prototype · Wanderbots | 1 / 2 / 2 / 2 / 1；8 | S | 否，让位给 11-17 后新片 | 是，已核未入正文 |
| [Steam 自动战斗节合集](https://www.youtube.com/watch?v=5ZBH_sVLHZk) | video_prototype · Steam | 1 / 2 / 2 / 1 / 1；7 | A | 否，与 11-17 未推送稿重复且合集信息密度低于单作 | 是，已核未入正文 |
| [Order of Battle: World War II](https://www.youtube.com/watch?v=LKHGGVZzYLI) | video_prototype · Nookrium | 1 / 2 / 2 / 2 / 1；8 | S | 否，让位给 11-17 后新片 | 是，已核未入正文 |
| [Surviving Mars: Relaunched](https://www.youtube.com/watch?v=bncci92YznI) | video_prototype · quill18 | 1 / 2 / 2 / 1 / 1；7 | A | 否，与 11-17 未推送稿同一条 | 是，已核未入正文 |
| [Polyaris](https://www.youtube.com/watch?v=wU5jQZEFW6g) | video_prototype · GameTrailers | 1 / 1 / 2 / 1 / 1；6 | A | 否，北极生存制作表述较泛，用法不如前 8 条具体 | 是，已核未入正文 |
| [Cardaire: Eternal Aces](https://www.youtube.com/watch?v=GQVls0hHx1c) | video_prototype · Retromation | 1 / 1 / 2 / 1 / 1；6 | A | 否，说明偏首次试玩，题材匹配为空，未写出足够具体的用法 | 候选，未当正文原型凑数 |
| [November Steam Deals!](https://www.youtube.com/watch?v=aFplLdt7cUw) | video_prototype · Nookrium | 0 / 0 / 2 / 1 / 1；4 | C（gate 降级） | 否 | 否，折扣盘点，且点名 9 Kings（11-16 已用）等旧条 |
| [Embark 开发经历访谈](https://www.youtube.com/watch?v=6qvw1UoxEpE) | video_prototype · PocketGamerbiz | 0 / 0 / 2 / 0 / 1；3 | C | 否 | 否，背景访谈，不拿来凑原型 |
| [RoK 赛事祝贺片](https://www.youtube.com/watch?v=L-5vUlZkz9I) | video_prototype · Rise of Kingdoms | 0 / 0 / 2 / 1 / 1；4 | C（gate 降级） | 否 | 否，无玩法参考点 |
| [quill18 端游 4X 续集](https://www.youtube.com/watch?v=os1g_yCc2M8) | video_prototype · quill18 | 0 / 0 / 2 / 0 / 1；3 | C（gate 降级） | 否 | 否，题材匹配为空，未写用法 |
| [Dead by Daylight 展望](https://www.youtube.com/watch?v=I75rspK6oDY) | video_prototype · IGN | 0 / 0 / 2 / 0 / 1；3 | C | 否 | 否，综合频道生存恐怖更新，非本轮课题用法 |
| [Metal Gear Solid 合集预告](https://www.youtube.com/watch?v=XtlZ-bOe64M) | video_prototype · GameTrailers / IGN 同片 | 0 / 0 / 2 / 0 / 1；3 | C | 否 | 否 |
| [The Legend of California](https://www.youtube.com/watch?v=wWc-jZgd-7E) | video_prototype · IGN | 0 / 0 / 2 / 0 / 1；3 | C | 否 | 否，动作预告，用法不具体 |
| [Emptiness Sire](https://www.youtube.com/watch?v=h0rHYcHrtac) | video_prototype · GameTrailers | 0 / 0 / 2 / 1 / 1；4 | C（gate 降级） | 否 | 否，回合冒险预告信息不足 |

Australia Did It 的 IGN 链 [同名预告](https://www.youtube.com/watch?v=rKkgAag3BVg) 与 GameTrailers 链按同一作品聚簇，不拆条。Call of Dragons 一条 `g_nsTYI4Pbs` oEmbed 未确认可嵌入，未入库、未评分。

## 抓取统计

阶段 A 使用 11-17 已验证公开抓取脚本（日期与 90 天线已改为 20261118 / 2026-08-20），由公司 PC 管理员 Python 执行，EXIT_fetch 为 PASS。标准条目 70 条；视频主源窗口内 23 条，其中脚本标记的视频原型候选 21 条；正文入选 8 条，均为已核可打开的视频原型。商店 47 条记录、相对 11-16 同平台 GP 基线 10 款字段变化，全部留给周一周报，不进正文。

| 源 | 采集数 | 入报数 | 拒收或未用 | 状态或失败原因 |
|---|---:|---:|---:|---|
| video_prototype | 23 | 7（另 Clicky Islands 由 11-17 预告补入，合计正文 8） | 其余未入正文，见上表 | 部分成功。Deconstructor of Fun 停用不抓；Kingshot RSS 为空；Call of Dragons 一条验链失败 |
| creator_play | 0 | 0 | 0 | 缺口或未采，见下节 |
| store_public | 47 | 0 | 47（纯版本/日期变更留周报） | 部分成功；Total Battle、Puzzles & Survival 的 GP 包名待补 |
| steam_public | 0 | 0 | 0 | 未核到可独立入库的窗口内新视频 |
| sensortower_public | 0 | 0 | 0 | 今日非周一，未采周报榜单；公开博客无窗口内可看案例。汇总原文沿用了“周二不采”字样，今日实际为周三，口径相同 |
| ad_library_public | 0 | 0 | 0 | Google Ads Transparency 落地页可开、检索未完成；Meta / TikTok 维持缺口 |
| 其余停用或未采源 | 0 | 0 | 0 | 见「未采到的源」 |

视频原型候选（脚本口径 21） / 正文入选 8。数量达标，正文开头无须写数量缺口。

## 未采到的源

- Deconstructor of Fun、TapTap 安卓预约榜、Apk Gaming、github：停用不抓
- Kingshot：RSS 为空，标缺口
- creator_play 公开页：r/iosgaming 404、r/AndroidGaming 429；Pocket Gamer / TouchArcade / mobilegamer.biz / Sensor Tower / GameRefinery 公开页未取得含可靠发布时间与可验视频的帖子；SLG军师玖月、SLG伯约公开投稿接口风控 code=-799
- x_public：账号清单待补
- industry_news：RSS 列表待补
- feishu_internal：不重抓；inbox 仅供筛选补充，不改写飞书结论；飞书群未接入
- datalens_creative、sensortower（登录）、小红书、AGG、UX Insights、own_perf：登录态源未采
- steam_next_fest：开展前不当日常源（仅有 2027-02 预告页）
- Google Ads Transparency：落地页可开、检索未完成，标缺口
- Meta Ad Library、TikTok 广告库：维持缺口，不写成已能抓
- 试玩广告合集频道：仍缺，未扩造频道
- TouchArcade、Homa、Voodoo、Lilith 公司频道、Kwalee、FunPlus 公司频道、Supersonic、Whiteout Survival 官方：只做防重复核时，不指望供新片

## 用到的 UX 理论清单条目

来源为 `/workspace/theory/UX_theory_checklist.md` v1。实际用于成稿的是 **4、11、13、14、16**；编号只放附录。

| 编号 | 本轮处理 |
|---|---|
| 1 | 未用作玩家需求结论：没有访谈或玩家任务研究，正文只提改编用途 |
| 2 | 未用：没有足够证据判断玩家类型 |
| 3 | 未用：未完成动机模型标注，不把标题爽感词当玩家动机事实 |
| 4 | 使用：将组军、守车、增量掉落、卡牌占地盘、近战钩子等机制与可见动态相连；体验判断只作待验证假设 |
| 5 | 未完整使用：缺少实机过程与付费点证据，不编 30 秒 / 5 分钟 / 1 天循环 |
| 6 | 已核查、不适用：没有引用下载或收入估算 |
| 7 | 未用：没有以评论数估销量 |
| 8 | 未用：没有投放量与自然量拆分 |
| 9 | 已核查但未满足独立三角验证：预告说明、频道标题与商店文案可能同源；页面可开也不证明玩法有效。只支持“来源如此描述” |
| 10 | 未满足产品成效前提：按日报口径收灵感，不认定为已跑通或应放量的方向 |
| 11 | 使用：下节分列事实、假设、待验证；改编假设写出验证方法 |
| 12 | 已核查但未完成成败样本对照：不推断玩法成功率或趋势 |
| 13 | 使用：样本来自公开英文创作者与平台预告，偏内容创作与端游展示，不代表海外移动 SLG 用户总体 |
| 14 | 使用：窗口仍从 11-16 06:41 成功交件之后算；不把 11-17 未推送稿当成已发布去重；不把旧作新预告称为新品上线 |
| 15 | 未用作已完成验证：本轮没有亲玩前 30 分钟、录屏或逐帧核看 |
| 16 | 使用：正文每条都有具体产物、负责岗位和拍板字段，后续执行仍是建议 |

## 原文摘录

### 事实

- 阶段 A：17 个源已处理，EXIT_fetch `result=PASS`，本地时间 2026-11-18T07:34:29+08:00；视频窗口 `published_at > 2026-11-16T06:41:00+08:00`；近 90 天线为 2026-08-20。证据见 `evidence/run_20261118/EXIT_fetch.json`。
- 正文 8 条观看页在成稿时 YouTube oEmbed 均为 HTTP 200，返回标题与可嵌入 iframe，未下载视频。
- 《Here Comes the Horde》RSS 说明原文含 “slam massive armies into a wall of undead”，并给出 Steam `app/5066010`；发布时间 2026-11-18T03:32:10+08:00。
- 《Australia Did It》GameTrailers / IGN 预告说明写成 “bullet-hell train-based action roguelike”，并写 “turn-based battles to take on waves of enemies, defend the train, and deliver the cargo”；发布 2026-11-18T02:00:19+08:00（GameTrailers）与 02:00:36+08:00（IGN）。
- 《Ore Means More!》预告说明写成旋转镐采矿、矿石掉入 Plinko 熔炉、技能树强化镐子；发布 2026-11-18T04:38:33+08:00。
- SayGames 视频说明写成 “tactical squad battles”“deck builder mechanics with syndicate warfare”，并给出 `https://play.google.com/store/apps/details?id=com.prjcttwo`；发布 2026-11-17T21:20:54+08:00。本轮未打开该商店页核对页名。
- 《Deep Rock Galactic: Survivor》频道说明沿用 “single player survivor-like auto-shooter”；本片标题为 “Added PUNCHING And It's THE BEST”；发布 2026-11-17T22:00:23+08:00。
- Topdeck Automat、Bannerlings、Clicky Islands 的链接与 11-17 未推送正文相同，今日 oEmbed 仍为 200。Clicky Islands 未出现在今日 video_prototype jsonl（RSS 已滑出），不表示链接失效。
- 相对 11-16 GP 基线，10 款仅版本号和/或更新日期/更新说明变化：Kingshot、Age of Apes、Last Z: Survival Shooter、Last Asylum: Plague、Evony、Z Route: Redemption、Frontier War、Top Survivors、Last Human: Final Stand、Rush of Kings。未写入正文。
- 11-17 日报正文 sha256 `c151cc6f14c5ca284cd2ea622a2eea8d02579a92d399af0192a1d1c72575fc72` 已补回 `reports/`，但 11-17 例程当时未推送。

### 假设

- 《Here Comes the Horde》的组军在海量敌潮下能让观众看懂胜负原因；验证方法：固定机位分镜草案后，请未看过说明的人复述“因何获胜或失败”。
- 《Australia Did It》的守车/送货目标适合对照 NEO 铁路包装；验证方法：只依据预告画面能否画出目标先于战斗出现的镜头，不预先裁定是弹幕还是回合。
- 增量采矿的“掉落→熔炉→升级镐”能压成短视频钩子；验证方法：5–8 秒草案里逐步标反馈，看是否缺步。
- SayGames 该片展示的是可改编的卡牌占地盘链，且 `com.prjcttwo` 即该产品；验证方法：先打开商店页核对页名与预告，再决定是否进入素材库。

### 待验证

- 所有正文机制均来自标题、RSS/预告说明或 11-17 已抓摘要，不等于实机或逐帧核看。
- 《Australia Did It》说明中弹幕 roguelike 与回合制守车并写，实机模式未核。
- `com.prjcttwo` 商店页页名、开发者与预告是否一致，未打开页面。
- 《Deep Rock Galactic: Survivor》近战拳击是长期玩法还是版本活动，未核补丁说明。
- Call of Dragons `g_nsTYI4Pbs` 为何 oEmbed 失败，未用其他方法补链。
- 飞书 inbox 中的 Ashshot、Castaway Clash 等转述仍标未核实，未当视频原型，也未改写飞书结论。

## 配置版本

交件时用 Python 对任务卡目录下文件实算，全长小写：

- filter_rules.yaml version 0.2，SHA256 `9280490b54f3200cddb0622ee3f7f224ed8ae03fadf66199a53e016f114fd4da`
- sources.yaml version 0.4，SHA256 `a11456c217cf618da96340d31d043fa99b4cb5d9efc83b2a4f9239b058806b09`
- video_sources_v1.md SHA256 `90ca42796139e86b9f5056e9bb5a5a1ea468b62799794a8bbf3af6d1417f41b0`
- video_sources_scan_rules_v1.md SHA256 `d27dc1f89cb6367827043f5158e038ccd2e0125974951c70aff476620252d58c`
- FORMAT_v3.md SHA256 `65d05f3329dc1f7658954b362a02b3b16328ff47b29e426ef292e1a6800c5731`
- POSITIONING_v1.1.md SHA256 `f19317bae8253bb3a85a686ddca79e2af65334447a8d58e643155f37f6b63013`

本轮未改上述配置。定位采用 POSITIONING_v1.1；理论清单采用 UX_theory_checklist.md v1（SHA256 `8111783d967ea742c1b66360eed760356e4394ec735c0f56bb100141acd58866`）。

## 成稿说明

公司 PC Codex `gpt-6.1-sol max` 于 07:10、07:24 两次完成 HEADER，但终端 code-mode 通道报 `The service is currently unavailable / BrokenPipe`；第二次备用入口读文件可以，创建 `RD\\work` 与写 `EXIT_fetch.json` 返回 EPERM。阶段 A 改为在同一台公司 PC 上，用 11-17 已验证的公开抓取脚本（只改日期与 90 天线）由管理员 Python 跑完，07:34:29 EXIT_fetch PASS。阶段 B 因同一终端通道不可用，由 UX 在 box 按 FORMAT_v3 成稿，不伪称 Codex astra max 已写 EXIT_write。priority 未开。未登录、未发消息、未上传、未改 inputs 与既有 run。
