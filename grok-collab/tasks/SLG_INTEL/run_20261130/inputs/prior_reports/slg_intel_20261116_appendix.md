# SLG_INTEL 日报附录 · 2026-11-16

## 五维分数与分级

按 filter_rules.yaml v0.2：D1 有启发、D2 能拿来做、D3 有可看视频/试玩、D4 贴近课题、D5 海外语境；各 0–2。本轮 D5=1 表示英文海外频道或商店环境，并非已知海外投放成效。D3=2 的基础证据为 raw 留存的视频 oEmbed 成功，入选项再通过公开观看页确认；Steam 仅按已核商店页给 D3=1。所有分数属于编辑判断。

先检查启停与 reject，再做 topics：视频以 YouTube 单条内容命中 creator，Steam 页命中 creator；不把任意英文单词内的 ad/AI 子串当话题命中。S 要求合计 ≥8、D2=2 且 D3=2，A=6–7，B=4–5，C<4；无具体用法时无论合计多少都降 C。本轮日报候选按分级和具体用法排序，TopN 留 8 个 S 对象，其余符合条件者留附录。

| 对象 | 源 | D1 / D2 / D3 / D4 / D5；合计 | 级 | 是否进正文 | 是否视频原型 |
|---|---|---|---|---|---|
| [BALL x PIT](https://www.youtube.com/watch?v=qXcf1Mc2lsk) | video_prototype | 2 / 2 / 2 / 2 / 1；9 | S | 是；第 1 条 | 是（本阶段观看页已核） |
| [9 Kings](https://www.youtube.com/watch?v=NPoFTGtf7uo) | video_prototype | 2 / 2 / 2 / 2 / 1；9 | S | 是；第 2 条 | 是（本阶段观看页已核） |
| [King in the Mountain](https://www.youtube.com/watch?v=TKgmj13OwO4) | video_prototype | 2 / 2 / 2 / 2 / 1；9 | S | 是；第 3 条 | 是（本阶段观看页已核） |
| [All Army Attack](https://www.youtube.com/watch?v=f_f0r6O-_jg) | video_prototype | 2 / 2 / 2 / 2 / 1；9 | S | 是；第 4 条 | 是（本阶段观看页已核） |
| [Metalmercs](https://www.youtube.com/watch?v=5iLjGiOdTcA) | video_prototype | 2 / 2 / 2 / 2 / 1；9 | S | 是；第 5 条 | 是（本阶段观看页已核） |
| [Ironholm: Reign of the Isles](https://www.youtube.com/watch?v=V1u-EatWLCI) | video_prototype | 1 / 2 / 2 / 2 / 1；8 | S | 是；第 6 条 | 是（本阶段观看页已核） |
| [Crownfront](https://www.youtube.com/watch?v=_u7XLj7jxuA) | video_prototype | 1 / 2 / 2 / 2 / 1；8 | S | 是；第 7 条 | 是（本阶段观看页已核） |
| [Leaf Blower Co.](https://www.youtube.com/watch?v=cRdvxy4rDNo) | video_prototype | 1 / 2 / 2 / 2 / 1；8 | S | 是；第 8 条 | 是（本阶段观看页已核） |
| [Slay the Spire 2](https://www.youtube.com/watch?v=ftsjaEkROvU) | video_prototype | 1 / 2 / 2 / 1 / 1；7 | A | 否 | 候选；仅沿用阶段 A oEmbed 初核 |
| [Rise of Kingdoms](https://www.youtube.com/watch?v=enicZYCAJ0E) | video_prototype | 1 / 2 / 2 / 1 / 1；7 | A | 否 | 否 |
| [Once Human](https://www.youtube.com/watch?v=HJShi7lgMU4) | video_prototype | 1 / 2 / 2 / 1 / 1；7 | A | 否 | 候选；仅沿用阶段 A oEmbed 初核 |
| [Westlanders](https://www.youtube.com/watch?v=NeWJYJzSDRU) | video_prototype | 1 / 2 / 2 / 1 / 1；7 | A | 否 | 候选；仅沿用阶段 A oEmbed 初核 |
| [Temtem: Pioneers](https://www.youtube.com/watch?v=Jsu0oGRx1Xg) | video_prototype | 1 / 2 / 2 / 1 / 1；7 | A | 否 | 候选；仅沿用阶段 A oEmbed 初核 |
| [The Legend of California](https://www.youtube.com/watch?v=irSl-veaAe0) | video_prototype | 1 / 2 / 2 / 1 / 1；7 | A | 否 | 候选；仅沿用阶段 A oEmbed 初核 |
| [Descent of Lunaris](https://www.youtube.com/watch?v=zBtALH5Tlbk) | video_prototype | 1 / 2 / 2 / 1 / 1；7 | A | 否 | 候选；仅沿用阶段 A oEmbed 初核 |
| [Outcast Tales](https://www.youtube.com/watch?v=aDFjlwJuEm8) | video_prototype | 1 / 2 / 2 / 1 / 1；7 | A | 否 | 候选；仅沿用阶段 A oEmbed 初核 |
| [quill18 · Portugal 集数视频（对象未核实）](https://www.youtube.com/watch?v=ueOwisAJihw) | video_prototype | 0 / 0 / 2 / 0 / 1；3 | C | 否 | 否 |
| [Call of Dragons · 赛事](https://www.youtube.com/watch?v=jVlrq_GrmwE) | video_prototype | 0 / 0 / 2 / 1 / 1；4 | C | 否 | 否 |
| [The Looter](https://www.youtube.com/watch?v=dXc6X6cMUuk) | video_prototype | 1 / 0 / 2 / 1 / 1；5 | C | 否 | 否 |
| [Mage of Corruption](https://store.steampowered.com/app/4823460/) | steam_public | 1 / 2 / 1 / 1 / 1；6 | A | 否 | 否 |
| [Cycle of the First Dawn](https://store.steampowered.com/app/5408030/) | steam_public | 1 / 2 / 1 / 1 / 1；6 | A | 否 | 否 |
| [Crossroad Chaos](https://store.steampowered.com/app/4947690/) | steam_public | 1 / 2 / 1 / 2 / 1；7 | A | 否 | 否 |
| [Sepulcra](https://store.steampowered.com/app/4144630/) | steam_public | 1 / 2 / 1 / 1 / 1；6 | A | 否 | 否 |
| [MischkaSpace](https://store.steampowered.com/app/5523540/) | steam_public | 1 / 2 / 1 / 1 / 1；6 | A | 否 | 否 |
| [The Kings Last Hand](https://store.steampowered.com/app/4684960/) | steam_public | 1 / 2 / 1 / 2 / 1；7 | A | 否 | 否 |
| [BLOWHOLE](https://store.steampowered.com/app/5468610/) | steam_public | 1 / 2 / 1 / 1 / 1；6 | A | 否 | 否 |

### 行动门槛与聚簇去向

| 对象 | 硬筛话题 / 原始行号 | 具体用法或拒收理由 |
|---|---|---|
| BALL x PIT | creator（YouTube 频道/单条视频）；video_prototype JSONL:27 | 产品策划与创意策划画反弹清敌、资源入库、家园扩建的因果分镜。生产承接和融合反馈都有明确说明，优先。 |
| 9 Kings | creator（YouTube 频道/单条视频）；video_prototype JSONL:24,3 | 产品策划画建设选择、军队变化与战斗结果的纸面流程。城建与构筑可连接到成长反馈；两个频道合为同一产品。 |
| King in the Mountain | creator（YouTube 频道/单条视频）；video_prototype JSONL:15 | 创意策划与产品策划画矿石、工坊、装备和远征的物料动线。说明明确给出资源加工及远征链。 |
| All Army Attack | creator（YouTube 频道/单条视频）；video_prototype JSONL:25 | 创意策划画招募、队形扩张、迎敌的同机位对照。动植物组军与自动战斗提供具体题材钩子。 |
| Metalmercs | creator（YouTube 频道/单条视频）；video_prototype JSONL:20 | 产品策划与创意策划画任务、机甲出战、报酬兑现，另核整备承接。机甲任务回报能路由 NEO；整备属于我方改编。 |
| Ironholm: Reign of the Isles | creator（YouTube 频道/单条视频）；video_prototype JSONL:8 | 产品策划画进攻新区与回援要点的分支俯视布局。整军指挥、占区和增援有明确说明。 |
| Crownfront | creator（YouTube 频道/单条视频）；video_prototype JSONL:30,29 | 产品策划画建镇补给、选择方向、迷雾攻城的纸面关卡。补给与战场连接明确；赞助内容不当口碑证据。 |
| Leaf Blower Co. | creator（YouTube 频道/单条视频）；video_prototype JSONL:16 | 创意策划与素材制作画清理前后构图，升级覆盖差异待验证。清理与工具成长可迁到经营入口，未当作 SLG 产品。 |
| Slay the Spire 2 | creator（YouTube 频道/单条视频）；video_prototype JSONL:21,2,22,23 | 产品策划对照常规进入与 Blitz 直达战斗的流程草图，检查首轮决策。Blitz 与新角色合在同对象；标题不足以证明时长收益，留附录。 |
| Rise of Kingdoms | creator（YouTube 频道/单条视频）；video_prototype JSONL:6,5 | UX 试画机制、使用场景、搭配的统帅说明卡，再核技能原文。讲解与赛事聚簇，研究信息表达；不拿赛事计入正文原型。 |
| Once Human | creator（YouTube 频道/单条视频）；video_prototype JSONL:9,13 | 创意策划画怪物威胁轮廓与队伍目标的并排方案。两个频道同名预告合并；题材可迁移但暂不优先。 |
| Westlanders | creator（YouTube 频道/单条视频）；video_prototype JSONL:10 | 创意策划画西部聚落建设与外部威胁的同场景构图。保留生存建设的包装参考，具体机制待体验。 |
| Temtem: Pioneers | creator（YouTube 频道/单条视频）；video_prototype JSONL:11 | 产品策划画探索、采集制作与聚落需求的纸面任务图。基于生存制作说明提出研究动作，不能推断实际循环顺序。 |
| The Legend of California | creator（YouTube 频道/单条视频）；video_prototype JSONL:12 | 创意策划画家园自定义前后构图，检查是否能对应成长目标。家园包装可以迁移，承接证据少于入选项。 |
| Descent of Lunaris | creator（YouTube 频道/单条视频）；video_prototype JSONL:18 | 创意策划为 NEO 画废弃设施探索的目标与危险层次布局。机器人末日设施搜刮可作题材参照，未证实退出与奖励规则。 |
| Outcast Tales | creator（YouTube 频道/单条视频）；video_prototype JSONL:28 | 产品策划设计队友缺陷触发战术取舍的纸面关卡并走查。小队心理压力题材有迁移点，实际作用待核。 |
| quill18 · Portugal 集数视频（对象未核实） | creator（YouTube 频道/单条视频）；video_prototype JSONL:1 | 无具体用法，actionable_gate 未过。标题与频道通用简介不足以锁定可复用动作，行动门槛未过。 |
| Call of Dragons · 赛事 | creator（YouTube 频道/单条视频）；video_prototype JSONL:7 | 无具体用法，actionable_gate 未过。只有赛事介绍，未提取到可交办的具体玩法或素材用法，降 C。 |
| The Looter | creator（YouTube 频道/单条视频）；video_prototype JSONL:19 | 无具体用法，actionable_gate 未过。现有说明只有末日与不死生物背景，不能据标题自行补搜刮规则，降 C。 |
| Mage of Corruption | creator（Steam）；steam_public JSONL:1 | 产品策划画放置战斗与升级选择的反馈流程，腐化规则另核。预告发布时间未核实；只按可见商店页给 D3=1，留周报候选。 |
| Cycle of the First Dawn | creator（Steam）；steam_public JSONL:2 | 产品策划列出轮回前后保留与重置项，再用纸面任务验证解释是否清楚。预告发布时间未核实；只按可见商店页给 D3=1，留周报候选。 |
| Crossroad Chaos | creator（Steam）；steam_public JSONL:3 | 产品策划画交通灯调度与车辆等待的交互草图，检查错误反馈是否可读。预告发布时间未核实；只按可见商店页给 D3=1，留周报候选。 |
| Sepulcra | creator（Steam）；steam_public JSONL:4 | 产品策划核对连招与盟友组合，筛出可压缩到单次决策的搭配。预告发布时间未核实；只按可见商店页给 D3=1，留周报候选。 |
| MischkaSpace | creator（Steam）；steam_public JSONL:5 | 产品策划画回合经营与即时太空战斗之间的状态切换图。预告发布时间未核实；只按可见商店页给 D3=1，留周报候选。 |
| The Kings Last Hand | creator（Steam）；steam_public JSONL:6 | 产品策划画卡牌选项与守城结果的对应表，先验证选择可读性。预告发布时间未核实；只按可见商店页给 D3=1，留周报候选。 |
| BLOWHOLE | creator（Steam）；steam_public JSONL:7 | 创意策划画喷水清理前后对照，检查海豚题材与操作反馈是否一致。预告发布时间未核实；只按可见商店页给 D3=1，留周报候选。 |

同对象在 7 天设定下合并：9 Kings、Slay the Spire 2、Rise of Kingdoms、Once Human、Crownfront；不按频道或长短版拆占名额。与本包既有报告、候选表及去重清单做对象对照；本包未提供完整 7 天 seen 库，不声称覆盖缺失日期。

### 未进入评分的拒收记录

| 对象 | 原始记录与链接 | 规则与去向 |
|---|---|---|
| PocketGamerbiz 行业会谈 | video_prototype JSONL:4；[原视频](https://www.youtube.com/watch?v=eLqXZsptXdE) | 背景访谈没有本轮可复用玩法，不算视频原型；不凑数量。 |
| Man I Just Wanna Live | video_prototype JSONL:14；[原视频](https://www.youtube.com/watch?v=q_1GZGdFzm4) | 视觉恐怖冒险；本轮资料未提供与 SLG、休闲、放置、策略的具体迁移点。 |
| Tenebris Somnia | video_prototype JSONL:17；[原视频](https://www.youtube.com/watch?v=h79WUpaIAXs) | 恐怖游戏宣传；本轮只有氛围介绍，写不出具体可交办用法。 |
| DERELIKT | video_prototype JSONL:26；[原视频](https://www.youtube.com/watch?v=1niwZqECO3I) | 复古恐怖 FPS；本轮未建立可迁移点，按 reject 排除。 |

商店 JSONL 全部 29 条为更新/基线记录：纯版本日期变化或无新媒介用法，不以商店补丁作日报硬筛话题，统一移交周报与比较底稿；公开市场文章 4 条没有可复用视频/试玩，日报不评分。详见统计及周报附录，未用新增建议反向制造话题命中。

## 抓取统计

采集数直接取本轮 `work/fetch_summary.md` 及各源 `20261116.status.json` 的 count，并与 JSONL 非空行数核对；入报数按日报主引用原始记录计，拒收数为未过硬筛/行动门槛或仅宜周报的记录，附录储备与同对象并入另列。评分、记录计数、入选数为本地编辑判断或计算，不是外部业务指标。

| 源 | 采集数 | 入报数 | 拒收数 | 状态或去向 |
|---|---|---|---|---|
| video_prototype | 30 | 8 | 7 | 附录储备 8；同对象并入 7；采集状态部分成功，RSS 覆盖缺口见下一节 |
| creator_play | 0 | 0 | 0 | 未形成新结构化记录；公开 X、Bilibili、Reddit 的具体缺口见下一节 |
| store_public | 29 | 0 | 29 | 日报拒收；其中相对 11-13 变化 7 款转周报，其余作比较基线；iOS 未采成功 |
| steam_public | 7 | 0 | 0 | 留周报候选 7；页面及播放器元数据已抓，预告时间未核实 |
| sensortower_public | 4 | 0 | 4 | 日报拒收；韩国市场文章作周报背景，其余不作灵感或新原型 |
| ad_library_public | 0 | 0 | 0 | Google 落地页可开、检索未完成；Meta / TikTok 检索缺口 |
| x_public | 0 | 0 | 0 | 未采：账号清单待补 |
| industry_news | 0 | 0 | 0 | 未采：RSS 列表待补 |
| feishu_internal | 0 | 0 | 0 | 未采：飞书群未接入；只引已有 Jarvis 收件 |
| datalens_creative | 0 | 0 | 0 | 未采：登录态源 |
| sensortower_adclaw | 0 | 0 | 0 | 未采：登录态源 |
| xiaohongshu | 0 | 0 | 0 | 未采：登录态源 |
| agg | 0 | 0 | 0 | 未采：登录态源 |
| ux_insights | 0 | 0 | 0 | 未采：登录态源 |
| own_perf | 0 | 0 | 0 | 未采：登录态源 |
| steam_next_fest | 0 | 0 | 0 | 未采：仅活动预告页，开展前不作 Demo 日常源 |
| meta_ad_library | 0 | 0 | 0 | 未采：维持检索缺口 |
| tiktok_ad_library | 0 | 0 | 0 | 未采：维持检索缺口 |

本地合计：采集 70、日报主引 8、拒收日报 40、附录/周报储备 15、同对象并入 7，合计关系为 `70 = 8 + 40 + 15 + 7`。拒收日报不等于删除来源或否定周报价值。

阶段 A 视频原型候选数 29（`work/fetch_summary.md` 原值），另有行业背景会谈 1 条不计；按对象聚簇后为媒体候选 22 个（尚未扣除本轮 reject 与行动门槛淘汰），日报入选视频原型 8 个，均有本阶段公开观看页核验。Steam 与商店旧预告未计入新视频数量；没有用 X 文字、行业背景或赛事补足数量。

视频新内容窗口沿用 raw：严格晚于 `2026-11-13T07:24:00+08:00`，不晚于阶段 A 抓取时间；日常源近 90 天阈值为 `2026-08-18`。窗口与数量是抓取口径，不证明市场完整覆盖。

## 未采到的源

依据 `work/raw/*/20261116.status.json`、对应 `.error`、`inputs/video_sources_v1.md` 与 `inputs/jarvis_fyi_20261113.md`；下表只记录访问与覆盖状态，不评价未采内容。

| 源或对象 | 状态与原因 |
|---|---|
| github | 停用，未采；历史抓取内容也不纳入本轮条目。 |
| TapTap 安卓预约榜 | creators_disabled，停用，未采。 |
| Apk Gaming | creators_disabled，停用，未采。 |
| Deconstructor of Fun | creators_disabled，停用，未采；不计视频原型。 |
| Kingshot 视频频道 | RSS feed 为空；未取得视频条目，维持缺口。 |
| IGN | RSS 仅最近 15 条，最早条仍晚于窗口起点；周末较早内容覆盖不完整。 |
| GameTrailers | RSS 仅最近 15 条，最早条仍晚于窗口起点；周末较早内容覆盖不完整。 |
| 试玩广告 / SLG 买量素材合集频道 | 尚未核到可用主体；不编频道或链接。 |
| Century Games 公司频道 | 清单未核到可用公司主体；不采用同名占用频道。 |
| First Fun / 37GAMES / IGG / Evony / Last Z / War Day / Lordrush / Goodgame Studios 视频频道 | 清单未核到可用官方主体，维持缺口。 |
| CrazyLabs / Habby / Lion Studios 视频频道 | 未核到可用官方主体，维持缺口。 |
| Pocket Gamer 实玩频道 | 清单仍缺可用实玩向主体；行业会谈频道不能替代。 |
| TouchArcade / Homa / Voodoo / Lilith 公司 / Kwalee / FunPlus 公司 / Supersonic / Whiteout Survival 视频频道 | 已核 RSS 最近时间，但属于防重复、非日更来源；没有当作当日新视频供给。 |
| Age of Apes / Puzzles & Survival / Miniclip 视频频道 | 本轮最近更新早于近 90 天阈值，未作日常新片源；前两者不标已证实官方。 |
| creator_play · Reddit r/iosgaming | 未采：清单公开接口需 OAuth/换出口；本轮未登录。 |
| creator_play · Reddit r/AndroidGaming | 未采：清单公开接口需 OAuth/换出口；本轮未登录。 |
| creator_play · Pocket Gamer / X | 公开页未取得可核实发布时间和视频的帖子，未采成条目。 |
| creator_play · TouchArcade / X | 公开页未取得可核实发布时间和视频的帖子，未采成条目。 |
| creator_play · mobilegamer.biz / X | 公开页未取得可核实发布时间和视频的帖子，未采成条目。 |
| creator_play · Sensor Tower / X | 公开页未取得可核实发布时间和视频的帖子，未采成条目。 |
| creator_play · GameRefinery / X | 公开页未取得可核实发布时间和视频的帖子，未采成条目。 |
| Bilibili · SLG军师玖月 | 未采：公开接口 HTTP 412，未使用 Cookie。 |
| Bilibili · SLG伯约 | 未采：公开接口 code=-799，请求过于频繁，未使用 Cookie。 |
| store_public · App Store | 未采成功：首个公开请求 HTTP 429 后停止该域；未将历史 iOS 数据当今日抓取。 |
| store_public · Total Battle / Google Play | 未采：输入 GP 链接与包名待补。 |
| store_public · Puzzles & Survival / Google Play | 未采：输入 GP 链接与包名待补。 |
| steam_public 视频时间 | 页面与播放器元数据已抓；视频发布时间未公开，不能确认是窗口内新片。 |
| Steam Next Fest | 未采：目前只有 2027-02 预告页，开展前不当日常 Demo 列表。 |
| Google Ads Transparency | 落地页可开，检索未完成；未采到可引用广告条目。 |
| Meta Ad Library | 未采：检索缺口持续；没有写成已能抓。 |
| TikTok 广告库 | 未采：检索结果未读到；没有写成已能抓。 |
| x_public | 未采：独立账号清单待补。 |
| industry_news | 未采：RSS 列表待补。 |
| feishu_internal | 未采；飞书群未接入。周报只引用已提供的 Jarvis 转述。 |
| Datalens / datalens_creative | 未采：登录态源。 |
| adclaw Sensor Tower / sensortower_adclaw | 未采：登录态源。 |
| 小红书 / xiaohongshu | 未采：登录态源。 |
| AGG / agg | 未采：登录态源。 |
| UX Insights / ux_insights | 未采：登录态源；Jarvis 收件也说明 UX 站新内容未读，不能判断有无更新。 |
| own_perf | 未采：登录态源。 |
| 飞书周报 / KOA 双周报 / 新品监控 / 回本周报原文 | 原文链接未随包提供，链接待补；不重抓、不伪造直达链接。 |
| 造个英雄 | 链接待补；只保留收件中的内部参考状态，不算视频原型。 |

## 用到的 UX 理论清单条目

实际用到编号：1、4、8、9、11、13、14、15、16；6、10、12 已检查适用性与证据边界，其余未用原因如下。

| 编号 | 条目 | 使用情况与原因 |
|---|---|---|
| 1 | 用户任务理论 | 已用作设计假设：优先核对玩家首轮动作和得到的结果；尚未做玩家访谈。 |
| 2 | 玩家类型 | 未用；没有玩家行为样本，不推定 Bartle 类型。 |
| 3 | 动机模型 | 未用；没有问卷或行为证据，不给动机赋权。 |
| 4 | MDA | 已用作拆解假设：将招募、采集、加工等机制与拟议可见反馈分开，未证明体验效果。 |
| 5 | 核心循环拆解 | 未完整使用；只画候选因果链，缺少实际时长、日循环与付费点，不编完整循环。 |
| 6 | 下载估算有偏差 | 已检查；日报没有引用下载、收入估算或频道播放量，不用热度代替可用性。 |
| 7 | 评论数代理 | 未用；没有用评论量换算销量。 |
| 8 | 买量与自然量区分 | 已用作边界；没有同期投放证据，不认定自然爆款或素材胜出。 |
| 9 | 三角验证 | 已用作限制；9 Kings 有不同创作者材料，仍不足以证明机制收益；同预告转发和同商店自述不当独立效果验证。 |
| 10 | 先产品后素材 | 已检查；按本轮 v1.1 先收灵感，未验证产品留存或量级，因此只提出草图研究，不宣布可放量。 |
| 11 | 事实 / 假设 / 待验证 | 已用；原文事实、改编假设、核验缺口分栏；转述与 UX 已验证事实分开。 |
| 12 | 幸存者偏差 | 已检查；没有同类失败对照，不由创作者推荐、下载标题或单条预告推断成功率。 |
| 13 | 样本偏差 | 已用；公开频道、商店自述及转述非完整市场样本；Crownfront 明示赞助。 |
| 14 | 时间窗口 | 已用；新视频窗口与近 90 天源条件独立，商店按同平台、同地区基线比较，旧收件和补齐字段不冒充新增。 |
| 15 | 实机体验优先 | 已用作边界；未亲玩或逐帧审片，观看页可打开不等于玩法、时长或效果已证实。 |
| 16 | 可执行结论 | 已用；入选项给负责人和具体草图/走查任务，写不出用法的候选降 C。 |

## 原文摘录

### 【事实】

以下事实是“来源如此表述”和本机链接返回结果，不是亲玩后的机制结论。原文保留英文；说明中的推广措辞不作为效果证据。

| 日报条目 | 链接 | 机器核验时间 | 核验结果 |
|---|---|---|---|
| 1 | [BALL x PIT](https://www.youtube.com/watch?v=qXcf1Mc2lsk) | 2026-11-16T06:23:01+08:00 | HTTP 200；playabilityStatus=OK；videoId、标题与 raw 一致；未登录 |
| 2 | [9 Kings](https://www.youtube.com/watch?v=NPoFTGtf7uo) | 2026-11-16T06:23:16+08:00 | HTTP 200；playabilityStatus=OK；videoId、标题与 raw 一致；未登录 |
| 3 | [King in the Mountain](https://www.youtube.com/watch?v=TKgmj13OwO4) | 2026-11-16T06:23:17+08:00 | HTTP 200；playabilityStatus=OK；videoId、标题与 raw 一致；未登录 |
| 4 | [All Army Attack](https://www.youtube.com/watch?v=f_f0r6O-_jg) | 2026-11-16T06:23:18+08:00 | HTTP 200；playabilityStatus=OK；videoId、标题与 raw 一致；未登录 |
| 5 | [Metalmercs](https://www.youtube.com/watch?v=5iLjGiOdTcA) | 2026-11-16T06:23:19+08:00 | HTTP 200；playabilityStatus=OK；videoId、标题与 raw 一致；未登录 |
| 6 | [Ironholm: Reign of the Isles](https://www.youtube.com/watch?v=V1u-EatWLCI) | 2026-11-16T06:23:20+08:00 | HTTP 200；playabilityStatus=OK；videoId、标题与 raw 一致；未登录 |
| 7 | [Crownfront](https://www.youtube.com/watch?v=_u7XLj7jxuA) | 2026-11-16T06:23:21+08:00 | HTTP 200；playabilityStatus=OK；videoId、标题与 raw 一致；未登录 |
| 8 | [Leaf Blower Co.](https://www.youtube.com/watch?v=cRdvxy4rDNo) | 2026-11-16T06:23:23+08:00 | HTTP 200；playabilityStatus=OK；videoId、标题与 raw 一致；未登录 |

核验详单：`work/write_evidence/video_link_checks.json`；仅请求已存在的观看页，未下载视频。没有把 oEmbed 可读、页面有播放器与实际已观看混为一谈；本阶段入选链接进一步取得播放器可播放状态。

| JSONL 行号 / 频道 | 原文标题 / 采用的关键句 | 发布时间原值 | raw 证据 |
|---|---|---|---|
| 1 · [quill18](https://www.youtube.com/watch?v=ueOwisAJihw) | “Peasant Powered Portugal - 1.4 Rio Salado -  Ep 12” | 2026-11-15T21:27:45+08:00 | `work/raw/video_prototype/20261116/UCbx1TZgxfIauUZyPuBzEwZg.xml` |
| 2 · [quill18](https://www.youtube.com/watch?v=VymSoo82dVY) | “Trying the NEW class in Slay the Spire 2: The Fool!” | 2026-11-15T05:16:02+08:00 | `work/raw/video_prototype/20261116/UCbx1TZgxfIauUZyPuBzEwZg.xml` |
| 3 · [DasTactic](https://www.youtube.com/watch?v=wH87Snqz5Gs) | “9 Kings ~ Awesome Roguelike City Builder Autobattler” | 2026-11-14T15:43:29+08:00 | `work/raw/video_prototype/20261116/UCHJM-Vd74Egk1xvGp4BHWBA.xml` |
| 4 · [PocketGamerbiz](https://www.youtube.com/watch?v=eLqXZsptXdE) | “Nvidia scandal and the EU's Digital Fairness Act problem \| Week in Mobile Games podcast” | 2026-11-16T02:30:26+08:00 | `work/raw/video_prototype/20261116/UCIQ3KtupJCawXGMyTqpADXg.xml` |
| 5 · [Rise of Kingdoms](https://www.youtube.com/watch?v=1sWH-HJoCDk) | “SBER vs 45Q \| 2026 Grand Prix Finals” | 2026-11-16T01:44:44+08:00 | `work/raw/video_prototype/20261116/UC7fU_pfnhSBM1RkBz-pJoHA.xml` |
| 6 · [Rise of Kingdoms](https://www.youtube.com/watch?v=enicZYCAJ0E) | “Selim I Pre-Launch Intel: Mechanics, Pairings, and MORE! \| Commander Community Intel” | 2026-11-13T19:00:31+08:00 | `work/raw/video_prototype/20261116/UC7fU_pfnhSBM1RkBz-pJoHA.xml` |
| 7 · [Call of Dragons](https://www.youtube.com/watch?v=jVlrq_GrmwE) | “[NVR!] vs [RFF] \| 2026 ROWL S2 Final Round 1” | 2026-11-16T00:10:11+08:00 | `work/raw/video_prototype/20261116/UCMTqr8lzoTFO_NtPURyPThw.xml` |
| 8 · [IGN](https://www.youtube.com/watch?v=V1u-EatWLCI) | “Ironholm: Reign of the Isles - Official Early Access Trailer”<br>“Expand your kingdom, raise armies, and capture new regions while commanding entire forces instead of individual soldiers. Plan your expansion, reinforce key positions, and choose the right moment to strike.” | 2026-11-16T03:00:31+08:00 | `work/raw/video_prototype/20261116/UCKy1dAqELo0zrOtPkf0eTMw.xml` |
| 9 · [IGN](https://www.youtube.com/watch?v=HJShi7lgMU4) | “Once Human - Official Season 5: Dissonant Resonance Gameplay Trailer” | 2026-11-16T02:00:22+08:00 | `work/raw/video_prototype/20261116/UCKy1dAqELo0zrOtPkf0eTMw.xml` |
| 10 · [IGN](https://www.youtube.com/watch?v=NeWJYJzSDRU) | “Westlanders - Official Closed Playtest Gameplay Trailer” | 2026-11-15T22:00:06+08:00 | `work/raw/video_prototype/20261116/UCKy1dAqELo0zrOtPkf0eTMw.xml` |
| 11 · [IGN](https://www.youtube.com/watch?v=Jsu0oGRx1Xg) | “Temtem: Pioneers - Official Extended Announcement Trailer” | 2026-11-15T11:00:33+08:00 | `work/raw/video_prototype/20261116/UCKy1dAqELo0zrOtPkf0eTMw.xml` |
| 12 · [IGN](https://www.youtube.com/watch?v=irSl-veaAe0) | “The Legend of California - Official ‘Home Sweet Homestead’ Trailer” | 2026-11-15T07:00:06+08:00 | `work/raw/video_prototype/20261116/UCKy1dAqELo0zrOtPkf0eTMw.xml` |
| 13 · [GameTrailers](https://www.youtube.com/watch?v=iCC9fs5-3mE) | “Once Human - Official Season 5: Dissonant Resonance Gameplay Trailer” | 2026-11-16T02:00:20+08:00 | `work/raw/video_prototype/20261116/UCJx5KP-pCUmL9eZUv-mIcNw.xml` |
| 14 · [GameTrailers](https://www.youtube.com/watch?v=q_1GZGdFzm4) | “Man I Just Wanna Live - Official Announcement Trailer” | 2026-11-14T23:46:32+08:00 | `work/raw/video_prototype/20261116/UCJx5KP-pCUmL9eZUv-mIcNw.xml` |
| 15 · [GameTrailers](https://www.youtube.com/watch?v=TKgmj13OwO4) | “King in the Mountain - Official Launch Trailer”<br>“In King in the Mountain, you can't rebuild a fallen kingdom on gold alone. You need dwarves to mine it, workshops to process it, equipment to make the next expedition worthwhile, and a settlement that can keep it all running.” | 2026-11-14T07:43:27+08:00 | `work/raw/video_prototype/20261116/UCJx5KP-pCUmL9eZUv-mIcNw.xml` |
| 16 · [GameTrailers](https://www.youtube.com/watch?v=cRdvxy4rDNo) | “Leaf Blower Co. - Official Console Launch Trailer”<br>“Players will create a bustling business to clear leaves from yard to yard. Get new tools, acquire upgrades, and let the leaves fall where they may.” | 2026-11-14T06:25:55+08:00 | `work/raw/video_prototype/20261116/UCJx5KP-pCUmL9eZUv-mIcNw.xml` |
| 17 · [PC Gamer](https://www.youtube.com/watch?v=h79WUpaIAXs) | “Have you played spooky survival horror Tenebris Somnia yet?” | 2026-11-15T01:01:51+08:00 | `work/raw/video_prototype/20261116/UCgaPRP68bbyHnfkPhWWBrNw.xml` |
| 18 · [Splattercatgaming](https://www.youtube.com/watch?v=zBtALH5Tlbk) | “A Derelict Facility Scavenging Cyberpunk Dungeon Crawler RPG! - Descent of Lunaris” | 2026-11-16T03:22:01+08:00 | `work/raw/video_prototype/20261116/UC8nZUXCwCTffxthKLtOp6ng.xml` |
| 19 · [Splattercatgaming](https://www.youtube.com/watch?v=dXc6X6cMUuk) | “I've Been Waiting For This Post Apocalyptic Survival Game! - The Looter” | 2026-11-15T03:12:19+08:00 | `work/raw/video_prototype/20261116/UC8nZUXCwCTffxthKLtOp6ng.xml` |
| 20 · [Splattercatgaming](https://www.youtube.com/watch?v=5iLjGiOdTcA) | “I Am Super Amped About This New Mech Strategy RPG! - Metalmercs”<br>“Metalmercs gameplay with Splattercat! Let's Play Metalmercs and check out a game where you'll command a battalion of mechs as you do missions throughout the galaxy to make stacks of money.” | 2026-11-14T03:20:48+08:00 | `work/raw/video_prototype/20261116/UC8nZUXCwCTffxthKLtOp6ng.xml` |
| 21 · [Retromation](https://www.youtube.com/watch?v=ftsjaEkROvU) | “Brand New Blitz Mode Gets You Right to the Action \| Slay the Spire 2” | 2026-11-16T00:00:15+08:00 | `work/raw/video_prototype/20261116/UC4Xj6emHTXnKHUq8btUuN6A.xml` |
| 22 · [Retromation](https://www.youtube.com/watch?v=6nAcQSYGxgU) | “This Video Contains an Absurd Amount of "Wah" \| Slay the Spire 2” | 2026-11-15T00:00:07+08:00 | `work/raw/video_prototype/20261116/UC4Xj6emHTXnKHUq8btUuN6A.xml` |
| 23 · [Retromation](https://www.youtube.com/watch?v=AT8WibQpgvI) | “New Character, The Fool \| Slay the Spire 2” | 2026-11-14T00:00:04+08:00 | `work/raw/video_prototype/20261116/UC4Xj6emHTXnKHUq8btUuN6A.xml` |
| 24 · [Wanderbots](https://www.youtube.com/watch?v=NPoFTGtf7uo) | “Every Build Is Gloriously Busted - 9 Kings”<br>“A fast-paced roguelike kingdom builder. Grow your empire and fight massive battles against powerful rival kings.” | 2026-11-16T01:00:33+08:00 | `work/raw/video_prototype/20261116/UC2wac-sRkNMPSFEnaOHCL3g.xml` |
| 25 · [Wanderbots](https://www.youtube.com/watch?v=f_f0r6O-_jg) | “This Might Be The Best Army-Builder Roguelite I've Played So Far! - All Army Attack [Demo]”<br>“All Army Attack is a chaotic large-scale roguelike auto-battler. Unite animals and plants, build an army that spills off the screen, gamble it all with every battle, and fight your way toward a formidable cosmic threat!” | 2026-11-15T05:44:33+08:00 | `work/raw/video_prototype/20261116/UC2wac-sRkNMPSFEnaOHCL3g.xml` |
| 26 · [Wanderbots](https://www.youtube.com/watch?v=1niwZqECO3I) | “This PERFECTLY Captures 90's Era Sci-Fi Horror! - Derelikt” | 2026-11-14T03:57:43+08:00 | `work/raw/video_prototype/20261116/UC2wac-sRkNMPSFEnaOHCL3g.xml` |
| 27 · [Wanderbots](https://www.youtube.com/watch?v=qXcf1Mc2lsk) | “Discovering Every New Fusion To Become EVEN MORE BUSTED - BALL x PIT”<br>“BALL x PIT is a brick-breaking, ball-fusing, base-building survival roguelite. Batter hordes of enemies with ricocheting balls and gather the riches of the pit to expand your homestead, generate resources and recruit unique heroes.” | 2026-11-13T22:00:31+08:00 | `work/raw/video_prototype/20261116/UC2wac-sRkNMPSFEnaOHCL3g.xml` |
| 28 · [Nookrium](https://www.youtube.com/watch?v=aDFjlwJuEm8) | “Free Game! Turn Based Squad Strategy - Outcast Tales” | 2026-11-16T02:54:08+08:00 | `work/raw/video_prototype/20261116/UCwX8RD5ivBjTm1QHIv7fm_Q.xml` |
| 29 · [Nookrium](https://www.youtube.com/watch?v=4Ny-TtHtT1I) | “A Free Turn Based Strategy - Crownfront #turnbased #sponsored” | 2026-11-13T23:15:12+08:00 | `work/raw/video_prototype/20261116/UCwX8RD5ivBjTm1QHIv7fm_Q.xml` |
| 30 · [Nookrium](https://www.youtube.com/watch?v=_u7XLj7jxuA) | “Completely Free Medieval Turn Based Strategy - Crownfront”<br>“A free turn-based medieval strategy game on a chessboard. Build a town, feed your army and take enemy castles through the fog of war.” | 2026-11-13T23:02:36+08:00 | `work/raw/video_prototype/20261116/UCwX8RD5ivBjTm1QHIv7fm_Q.xml` |

Steam 评分依据为商店自述，预告发布时间未核实：

| 对象 | 原文简介 | raw 证据 |
|---|---|---|
| [Mage of Corruption](https://store.steampowered.com/app/4823460/) | “Fight. Upgrade. Corrupt. Become overwhelmingly powerful. Will you bend under the assault... or become the ultimate force of evil? No Microtransactions, No P2W, just pure idle fun.” | `work/raw/steam_public/20261116/app_4823460.json` |
| [Cycle of the First Dawn](https://store.steampowered.com/app/5408030/) | “A slow, story-rich xianxia idle RPG about cultivation, discovery, and reincarnation. Work, train, explore, and uncover new systems across repeated lives. Progress carries forward, the world changes, and each journey reveals more than the last.” | `work/raw/steam_public/20261116/app_5408030.json` |
| [Crossroad Chaos](https://store.steampowered.com/app/4947690/) | “Take control of this chaotic intersection in this fast-paced traffic management game. Manage traffic lights, impatient drivers, and increasingly chaotic intersections to get everyone through safely.” | `work/raw/steam_public/20261116/app_4947690.json` |
| [Sepulcra](https://store.steampowered.com/app/4144630/) | “Sepulcra is a unique combo-based dungeon crawler roguelike. Befriend unlikely allies and discover powerful combos to escape the Spiral. With a gorgeous, hand-drawn 2D look, explore this world of lost souls.” | `work/raw/steam_public/20261116/app_4144630.json` |
| [MischkaSpace](https://store.steampowered.com/app/5523540/) | “Lead your species from the Atomic Age to Transcendence: explore a random galaxy, colonize worlds, design ships, forge alliances and command real-time space battles – a turn-based 4X space strategy game.” | `work/raw/steam_public/20261116/app_5523540.json` |
| [The Kings Last Hand](https://store.steampowered.com/app/4684960/) | “The Kingdom is under siege. Gather powerful cards, and build unique defensive strategies to withstand increasingly deadly enemy assaults. Each defeat teaches a lesson. Each victory unlocks new possibilities.” | `work/raw/steam_public/20261116/app_4684960.json` |
| [BLOWHOLE](https://store.steampowered.com/app/5468610/) | “You're a dolphin. Your job: make everything sparkle by spitting high-pressure water. 1–6 players, seagulls with a grudge, crazy modifiers and absolutely zero professionalism.” | `work/raw/steam_public/20261116/app_5468610.json` |

### 【假设】

正文“关系”和“能怎么用”均为我方拟议用法，未执行制作或实验；项目路由不表示现有产品已承接。优先用布局、纸面流程和分镜检查动作、结果与成长的因果可读性；Metalmercs 报酬用于整备、Leaf Blower 工具升级覆盖差异，以及所提流程顺序均须另核，不能写成已观察到的规则。验证方法：负责人先对照原视频/实际产品确认规则，再用同一玩家任务走查草图，记录能否复述触发条件与结果。

### 【待验证】

未逐帧审片、未亲玩前期流程、未检验长期留存、成熟收入队列或投放表现；不从频道标题、赞助评价或播放数推断产品成功。Crownfront 的赞助标注来自原始说明。储备对象仅沿用阶段 A 的链接初核，没有冒称完成本阶段观看页复核；Steam 预告新旧、具体媒体可播放性与 Demo 运行状态待验证。完整 7 天跨日指纹覆盖缺口与未采源见前述章节。

## 配置版本

对 `inputs` 下原始字节用 Python `hashlib.sha256` 实算；以下全长小写 SHA256 均与 `BRIEF.md` 对应值一致。生效配置为 filter_rules.yaml version 0.2、sources.yaml version 0.4；版式中的旧配置引用不替代本轮 BRIEF。

| 文件 | 实际版本 | SHA256 |
|---|---|---|
| `inputs/filter_rules.yaml` | 0.2 | `9280490b54f3200cddb0622ee3f7f224ed8ae03fadf66199a53e016f114fd4da` |
| `inputs/sources.yaml` | 0.4 | `a11456c217cf618da96340d31d043fa99b4cb5d9efc83b2a4f9239b058806b09` |
| `inputs/video_sources_v1.md` | v1 | `90ca42796139e86b9f5056e9bb5a5a1ea468b62799794a8bbf3af6d1417f41b0` |
| `inputs/video_sources_scan_rules_v1.md` | v1 | `d27dc1f89cb6367827043f5158e038ccd2e0125974951c70aff476620252d58c` |
| `inputs/FORMAT_v3.md` | v3 | `65d05f3329dc1f7658954b362a02b3b16328ff47b29e426ef292e1a6800c5731` |
| `inputs/POSITIONING_v1.1.md` | v1.1 | `f19317bae8253bb3a85a686ddca79e2af65334447a8d58e643155f37f6b63013` |
| `inputs/jarvis_fyi_20261113.md` | 2026-11-13 收件 | `d1fe124126938d166a66b5fbf657ff0528ddcc6fb6a59d2c572e0eba263bd101` |
| `inputs/UX_theory_checklist.md` | v1 | `8111783d967ea742c1b66360eed760356e4394ec735c0f56bb100141acd58866` |
| `inputs/RULES_AGENTS_S6.md` | 本包 §6 快照（无独立版本号） | `dff825e548f7700cca7e81538afc3ee38fd7f2ed8645bcefd5d0fabd249e955b` |

本阶段生成时间：`2026-11-16T06:39:49+08:00`（执行机器时间）；hop=1，未转派。仅按指定输入与已抓 raw 成稿；外部轻量访问仅核验已存在的入选视频链接，未登录、未抓新候选、未下载视频、未发消息或上传。

