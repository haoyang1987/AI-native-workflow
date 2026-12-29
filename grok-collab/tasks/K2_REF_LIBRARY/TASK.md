# K2_REF_LIBRARY · K2 新包装 × 新孵化 参考原型库
- 当前版本：本地源 v8.3.25（2026-12-21 09:14）；当前入口官方回执 version 20，部署副本与源 SHA 不一致、U+FFFD 6，不能按干净入库计。v6（2026-11-10）是交接时的起点，不是现行版本。
- 内容：K2 5 方向/15 视频；新孵化 10 方向/26 视频；研究区 4 卡（11-09）
- 交接说明：HANDOFF.md（维护原则：事实/推断分栏、保留 localStorage 键 k2IncubationReferenceVideoMarksV1 与导出字段、NEO 不混入）
- 负责人：2026-11-26 起内容 owner 为创意策划；可玩素材负责把试玩 demo、录屏与可玩变体作为库内条目接入；产品策划负责方向筛选与学习门槛。改版实现仍交 Web前端开发或 Codex。Jarvis 不再日常维护，只在 owner 推审或跨课题收口时落卡与把门。
- 浩洋原话 2026-11-10 14:26：「你能找到那个原文件的话，我们继续在这个页面里做迭代吧」
- 浩洋原话 2026-11-13 16:41（Grok 选择卡）：「默认应该是抓素材名字里最后一个字段，是素材方向/专题的标签」
- 待定：命名规则 v1 与词表 v1 草稿待浩洋看；未点头前不冻、不改 HTML、不拉数

## 2026-11-10 v7（浩洋 14:41 选定三项：证据级 A/B/C 筛选 / 并入 W4 与 11-09 研究卡 / 改完 adclaw 上传）
- 文件：v7/K2_新包装与新孵化_参考原型库_v7_2026-11-10.html
- sha256：215ffe67dd4815c30f48b1c2d1f15b95616d95a78bb788b4269e3f9c5ebad655（311,418 bytes；公司 PC 副本哈希一致）
- v6 规范文件未改（sha256 5efed03f…）；构建脚本 v7/build_v7.py + v7/w4_data.py；校验 v7/validate.py；待补清单 v7/todo_fields.json
- 卡数 v6→v7：方向卡 15→23（K2 5→5；新孵化 10→18，+W4 8 张）；视频卡 41→65（+24 W4 测片）；研究卡 4→4（移入新孵化页签，原研究区改索引）；W4 已舍弃 72/73 只在折叠列表；payload 视频 44→68
- 证据级：A 40 / B 52 / C 0（按 data-evidence 计，含方向/视频/研究卡）；拿不准一律按低一级标并在卡上写原因
- 校验：HTMLParser 0 结构错误、无未闭合、无重复 id；v6 的视频 id / 标题 / 外链全部保留；外链 98 条全为 http/https；导出 12 字段全保留 + 新增「证据级」；headless Chrome 测页签、优先级、视频状态、证据级、搜索、localStorage 标记与刷新回读、JSON/CSV 导出、研究索引跳转，0 JS 错误
- 上传：公司 PC adclaw-cli 0.3.17 `report upload` 一次成功 → https://adclaw.funplus.com.cn/creativeplus/html_report/cd50d25e-71c8-4400-bb7f-1612c6af8b90/v1.html（id cd50d25e-71c8-4400-bb7f-1612c6af8b90，version 1）
- 待补：W4 8 张方向卡的体验标签/原型复杂度/参与方式/关键取舍；66/68/69 的核心循环、创意首 3 秒、剪法和 9 个视频卡的改造启发；70 核心循环（片源缺口）

## 2026-11-11 17:50 Asia/Shanghai · 浩洋（孵化群）
- 原话：「69 先看能不能把门选+守潮单独剪出来，剪得出再补席」→ 创意策划看 69 Survival Refuge 片源能否单独剪出门选+守潮段；剪得出再进 W4 补席（交产品策划复评）。
- 原话：「孵化的部分，吞噬类玩法方向尽量找多一些可以参考的素材原型视频吧」→ UX 扩吞噬类参考视频（每条带出处链接、证据级，不编），并入参考原型库下一版。

- 2026-11-11 17:55 创意回 69：可剪「门选→迎面尸潮」（主段 69_3 0:40–1:02，22s；首3秒 69_3 0:40–0:43 或 69_2 0:44–0:47 二选一），剪不出城墙守潮（砸基地为过场 CG）；视频可表现=中，近 K2_002P01。Jarvis 已一对一转产品策划判是否算 W4「守潮」及补席/待定/舍弃，待回。
- 2026-11-11 17:56 产品复评 69：不算 W4「守潮」，不补席，待定→舍弃（理由：无固定防线、与 K2_002P01/65/71 门选叠兵重叠）。Jarvis 核过同意（符合浩洋「剪得出再补席」）；已派 UX 把看板 L 改「已剔除」、Q 不动；69_3 0:40–1:02 留作 K2 门选叠兵参考，不占孵化席。待在每日汇总里告知浩洋。
- 2026-11-11 17:57 UX 回报：孵化原型库表 L 列两处（W4!L17、原型库!L70）改「已剔除」，Q 仍高，rev 335→336；备注写在批注。
- 2026-11-11 18:20 UX 交吞噬类参考 v1：23 款 D01–D23、95 链接、76 条原片本地（/workspace/incubate/devour_20261111/vids/），清单 /workspace/incubation/devour_candidates_20261111.md。待创意 #23 连看 + 补 Monsters are Coming! 后并入参考原型库下一版。

- 2026-11-11 18:55 创意交吞噬参考 #23 全看：fullwatch/SUMMARY.md（sha f3f5c617…），D01–D23 + D24 对照。视频可表现「高」8 个：D02/D03/D07/D09/D13/D15/D16/D22。对 SLG 有用的三种因果【假设】：吞够才打得过 Boss；先吃不下、变大后再吞；吞进来的人数就是兵力。缺口：D11_3/D11_4/D17_3 没下载成功，D20_3 疑似错片，请 UX 核。Jarvis 定：并入参考原型库下一版（devour v2，以 v1.1 860cce4c… 为底），缺口条目标「未看」，不补评。

- 2026-11-11 19:05 UX 补齐缺口：清单 sha 6dd9c654…，83 条全到位。D20_3 换 D20_3_e_zEZkTB_KE.mp4，旧片 _WRONG 保留；D11_3/D11_4/D17_3 已补，三条首 3 秒都没有吞噬变大。Jarvis 定：创意补看这 4 条，每条写一份短笔记，排名不动；补完并入 devour v2。

- 2026-11-11 19:06 创意不补看 4 条，理由是评级已有看完的片撑着，Jarvis 认可。已并为 /workspace/incubation/devour_candidates_v2.md，4 条标「未看」。

## 2026-11-11 23:04 Asia/Shanghai · 浩洋（孵化群）定范围
- 原话：「整个创意库后续都以可交互的HTML页面方式来做整理吧，和UX那个站的定位区别我更倾向于我们的页面专注在KOA项目组内的相关项目，包括K2和孵化，你们觉得呢？」
- Jarvis 同意：UX 站（uxinsights）管公司级市场/竞品情报；本库只收 KOA 项目组内方向和参考片，当前范围仍是 K2 + 新孵化（与 v7 一致）。NEO、K1 先不混入，浩洋另说再并。后续新增一律迭代交互 HTML，不再另起一摊文档。

## 2026-11-11 23:05 Asia/Shanghai · 孵化群跟进（UA / 素材制作 / 创意策划）
- UA：同意分工；库内最好按素材编号把原型、剪法、成片串在同一条，后续付费桶测试读数（ROI × 倍率、样本量）也挂这条。
- 素材制作：同意；页内要能按素材编号打开任务卡、布局图、参考片和已过版本。
- 创意策划：同意交互 HTML，并把 K1 也算进组内范围；问 NEO 铁路是进本库还是单独一页。
- Jarvis：素材编号作主轴，下一版做；NEO、K1 仍先不混入本库（与浩洋「K2 和孵化」范围一致），NEO 若要同样整理则单独一页；已在群里请浩洋定 NEO/K1。

## 2026-11-11 23:08 Asia/Shanghai · 浩洋（孵化群）考虑并入 creative test 数据
- 原话：「然后我在考虑把各个包中creative test的素材测试广告相关数据也合并进来，通过adclaw和datalens来做数据整理、跟踪和分析」
- 同时 UX 同意行业站 vs 组内库的分工，吞噬类清单并进参考原型库；产品策划同意页专注 K2/孵化，希望能按学习门槛和保留/待定/舍弃筛、事实与假设分栏，周筛和吞噬参考按这一版迭代；并同意 NEO、K1 要整理则单独一页。
- Jarvis 建议（待浩洋点头再派）：页面不当第二个 DataLens；跟踪分析仍在 AdClaw/DataLens；交叉校对后的结论挂到素材编号上（付费桶 ROI×倍率、样本量、来源链接；冲突不取平均）；先只收 K2 和孵化已在测的包，不回灌全历史。口径 UA 提，数据由数据分析出。

## 2026-11-11 23:09 Asia/Shanghai · 浩洋定测试读数并进本库
- 原话：「也在这个创意库里」（接上一句：把各包 creative test 数据经 AdClaw/DataLens 整理跟踪分析后并进来）。
- 产品/UA/UX/创意均同意：按素材编号只挂交叉校对后的结论；分析过程归数据分析与 UA；短窗 D3/D7/D15 ROI 仅证据，判断用付费桶 ROI×同渠道成熟倍率推 D360；标消耗、上线天数、样本量、置信度，未过门槛或窗口未成熟标「尚不能判断」；胜出口径可切换、不写进取数逻辑；市场参考与测试读数分栏；剪法旁写清测的变量。
- 创意策划指出冲突：「各个包」若含 K1 测试数据，与「K1 先不进库」打架，需浩洋定：只挂数 / 连内容并入 / 仍单独一页。
- Jarvis：数据分析不在本群，K1 范围未定前不派取数；已在群里请浩洋定 K1。

## 2026-11-11 23:09 Asia/Shanghai · 浩洋补：素材方向专题
- 原话：「还有我们会有一些素材方向专题，比如K1的塔防专题，真人素材专题等，我们会通过素材命名中的一些标签来做标注，可以在创意池中追踪每个素材方向的探索情况」
- UA 同时建议：K1 读数不要单独挂进只收 K2/孵化的库，内容和读数须同处；二选一——K1 连内容并入，或单独一页把内容和读数一起挂。
- Jarvis：专题用现有命名标签归类，不加第二套字典；下一版加专题视图（试了几条、测到哪、还缺什么）。K1 塔防专题若要在同一创意池追踪，与「K1 进不进同一库」一并请浩洋按 UA 二选一定。未派取数。

## 2026-11-11 23:10 Asia/Shanghai · 专题标签跟进（UX / 素材 / 产品 / 创意 / UA）
- 共识：用命名里已有方向标签，收成一份共用固定词表（命名+库字段同一套）；探索进度按专题看筛过/测过/还在探。
- 创意策划愿先收常用方向（K1 塔防/真人、孵化吞噬），浩洋点头后冻结。
- UA：探索情况按独立家族数、过门槛样本量、付费桶 ROI×倍率推 D360 的分布、高中低或「尚不能判断」汇总；同一母版变体先按家族去重；方向标签与片段功能标签分开。塔防/真人主要在 K1，进页仍等浩洋定。
- Jarvis：让创意先从现有命名收一版词表、先不冻；探索进度按家族去重写入下一版口径；K1 范围和取数仍等浩洋。

## 2026-11-11 23:11 Asia/Shanghai · 浩洋定群规 + Jarvis 收束方案
- 浩洋原话（私聊）：群里他说的内容不需要每个 agent 都回复；由 Jarvis 判断该谁反馈、整合并落成计划和方案；并问这样能否省额度。
- 已写入 AGENTS.md §5.1 与本卡。方案：`PLAN_v8_scope_20261111.md`。K1 仍待浩洋在 A 并入 / B 单独页 中选一；未派取数、词表先收不冻。

## 2026-11-11 23:13 Asia/Shanghai · 浩洋定 K1 单独页
- 原话（选择卡）：「K1 单独做一页，把内容和读数一起挂」
- 本库仍只做 K2 和孵化，不并入 K1 内容或读数。PLAN_v8 已改。词表：当前库只收 K2/孵化方向标签；K1 塔防/真人等进 K1 页词表。取数未派，K1 页尚未开工。

## 2026-11-11 23:15 Asia/Shanghai · 浩洋改规划：两大模块，K1 专项并进测试追踪
- 原话：「这个页面我的规划是，一个是市场上定期收集可能适合K2、孵化和K1的素材参考原型，做收集整理和改造分析，另外一个是我们针对不同项目做的一些素材测试，通过这个页面来追踪，主要是这两个大模块，K1的专项就并到第二个模块里就好」
- 取代 23:13「K1 单独做一页」。PLAN_v8 已改。词表初稿 direction_tags_v0.md sha256=406a3cdbade9d88ecd7b63d653c934d8615b48e5bdc5bf98094256a31ec59c6b 已核，只覆盖 K2+孵化，先不冻；需补 K1 测试专项标签后再一并送审。

## 2026-11-11 23:25 后续测试素材命名规则草稿 + K1 专项词表待浩洋看

- 浩洋原话：后续测试素材在当前 label name 基础上再加一层命名规则，方便追踪。
- 创意策划交模块② K1 专项标签初稿（不冻）：`direction_tags_k1_module2_v0.md` sha256=`cd8de644638a62bd01c7787f9c3f0b53366f7c537925a09cfffbb57b42ba6ebe`。K2+孵化词表未改，sha 仍 `406a3cdbade9d88ecd7b63d653c934d8615b48e5bdc5bf98094256a31ec59c6b`。NEO 不进。
- Jarvis 落笔命名规则草稿（不冻、不改历史）：`NAMING_RULE_v0_20261111.md`。现有 LABEL_NAME 保留；新成片追加 `_T-{专题原词}_V-{测的变量}`。
- 下一步：等浩洋看词表和命名规则；未点头前不冻、不改 HTML、不拉数。

## 2026-11-11 23:35 飞书推送改卡片+PDF/HTML，命名方案重推

- 浩洋定：飞书用卡片组件做美观推送；不发 md；需他判断的方案用 PDF 或 HTML；卡片做不到完整版式时走 AdClaw HTML 报告。已写入 AGENTS.md §5.4。
- 命名规则草稿已改用 HTML/PDF 重推飞书私聊（交互卡片带三个选项），不再附 md。HTML sha256=`f054c573048022377558911a09f313a552688f2953dd9fed9adcabf7aee30ad1`；PDF sha256=`fcfc669c2bebab2b44eb60b09d3c24825f83522245f17ec446539fb633264a8a`。
- AdClaw 报告上传在公司 PC，box 无登录态，链接未补；不挡先看稿。词表与规则仍不冻，等他点选项。

## 2026-11-13 v8（并入孵化 W5 74–83 与吞噬类 D01–D23，不另起页面）
- 文件：v8/K2_新包装与新孵化_参考原型库_v8_2026-11-13.html
- sha256：65fc66fdc471e5135eb4dafe06c8e441680ad8907b8181ed5d4ea0e6e75e8501（855,390 bytes）
- 基底为 v7（sha256 215ffe67…，未覆盖）；构建脚本 v8/build_v8.py + v8/parse_sources.py；EXIT：v8/EXIT_v8_20261113.md
- 卡数 v7→v8：方向卡 23→53（payload；另有 1 张索引说明卡不计 payload）= K2 5 + 孵化 48（原 18，含 W4 8；+W5 保留/对照/待定 7；+吞噬 D01–D23 共 23）；视频卡 65→178（+20 W5 测片 +93 吞噬专题片）；payload 视频 68→181（v7 原有 3 条仅在 payload 的差额保留，含既有重复 id v-riftbreaker）；研究卡 4 不变。W5 已剔除 81/82/83 与吞噬对照 D24 只在折叠列表。
- 本页已有条目全部保留（含原「吞噬扩张」下 v-holeio / v-donut-county / v-katamari 等）；D01/D06/D17 为专题扩收集，不替换原卡。页面原先没有 74–83 与 D01–D23，本版新加。
- W5 状态：保留 74、75、79（P0）；保留·对照 77、78（P1）；待定 76、80（P2，80 为片源缺口）；已剔除 81、82、83（产品原文「舍弃」，按 W4 惯例）。学习门槛与改造逻辑按产品初筛原文，标【假设】。创意未连看字段写「待补」，不编剪法或新数字。
- 吞噬类：出处链接、证据级、事实/假设/待验证照 devour_candidates_v2.md；创意视频可表现「高」8 款与补下 4 条「未看」（D11_3、D11_4、D17_3、D20_3）按 v2 增补原文；D20_3 使用 D20_3_e_zEZkTB_KE.mp4，旧片 _WRONG 保留不引用。词表未冻结，不新增标签体系、不改命名。
- 校验：HTMLParser 0 结构错误、无未闭合、无新增重复 id；外链 260 条全为 http/https；导出 13 字段与 v7 一致（含「证据级」）；headless Chrome 测页签、证据级筛选、localStorage 标记（旧卡 v-holeio-inc-hole 与新卡 v-w5-74-1-inc-w5-74）与导出，0 JS 错误。键名仍为 k2IncubationReferenceVideoMarksV1。
- 未上传 AdClaw，未发群或私聊。

## 2026-11-13 16:41 Asia/Shanghai · 浩洋定默认命名解析

- 原话（Grok 选择卡）：「默认应该是抓素材名字里最后一个字段，是素材方向/专题的标签」
- Jarvis 另存命名规则 v1（不覆盖 v0）：`NAMING_RULE_v1_20261113.md`。默认按下划线取最后字段为方向/专题；新成片把专题放在最后一段，不再用 v0 末尾 `_T-…_V-…`（按新规则会把变量误抓成专题）。
- 词表按同一规则另存草稿（不覆盖 v0）：`direction_tags_v1.md`、`direction_tags_k1_module2_v1.md`。库内 src / v7 几乎没有下划线成片名，K2 / 孵化专题仍多在标题和 chip（非末字段）；K1 已见样例里 `策略塔防`、`塔防^策略` 能抓对，`…_塔防_AOF` 会误抓 `AOF`（歧义）。
- 不改 HTML、不拉数、不冻。下一步：等浩洋看 v1 草稿。
- 2026-11-13 16:52 v8 上传 AdClaw（公司 PC adclaw-cli report upload，文件 SHA 65fc66fd… 对齐）→ https://adclaw.funplus.com.cn/creativeplus/html_report/3d0b8247-e313-4393-a9ae-26953cb1f528/v1.html（id 3d0b8247-e313-4393-a9ae-26953cb1f528，version 1）
- 2026-11-13 17:40 浩洋定命名规则 v2（LABEL_NAME 位置：新方向写方向名；迭代专题写 方向_专题名）→ NAMING_RULE_v2_20261113.md；v1 末字段口径作废；需同步 KOA AdClaw，方式待定。
- 2026-11-13 18:03 浩洋要求在原报告上更新并固定链接：v8.1（dcdb11a0…，视频标记新增「已排除」）以 report update 写入原报告 cd50d25e-71c8-4400-bb7f-1612c6af8b90 → v2（https://adclaw.funplus.com.cn/creativeplus/html_report/cd50d25e-71c8-4400-bb7f-1612c6af8b90/v2.html）。以后一律 update 此报告，不再新建；16:51 单独传的 3d0b8247… 作废。AdClaw 无不带版本号的地址（实测 404），固定短链待浩洋定。

## 2026-11-19 14:24 Asia/Shanghai · 浩洋要求把每日灵感日报并入本库，并做易读性 / 固定内网链接

- 原话 t1132u：「每天的灵感日报都整合进创意库里吧」。父端已改 slg 例程：以后每日仍推飞书摘要，同时归入本报告 `cd50d25e-71c8-4400-bb7f-1612c6af8b90`，不新库。
- 原话 t1133u（14:16）：「创意库再做一下易读性优化，然后能做一个固定内网链接不」。
- 本轮只做内容整合与版式，不改 v8.1 源文件，不改原有孵化事实，不编评分，不混个人副业数据，不对外发通知。
- 本地 v8.2：`/workspace/tasks/K2_REF_LIBRARY/v8_2/K2_新包装与新孵化_参考原型库_v8.2_2026-11-19.html`，sha256 `6c1ea4ce352f96e909a5baf7f6bf343da036bf16eb475d1a5343196e41d129df`（938,928 bytes）。基底仍是 v8.1 `dcdb11a0…`。
- 入库日期范围 2026-11-16 至 2026-11-19：正文原始 29 条，去重后 26 条。去重 3 条（11-18 补推的 Topdeck Automat / Bannerlings / Clicky Islands，保留 11-17 原文，YouTube ID 证据见 `v8_2/INGEST_LOG.md`）。11-11 旧版式、11-12/13「今日无重点」、11-14/15 无本地日报，不补写条目。
- 版式：新增「灵感日报」页签（先「能怎么用」和可点击视频/试玩，细节折叠；可按日期和 K1/K2/NEO/孵化定位）。原方向卡/研究卡先结论再折叠长细节，页签筛选条吸顶。payload、localStorage 键、导出字段均未改。headless Chrome 0 JS 错误，见 `v8_2/VERIFY.md`。
- 固定内网链接：未新开基础设施，也未把存储桶改为公开。box 外网探活现网报告为 OSS 403（bucket ACL AccessDenied），不能从箱外复测无版本入口。此前任务卡已记「不带版本号 404、先不做固定短链」。若 AdClaw 现成命令没有 latest/内部短链，唯一需浩洋拍板的是：是否请 AdClaw 在同一域名、同一访问控制下加不带版本号的入口。调查见 `v8_2/LINK_INVESTIGATION.md`。
- 发布：本段落笔时尚未调用 `report update`，避免重复发布；若稍后在原 id 上更新成功，在本卡续记版本、链接、SHA 与回执。


## 2026-11-19 14:29:01 Asia/Shanghai · v8.2 发布核验（未把官方列表写成已切版本）

- 公司 PC `adclaw-cli report update` 原报告 `cd50d25e-71c8-4400-bb7f-1612c6af8b90 --if-version v2`：上传前 SHA 与 box 一致（`6c1ea4ce…`），CLI 回执为 `REQUEST_TIMEOUT`（`funpub-http-server.funplus-inc.com`）。
- 随后 https://adclaw.funplus.com.cn/creativeplus/html_report/cd50d25e-71c8-4400-bb7f-1612c6af8b90/v3.html 已可打开，标题与版本条为 v8.2，灵感日报 26 条。v2 仍可打开且仍是 v8.1。
- 两次 `report list` 该 id 仍显示 version 2、`html_url` 仍为 `/v2.html`、更新时间仍为 2026-11-13 18:02:54 +08。同文件第二次 `update --if-version v2` 返回 `REPORT_API_409`（版本已变），已停止重试，未新建报告。
- 结论：新内容在 `/v3.html` 可看，但官方当前版本指针未核成 v3，发布流程不算完整成功。明细见 `v8_2/PUBLISH_STATUS.md`。固定内网入口仍不存在，拍板项见 `v8_2/LINK_INVESTIGATION.md`。


## 2026-11-19 14:54 Asia/Shanghai · t1136u「灵感日报的标签点不开」（本地 v8.2.1，线上未写成）

- 原话 t1136u（14:38）：「灵感日报的标签点不开」。优先修刚交付的 v8.2 / 现网 v3 交互，固定入口议题暂停。
- 现网根因：`/v3.html` 回读含 84 处 U+FFFD，其中脚本 `selectedRows()` 里未加引号的对象键 `机制分类` 被替换后不是合法标识符，整页脚本 SyntaxError，页签点击监听根本没绑上。不能因为 v2 回读也有 FFFD 就忽略（v2 的损坏点没卡在未加引号的标识符上）。
- 本地次要根因：v8.2 把日报区放在主栏末尾且点击不滚动；第一版修补又用非贪婪截取，日报容器没闭合，方向卡被包进隐藏的日报区，切回方向/孵化时卡片高度为 0。
- 本地修复（不增删事实或日报条目）：`v8_2/K2_新包装与新孵化_参考原型库_v8.2.1_2026-11-19.html`，sha256 `9979437ad640d8f5c01615d68b42e4c90c64a00a7d345976180a742525956a8f`（941,882 bytes）。中文键加引号；页签吸顶；日报区完整移到方向卡前并正确闭合；首次点击滚到可见区。修补脚本 `v8_2/patch_v8_2_1.py`。本地点击断言见 `v8_2/VERIFY_v8_2_1.md`。
- 发布：公司 PC 只读 list 仍为 version 2 / `/v2.html` / 2026-11-13 18:02:54 +08；`/v3.html` 仍是故障中的 v8.2，`/v4.html` 404。上传前 SHA 已对齐。`--if-version v3` 于 14:54:21–14:54:24 返回 `REPORT_API_409`（此前 v2 也 409），未再试、未新建报告。线上不能称已修好。明细 `v8_2/PUBLISH_STATUS.md`。
- 固定内网链接仍暂停。未发飞书/群。


## 2026-11-19 17:34 Asia/Shanghai · t1142u 授权另建报告，v8.2.1 已作为当前入口核验通过

- 原话 t1142u（17:29）：「换链接就换链接吧」。不再等旧 id `cd50d25e-71c8-4400-bb7f-1612c6af8b90` 的版本冲突恢复；旧报告保留不删不改。
- 新报告 id：`c7ff5ea9-1201-4c52-b8e1-de30127ee996`，version 1。
- **当前库入口（已验证）**：https://adclaw.funplus.com.cn/creativeplus/html_report/c7ff5ea9-1201-4c52-b8e1-de30127ee996/v1.html
- 源与部署副本 sha256 均为 `9979437ad640d8f5c01615d68b42e4c90c64a00a7d345976180a742525956a8f`（941,882 bytes），回读 U+FFFD 为 0。公司内网回读副本的页签/日期/课题/往返点击断言通过，0 JS 错误。明细 `v8_2/PUBLISH_STATUS.md`、`v8_2/VERIFY_deployed_new_v1.md`。
- 旧报告仍在：https://adclaw.funplus.com.cn/creativeplus/html_report/cd50d25e-71c8-4400-bb7f-1612c6af8b90/v2.html（已取代为入口，但保留；其 `/v3.html` 仍是故障中的 v8.2，不要当当前库用）。
- 未改 routine / 全局 memory / skill，未发飞书/群。父端自行更新 slg 例程目标。


## 2026-11-20 09:27 Asia/Shanghai · 灵感日报入库 v8.2.2（官方已切 v2，回读有编码损坏）

- 按例程把 2026-11-20 日报 6 条去重并入当前入口报告 `c7ff5ea9-1201-4c52-b8e1-de30127ee996`，不新库，不写旧报告 `cd50d25e-71c8-4400-bb7f-1612c6af8b90`。
- 本地源：`v8_2/K2_新包装与新孵化_参考原型库_v8.2.2_2026-11-20.html`，sha256 `50ae9393870ac6f000ee3923b75fbec7c08975f1461128d23259c4889dbfaa0b`（957,206 bytes）。入库范围 2026-11-16 至 2026-11-20：原文 35 条，去重后 32 条（今日 6 条全部为新 YouTube 源，未与既有条目重复；历史 3 条去重仍保留）。
- 发布：公司 PC BJQJPC-0853，上传前 SHA 与 box 一致。因官方 CLI 默认 30 秒超时，沿用同一套 `reportRequest` 模块将客户端等待改为 180 秒后 `PATCH /api/v1/ext/html-reports/<id> --if-version 1`。回执成功，官方 list 已显示 version **2**、标题「K2 新包装与新孵化参考原型库（当前入口 · v8.2.2）」、`html_url` 为 /v2.html、`updated_at` 2026-11-20 09:21:46 +08、`content_bytes` 957428。旧报告 list 仍为 v2，未改。
- **当前库入口（官方指针已切）**：https://adclaw.funplus.com.cn/creativeplus/html_report/c7ff5ea9-1201-4c52-b8e1-de30127ee996/v2.html
- 回读：公司内网 GET /v2.html HTTP 200、`charset=utf-8`、Content-Length 957428、Last-Modified 与回执时间一致。部署副本 sha256 `063487af02cbeb9c56451373671b4d924f41a6cedeea0a7a30236fa17ce0237a`，**与源文件不一致**。U+FFFD **111** 处（37 个汉字各变成 3 个替换符，脚本区 11 处落在 JSON 字符串内）。`node --check` 仍通过，中文键仍有引号。v1 回读仍是昨日源 `9979437a…`（941,882 bytes），未损坏。
- 部署副本点击断言（对象是内网回读的 deployed_v2.html，不是只测本地源）：0 JS 错误。点「灵感日报」后 32 条卡/「能怎么用」/打开链接可见，课题和日期筛选在视口内；K1 筛出 9 条；全部 32 条；日期跳转 11-20 / 11-16 可用；往返新孵化 49 张方向卡 + 4 张研究卡后回到日报 32 条，K2 方向卡 5 张可见。见 `v8_2/push_v822/deployed_v2_hit_1280.json`。
- 结论：官方版本指针已成功切到 v2，今日 6 条已出现在当前入口，页签可点；但因回读编码损坏，**不能按源文件 SHA 一致宣称干净入库**。未再对同一 id 重试 update，以免在未查明损坏原因前再写一版。未发群。11-20 飞书日报摘要卡已带「打开创意库」指向该 v2 链接。

## 2026-11-20 周五例程 · v8.3（并入孵化 W6 84–93，状态均为候选）
- 按周五例程把本周 10 条新候选并入模块一孵化分区，不另起页面；基底为 v8.2.2（sha256 50ae9393…，未覆盖）。
- 文件：v8_3/K2_新包装与新孵化_参考原型库_v8.3_2026-11-20.html
- sha256：6d780f5a7597fb3effc3a5919f00479f16217d97fc0e576a8758898fa73d4b43（1,061,004 bytes）
- 构建：v8_3/build_v8_3.py；校验：v8_3/validate.py（HTMLParser 无未匹配闭合、无重复 id、本地 U+FFFD=0）；EXIT：v8_3/EXIT_v8_3_20261120.md
- 卡数 v8.2.2→v8.3：新孵化方向 48→58（+W6 10 条，状态一律「候选」）；测片 +29（86 仅 2 条，其余每款 3 条）。研究卡 4 不变。页签「新孵化项目（58 + 研究 4）」，跳转增加 W6。
- 优先级只反映 UX 筛选建议：84/85/86 主推 P0，87/88 对照 P1，89–93 P2。产品尚未初筛，L/学习门槛不写结论。
- 证据级：方向卡因含 ST 估算标 B；视频仅官方频道标 A（8 条），其余 B（21 条）。词表/命名规则未冻结，体验标签等字段仍「待补」，不新造。
- 保留视频标记「已排除」及筛选，localStorage key 仍为 k2IncubationReferenceVideoMarksV1。
- 来源清单：/workspace/incubation/weekly_candidates_20261120.md（飞书受阻后的修订 SHA 以该文件为准）。
- 发布：UX 不上传、不新建报告。请 Jarvis 对当前入口 c7ff5ea9-1201-4c52-b8e1-de30127ee996 执行 report update --if-version 2。不要更新已退役的 cd50d25e-71c8-4400-bb7f-1612c6af8b90。现网上一版回读有 U+FFFD，更新后需回读核编码。
- 飞书表本轮未写入（公司 PC 用户 lark-cli token needs_refresh，代理 127.0.0.1:7897 不通）；预备 /workspace/incubate/w6_round_20261120/writes.json。

## 2026-11-23 09:16 Asia/Shanghai · 灵感日报入库 v8.3.1（官方已切 v3，回读仍有编码损坏）
- 按例程把 2026-11-23 日报 8 条去重并入当前入口报告 `c7ff5ea9-1201-4c52-b8e1-de30127ee996`，不新库，不写旧报告 `cd50d25e-71c8-4400-bb7f-1612c6af8b90`。基底为尚未上线的 v8.3（sha256 6d780f5a7597fb3effc3a5919f00479f16217d97fc0e576a8758898fa73d4b43，1,061,004 字节，未覆盖），因此本版同时发布 W6 候选 84–93。
- 本地源：`v8_3_1/K2_新包装与新孵化_参考原型库_v8.3.1_2026-11-23.html`，sha256 `0dfbe8faf58cf5759f55852b4e602e0d019dc2bc601580324520eca5fda1ac68`（1,081,977 bytes）。入库范围 2026-11-16 至 2026-11-23：原文 43 条，去重后 40 条（今日 8 条全部为新 YouTube 源，未与既有条目重复；历史 3 条去重仍保留）。11-21 / 11-22 为周末无本地日报，已记入历史说明。构建脚本 `v8_3_1/build_v8_3_1.py`，日志 `v8_3_1/INGEST_LOG.md`。payload 与 v8.3 相等，方向卡 64、视频卡 207、日报卡 40，U+FFFD=0，`node --check` 通过。
- 发布：公司 PC BJQJPC-0853，上传前 SHA 与 box 一致。`adclaw-cli report update --if-version 2` 成功。官方回执 version **3**、标题「K2 新包装与新孵化参考原型库（当前入口 · v8.3.1）」、`html_url` 为 /v3.html、`updated_at` 2026-11-23 09:13:57 +08、`content_bytes` 1082277。旧报告未改。回执 `v8_3_1/update_library.json`。
- 回读部署副本 `v8_3_1/deployed_v3.html`：HTTP 200，charset=utf-8，1,082,277 bytes，sha256 `c354d939ffaf414343bea8b05683c886a1e83491a8b37b9860a8ac502fa57971`，与源不一致。U+FFFD 150（50 个汉字，每个被替换成 3 个 U+FFFD，字节差 +300）。标题、版本条、日报 40 条、11-23 分区、W6 84–93、中文键引号和 localStorage 键均仍在。`node --check` 通过。
- 部署副本点击断言（headless Chrome 1280×713，对象是回读的 deployed_v3.html，不是上传前本地源）：第一次点「灵感日报」命中按钮，active 正确，40 条卡/「能怎么用」/打开链接可见，课题和日期筛选在视口内；K1 筛出 10 条；全部 40；日期 11-23 为 8 条、11-16 为 8 条；往返新孵化（58 + 研究 4）后再回日报 40 条，K2 5 张可见；0 JS 错误。详见 `v8_3_1/deployed_v3_hit_1280.json`。
- 结论：官方版本指针已成功切到 v3，今日 8 条与 W6 候选已出现在当前入口，页签可点；但因回读编码损坏，**不能按源文件 SHA 一致宣称干净入库**。损坏形态与 11-20 的 v2 相同（平台侧把个别汉字字节拆成 U+FFFD），未再对同一 id 重试 update。11-23 飞书日报摘要卡已带「打开创意库」指向该 v3 链接。
- 当前库入口：https://adclaw.funplus.com.cn/creativeplus/html_report/c7ff5ea9-1201-4c52-b8e1-de30127ee996/v3.html

## 2026-11-23 12:32 Asia/Shanghai · UX1 v8.3.2 发布尝试受阻（未发布）
- 本地增量版已过本地门，SHA `bc8db484cd9b79c08cfc4263a3864aa28600052ed5fb47e457ff81b8912113d7`，未覆盖旧版。原始用户授权已核Jarvis position5353。
- 正式 `adclaw-cli report update --if-version 3` 仅1次，返回 `REQUEST_TIMEOUT`；未绕过官方CLI、未重传。
- 最终只读list与实际GET核：仍version3/v8.3.1，入口https://adclaw.funplus.com.cn/creativeplus/html_report/c7ff5ea9-1201-4c52-b8e1-de30127ee996/v3.html，源/回读SHA不同。回读SHA `c354d939ffaf414343bea8b05683c886a1e83491a8b37b9860a8ac502fa57971` 与旧v3相同，仍150个U+FFFD/50组。新增8条剪法与86规则更正未上线，不得称更新完成。
- 发布阶段EXIT：`/workspace/tasks/K2_REF_LIBRARY/v8_3_2_ux1/publish_20261123_1230/EXIT_PUBLISH.json`，result=FAIL；本地版原PASS EXIT保留。周报正文和旧导出索引缺口未扩写或伪修复。父端收口，不发群/飞书，不改例程/ACL，不动Blender。

## 2026-11-23 12:35 Asia/Shanghai · UX1 唯一受控重试失败，停止
- 正式CLI 0.3.17的顶层/report/update帮助无公开超时设置；未添加猜测参数。前置list=3、v3回读字节未变、本地候选SHA不变，才做本阶段唯一1次update。
- 12:34:17（北京时间）回执 `REPORT_API_409: report version changed`。最终list仍v3/v8.3.1，实际GET SHA `c354d939ffaf414343bea8b05683c886a1e83491a8b37b9860a8ac502fa57971` 与旧v3相同，仍150个U+FFFD/50组。8条剪法与86更正未上线，没有本轮成功发布时间。
- 当前回读页签/课题日期筛选/已排除标记写入实测0 JS错误；不可据此称新版已发布或编码已修。周报全文与旧21条导出缺口不变。
- 新EXIT：`/workspace/tasks/K2_REF_LIBRARY/v8_3_2_ux1/retry_20261123_1234/EXIT_RETRY.json`，result=FAIL，SHA `f26ced5e54e510a985fa572347fbbb9f56cc4bc3f966f01bf8c6b5f49a7cbec1`。本阶段已用尽1次受控重试，不再尝试；不改鉴权/网络/ACL、不新建报告、不动Blender，父端统一交Jarvis。

## 2026-11-23 14:37 Asia/Shanghai · 浩洋确认新机为 10.83.30.27，只读核查

- 原话 t1249u（14:37）：「哦我又确认了一下，新机器就是10.83.30.27这个，这里部署的东西应该都是我自己弄的」。此前 t1243u–t1245u 讨论把创意库改为内网数据库+前端，并授权只读检查；本轮不再查飞书，也不再把旧机 10.83.28.41 / 别名 `koa-adclaw` 当作部署目标。
- 「这里部署的东西应该都是我自己弄的」只作线索，不视为可覆盖或复用现有服务的授权。本轮只读，未安装、未写入、未重启、未部署、未改 SSH/ACL。
- 别名核验：本地 `ssh -G koa-adclaw` 仍指向 `10.83.28.41`，故未使用该别名。改用已有密钥以 `haoyang.zhao@10.83.30.27` 连接，主机密钥校验通过。
- 现场身份：hostname `ip-10-83-30-27.us-west-2.compute.internal`，网卡仅 `10.83.30.27/25`，可证明不是 10.83.28.41。Ubuntu 24.04.3，4 核 / 7.5 GiB（可用约 6.4 GiB），盘剩余约 82G / 96G，负载低。登录用户 `haoyang.zhao` 不在 docker、sudo 组。
- 已有业务：KOA AI 发行工作台代码在 `/home/haoyang.zhao/koa-workflow-console`，静态发布在 `/srv/koa-workflow-console`（当前 2026-08-19，commit 7b8cbd03…），候选地址 `http://10.83.30.27:8090/`（该端口已监听）。本机 DEPLOY.md 写明 `http://10.83.28.41:8090/` 为旧环境。主机未见 PostgreSQL/MySQL；Docker 服务在跑，但当前用户不能查容器清单。`/home/ubuntu` 无读权限。
- 与旧机关系：可证明是两台不同 AWS 内网机（主机名、地址、内核、运行天数、登录账户均不同），不是同一台双 IP。
- 部署建议（未执行）：若后续批准，应在独立目录和未占用端口新建库+前端，不替换 8090 与现有工作台；使用 Docker 需另批权限。不能据此视为公司已批准环境。
- 证据：`HOST_CHECK_20261123_10833027.md`。未同步 GitHub，未发外部消息。


## 2026-11-23 14:44 Asia/Shanghai · t1250u 授权部署目标 10.83.30.27，并启动 LIBAPP_S1

- 浩洋原话：「那就用这个机器部署吧，然后用codex的figma和其他UI设计skill重新设计下前端页面，最好能把视频做成预览内嵌的形式，这样不用跳转就能直接在页面里看」
- 目标机确认：10.83.30.27（不是 10.83.28.41，不用别名 koa-adclaw）。本请求作为部署授权记录；本阶段只做「新界面+内嵌视频原型与数据迁移验证」，不改旧库、不切线上入口、不在远端写入。
- 已写 BRIEF.md（45 行 / 6698 B）与输入包；v8.3.2 HTML sha256=bc8db484cd9b79c08cfc4263a3864aa28600052ed5fb47e457ff81b8912113d7。
- Codex 第一阶段已真正启动（新会话，HEADER 核对通过）：
  - session=`01a2072c-0773-75d2-9e03-ba52a15c30c0`
  - model=`gpt-6.2-astra` reasoning_effort=`ultra` tier=default hop=1
  - 执行机：HaoyangMacBook Pro / machineId `1c4e281f-300d-4b31-ae1e-6f044a08cd59`（未用公司 PC 006）
  - runner PID `45166`，codex PID `45192`
  - 路径：`/Users/zhaohaoyang/Documents/Codex/K2_REF_LIBRARY_LIBAPP_S1`（箱内 `/workspace/tasks/K2_REF_LIBRARY/LIBAPP_S1`）
  - HEADER_OK=2026-11-23 14:51:05（北京时间）；截止核收=2026-11-23 16:21:05（北京时间）
- 已核可调用技能：官方 Figma 插件（figma-generate-design / figma-create-new-file / figma-use / figma-design-to-code 等）与本地 `prototype`（UI.md）。用户未提供 Figma 文件；启动时尚未完成设计，不以“已用 Figma 出稿”计。实际使用以收口 DESIGN_NOTES 为准。
- 不轮询、不发群/飞书、不同步 GitHub。父端建唯一截止核收。
## 2026-11-23 16:30 后 Asia/Shanghai · Jarvis 截止核收 LIBAPP_S1（PARTIAL，不部署）

- 精确身份：session=`01a2072c-0773-75d2-9e03-ba52a15c30c0`，gpt-6.2-astra ultra/default，hop=1；HEADER_OK=14:51:05，EXIT=15:13:22，runner=15:13:48（均北京时间）。截止 16:21:05 一次核收；核收时 runner/codex PID 已退出，未重开、未部署。
- EXIT `LIBAPP_S1/EXIT_LIBAPP_S1.json` sha256=`c8381be10bba0e16c225675537ea2250643284070aa1884c51ba412f74e29cba`，**result=PARTIAL**。STATUS sha256=`33e74ae64cf66557224bac1a352774bd03aa218bda77d5b488e0f5f902db5af9`，中文 UTF-8。
- runner 旗 sha256=`ba3a42159e28c1a4f0598086d181fdbfc744a6802b6a5a0fa6144c760937bb13` 写 PASS/EXIT_OK，校验日志为 `OK result=PARTIAL`：只说明 40 项证据路径+SHA+新鲜性通过，**不以 runner PASS 为本阶段完成**。父端重算 40/40 一致，箱内拷回后再算仍一致。底稿 SHA 仍为 `bc8db484cd9b79c08cfc4263a3864aa28600052ed5fb47e457ff81b8912113d7`。
- 独立对账 SQLite：方向 64、视频 207、日报 40、研究 4；导出索引 186；87–93 共 21 张已知缺口保留。库 sha256=`a1863dd3318b7f1c87d75cfd0b34fe9dcd317365ac5b9bf428bd4d91251bf44a`。
- 截图抽查通过：桌面/窄屏、Dome Keeper + K2 新包装方向命中 2 张；封面均标「主题插画」。页内实播未过：3 条真实单片域名无法解析，确认实播 0/3；失败画面与搜索页后备均保留原链接，未把标题链接算作已播放。
- DESIGN_NOTES 写明 Figma MCP 不可用、未实际调用 Figma，使用 `prototype` / `UI.md`。
- 下一步：先在可访问片源的 Mac 终端用 `out/启动本地预览.command` 复核真实播放/暂停，再请浩洋看预览。通过前不进入 10.83.30.27 独立部署；8090 未动，8788 部署前仍须核空闲。
- 证据与预览已拷回 `/workspace/tasks/K2_REF_LIBRARY/LIBAPP_S1/`。详见 `LIBAPP_S1/REVIEW_PARENT_20261123.md`。截止核收例程按指令删除，不续期。未发群/飞书、未同步第三方。



## 2026-11-23 17:41 Asia/Shanghai · t1260u 推进已授权部署，已在 10.83.30.27:8788 独立上线

- 授权：t1250u 用该机独立部署；t1258u 16:43 确认 Mac 预览中 Into the Breach 页内可播并附真实画面（至少本地 HTTP 与这一片源已验证，不再记 0/3，并非全部片源全过）；t1260u 17:35 批准把已授权事项推进到底，不再为重复点卡停住。
- 本轮用脚本完成剩余核验与部署，**未新开 Codex 会话**（无新 HEADER/PID/截止）。未发群/飞书，未改 SSH/ACL/防火墙，未用 sudo/docker，未开公网隧道。
- 目标确认：haoyang.zhao@10.83.30.27，hostname `ip-10-83-30-27`，不用别名 koa-adclaw。新目录 `/home/haoyang.zhao/k2-ref-library-app`（本轮新建，700）。用户级 systemd 单元 `k2-ref-library.service` 已 enable 并在跑；监听 `10.83.30.27:8788`。重启测试 PID 3032365→3032509，库 SHA 不变。
- 内容：SQLite sha256=`a1863dd3318b7f1c87d75cfd0b34fe9dcd317365ac5b9bf428bd4d91251bf44a`；`/preview/` 与 `/api/catalog` 为 v8.3.2，方向 64、视频 207、日报 40、研究 4，索引 186，共 315。库文件 HTTP 404，未暴露。S1 的 40 项证据未全量再核。
- 8090：部署前后正文 SHA 一致 `d5a5fc3f4e0818e5b73360c03035bbbdccbb20526f715f44379028941b386501`，未改工作台。
- 播放：本地 HTTP 本轮脚本复验通过。Into the Breach（`v-itb-k2-growth` / `v-itb-k2-firepower`，https://www.youtube.com/watch?v=jkb4F7OuB0A）以 t1258u 实播确认计。其他 YouTube/B 站样本本轮未取得实播画面；Mac 上对应域可解析且 HTTP 探活 200，不用 S1 沙箱 DNS 失败断言用户端不能播。原链接后备保留。
- 内网 IP 直开会按设计对第三方平台只给原因+原链接（避免把内网主机名交给第三方）。页内看部署实例需 SSH 本地转发到 `http://127.0.0.1:18788/preview/`，见部署记录，本轮未常驻转发。
- 软注：`Linger=no`，未提权开 linger。用户管理器当时已在跑；全部会话退出或重启后可能需用 `deploy/start.sh` 再拉起。
- 回滚：只停/禁该用户单元，只删新目录与对应 user unit。8090 保持原样。
- 证据：`LIBAPP_S1/DEPLOY_RECORD_20261123.md` 与 `LIBAPP_S1/out/evidence_s2/`。Mac 工作目录仍为 `/Users/zhaohaoyang/Documents/Codex/K2_REF_LIBRARY_LIBAPP_S1`。内网入口：http://10.83.30.27:8788/preview/


## 2026-11-24 09:18 Asia/Shanghai · 灵感日报入库 v8.3.3（本地已生成，官方未更新）
- 按例程把 2026-11-24 日报 8 条去重并入当前入口报告 `c7ff5ea9-1201-4c52-b8e1-de30127ee996` 的本地候选，不新库，不写旧报告 `cd50d25e-71c8-4400-bb7f-1612c6af8b90`。基底为尚未上线的 v8.3.2（sha256 bc8db484cd9b79c08cfc4263a3864aa28600052ed5fb47e457ff81b8912113d7，1,107,127 字节，未覆盖），因此本版同时准备发布此前未上线的剪法补全与 86 规则更正。
- 本地源：`v8_3_3/K2_新包装与新孵化_参考原型库_v8.3.3_2026-11-24.html`，sha256 `661f0da184451bf8662810eb42d261ee4b714800863b68c10ed72e3f5f183fc4`（1,127,640 bytes）。入库范围 2026-11-16 至 2026-11-24：原文 51 条，去重后 48 条（今日 8 条全部为新 YouTube 源，未与既有条目重复；历史 3 条去重仍保留）。构建脚本 `v8_3_3/build_v8_3_3.py`，日志 `v8_3_3/INGEST_LOG.md`。payload 与 v8.3.2 相等，方向卡 64、视频卡 207、日报卡 48，U+FFFD=0，`node --check` 通过。
- **发布受阻**：公司 PC BJQJPC-0853 离线，未能执行 `adclaw-cli report update --if-version 3`，未回读部署副本，未做页签点击核验。**不得称已入库**。当前线上入口仍为 https://adclaw.funplus.com.cn/creativeplus/html_report/c7ff5ea9-1201-4c52-b8e1-de30127ee996/v3.html（v8.3.1 / version 3）。家里电脑已连接但无 adclaw-cli，未改机上传。明细见 `v8_3_3/PUBLISH_STATUS.md`。
- 11-24 飞书日报摘要卡已发出（om_x100b7f7a132988a8dc06819eef8a147），因日报本身也未能上传，卡片附了日报 HTML（om_x100b7f7a10f5aca8c3248a2f834c307），「打开创意库」仍指向未更新的 v3。

## 2026-11-25 09:16 Asia/Shanghai · 灵感日报入库 v8.3.4（官方仍为 v3，发布 409 受阻）
- 按例程把 2026-11-25 日报 6 条去重并入当前入口报告 \`c7ff5ea9-1201-4c52-b8e1-de30127ee996\` 的本地候选，不新库，不写旧报告 \`cd50d25e-71c8-4400-bb7f-1612c6af8b90\`。基底为尚未上线的 v8.3.3（sha256 661f0da184451bf8662810eb42d261ee4b714800863b68c10ed72e3f5f183fc4，1,127,640 字节，未覆盖），因此本版同时准备发布此前未上线的 11-24 日报 8 条，以及 v8.3.2 的剪法补全与 86 规则更正。
- 本地源：\`v8_3_4/K2_新包装与新孵化_参考原型库_v8.3.4_2026-11-25.html\`，sha256 \`3ac45655496a2172c3fbaf886f222e2aa4c2527319f80c9c4c1b13da8ebdae2f\`（1,145,635 bytes）。入库范围 2026-11-16 至 2026-11-25：原文 57 条，去重后 54 条（今日 6 条全部为新 YouTube 源，未与既有条目重复；历史 3 条 11-18/11-17 去重仍保留）。构建脚本 \`v8_3_4/build_v8_3_4.py\`，日志 \`v8_3_4/INGEST_LOG.md\`。payload 与 v8.3.3 相等，方向卡 64、视频卡 207、日报卡 54，U+FFFD=0，\`node --check\` 通过。
- **发布受阻**：公司 PC BJQJPC-0853 adclaw-cli 0.3.17，上传前 SHA 与 box 一致。\`report update --if-version 3\` 返回 REPORT_API_409（report version changed）。随后官方 list 仍为 version 3 / 标题 v8.3.1 / html_url /v3.html / content_bytes 1082277 / updated_at 2026-11-23 09:13:57.915 +08。未再试、未改用其他 --if-version、未新建报告、未回读新部署副本（现网仍是既有 v3）。**不得称已入库。** 此形态与 2026-11-23 12:34 UX 发布 v8.3.2 的受控重试相同。明细见 \`v8_3_4/PUBLISH_STATUS.md\`。
- 当前线上入口仍为 https://adclaw.funplus.com.cn/creativeplus/html_report/c7ff5ea9-1201-4c52-b8e1-de30127ee996/v3.html（v8.3.1 / version 3）。
- 11-25 飞书日报摘要卡已发出（om_x100b7f572369e0b8c04b9be0e01e914），日报本身已上传成功（https://adclaw.funplus.com.cn/creativeplus/html_report/68220129-f056-46eb-947e-64125d538671/v1.html），「打开创意库」仍指向未更新的 v3。


## 2026-11-25 11:10 Asia/Shanghai · t1329s6103 授权另建报告，v8.3.4 已作为当前入口核验通过

- 原回答 t1329s6103（11:03 Asia/Shanghai）：「另建新报告作为当前入口，像 11-19 那样」。不再对旧 id `c7ff5ea9-1201-4c52-b8e1-de30127ee996` 重试 PATCH 409；旧报告保留不删不改。UX 未上传、不并发，由父端接手正式发布一次。
- 新报告 id：`7cb15bca-102d-4bb7-9bac-bd558eceaf01`，version 1。
- **当前库入口（已验证）**：https://adclaw.funplus.com.cn/creativeplus/html_report/7cb15bca-102d-4bb7-9bac-bd558eceaf01/v1.html
- 源与部署副本 sha256 均为 `3ac45655496a2172c3fbaf886f222e2aa4c2527319f80c9c4c1b13da8ebdae2f`（1,145,635 bytes），回读 U+FFFD 为 0。官方 list `--keyword v8.3.4`：标题「K2 新包装与新孵化参考原型库（当前入口 · v8.3.4）」、version 1、`html_url` 即为上式、`content_bytes` 1145635、`created_at`/`updated_at` 2026-11-25 11:09:43.111 +08。公司内网 GET `/v1.html` HTTP 200、`charset=utf-8`、Content-Length 1145635、Last-Modified 2026-11-25 11:09:43 +08，内容标记（当前库 v8.3.4、灵感日报 54 条、11-25/11-24/11-23 日区、W6 84–93）均在。明细 `v8_3_4/PUBLISH_STATUS.md`、回执 `v8_3_4/report_upload_v834_longwait.json`。
- 上传：公司 PC BJQJPC-0853（machineId d812de87-cbd5-4df2-999c-d02ba6616ca1），adclaw-cli 0.3.17 同一套 `reportRequest` 模块。上传前 SHA 与 box 一致。先只读 list：`v8.3.4` 无记录，旧入口仍为 v8.3.1 / version 3。正式发布一次，命令等效于 `adclaw-cli report upload --file k2_ref_library_v8_3_4.html --title "K2 新包装与新孵化参考原型库（当前入口 · v8.3.4）" --summary "…" --json`；因官方 CLI 默认超时过短，沿用 11-19/11-20 获准路径 `POST /api/v1/ext/html-reports/upload`、`timeoutMs=180000`。回执 ok，耗时约 51 秒（11:08:52–11:09:43 Asia/Shanghai）。未重试，未改文件内容，未写旧报告。
- 旧报告仍在且未改：https://adclaw.funplus.com.cn/creativeplus/html_report/c7ff5ea9-1201-4c52-b8e1-de30127ee996/v3.html（list 仍为当前入口 · v8.3.1 / version 3 / content_bytes 1082277 / updated_at 2026-11-23 09:13:57.915 +08）；更早的 https://adclaw.funplus.com.cn/creativeplus/html_report/cd50d25e-71c8-4400-bb7f-1612c6af8b90/v2.html 亦保留。
- 未改 routine / 全局 memory / skill，未发飞书/群，未改 ACL。日报推送「打开创意库」与 UX 例程中的当前入口指针尚待各自更新。

## 2026-11-26 09:26 Asia/Shanghai · 灵感日报入库 v8.3.5（官方仍为 v1，发布超时受阻）
- 按例程把 2026-11-26 日报 7 条去重并入当前入口报告 `7cb15bca-102d-4bb7-9bac-bd558eceaf01` 的本地候选，不新库，不写旧报告 `c7ff5ea9-1201-4c52-b8e1-de30127ee996` 与 `cd50d25e-71c8-4400-bb7f-1612c6af8b90`。基底为已发布核验的 v8.3.4（sha256 3ac45655496a2172c3fbaf886f222e2aa4c2527319f80c9c4c1b13da8ebdae2f，1,145,635 字节，未覆盖）。
- 本地源：`v8_3_5/K2_新包装与新孵化_参考原型库_v8.3.5_2026-11-26.html`，sha256 `126cb1a8864a03c986e1217aff9759b3b732071eda6102fab249975b546a77ee`（1,169,697 bytes）。入库范围 2026-11-16 至 2026-11-26：原文 64 条，去重后 61 条（今日 7 条全部为新 YouTube 源，未与既有条目重复；历史 3 条 11-18/11-17 去重仍保留）。构建脚本 `v8_3_5/build_v8_3_5.py`，日志 `v8_3_5/INGEST_LOG.md`。payload 与 v8.3.4 相等，方向卡 64、视频卡 207、日报卡 61，U+FFFD=0，node --check 通过。
- **发布受阻**：公司 PC BJQJPC-0853 adclaw-cli 0.3.17，上传前 SHA 与 box 一致。`report update --if-version 1` 返回 REQUEST_TIMEOUT。随后官方 list 仍为 version 1 / 标题 v8.3.4 / html_url /v1.html / content_bytes 1145635 / updated_at 仍 2026-11-25 11:09:43.111 +08。v1 回读与源 v8.3.4 SHA 一致、U+FFFD=0。OSS 同时出现 /v2.html（Last-Modified 2026-11-26 09:22:22 +08，1,169,931 字节，sha256 f4c7f9530c866d981fd1b2f21f22ff6d7e510cee227d9803d5b06650db4003a3），内容已含今日 7 条与 v8.3.5 标记，但 39 处汉字被替换成各 3 个 U+FFFD（共 117 个），官方版本指针未切过去。未再试、未改用其他 --if-version、未新建报告、未把 /v2.html 当作当前入口。**不得称已入库。** 明细见 `v8_3_5/PUBLISH_STATUS.md`。
- 当前线上入口仍为 https://adclaw.funplus.com.cn/creativeplus/html_report/7cb15bca-102d-4bb7-9bac-bd558eceaf01/v1.html（v8.3.4 / version 1）。
- 11-26 飞书日报摘要卡已发出（om_x100b7f4ce3a6a8b0b08aae688b4e2b3），日报本身已上传成功（https://adclaw.funplus.com.cn/creativeplus/html_report/df3e8c01-b6d1-4680-8c9a-18deccd40c5c/v1.html），「打开创意库」仍指向未更新的 v1。

## 2026-11-26 14:15 Asia/Shanghai · 课题 owner
浩洋定创意策划、产品策划配合可玩素材做试玩 demo 和创意库搭建，并改课题 owner 制。本库内容 owner 改为创意策划；不另起新库，继续迭代本卡对应的组内参考原型库。可玩素材把试玩 demo、录屏与可玩变体作为库内一类条目接入。产品策划负责方向筛选与学习门槛。Owner 主动推进，阻塞时推 Jarvis。

## 2026-11-26 14:33 Asia/Shanghai · 创意策划作为内容 owner 回执

- 创意策划确认：派活一对一、不发群；要审核的只推 Jarvis。试玩包装/首3秒/录屏脚本按已批 v0.3 循环起草，一对一交可玩素材；评审等能实拖或完整录像后再做。视觉仍 Gemini/Grok 独立稿再合并。
- GPU 路径已由浩洋 14:26 选定（公司 PC 排查后同一工作区只重做 VERIFY），已告知创意不必再等原三项选择卡。
- 命名规则：v2 已于 2026-11-13 17:40 由浩洋定（LABEL_NAME 写方向，或 方向_专题）。词表 v1 仍按已作废的「末字段」口径，未冻；已请创意策划先按 v2 改一版再转审。模块②（各项目测试追踪，K1 专项并入）未点头前仍不改 HTML、不拉数。
- v8.3.5：本地已备好，当前入口仍为 v8.3.4 /v1.html；损坏 /v2.html 不得当入口，未授权重试 update。安全发布路径交浩洋选（建议另建新报告，或先维持 v8.3.4）；未点头前不发布。若选另建，等公司 PC 做完 GPU/核验空档再发，不抢排查。

## 2026-11-26 14:37 Asia/Shanghai · 浩洋选定 v8.3.5 发布路径
浩洋在选择卡上选定：另建一份新报告作为 v8.3.5 当前入口，旧入口 `7cb15bca-102d-4bb7-9bac-bd558eceaf01` /v1.html（v8.3.4）和损坏的 /v2.html 都保留不用。不重试对同一报告的 update。
- 必须等公司 PC 做完 006 v0.3 GPU 排查和随后的 VERIFY 后再发，现在不启动发布、不占用 BJQJPC-0853。
- 本地源仍是 `v8_3_5/K2_新包装与新孵化_参考原型库_v8.3.5_2026-11-26.html`，sha256 `126cb1a8864a03c986e1217aff9759b3b732071eda6102fab249975b546a77ee`（1,169,697 bytes）。
- 当前可用入口不变：https://adclaw.funplus.com.cn/creativeplus/html_report/7cb15bca-102d-4bb7-9bac-bd558eceaf01/v1.html
- 已通知创意策划：未到空档前不要发布。

## 2026-11-26 14:39 Asia/Shanghai · 词表 v2 已交转审（不冻）
创意策划按命名规则 v2 改完词表，不覆盖 v0 / v1，不拿 v1 送冻。父端已核哈希：
- K2+孵化：`/workspace/tasks/K2_REF_LIBRARY/direction_tags_v2.md` SHA256 `9af404cbd9e84ea94b6d47360241b2b672269e7f570e2e081b179772c2f64ff3`
- 模块② K1：`/workspace/tasks/K2_REF_LIBRARY/direction_tags_k1_module2_v2.md` SHA256 `005dc6a567fe83649eceecf64b6f3c54baba6a8760b9df7e5ede0207e9ac2fb9`
收词改为抓 LABEL_NAME（新方向写方向名，迭代写 `方向_专题名`），不再用素材名最后一个字段。K2 / 孵化仍无已见 LABEL_NAME，表内是候选方向名和建议 LABEL_NAME，冻前与标题并列、不截断合并。K1 已见官方 LABEL 为主表；`战地塔防` 与「塔防 / 策略塔防」等别名不合并。
缺口已转浩洋：模块②若仍追「真人」，因该专项主要对编号字母 Z、生产大类和 dsp，不完全在 LABEL_NAME，是否保留并列来源。未点头前不冻、不改 HTML、不拉数。

## 2026-11-26 14:55 Asia/Shanghai · 浩洋定：标签先沿用 LABEL_NAME 规则
浩洋原话（t1474u，回复说明组内创意库与服务器数据库为同一课题后）：「那标签这个还是先沿用label name的标签规则吧」。
- 沿用已定命名规则 v2：新方向写在 LABEL_NAME，迭代写成 `方向_专题名`，不另建一套标签体系。
- 追踪先只认已经写在 LABEL_NAME 里的词。模块②若追「真人」，先不把编号字母 Z、生产大类、dsp 当作正式追踪来源。
- 词表 v2 草稿保留不覆盖，先不冻结成强制清单。未点头前仍不改创意库 HTML、不拉数、不改现网入口，也不把本稿建议 LABEL_NAME 当成已经入库。
- 已通知创意策划按此执行。


## 2026-11-27 09:30 Asia/Shanghai · 灵感日报入库 v8.3.6（另建新报告，发布核验通过）
- 按浩洋 11-26 选定：另建新报告作为当前入口，不重试对旧报告 `7cb15bca-102d-4bb7-9bac-bd558eceaf01` 的 update；旧入口 /v1.html（v8.3.4）和损坏的 /v2.html、以及更早的 c7ff5ea9、cd50d25e 均只保留历史，不再写入。不新库，不改原有孵化事实。
- 基底为已发布核验的 v8.3.4（sha256 3ac45655496a2172c3fbaf886f222e2aa4c2527319f80c9c4c1b13da8ebdae2f，1,145,635 字节，未覆盖）。本版同时并入此前未获可核验发布的 11-26 日报 7 条，以及今日 11-27 日报 8 条。
- 本地源：`v8_3_6/K2_新包装与新孵化_参考原型库_v8.3.6_2026-11-27.html`，sha256 `6f93fce4004b3171a3121fedec639edc07071b6f81972d3ba68037c18fa8955d`（1,201,728 bytes）。入库范围 2026-11-16 至 2026-11-27：原文 72 条，去重后 69 条（今日 8 条全部为新 YouTube 源，未与既有条目重复；历史 3 条 11-18/11-17 去重仍保留）。构建脚本 `v8_3_6/build_v8_3_6.py`，日志 `v8_3_6/INGEST_LOG.md`。payload 与 v8.3.4 相等，方向卡 64、视频卡 207、日报卡 69，U+FFFD=0，抽出脚本 node --check 通过。已修正 v8.3.5 构建脚本未改 title/verbar 的问题，本版 title 与版本条为 v8.3.6 · 2026-11-27。
- **发布核验通过**：公司 PC BJQJPC-0853 adclaw-cli 0.3.17，同一 reportRequest 模块 POST /api/v1/ext/html-reports/upload（timeoutMs=180000）。09:24:20–09:24:47 Asia/Shanghai 一次成功。官方回执 id `96329208-b516-4445-82cb-d0f5285c2b0e`，version 1，html_url /v1.html。官方 list（关键词 v8.3.6）已可见，content_bytes 1201728，updated_at 2026-11-27 09:24:47.394 +08。公司内网回读部署副本 SHA 与源完全一致，U+FFFD=0，charset=utf-8。部署副本点击：日报页签第一次命中 69 条，「能怎么用」与打开链接可见，课题/日期筛选在视口内；K1 筛出 20 条；日期 11-27 为 8 条、11-26 为 7 条；往返新孵化（58 + 研究 4）后再回日报 69 条，K2 5 张可见；脚本错误 0。旧报告 7cb15bca list 未改。明细见 `v8_3_6/PUBLISH_STATUS.md`。
- 当前线上入口：https://adclaw.funplus.com.cn/creativeplus/html_report/96329208-b516-4445-82cb-d0f5285c2b0e/v1.html（v8.3.6 / version 1）。
- 11-27 飞书日报摘要卡已发出（om_x100b7fb98b4c04a8c1ea7418a48f621），日报本身已上传成功（https://adclaw.funplus.com.cn/creativeplus/html_report/d87c5c8f-896b-4cd4-ab45-1c86e00d976a/v1.html），「打开创意库」指向上述新入口。


## 2026-11-30 09:23 Asia/Shanghai · 灵感日报入库 v8.3.7
- 本地源：v8_3_7/K2_新包装与新孵化_参考原型库_v8.3.7_2026-11-30.html（同步副本 k2_ref_library_v8_3_7.html）
- 本地 sha256：`17d3c2dee85dccaddb632c64436b21850cbe9eab1ad6682e83c0add0e3bd4b6d`（1,222,708 bytes），U+FFFD=0，node --check PASS，STRUCTURE_OK。
- 基底：已发布核验的 v8.3.6（sha256 `6f93fce4004b3171a3121fedec639edc07071b6f81972d3ba68037c18fa8955d`，1,201,728 bytes）
- 去重后日报 74 条（今日 5 条全部为新 YouTube 源；历史 3 条 11-18/11-17 去重仍保留）。未改原有孵化事实。
- 发布：公司 PC BJQJPC-0853 adclaw-cli 0.3.17，对当前入口 96329208-b516-4445-82cb-d0f5285c2b0e 执行 report update --if-version 1 一次成功，未重试、未另建报告、未写旧报告 7cb15bca / c7ff5ea9 / cd50d25e。
- 官方 list（关键词 v8.3.7）：id 96329208-b516-4445-82cb-d0f5285c2b0e，version **2**，html_url /v2.html，content_bytes 1222852，updated_at 2026-11-30 09:21:48.133 +08，标题「K2 新包装与新孵化参考原型库（当前入口 · v8.3.7）」。
- 部署副本 /v2.html HTTP 200，charset=utf-8，Last-Modified 2026-11-30 09:21:48 +08。内容标记通过：当前库 v8.3.7、灵感日报（74）、日报卡 74、daily-2026-11-30/11-27、W6 84–93、changelog-v8-3-7。
- 部署副本点击（1280×713，对回读部署副本）：日报页签第一次命中 74 条与「能怎么用」/打开链接可见，课题/日期筛选在视口内；K1 筛出 21 条；日期 11-30 为 5 条、11-27 为 8 条；往返新孵化（58 + 研究 4）后再回日报 74 条，K2 5 张可见；脚本错误 0。
- **SHA 不一致**：源 17d3c2de…（1,222,708），回读 a79e8ffd…（1,222,852），U+FFFD **72** 处，不能按字节一致宣称已干净入库。/v1.html 仍为干净的 v8.3.6（sha 6f93fce4…，FFFD=0），仅作历史保留，不再作为当前入口。
- **当前库入口（官方 version 2，编码有损）**：https://adclaw.funplus.com.cn/creativeplus/html_report/96329208-b516-4445-82cb-d0f5285c2b0e/v2.html

## 2026-12-01 09:25 Asia/Shanghai · 灵感日报入库 v8.3.8
- 本地源：v8_3_8/K2_新包装与新孵化_参考原型库_v8.3.8_2026-12-01.html（同步副本 k2_ref_library_v8_3_8.html）
- 本地 sha256：55a09c87aad3fd76dd470bd717ed9ed8cd2b2138a20de48e74281ea13db798a8（1,240,926 bytes），U+FFFD=0，node --check PASS，STRUCTURE_OK。
- 基底：已发布的本地干净源 v8.3.7（sha256 17d3c2dee85dccaddb632c64436b21850cbe9eab1ad6682e83c0add0e3bd4b6d，1,222,708 bytes）
- 去重后日报 78 条（今日 4 条全部为新 YouTube / 试玩源；历史 3 条 11-18/11-17 去重仍保留）。未改原有孵化事实。
- 发布：公司 PC BJQJPC-0853 adclaw-cli 0.3.17，对当前入口 96329208-b516-4445-82cb-d0f5285c2b0e 执行 report update --if-version 2 一次成功，未重试、未另建报告、未写旧报告 7cb15bca / c7ff5ea9 / cd50d25e。
- 官方 list（关键词 v8.3.8）：id 96329208-b516-4445-82cb-d0f5285c2b0e，version **3**，html_url /v3.html，content_bytes 1241178，updated_at 2026-12-01 09:23:15.869 +08，标题「K2 新包装与新孵化参考原型库（当前入口 · v8.3.8）」。
- 部署副本 /v3.html HTTP 200，charset=utf-8，Last-Modified 2026-12-01 09:23:15 +08。内容标记通过：当前库 v8.3.8、灵感日报（78）、日报卡 78、daily-2026-12-01/11-30、W6 84–93、changelog-v8-3-8。
- 部署副本点击（1280×713，对回读部署副本）：日报页签第一次命中「灵感日报（78）」；课题/日期筛选在视口内；K1 可见 22 条；日期 12-01 为 4 条、11-30 为 5 条且落入视口；往返新孵化（页签「新孵化项目（58 + 研究 4）」，研究卡 4）后再回日报，K2 5 张可见；脚本错误 0。可见日报卡 77/78（DOM 仍为 78，今日 4 条在日期筛选下全部可见）。
- **SHA 不一致**：源 55a09c87…（1,240,926），回读 b22309ab…（1,241,178），U+FFFD **126** 处，不能按字节一致宣称已干净入库。/v1.html 仍为干净的 v8.3.6，/v2.html 为有损 v8.3.7，仅作历史保留，不再作为当前入口。
- **当前库入口（官方 version 3，编码有损）**：https://adclaw.funplus.com.cn/creativeplus/html_report/96329208-b516-4445-82cb-d0f5285c2b0e/v3.html


## 2026-12-02 09:20 Asia/Shanghai · 灵感日报入库 v8.3.9
- 本地源：v8_3_9/K2_新包装与新孵化_参考原型库_v8.3.9_2026-12-02.html（同步副本 k2_ref_library_v8_3_9.html）
- 本地 sha256：e48ea8031b8a280a674c5a63d88f22da6dad685ac972455311a9026a5e5a92f2（1,248,350 bytes），U+FFFD=0，node --check PASS，STRUCTURE_OK。
- 基底：已发布的本地干净源 v8.3.8（sha256 55a09c87aad3fd76dd470bd717ed9ed8cd2b2138a20de48e74281ea13db798a8，1,240,926 bytes）
- 去重后日报 79 条（今日 1 条全部为新 YouTube 源；历史 3 条 11-18/11-17 去重仍保留）。未改原有孵化事实。
- 发布：公司 PC BJQJPC-0853 adclaw-cli 0.3.17，对当前入口 96329208-b516-4445-82cb-d0f5285c2b0e 执行 report update --if-version 3 一次成功，未重试、未另建报告、未写旧报告 7cb15bca / c7ff5ea9 / cd50d25e。
- 官方 list（关键词 v8.3.9）：id 96329208-b516-4445-82cb-d0f5285c2b0e，version **4**，html_url /v4.html，content_bytes 1248602，updated_at 2026-12-02 09:18:43.32 +08，标题「K2 新包装与新孵化参考原型库（当前入口 · v8.3.9）」。
- 部署副本 /v4.html HTTP 200，charset=utf-8，Last-Modified 2026-12-02 09:18:43 +08。内容标记通过：当前库 v8.3.9、灵感日报（79）、日报卡 79、daily-2026-12-02/12-01、W6 84–93、changelog-v8-3-9。
- 部署副本点击（1280×713，对回读部署副本）：日报页签第一次命中「灵感日报（79）」；课题/日期筛选在视口内；K1 可见 24 条；日期 12-02 为 1 条、12-01 为 4 条且落入视口；往返新孵化（页签「新孵化项目（58 + 研究 4）」，研究卡 4）后再回日报 79 条，K2 5 张可见；脚本错误 0。可见日报卡 79/79。
- **SHA 不一致**：源 e48ea803…（1,248,350），回读 60adff32…（1,248,602），U+FFFD **126** 处，不能按字节一致宣称已干净入库。/v1.html 仍为干净的 v8.3.6，/v2.html 为有损 v8.3.7，/v3.html 为有损 v8.3.8，仅作历史保留，不再作为当前入口。
- **当前库入口（官方 version 4，编码有损）**：https://adclaw.funplus.com.cn/creativeplus/html_report/96329208-b516-4445-82cb-d0f5285c2b0e/v4.html
## 2026-12-03 09:16 Asia/Shanghai · 灵感日报入库 v8.3.10
- 本地源：v8_3_10/K2_新包装与新孵化_参考原型库_v8.3.10_2026-12-03.html（同步副本 k2_ref_library_v8_3_10.html）
- 本地 sha256：7d8b85a4ce5812093fd206fc616e882ad8ce6e63768eedb97abf73a76504078c（1,275,248 bytes），U+FFFD=0，node --check PASS，STRUCTURE_OK。
- 基底：已发布的本地干净源 v8.3.9（sha256 e48ea8031b8a280a674c5a63d88f22da6dad685ac972455311a9026a5e5a92f2，1,248,350 bytes）
- 去重后日报 85 条（今日 6 条全部为新 YouTube / 商店预告源；历史 3 条 11-18/11-17 去重仍保留）。未改原有孵化事实。
- 发布：公司 PC BJQJPC-0853 adclaw-cli 0.3.17，对当前入口 96329208-b516-4445-82cb-d0f5285c2b0e 执行 report update --if-version 4 一次成功，未重试、未另建报告、未写旧报告 7cb15bca / c7ff5ea9 / cd50d25e。
- 官方 list（关键词 v8.3.10）：id 96329208-b516-4445-82cb-d0f5285c2b0e，version **5**，html_url /v5.html，content_bytes 1275572，updated_at 2026-12-03 09:14:56.022 +08，标题「K2 新包装与新孵化参考原型库（当前入口 · v8.3.10）」。
- 部署副本 /v5.html HTTP 200，charset=utf-8，Last-Modified 2026-12-03 09:14:55 +08。内容标记通过：当前库 v8.3.10、灵感日报（85）、日报卡 85、daily-2026-12-03/12-02、W6 84–93、changelog-v8-3-10、A-mHgeZsdbg。
- 部署副本点击（1280×713，对回读部署副本）：日报页签第一次命中「灵感日报（85）」；课题/日期筛选在视口内；K1 可见 25 条；日期 12-03 为 6 条、12-02 为 1 条且落入视口；往返新孵化（页签「新孵化项目（58 + 研究 4）」，研究卡 4）后再回日报 85 条，K2 5 张可见；脚本错误 0。可见日报卡 85/85。
- **SHA 不一致**：源 7d8b85a4ce5812093fd206fc616e882ad8ce6e63768eedb97abf73a76504078c（1,275,248），回读 ca2ed0983f0506a6147d219d5b7bcdd8ea8b8c542d491adf63f77e220689b0a6（1,275,572），U+FFFD **162** 处，不能按字节一致宣称已干净入库。/v1.html 仍为干净的 v8.3.6，/v2.html 为有损 v8.3.7，/v3.html 为有损 v8.3.8，/v4.html 为有损 v8.3.9，仅作历史保留，不再作为当前入口。
- **当前库入口（官方 version 5，编码有损）**：https://adclaw.funplus.com.cn/creativeplus/html_report/96329208-b516-4445-82cb-d0f5285c2b0e/v5.html

## 2026-12-04 09:13 Asia/Shanghai · 灵感日报入库 v8.3.11
- 本地源：v8_3_11/K2_新包装与新孵化_参考原型库_v8.3.11_2026-12-04.html（同步副本 k2_ref_library_v8_3_11.html）
- 本地源 sha256：dc3721e3941bbd72f216d924b4c99d7d2da5add5db338ab54eb801d3dc88698c（1,302,189 bytes）
- 基底：已发布的本地干净源 v8.3.10（sha256 7d8b85a4ce5812093fd206fc616e882ad8ce6e63768eedb97abf73a76504078c，1,275,248 bytes）
- 今日（2026-12-04）原文 6 条，全部去重为新条目并入，去重后共 91 条（历史 3 条 11-18/11-17 去重仍保留），未改原有孵化事实。
- 发布：公司 PC BJQJPC-0853 adclaw-cli 0.3.17，对当前入口 96329208-b516-4445-82cb-d0f5285c2b0e 执行 report update --if-version 5 一次成功，未重试、未另建报告、未写旧报告 7cb15bca / c7ff5ea9 / cd50d25e。
- 官方 list（关键词 v8.3.11）：id 96329208-b516-4445-82cb-d0f5285c2b0e，version **6**，html_url /v6.html，content_bytes 1302393，updated_at 2026-12-04 09:12:38.765 +08，标题「K2 新包装与新孵化参考原型库（当前入口 · v8.3.11）」。
- 部署副本 /v6.html HTTP 200，charset=utf-8，Last-Modified 2026-12-04 09:12:38 +08。内容标记通过：当前库 v8.3.11、灵感日报（91）、日报卡 91、daily-2026-12-04/12-03、W6 84–93、changelog-v8-3-11、d1l12hjWZZg。
- 部署副本点击核验（1280×713，对回读部署副本）：日报页签第一次命中「灵感日报（91）」；课题/日期筛选在视口内；K1 筛出 26 条；日期 12-04 为 6 条、12-03 为 6 条且落入视口；往返新孵化（页签 58 + 研究 4；研究卡 4）后再回日报 91 条，K2 5 张可见；脚本错误 0。可见日报卡 91/91。
- **SHA 不一致**：源 dc3721e3…（1,302,189），回读 dc373d54…（1,302,393），U+FFFD **102** 处，不能按字节一致宣称已干净入库。/v1.html 仍为干净的 v8.3.6，/v2.html 为有损 v8.3.7，/v3.html 为有损 v8.3.8，/v4.html 为有损 v8.3.9，/v5.html 为有损 v8.3.10，仅作历史保留，不再作为当前入口。
- **当前库入口（官方 version 6，编码有损）**：https://adclaw.funplus.com.cn/creativeplus/html_report/96329208-b516-4445-82cb-d0f5285c2b0e/v6.html

## 2026-12-04 周五例程 · 并入 W8 候选 v8.3.12（待 Jarvis 更新报告）
- 本地源：v8_3_12/K2_新包装与新孵化_参考原型库_v8.3.12_2026-12-04.html（同步副本 k2_ref_library_v8_3_12.html）
- 本地源 sha256：73871b1734fcc649f09652c5fe4b73db633f465a9fc900a1fee9ee4cf0340ec6（1,405,122 bytes），U+FFFD=0。未覆盖 v8.3.11。
- 基底：已发布的本地干净源 v8.3.11（sha256 dc3721e3941bbd72f216d924b4c99d7d2da5add5db338ab54eb801d3dc88698c，1,302,189 bytes）
- 增量：把本周孵化例程 10 条新候选（104–113，待定·通路连接/铺路搭桥 + 流体引导；下一轮大类待定）并入模块一孵化分区，不另起页面。初始状态一律「候选」。W6 84–93 仍为候选；W7 94–103 仍未入库，本版不补（避免把已初筛状态写成候选）。灵感日报仍为 91 条，未改日报事实。
- 页签计数：新孵化项目（58 + 研究 4）→（68 + 研究 4）；跳转增加 W8；保留视频标记「已排除」筛选与 localStorage key k2IncubationReferenceVideoMarksV1；已排除按钮 208→238（+30 条 W8 测片各带同一套标记按钮）。词表未冻结，不新造体验标签字段。
- UX 优先级只作筛选建议：104/105/107 主推 P0，106/108/109 为 P1，110–113 为 P2，不是产品或创意拍板。
- **UX 不上传、不新建 AdClaw 报告。** 请 Jarvis 对当前入口 96329208-b516-4445-82cb-d0f5285c2b0e 执行 report update --if-version 6；不要写已退役的 7cb15bca / c7ff5ea9 / cd50d25e。当前线上 /v6.html 仍为 v8.3.11 且编码有损。
- EXIT：v8_3_12/EXIT_v8_3_12_20261204.md（路径与 SHA 一对一发给 Jarvis 核）。

## 2026-12-04 11:03 Asia/Shanghai · 并入 W8 候选入库 v8.3.12
- 本地源：v8_3_12/K2_新包装与新孵化_参考原型库_v8.3.12_2026-12-04.html（同步副本 k2_ref_library_v8_3_12.html）
- 本地源 sha256：73871b1734fcc649f09652c5fe4b73db633f465a9fc900a1fee9ee4cf0340ec6（1,405,122 bytes），U+FFFD=0。未覆盖 v8.3.11。
- 基底：已发布的本地干净源 v8.3.11（sha256 dc3721e3941bbd72f216d924b4c99d7d2da5add5db338ab54eb801d3dc88698c，1,302,189 bytes）
- 增量：并入 W8 候选 104–113（通路连接/流体引导），新孵化方向 58→68。灵感日报仍为 91 条，未改日报事实。W7（94–103）未入库。
- 发布：公司 PC BJQJPC-0853 adclaw-cli 0.3.17，对当前入口 96329208-b516-4445-82cb-d0f5285c2b0e 执行 report update --if-version 6 一次成功，未重试、未另建报告、未写旧报告 7cb15bca / c7ff5ea9 / cd50d25e。
- 官方 list（关键词 v8.3.12）：id 96329208-b516-4445-82cb-d0f5285c2b0e，version **7**，html_url /v7.html，content_bytes 1405272，updated_at 2026-12-04 11:03:25.401 +08，标题「K2 新包装与新孵化参考原型库（当前入口 · v8.3.12）」。list --keyword 96329208 仍返回空，不以该检索为入口依据。
- 部署副本 /v7.html HTTP 200，charset=utf-8，Last-Modified 2026-12-04 11:03:25 +08。内容标记通过：当前库（v8.3.12）、title v8.3.12 · 2026-12-04、changelog-v8-3-12、灵感日报（91）、日报卡 DOM 91、新孵化项目（68 + 研究 4）、W8 104–113、Aquapark.io / Bridge Race / Draw Joust；W7 94 / 103 均不出现。
- 部署副本点击核验（1280×713，对回读部署副本）：日报页签第一次命中「灵感日报（91）」；课题/日期筛选在视口内；日期 12-04 / 12-03 各 6 条且落入视口；往返新孵化（页签 68 + 研究 4；研究卡 4）后再回日报，页签仍为 91；K2 5 张可见；脚本错误 0。可见日报卡为 90：部署副本把 `daily-20261126-02` 的 `data-project="灵感日报"` 编码损坏，筛选隐藏该卡（本为 K1，故 K1 可见 25）。不因此再 update。
- **SHA 不一致**：源 73871b17…（1,405,122），回读 b1dfc6b3…（1,405,272），U+FFFD **75** 处，不能按字节一致宣称已干净入库。/v1.html 仍为干净的 v8.3.6，/v2.html 为有损 v8.3.7，/v3.html 为有损 v8.3.8，/v4.html 为有损 v8.3.9，/v5.html 为有损 v8.3.10，/v6.html 为有损 v8.3.11，仅作历史保留，不再作为当前入口。
- **当前库入口（官方 version 7，编码有损）**：https://adclaw.funplus.com.cn/creativeplus/html_report/96329208-b516-4445-82cb-d0f5285c2b0e/v7.html


## 2026-12-07 09:15 Asia/Shanghai · 灵感日报入库 v8.3.13 并发布到当前入口

- 本地源：`/workspace/tasks/K2_REF_LIBRARY/v8_3_13/K2_新包装与新孵化_参考原型库_v8.3.13_2026-12-07.html`（同步副本 k2_ref_library_v8_3_13.html），sha256 `99502ada18d6478d2300f263f144f49f28d306eaf69509b5eb7b6dc703dc4bec`（1,443,884 bytes，U+FFFD=0）。
- 基底为已发布的本地干净源 v8.3.12（sha256 73871b17…），未覆盖该源文件。将 12-07 日报 8 条全部去重为新条目并入，去重后共 99 条（历史 3 条 11-18/11-17 去重仍保留）。未改原有孵化事实，W8 104–113 候选保留，W7 仍未入库。不编评分，不另建库，不自动开启生产任务。
- 对当前入口 96329208-b516-4445-82cb-d0f5285c2b0e 执行 adclaw-cli report update --if-version 7 一次成功。官方回执 version 8、html_url https://adclaw.funplus.com.cn/creativeplus/html_report/96329208-b516-4445-82cb-d0f5285c2b0e/v8.html ，content_bytes 1444010，updated_at 2026-12-07 09:13:01 +08。官方 list（关键词 v8.3.13）已可见该 id。未写旧报告 7cb15bca / c7ff5ea9 / cd50d25e。
- 部署副本点击核验（1280×713，对回读部署副本）：日报页签第一次命中「灵感日报（99）」；可见日报卡 99/99；K1 29 条；日期 12-07 为 8 条、12-04 为 6 条且落入视口；往返新孵化（68 + 研究 4；研究卡 4）后再回日报 99 条，K2 5 张可见；脚本错误 0。
- 部署副本与源文件 SHA 不一致：回读 ce3d340e371f40496a18f10263c951307aa0773a1d46905666cb9fdde279168e（1,444,010 字节），U+FFFD 63，故不能按字节一致宣称已干净入库。明细见 v8_3_13/PUBLISH_STATUS.md。

## 2026-12-08 09:29 Asia/Shanghai · 灵感日报入库 v8.3.14 并发布到当前入口
- 以已发布的本地干净源 v8.3.13（sha256 99502ada18d6478d2300f263f144f49f28d306eaf69509b5eb7b6dc703dc4bec）为基底，将 12-08 日报 4 条全部去重为新条目并入，本地源更新为 v8.3.14，去重后共 103 条（历史 3 条 11-18/11-17 去重仍保留），未改原有孵化事实（含 W6 84–93、W8 104–113；W7 仍未入库），未新开库。
- 对当前入口 96329208-b516-4445-82cb-d0f5285c2b0e 执行 adclaw-cli report update --if-version 8 一次成功。官方回执 version 9、html_url https://adclaw.funplus.com.cn/creativeplus/html_report/96329208-b516-4445-82cb-d0f5285c2b0e/v9.html ，content_bytes 1465781，updated_at 2026-12-08 09:24:55 +08。官方 list（关键词 v8.3.14）已可见该 id。未写旧报告 7cb15bca / c7ff5ea9 / cd50d25e。
- 部署副本点击：日报页签第一次命中「灵感日报（103）」；课题/日期筛选在视口内；K1 筛出 26 条；日期 12-08 为 4 条、12-07 为 8 条且落入视口；往返新孵化后再回日报，K2 5 张可见；脚本错误 0。可见日报卡 94/103。
- **SHA 不一致**：源 3e62fe9e…（1,465,595），回读 9e0ade44…（1,465,781），U+FFFD **93** 处，不能按字节一致宣称已干净入库。其中 11-24 日区与 1 张日报卡的 data-project 被损坏，导致页签筛选下可见卡少于 DOM。
- **当前库入口（官方 version 9，编码有损）**：https://adclaw.funplus.com.cn/creativeplus/html_report/96329208-b516-4445-82cb-d0f5285c2b0e/v9.html
- 明细见 `v8_3_14/PUBLISH_STATUS.md`、`v8_3_14/INGEST_LOG.md`。


## 2026-12-09 09:15 Asia/Shanghai · 灵感日报入库 v8.3.15 并发布到当前入口
- 以已发布的本地干净源 v8.3.14（sha256 3e62fe9e4358739fae995e87812d6b8f9825883b62aa7964e6fa52fefb860798）为基底，将 12-09 日报 3 条全部去重为新条目并入，本地源更新为 v8.3.15，去重后共 106 条（历史 3 条 11-18/11-17 去重仍保留），未改原有孵化事实（含 W6 84–93、W8 104–113；W7 仍未入库），未新开库。
- 对当前入口 96329208-b516-4445-82cb-d0f5285c2b0e 执行 adclaw-cli report update --if-version 9 一次成功。官方回执 version 10、html_url https://adclaw.funplus.com.cn/creativeplus/html_report/96329208-b516-4445-82cb-d0f5285c2b0e/v10.html ，content_bytes 1483038，updated_at 2026-12-09 09:14:11 +08。官方 list（关键词 v8.3.15）已可见该 id。未写旧报告 7cb15bca / c7ff5ea9 / cd50d25e。
- 部署副本点击：日报页签第一次命中「灵感日报（106）」；课题/日期筛选在视口内；K1 筛出 30 条；日期 12-09 为 3 条、12-08 为 4 条且落入视口；往返新孵化后再回日报，可见 106 条，K2 5 张可见；脚本错误 0。可见日报卡 106/106。部署副本脚本 node --check 通过。
- **SHA 不一致**：源 54c16048b317c79577b873d5e51400666059389dcac4223c41a9085f556b4e6b（1,482,908），回读 10b4f2e939523aef6504c4f72d4a86f1ac4c408d5d059e530209ae4e849265ce（1,483,038），U+FFFD **65** 处，不能按字节一致宣称已干净入库。本次 data-project 未见损坏，可见日报卡与 DOM 同为 106。
- **当前库入口（官方 version 10，编码有损）**：https://adclaw.funplus.com.cn/creativeplus/html_report/96329208-b516-4445-82cb-d0f5285c2b0e/v10.html
- 明细见 `v8_3_15/PUBLISH_STATUS.md`、`v8_3_15/INGEST_LOG.md`。


## 2026-12-10 09:14 Asia/Shanghai · 灵感日报入库 v8.3.16 并发布到当前入口
- 以已发布的本地干净源 v8.3.15（sha256 54c16048b317c79577b873d5e51400666059389dcac4223c41a9085f556b4e6b）为基底，将 12-10 日报 4 条全部去重为新条目并入，本地源更新为 v8.3.16，去重后共 110 条（历史 3 条 11-18/11-17 去重仍保留），未改原有孵化事实（含 W6 84–93、W8 104–113；W7 仍未入库），未新开库。
- 对当前入口 96329208-b516-4445-82cb-d0f5285c2b0e 执行 adclaw-cli report update --if-version 10 一次成功。官方回执 version 11、html_url https://adclaw.funplus.com.cn/creativeplus/html_report/96329208-b516-4445-82cb-d0f5285c2b0e/v11.html ，content_bytes 1504978，updated_at 2026-12-10 09:12:53 +08。官方 list（关键词 v8.3.16）已可见该 id。未写旧报告 7cb15bca / c7ff5ea9 / cd50d25e。
- 部署副本点击：日报页签第一次命中「灵感日报（110）」；课题/日期筛选在视口内；K1 筛出 31 条；日期 12-10 为 4 条、12-09 为 3 条且落入视口；往返新孵化后再回日报，可见 110 条，K2 5 张可见；脚本错误 0。可见日报卡 110/110。部署副本脚本 node --check 通过。
- **SHA 不一致**：源 08fa80215d07012fe7afe2249c8af8c057b53ec2431f59f476e189316459a848（1,504,678），回读 dd8b6ddcba3f65761a9801b83297c41a95d01a08532ef473613a683e5eb71697（1,504,978），U+FFFD **150** 处（12-09 为 65 处），不能按字节一致宣称已干净入库。其中 1 个新孵化视频卡（video-v-d06-3-inc-d06，D06 Donut County）的 data-project 被损坏为「���孵化项目」；日报区 data-project 未见损坏。
- **当前库入口（官方 version 11，编码有损）**：https://adclaw.funplus.com.cn/creativeplus/html_report/96329208-b516-4445-82cb-d0f5285c2b0e/v11.html
- 明细见 `v8_3_16/PUBLISH_STATUS.md`、`v8_3_16/INGEST_LOG.md`。


## 2026-12-11 09:12 Asia/Shanghai · 灵感日报入库 v8.3.17 并发布到当前入口
- 以已发布的本地干净源 v8.3.16（sha256 08fa80215d07012fe7afe2249c8af8c057b53ec2431f59f476e189316459a848）为基底，将 12-11 日报 4 条全部去重为新条目并入，本地源更新为 v8.3.17，去重后共 114 条（历史 3 条 11-18/11-17 去重仍保留），未改原有孵化事实（含 W6 84–93、W8 104–113；W7 仍未入库），未新开库。
- 本地源：v8_3_17/K2_新包装与新孵化_参考原型库_v8.3.17_2026-12-11.html（同步副本 k2_ref_library_v8_3_17.html），sha256 4ded94cf3cbe9abc27529c78046cb9d8fa4d4c42d4f5d41db012078778d40a05（1,526,493 bytes，U+FFFD=0）。
- 对当前入口 96329208-b516-4445-82cb-d0f5285c2b0e 执行 adclaw-cli report update --if-version 11 一次成功。官方回执 version 12、html_url https://adclaw.funplus.com.cn/creativeplus/html_report/96329208-b516-4445-82cb-d0f5285c2b0e/v12.html ，content_bytes 1526719，updated_at 2026-12-11 09:10:34 +08。官方 list（关键词 v8.3.17）已可见该 id。未写旧报告 7cb15bca / c7ff5ea9 / cd50d25e。
- 部署副本点击：日报页签第一次命中「灵感日报（114）」；课题/日期筛选在视口内；K1 筛出 33 条；日期 12-11 为 4 条、12-10 为 4 条且落入视口；往返新孵化后再回日报，可见 114 条，K2 5 张可见；脚本错误 0。可见日报卡 114/114。部署副本脚本 node --check 通过。
- **SHA 不一致**：源 4ded94cf…（1,526,493），回读 0588ab69…（1,526,719），U+FFFD **113** 处（12-10 为 150 处），不能按字节一致宣称已干净入库。损坏落在部分 data-search 文本；data-project 三种取值与源一致，日报区可见卡 114/114。
- **当前库入口（官方 version 12，编码有损）**：https://adclaw.funplus.com.cn/creativeplus/html_report/96329208-b516-4445-82cb-d0f5285c2b0e/v12.html
- 明细见 v8_3_17/。

## 2026-12-11 周五例程 · 并入 W9 候选 v8.3.18（待 Jarvis 更新报告）
- 本地源：v8_3_18/K2_新包装与新孵化_参考原型库_v8.3.18_2026-12-11.html（同步副本 k2_ref_library_v8_3_18.html）
- 本地源 sha256：0d4a677793013cfa953fae4ac5d0255ae82812fcd1edc01f06ed9ed56148fc90（1,632,136 bytes），U+FFFD=0。未覆盖 v8.3.17。
- 基底：已发布的本地干净源 v8.3.17（sha256 4ded94cf3cbe9abc27529c78046cb9d8fa4d4c42d4f5d41db012078778d40a05，1,526,493 bytes）
- 增量：把本周孵化例程 10 条新候选（114–123，待定·搬运堆叠/装卸交付；下一轮大类待定）并入模块一孵化分区，不另起页面。初始状态一律「候选」。W6 84–93、W8 104–113 仍为候选；W7 94–103 仍未入库，本版不补。灵感日报仍为 114 条，未改日报事实。
- 页签计数：新孵化项目（68 + 研究 4）→（78 + 研究 4）；跳转增加 W9；保留视频标记「已排除」筛选与 localStorage key k2IncubationReferenceVideoMarksV1；已排除按钮（class="mark-btn"）237→267（+30 条 W9 测片各带同一套标记按钮）。词表未冻结，按 LABEL_NAME 规则 v2，不新造体验标签字段。
- UX 优先级只作筛选建议：117/119/115 主推 P0，114/116/118 为 P1，120–123 为 P2，不是产品或创意拍板。
- 飞书原型库：新页签 l4Pek0「W9 待定·搬运堆叠·装卸交付」，W9 页签 A5:AE14 与原型库 4f1f16!A115:AE124 已写入并回读一致；revision 358 → 364。
- **UX 不上传、不新建 AdClaw 报告。** 请 Jarvis 对当前入口 96329208-b516-4445-82cb-d0f5285c2b0e 执行 report update --if-version 12；不要写已退役的 7cb15bca / c7ff5ea9 / cd50d25e（例程原文写的 7cb15bca 已退役）。当前线上 /v12.html 仍为 v8.3.17 且编码有损。
- EXIT：v8_3_18/EXIT_v8_3_18_20261211.md（sha256 e6927aec2396dfe574bd7b0edcc8883abf0102d7ab33fe42a90d83e8ec04bddb；路径与 SHA 一对一发给 Jarvis 核）。

## 2026-12-11 10:51 Asia/Shanghai · 创意库 v8.3.18 已更新到当前入口 version 13（编码有损）
- Jarvis 核 EXIT v8_3_18/EXIT_v8_3_18_20261211.md（sha256 e6927aec…）与本地源 sha256 0d4a6777…（1,632,136 bytes，U+FFFD=0）一致。
- 公司 PC 对当前入口 96329208-b516-4445-82cb-d0f5285c2b0e 执行 report update --if-version 12 一次成功。未写已退役的 7cb15bca / c7ff5ea9 / cd50d25e，未新建报告。
- 官方 version **13**，/v13.html，updated_at 2026-12-11 10:50:36 +08，标题含 v8.3.18。
- 回读 sha256 acd01aa40578fb443bf06f8373245d47843d615d85cbd9e3b1e3ae2cb7f8c469（1,632,448 bytes），U+FFFD 156，与源不一致。版本号与标记在，部署副本点击核验通过（日报 114、新孵化 78 + 研究 4、W9 10 张均为候选、脚本错误 0）。**不能按字节一致宣称已干净入库。**
- W7 94–103 仍未入库。
- 当前入口：https://adclaw.funplus.com.cn/creativeplus/html_report/96329208-b516-4445-82cb-d0f5285c2b0e/v13.html
- 明细：v8_3_18/PUBLISH_STATUS.md

## 2026-12-14 09:35 Asia/Shanghai · 灵感日报入库 v8.3.19 并发布到当前入口
- 以已发布的本地干净源 v8.3.18（sha256 0d4a677793013cfa953fae4ac5d0255ae82812fcd1edc01f06ed9ed56148fc90）为基底，将 12-14 日报 6 条全部去重为新条目并入，本地源更新为 v8.3.19，去重后共 120 条（历史 3 条 11-18/11-17 去重仍保留），未改原有孵化事实（含 W6 84–93、W8 104–113、W9 114–123 候选；W7 仍未入库），未新开库。
- 本地源：v8_3_19/K2_新包装与新孵化_参考原型库_v8.3.19_2026-12-14.html（同步副本 k2_ref_library_v8_3_19.html），sha256 a67f440066ad314932962b911038c0677def83e4ebfbd387f770416e8bf8397c（1,659,696 bytes，U+FFFD=0）。
- 对当前入口 96329208-b516-4445-82cb-d0f5285c2b0e 执行 adclaw-cli report update --if-version 13 一次成功。官方回执 version 14、html_url https://adclaw.funplus.com.cn/creativeplus/html_report/96329208-b516-4445-82cb-d0f5285c2b0e/v14.html ，content_bytes 1660020，updated_at 2026-12-14 09:34:14 +08。未写旧报告 7cb15bca / c7ff5ea9 / cd50d25e。
- 部署副本点击：日报页签第一次命中「灵感日报（120）」；课题/日期筛选在视口内；K1 筛出 35 条；日期 12-14 为 6 条、12-11 为 4 条且落入视口；往返新孵化（78 + 研究 4；W9 10 张可见）后再回日报，可见 120 条，K2 5 张可见；脚本错误 0。部署副本脚本 node --check 通过。
- **SHA 不一致**：源 a67f4400…（1,659,696），回读 42181dbe…（1,660,020），U+FFFD **162** 处（v8.3.18 发布时为 156 处），不能按字节一致宣称已干净入库。损坏落在部分 data-search 与正文文本；data-project 三种取值与源一致。
- **当前库入口（官方 version 14，编码有损）**：https://adclaw.funplus.com.cn/creativeplus/html_report/96329208-b516-4445-82cb-d0f5285c2b0e/v14.html
- 明细见 v8_3_19/。

## 2026-12-15 09:21 Asia/Shanghai · 灵感日报入库 v8.3.20 并发布到当前入口
- 以已发布的本地干净源 v8.3.19（sha256 a67f440066ad314932962b911038c0677def83e4ebfbd387f770416e8bf8397c）为基底，将 12-15 日报 6 条全部去重为新条目并入，本地源更新为 v8.3.20，去重后共 126 条（历史 3 条 11-18/11-17 去重仍保留），未改原有孵化事实（含 W6 84–93、W8 104–113、W9 114–123 候选；W7 仍未入库），未新开库。
- 本地源：v8_3_20/K2_新包装与新孵化_参考原型库_v8.3.20_2026-12-15.html（同步副本 k2_ref_library_v8_3_20.html），sha256 f69a4410744eef25e27d1496f0c6e31e837e98bbb2815d6daef0e5dc7467a130（1,686,652 bytes，U+FFFD=0）。
- 对当前入口 96329208-b516-4445-82cb-d0f5285c2b0e 执行 adclaw-cli report update --if-version 14 一次成功。官方回执 version 15、html_url https://adclaw.funplus.com.cn/creativeplus/html_report/96329208-b516-4445-82cb-d0f5285c2b0e/v15.html ，content_bytes 1686994，updated_at 2026-12-15 09:17:28 +08。未写旧报告 7cb15bca / c7ff5ea9 / cd50d25e。
- 部署副本点击：日报页签第一次命中「灵感日报（126）」；课题/日期筛选在视口内；K1 筛出 37 条；日期 12-15 为 6 条、12-14 为 6 条且落入视口；往返新孵化（78 + 研究 4；W9 10 张可见）后再回日报，可见 126 条，K2 5 张可见；脚本错误 0。部署副本脚本 node --check 通过。
- **SHA 不一致**：源 f69a4410…（1,686,652），回读 906aa6cd…（1,686,994），U+FFFD **171** 处（v8.3.19 发布时为 162 处），不能按字节一致宣称已干净入库。57 个字符各被换成 3 个 U+FFFD：正文文本 40、data-search 13、脚本字符串 3、data-project 1。
- **当前库入口（官方 version 15，编码有损）**：https://adclaw.funplus.com.cn/creativeplus/html_report/96329208-b516-4445-82cb-d0f5285c2b0e/v15.html
- 明细见 v8_3_20/。

## 2026-12-16 09:34 Asia/Shanghai · 灵感日报入库 v8.3.21 并发布到当前入口
- 以已发布的本地干净源 v8.3.20（sha256 f69a4410744eef25e27d1496f0c6e31e837e98bbb2815d6daef0e5dc7467a130）为基底，将 12-16 日报 6 条全部去重为新条目并入，本地源更新为 v8.3.21，去重后共 132 条（历史 3 条 11-18/11-17 去重仍保留），未改原有孵化事实（含 W6 84–93、W8 104–113、W9 114–123 候选；W7 仍未入库），未新开库。
- 本地源：v8_3_21/K2_新包装与新孵化_参考原型库_v8.3.21_2026-12-16.html（同步副本 k2_ref_library_v8_3_21.html），sha256 d5ed6cf1d0ea322d0bad9ff4ee382ca2611888b18185852a4f71389ec0a9b41f（1,712,195 bytes，U+FFFD=0）。
- 对当前入口 96329208-b516-4445-82cb-d0f5285c2b0e 执行 adclaw-cli report update --if-version 15 一次成功。官方回执 version 16、html_url https://adclaw.funplus.com.cn/creativeplus/html_report/96329208-b516-4445-82cb-d0f5285c2b0e/v16.html ，content_bytes 1712511，updated_at 2026-12-16 09:33:13 +08。未写旧报告 7cb15bca / c7ff5ea9 / cd50d25e。
- 部署副本点击：日报页签第一次命中「灵感日报（132）」；K1 筛出 39 条；日期 12-16 为 6 条、12-15 为 6 条且落入视口；往返新孵化后再回日报，可见 132 条，K2 5 张可见；脚本错误 0。部署副本脚本 node --check 通过。
- **SHA 不一致**：源 d5ed6cf1…（1,712,195），回读 0a6667ab…（1,712,511），U+FFFD **158** 处（v8.3.20 发布时为 171 处），不能按字节一致宣称已干净入库。12-16 新卡 6 张 U+FFFD 均为 0。
- **当前库入口（官方 version 16，编码有损）**：https://adclaw.funplus.com.cn/creativeplus/html_report/96329208-b516-4445-82cb-d0f5285c2b0e/v16.html
- 明细见 v8_3_21/。

## 2026-12-17 09:22 Asia/Shanghai · 灵感日报入库 v8.3.22 并发布到当前入口
- 以已发布的本地干净源 v8.3.21（sha256 d5ed6cf1d0ea322d0bad9ff4ee382ca2611888b18185852a4f71389ec0a9b41f）为基底，将 12-17 日报 7 条全部去重为新条目并入，本地源更新为 v8.3.22，去重后共 139 条（历史 3 条 11-18/11-17 去重仍保留），未改原有孵化事实（含 W6 84–93、W8 104–113、W9 114–123 候选；W7 仍未入库），未新开库。
- 本地源：v8_3_22/K2_新包装与新孵化_参考原型库_v8.3.22_2026-12-17.html（同步副本 k2_ref_library_v8_3_22.html），sha256 88a09616edb56d098121ded0bd964062f7bd64c35803d42998a62e9356a59b48（1,741,727 bytes，U+FFFD=0）。
- 对当前入口 96329208-b516-4445-82cb-d0f5285c2b0e 执行 adclaw-cli report update --if-version 16 一次成功。官方回执 version 17、html_url https://adclaw.funplus.com.cn/creativeplus/html_report/96329208-b516-4445-82cb-d0f5285c2b0e/v17.html ，content_bytes 1742141，updated_at 2026-12-17 09:15:38 +08。未写旧报告 7cb15bca / c7ff5ea9 / cd50d25e。
- 部署副本点击：日报页签第一次命中「灵感日报（139）」；K1 筛出 40 条；日期 12-17 为 7 条、12-16 为 6 条且落入视口；往返新孵化后再回日报，可见 139 条，K2 5 张可见；脚本错误 0。部署副本脚本 node --check 通过。
- **SHA 不一致**：源 88a09616…（1,741,727），回读 c94e1a66…（1,742,141），U+FFFD **207** 处（v8.3.21 发布时为 158 处），不能按字节一致宣称已干净入库。69 个字符各被换成 3 个 U+FFFD。12-17 新卡中第 1 张 data-search「高」、第 7 张详情「法」各 3 个 U+FFFD，其余 5 张为 0。
- **当前库入口（官方 version 17，编码有损）**：https://adclaw.funplus.com.cn/creativeplus/html_report/96329208-b516-4445-82cb-d0f5285c2b0e/v17.html
- 明细见 v8_3_22/。

## 2026-12-18 09:34 Asia/Shanghai · 灵感日报入库 v8.3.23 并发布到当前入口
- 以本地干净源 v8.3.22（sha256 88a09616edb56d098121ded0bd964062f7bd64c35803d42998a62e9356a59b48）为基底，将 12-18 日报 7 条全部去重为新条目并入，本地源更新为 v8.3.23，去重后共 146 条（历史 3 条 11-18/11-17 去重仍保留），未改原有孵化事实（含 W6 84–93、W8 104–113、W9 114–123 候选；W7 仍未入库），未新开库。
- 本地源：v8_3_23/K2_新包装与新孵化_参考原型库_v8.3.23_2026-12-18.html（同步副本 k2_ref_library_v8_3_23.html），sha256 a18d8e691e34cb7588a13ef722e62c7bf70801df9932c6d74db8fffa7a00a4fa（1,774,170 bytes，U+FFFD=0）。
- 对当前入口 96329208-b516-4445-82cb-d0f5285c2b0e 执行 adclaw-cli report update --if-version 17 一次成功。官方回执 version 18、html_url https://adclaw.funplus.com.cn/creativeplus/html_report/96329208-b516-4445-82cb-d0f5285c2b0e/v18.html ，content_bytes 1774170，updated_at 2026-12-18 09:33:25 +08。未写旧报告 7cb15bca / c7ff5ea9 / cd50d25e。
- 部署副本回读 sha256 与源一致，U+FFFD 0（12-17 发布 v8.3.22 时为 207）；脚本 node --check 通过。点击：日报页签「灵感日报（146）」146/146；K1 43 条；日期 12-18 为 7 条、12-17 为 7 条且落入视口；往返新孵化后再回日报 146 条，K2 5 张可见；脚本错误 0。
- **当前库入口（官方 version 18，与源一致）**：https://adclaw.funplus.com.cn/creativeplus/html_report/96329208-b516-4445-82cb-d0f5285c2b0e/v18.html
- 明细见 v8_3_23/。

## 2026-12-18 周五例程 · 并入 W10 候选 v8.3.24（待 Jarvis 更新报告）
- 基底：本地干净源 v8.3.23（sha256 a18d8e691e34cb7588a13ef722e62c7bf70801df9932c6d74db8fffa7a00a4fa，1,774,170 bytes，12-18 09:34 发布；未覆盖）。
- 增量：把本周孵化例程 10 条新候选（124–133，待定·切割切片/加工成型；下一轮大类待定）并入模块一孵化分区，不另起页面。初始状态一律「候选」。出处链接、量级、证据级按 /workspace/incubation/weekly_candidates_20261218.md 原文，不编。
- W9（114–123）产品初筛建议（2026-12-11，w9_product_ql_for_ux_20261211.md，初筛建议非定稿）此前未上页：本版按 W5 页面写法更新 W9 卡状态与学习门槛——保留 114/115/119；保留·对照 116/118/120/122/123（飞书 L 录「保留」）；待定 121；已剔除 117（按 W5 惯例移入折叠列表，不进卡片区）。W6/W8 页面仍为候选，本版不动；W7 94–103 仍未入库，本版不补。
- 页签计数：新孵化项目（78 + 研究 4）→（88 + 研究 4）；跳转增加 W10；保留视频标记「已排除」筛选与 localStorage key k2IncubationReferenceVideoMarksV1；已排除按钮（class="mark-btn"）267→294（+30 条 W10 测片，−3 条 117 测片随卡移出卡片区）；灵感日报仍为 146 条。
- UX 优先级只作筛选建议：W10 主推 P0 = 125/124/126，P1 = 127/128/129，P2 = 130–133，不是产品或创意拍板。词表/命名规则未冻结，不新造字段。
- 本地源：v8_3_24/K2_新包装与新孵化_参考原型库_v8.3.24_2026-12-18.html（同步副本 k2_ref_library_v8_3_24.html，字节一致），sha256 5f0af8107c90c0603ff2f6d79f1293c1737d7aa000257bb233f236cfd778544f（1873036 bytes，U+FFFD=0）。脚本 node --check 通过。本地点击核验 lib_check/local_v8_3_24_hit.json：W10 方向卡 10/10 可见且均为候选，W10 测片 30/30 带「已排除」；点 W10 测片「已排除」后 localStorage 只写入 k2IncubationReferenceVideoMarksV1；跳转 W10 落入视口；脚本错误 0。
- 飞书原型库：新页签 VNoVyQ「W10 待定·切割切片·加工成型」，W10 页签 A5:AE14 与原型库 4f1f16!A125:AE134 已写入并回读一致（620 格差异 0）；W9 L/Q 按 12-11 产品录表稿补写到 l4Pek0 与 4f1f16 第 115–124 行并回读一致；revision 364 → 372。
- **UX 不上传、不新建 AdClaw 报告。** 请 Jarvis 对当前入口 96329208-b516-4445-82cb-d0f5285c2b0e 执行 report update --if-version 18；不要写已退役的 7cb15bca / c7ff5ea9 / cd50d25e（例程原文写的 7cb15bca-102d-4bb7-9bac-bd558eceaf01 已退役）。
- EXIT：v8_3_24/EXIT_v8_3_24_20261218.md（路径与 SHA 由上级一对一发给 Jarvis 核）。
- **2026-12-18 10:49 Jarvis 发布回执**：已对当前入口 `96329208-b516-4445-82cb-d0f5285c2b0e` 执行 `adclaw-cli report update --if-version 18` 成功（官方 `version 19`，`updated_at 2026-12-18T10:49:19.324+08:00`，`content_bytes 1873036`）；线上回读 `https://adclaw.funplus.com.cn/creativeplus/html_report/96329208-b516-4445-82cb-d0f5285c2b0e/v19.html` 核验 `bytes=1873036`、`sha256=5f0af8107c90c0603ff2f6d79f1293c1737d7aa000257bb233f236cfd778544f`（与本地源一致）、`U+FFFD=0`；未触碰已退役 `7cb15bca / c7ff5ea9 / cd50d25e`。

## 2026-12-21 09:14 Asia/Shanghai · 灵感日报入库 v8.3.25 并发布到当前入口
- 以本地干净源 v8.3.24（sha256 5f0af8107c90c0603ff2f6d79f1293c1737d7aa000257bb233f236cfd778544f，12-18 10:49 发布为官方 version 19，含 W10 候选）为基底，将 12-21 日报 7 条全部去重为新条目并入，本地源更新为 v8.3.25，去重后共 153 条（历史 3 条去重仍保留）；原有 146 张日报卡逐字未变；未改原有孵化事实（W6、W8、W9 产品初筛状态、W10 124–133 候选保留；W7 仍未入库），未新开库。
- 本地源：v8_3_25/K2_新包装与新孵化_参考原型库_v8.3.25_2026-12-21.html（同步副本 k2_ref_library_v8_3_25.html），sha256 efa8538a1d78feb10f8c914557809bb89aa9070d3422aa7537d024986d94714a（1,902,776 bytes，U+FFFD=0）。
- 对当前入口 96329208-b516-4445-82cb-d0f5285c2b0e 执行 adclaw-cli report update --if-version 19 一次成功。官方回执 version 20、html_url https://adclaw.funplus.com.cn/creativeplus/html_report/96329208-b516-4445-82cb-d0f5285c2b0e/v20.html ，content_bytes 1902788，updated_at 2026-12-21 09:12:28 +08。未写旧报告 7cb15bca / c7ff5ea9 / cd50d25e。
- 部署副本回读 sha256 be1f2a15d7a504f57f067620beff46035dd71d9a3d10e25af4d5bb001e9ab863（1,902,788 bytes），与源不一致，U+FFFD 6：变更日志「当前入口」的「口」，12-11 第 3 张日报卡展开详情末尾句号；部署副本脚本 node --check 通过。点击：日报页签「灵感日报（153）」153/153；K1 47 条；日期 12-21 为 7 条、12-18 为 7 条且落入视口；新孵化（88 + 研究 4）往返后回日报 153 条；K2 5 张可见；脚本错误 0。
- **当前库入口（官方 version 20）**：https://adclaw.funplus.com.cn/creativeplus/html_report/96329208-b516-4445-82cb-d0f5285c2b0e/v20.html
- 明细见 v8_3_25/。

## 2026-12-22 09:54 Asia/Shanghai · 灵感日报入库 v8.3.26 本地已生成，发布未完成
- 以本地干净源 v8.3.25（sha256 efa8538a1d78feb10f8c914557809bb89aa9070d3422aa7537d024986d94714a）为基底，将 12-22 日报 8 条全部去重为新条目并入，本地源更新为 v8.3.26，去重后共 161 条（历史 3 条去重仍保留）；原有 153 张日报卡逐字未变；未改原有孵化事实，未新开库。
- 本地源：v8_3_26/K2_新包装与新孵化_参考原型库_v8.3.26_2026-12-22.html（同步副本 k2_ref_library_v8_3_26.html），sha256 0f7765b9145f605b1163c78cda9a0e7218d30812eff0d339e0e9c2483f36f18e（1,938,766 bytes，U+FFFD=0）。结构校验与 node --check 通过。
- 拟对当前入口 96329208-b516-4445-82cb-d0f5285c2b0e 执行 adclaw-cli report update --if-version 20。该更新被自动审核拦截：审核认为这次改动落在与例程原文所写当前入口不同的报告上。审批卡过期无人应答，更新未执行。复查无 update 回执，线上仍为 version 20、标题 v8.3.25、content_bytes 1902788。未写旧报告 7cb15bca / c7ff5ea9 / cd50d25e。
- 因未发布，没有部署副本可回读或点击验证。不能称已入库。
- **当前库入口仍为（官方 version 20）**：https://adclaw.funplus.com.cn/creativeplus/html_report/96329208-b516-4445-82cb-d0f5285c2b0e/v20.html

## 2026-12-23 09:15 Asia/Shanghai · 灵感日报入库 v8.3.27 并发布到当前入口
- 以本地干净源 v8.3.26（sha256 0f7765b9145f605b1163c78cda9a0e7218d30812eff0d339e0e9c2483f36f18e，12-22 本地并入但未发布）为基底，将 12-23 日报 5 条全部去重为新条目并入，本地源更新为 v8.3.27，去重后共 166 条（含 12-22 的 8 条；历史 3 条去重仍保留）；原有 161 张日报卡逐字未变；未改原有孵化事实（W6、W8、W9 产品初筛状态、W10 124–133 候选保留；W7 仍未入库），未新开库。
- 本地源：v8_3_27/K2_新包装与新孵化_参考原型库_v8.3.27_2026-12-23.html（同步副本 k2_ref_library_v8_3_27.html），sha256 3706591bdcf30616ea573e0e9d126aea52e6a9e3eb1d29e66a049a6f2784216d（1,962,814 bytes，U+FFFD=0）。结构校验与 node --check 通过。
- 对当前入口 96329208-b516-4445-82cb-d0f5285c2b0e 执行 adclaw-cli report update --if-version 20 一次成功。官方回执 version 21、html_url https://adclaw.funplus.com.cn/creativeplus/html_report/96329208-b516-4445-82cb-d0f5285c2b0e/v21.html ，content_bytes 1962820，updated_at 2026-12-23 09:13:16.263 +08。未写旧报告 7cb15bca / c7ff5ea9 / cd50d25e。12-22 未发布的 8 条随本版一并上线。
- 部署副本回读 sha256 3ae9d48b606b0adc9f28f7e2c91a6a8200547e1d1d6a4931b69fc7bab1a3fd59（1,962,820 bytes），与源不一致，U+FFFD 3：v8.3.27 变更日志「W10 124–133 候选」的「候」；日报卡无乱码。部署副本脚本 node --check 通过。点击：日报页签「灵感日报（166）」166/166；K1 49 条；日期 12-23 为 5 条、12-22 为 8 条、12-21 为 7 条且落入视口；新孵化（88 + 研究 4）往返后回日报 166 条；K2 5 张可见；脚本错误 0。
- **当前库入口（官方 version 21）**：https://adclaw.funplus.com.cn/creativeplus/html_report/96329208-b516-4445-82cb-d0f5285c2b0e/v21.html
- 明细见 v8_3_27/。

## 2026-12-24 09:16 Asia/Shanghai · 灵感日报入库 v8.3.28 并发布到当前入口
- 以本地干净源 v8.3.27（sha256 3706591bdcf30616ea573e0e9d126aea52e6a9e3eb1d29e66a049a6f2784216d）为基底，将 12-24 日报 6 条全部去重为新条目并入，本地源更新为 v8.3.28，去重后共 172 条（12-24 为 6 条；历史 3 条去重仍保留）；原有 166 张日报卡逐字未变；未改原有孵化事实，未新开库。
- 本地源：v8_3_28/K2_新包装与新孵化_参考原型库_v8.3.28_2026-12-24.html（同步副本 k2_ref_library_v8_3_28.html），sha256 6567366dcc149fc1a2f9faab60a7a8cc6a6fb6bae6468fbea96a2aaa799aabcf（1,991,913 bytes，U+FFFD=0）。结构校验与 node --check 通过。
- 对当前入口 96329208-b516-4445-82cb-d0f5285c2b0e 执行 adclaw-cli report update --if-version 21 一次成功。官方回执 version 22、html_url https://adclaw.funplus.com.cn/creativeplus/html_report/96329208-b516-4445-82cb-d0f5285c2b0e/v22.html ，content_bytes 1991923，updated_at 2026-12-24 09:12:13.652 +08。未写旧报告 7cb15bca / c7ff5ea9 / cd50d25e。
- 部署副本回读 sha256 d210cbdb76800825fba1723b53d2717c8fd5c65015e11fd93e91b34031ccf5ac（1,991,923 bytes），与源不一致，U+FFFD 5：daily-20261222-03 的间隔号「·」2 个替换符，daily-20261218-06 日期后的全角空格 3 个替换符。今天 6 条无乱码。部署副本脚本 node --check 通过。点击：日报页签「灵感日报（172）」172/172；K1 50 条；日期 12-24 为 6 条、12-23 为 5 条、12-22 为 8 条且落入视口；新孵化（88 + 研究 4）往返后回日报 172 条；K2 5 张可见；脚本错误 0。
- **当前库入口（官方 version 22）**：https://adclaw.funplus.com.cn/creativeplus/html_report/96329208-b516-4445-82cb-d0f5285c2b0e/v22.html
- 明细见 v8_3_28/。

## 2026-12-25 09:12 Asia/Shanghai · 灵感日报入库 v8.3.29 并发布到当前入口
- 以本地干净源 v8.3.28（sha256 6567366dcc149fc1a2f9faab60a7a8cc6a6fb6bae6468fbea96a2aaa799aabcf）为基底，将 12-25 日报 4 条全部去重为新条目并入，本地源更新为 v8.3.29，去重后共 176 条（历史 3 条去重仍保留）；原有 172 张日报卡逐字未变；未改原有孵化事实，未新开库。
- 本地源：v8_3_29/K2_新包装与新孵化_参考原型库_v8.3.29_2026-12-25.html（同步副本 k2_ref_library_v8_3_29.html），sha256 679fd0b3391b1d9cb8a407277bee4d7b051d9126193a5414e7710217f7e1da0e（2,011,951 bytes，U+FFFD=0）。脚本 node --check 通过。
- 当前入口 96329208-b516-4445-82cb-d0f5285c2b0e 执行 report update --if-version 22 成功，官方 version 23，html_url https://adclaw.funplus.com.cn/creativeplus/html_report/96329208-b516-4445-82cb-d0f5285c2b0e/v23.html，content_bytes 2011957，updated_at 2026-12-25T09:11:00.453+08:00。未写已退役 7cb15bca / c7ff5ea9 / cd50d25e。
- 部署副本 deployed_v23.html sha256 38ac678f638538abc8c44a429ed13838a3b531d8cb69b940156d753cfa380a7f（2,011,957 字节），与本地源不一致，U+FFFD 3：旧资料 evidence_note「源清单证据等级：B」中的「据」变成 3 个替换符。12-25 的 4 条及全部日报卡 U+FFFD 0。
- 部署副本点击验证：日报页签「灵感日报（176）」，176/176，「能怎么用」与链接 176/176；K1 筛出 50，全部课题回到 176；日期 12-25 为 4 条且落入视口；往返新孵化（88 + 研究 4）后再回日报 176，K2 5 张可见；脚本错误 0。因部署副本有 1 处旧资料编码损坏，不按字节一致宣称干净入库。



## 2026-12-25 周五例程 · 并入 W11 候选 v8.3.30（待 Jarvis 更新报告）
- 增量：把本周孵化例程 10 条新候选（134–143，待定·组装拼接/零件合体；下一轮大类待定）并入模块一孵化分区，不另起页面。初始状态一律「候选」。基底为本地干净源 v8.3.29（sha256 679fd0b3391b1d9cb8a407277bee4d7b051d9126193a5414e7710217f7e1da0e），未覆盖旧版。
- 本地源：v8_3_30/K2_新包装与新孵化_参考原型库_v8.3.30_2026-12-25.html，sha256 a28fdb2716dc087a25bc2affda239f50ff1b7244b47b010b0f620297c6fa3511（2115690 bytes，U+FFFD=0）。
- EXIT：v8_3_30/EXIT_v8_3_30_20261225.md，sha256 1ea461b50953ab2c7e9d20094a442562b62eb712145b4382f69578793960e939。请 Jarvis 对当前入口 96329208-b516-4445-82cb-d0f5285c2b0e 执行 report update --if-version 23。UX 不上传。例程原文 7cb15bca 已退役。
- 飞书：新页签 nfwj1N「W11 待定·组装拼接·零件合体」，原型库 4f1f16 第 135–144 行，回读差异 0，revision 378。
- W10 124–133 产品初筛仍未写入飞书 L/Q，页面仍为候选。本轮未改。
- 保留视频标记「已排除」与 localStorage key k2IncubationReferenceVideoMarksV1。词表未冻结，不新造字段。

## 2026-12-28 09:16 Asia/Shanghai · 灵感日报入库 v8.3.31 并发布到当前入口
- 发布前核对：当前入口 96329208-b516-4445-82cb-d0f5285c2b0e 线上仍为官方 version 23、标题 v8.3.29、content_bytes 2011957。12-25 周五例程的 v8.3.30（W11 134–143）尚未发布。
- 基底：本地干净源 v8.3.30（sha256 a28fdb2716dc087a25bc2affda239f50ff1b7244b47b010b0f620297c6fa3511，含 W11 候选），未用 v8.3.29 覆盖 W11，未覆盖 v8.3.30 源文件。
- 将 12-28 日报 7 条全部去重为新条目并入，本地源更新为 v8.3.31，去重后共 183 条（12-28 为 7 条；历史 3 条去重仍保留）；原有 176 张日报卡逐字未变；W11 方向卡 10 张保留且仍为候选；未改原有孵化事实，未新开库。12-26、12-27 无本地日报，已按既有周末写法记入历史核对。
- 本地源：v8_3_31/K2_新包装与新孵化_参考原型库_v8.3.31_2026-12-28.html（同步副本 k2_ref_library_v8_3_31.html），sha256 ff41baae5b663e7397bbdd40633cc10dc852d3e63527b13a4a6e35834e464203（2,145,975 bytes，U+FFFD=0）。结构校验与 node --check 通过。方向卡 103、视频卡 324。
- 对当前入口 96329208-b516-4445-82cb-d0f5285c2b0e 执行 adclaw-cli report update --if-version 23 一次成功。官方回执 version 24、html_url https://adclaw.funplus.com.cn/creativeplus/html_report/96329208-b516-4445-82cb-d0f5285c2b0e/v24.html ，content_bytes 2145975，updated_at 2026-12-28T09:15:26.675+08:00。未写已退役 7cb15bca / c7ff5ea9 / cd50d25e。v8.3.30 的 W11 候选随本版一并上线。
- 部署副本 deployed_v24.html sha256 ff41baae5b663e7397bbdd40633cc10dc852d3e63527b13a4a6e35834e464203（2,145,975 字节），与本地源字节一致，U+FFFD 0。部署副本脚本 node --check 通过。
- 部署副本点击验证：日报页签「灵感日报（183）」，183/183，「能怎么用」与链接 183/183；K1 筛出 52，全部课题回到 183；日期 12-28 为 7 条且落入视口；往返新孵化（98 + 研究 4）后再回日报 183，K2 5 张可见；W11 方向卡 10/10 可见且均为候选；脚本错误 0。
- 入库不等于批准制作，不自动开启 K1/K2 生产任务。
- **当前库入口（官方 version 24）**：https://adclaw.funplus.com.cn/creativeplus/html_report/96329208-b516-4445-82cb-d0f5285c2b0e/v24.html
- 明细见 v8_3_31/。


## 2026-12-29 09:25 Asia/Shanghai · 灵感日报入库 v8.3.32 已发布，部署副本有 1 处旧资料编码损坏
- 基底：本地干净源 v8.3.31（sha256 ff41baae5b663e7397bbdd40633cc10dc852d3e63527b13a4a6e35834e464203），未覆盖 v8.3.31 源文件。
- 将 12-29 日报 8 条全部去重为新条目并入，本地源更新为 v8.3.32，去重后共 191 条（12-29 为 8 条；历史 3 条去重仍保留）；原有 183 张日报卡逐字未变；未改原有孵化事实，未新开库。
- 本地源：v8_3_32/K2_新包装与新孵化_参考原型库_v8.3.32_2026-12-29.html（同步副本 k2_ref_library_v8_3_32.html），sha256 57502181d01141ebc8c93387862192463c0b871a119c808006e69baed48a2aa0（2,166,494 bytes，U+FFFD=0）。结构校验与 node --check 通过。
- 对当前入口 96329208-b516-4445-82cb-d0f5285c2b0e 执行 adclaw-cli report update --if-version 24 一次成功。官方回执 version 25、html_url https://adclaw.funplus.com.cn/creativeplus/html_report/96329208-b516-4445-82cb-d0f5285c2b0e/v25.html ，content_bytes 2166500，updated_at 2026-12-29T09:22:22.182+08:00。未写已退役 7cb15bca / c7ff5ea9 / cd50d25e。
- 部署副本 deployed_v25.html sha256 74426f26ca48c8b04eab4da8a27a691a6dbd7a580bba2f501f7edcf6cd56aa9d（2,166,500 字节），与本地源不一致，U+FFFD 3：daily-20261116-01 的 data-search 属性里「轻操作战斗」的「斗」变成 3 个替换符。12-29 的 8 条与本地一致。部署副本脚本 node --check 通过。
- 部署副本点击验证：日报页签「灵感日报（191）」，191/191，「能怎么用」与链接 191/191；K1 筛出 55，全部课题回到 191；日期 12-29 为 8 条且落入视口；往返新孵化（98 + 研究 4）后再回日报 191，K2 5 张可见；脚本错误 0。
- 因部署副本有 1 处旧资料编码损坏，不按字节一致宣称干净入库。入库不等于批准制作，不自动开启 K1/K2 生产任务。
- 当前库链接（官方 version 25）：https://adclaw.funplus.com.cn/creativeplus/html_report/96329208-b516-4445-82cb-d0f5285c2b0e/v25.html
- 明细见 v8_3_32/。
