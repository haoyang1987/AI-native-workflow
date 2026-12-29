# 个人选题台 · 正式数据起步填充记录（2026-12-11 北京时间）

- 目标：https://topics.haoyang-lab.org 对应 D1 `side-topics-db`（id 4cce5249-bb5f-4294-998a-ca8fc5f1a1f2）。
- 触发：浩洋 19:49「个人工作台的部分，也可以先开始填充正式数据了」；19:56 补充赛道口径「一个是看下市面上的趋势情况，另外一个是考虑我自身的优势出发有什么赛道可以做」。
- 本次为起步填充。两条赛道在 `topics.track` 分开标为「市场趋势」「自身优势」，两条口径另记在 `sources`。
- 写入时间：2026-12-11 20:02（北京时间）。写入方式：D1 SQL 文件 `fill.sql`，按现有 intake 的结构写 clues → topics → topic_clues(seed) → observations(raw)。
- 未改 Worker 代码、页面、登录锁、域名，未部署。

## 小红书

- 未能核对。2026-12-11 19:52–19:53（北京时间）从本机（出口在美国）访问 xiaohongshu.com 的首页、explore 页和一条已知笔记页（6adc91d8000000001901dc00），都被 302 转到 rednote.com 登录页，或落到安全校验 404；带分享参数的 rednote 笔记页能打开，但页面数据里 `noteData.data` 为空，标题、正文、作者和互动数都没有。没有登录，也没有绕过登录墙。
- 所以改用能公开打开核对的 B 站和 YouTube 公开页。B 站 www 视频页从本机返回 412，改读同一视频的公开移动版页面 m.bilibili.com/video/{BV}，页面标题和内嵌数据里的 BV 号、标题、作者、发布时间、播放/点赞/收藏/评论都可核对。YouTube 读公开观看页；部分视频的播放器状态是 LOGIN_REQUIRED，但观看页上的标题、频道、发布日期、播放量仍能看到。

## 各表条数

| 表 | 写入前 | 写入后 |
|---|---|---|
| clues | 0 | 28 |
| topics | 0 | 28 |
| topic_clues | 0 | 28 |
| observations | 0 | 28 |
| issue_versions | 0 | 0 |
| feedback | 0 | 0 |
| saved | 0 | 0 |
| sources | 0 | 4 |
| audit_log | 1 | 2 |

写入前 audit_log=1 是 20:00（北京时间）的 cron 心跳记录，不是内容数据。

## 逐条记录

核验结果：28 条在写入前都打开公开页核对过标题、作者和发布时间，`verify_status=ok`；写入后 20:03–20:04（北京时间）又重新打开全部 28 条，标题和作者 28/28 一致。互动数是页面公开数据里读到的累计数，只放在 observations.meta_json，`interaction_delta` 全部留空。

### 市场趋势（13 条）

| # | 平台 | 标题 | 作者 | 发布时间 | 链接 | 页面读到的累计互动 | 方向 | 依据 | 复查 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | YouTube | The new rules of social media ／ 2027 trends everyone should know | Jade Beason | Oct 28, 2026 | https://www.youtube.com/watch?v=bqTY7eKWQPo | views=123715；likes=2473 | 海外创作者讨论 2027 社媒趋势与内容规则 | — | 一致（2026-12-11T20:03:51+08:00） |
| 2 | YouTube | Everything You Need to Know About Social Media in October 2026 | GaryVee | Oct 14, 2026 | https://www.youtube.com/watch?v=aCw9gmDlDtc | views=312207；likes=3157 | 海外创作者讨论 2027 社媒趋势与内容规则 | — | 一致（2026-12-11T20:03:52+08:00） |
| 3 | YouTube | The Only Social Media Strategy You Need to Crush It in 2027 | GaryVee | Sep 4, 2026 | https://www.youtube.com/watch?v=SqMcqr1RgAM | views=162695；likes=2606 | 海外创作者讨论 2027 社媒趋势与内容规则 | — | 一致（2026-12-11T20:03:54+08:00） |
| 4 | YouTube | YouTube Has Changed. Here's What I’m Doing Differently in 2027 | Think Media Podcast | Dec 8, 2026 | https://www.youtube.com/watch?v=wPUDOOdDF6M | views=50107；likes=1190 | 海外创作者讨论 2027 社媒趋势与内容规则 | — | 一致（2026-12-11T20:03:56+08:00） |
| 5 | YouTube | How "Regular" Creators will Win on YouTube in 2027 | vidIQ | Nov 13, 2026 | https://www.youtube.com/watch?v=0ItnO8Uuq58 | views=41114；likes=988 | 海外创作者讨论 2027 社媒趋势与内容规则 | — | 一致（2026-12-11T20:03:58+08:00） |
| 6 | YouTube | I'm Begging You To Create Content Like This in 2027 (Storytelling) | Jun Yuh | Nov 22, 2026 | https://www.youtube.com/watch?v=tUJgaUXyCfs | views=89621；likes=2120 | 海外创作者讨论 2027 社媒趋势与内容规则 | — | 一致（2026-12-11T20:03:59+08:00） |
| 7 | YouTube | 5 Social Media Predictions for 2027  (What Artists, Creators & Small Businesses Need to Know) | Bailey ／ Artist Growth Strategist | Dec 1, 2026 | https://www.youtube.com/watch?v=QQ_UPV12avQ | views=50；likes=1 | 海外创作者讨论 2027 社媒趋势与内容规则 | — | 一致（2026-12-11T20:04:01+08:00） |
| 8 | B站 | 2026内容趋势 | 亲爱的安先生_ | 2026-09-11 | https://www.bilibili.com/video/BV1EQYL6bEZ5 | views=5093；likes=160；favorites=326；replies=7 | 中文创作者谈内容/流量趋势 | — | 一致（2026-12-11T20:03:14+08:00） |
| 9 | B站 | 深度解析下行周期，自媒体2大流量趋势 | 李守洲 | 2026-11-04 | https://www.bilibili.com/video/BV1uBx96TE5o | views=1298；likes=58；favorites=159；replies=1 | 中文创作者谈内容/流量趋势 | — | 一致（2026-12-11T20:03:16+08:00） |
| 10 | B站 | 自媒体之后，是自应用？抖音兴趣卡、B站 Toy、小红书小工具我扒了一遍 | 徐兆猛 | 2026-12-07 | https://www.bilibili.com/video/BV16rkDzvE1C | views=1910；likes=84；favorites=194；replies=21 | 平台内小应用形态（小红书小工具、抖音兴趣卡、B站 Toy） | — | 一致（2026-12-11T20:03:19+08:00） |
| 11 | B站 | Kimi一键上架小红书小工具，普通人开启小红书无限想象 | AI创造加 | 2026-12-01 | https://www.bilibili.com/video/BV19u1Yz5E39 | views=348；likes=11；favorites=7；replies=0 | 平台内小应用形态（小红书小工具、抖音兴趣卡、B站 Toy） | — | 一致（2026-12-11T20:03:22+08:00） |
| 12 | B站 | 从0到1，用AI做一个小红书小工具｜开发、上传与手机实测 | 喘喘猴儿 | 2026-11-07 | https://www.bilibili.com/video/BV1HZ4j6QEKE | views=775；likes=28；favorites=35；replies=10 | 平台内小应用形态（小红书小工具、抖音兴趣卡、B站 Toy） | — | 一致（2026-12-11T20:03:25+08:00） |
| 13 | B站 | 小红书小工具入门｜从 0 做一个番茄钟 | 泉凭感觉 | 2026-11-25 | https://www.bilibili.com/video/BV1Puyzz1EvR | views=114；likes=4；favorites=3；replies=0 | 平台内小应用形态（小红书小工具、抖音兴趣卡、B站 Toy） | — | 一致（2026-12-11T20:03:27+08:00） |

### 自身优势（15 条）

| # | 平台 | 标题 | 作者 | 发布时间 | 链接 | 页面读到的累计互动 | 方向 | 依据 | 复查 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | B站 | 别折腾多Agent框架了！我用DeepSeek Harness加文件夹搭出创作流水线 | NodeByAI | 2026-12-08 | https://www.bilibili.com/video/BV1S3C8zbEyo | views=175；likes=22；favorites=20；replies=33 | 多 Agent / AI 工作流做内容 | 已知背景：长期搭多 agent 与 Codex/AI 工作流（按已知背景推断，待他确认） | 一致（2026-12-11T20:03:30+08:00） |
| 2 | B站 | 多Agent如何协同干活：三条分工原则+本地工作流实操 #agent #gemini #codex #分享我的实用经验 | ai发现 | 2026-12-09 | https://www.bilibili.com/video/BV13zCvz1ERr | views=141；likes=1；favorites=4；replies=2 | 多 Agent / AI 工作流做内容 | 已知背景：长期搭多 agent 与 Codex/AI 工作流（按已知背景推断，待他确认） | 一致（2026-12-11T20:03:33+08:00） |
| 3 | B站 | 【AI实战·全11集】自媒体 Agent 全栈实战｜从选题到成片全自动 | 橘醒时代 | 2026-12-06 | https://www.bilibili.com/video/BV1bqCMzwEty | views=191；likes=0；favorites=2；replies=0 | 多 Agent / AI 工作流做内容 | 已知背景：长期搭多 agent 与 Codex/AI 工作流（按已知背景推断，待他确认） | 一致（2026-12-11T20:03:36+08:00） |
| 4 | B站 | 【小白必看】一口气搞懂：AI到底怎么帮你做自媒体！ | GenJi是真想教会你 | 2026-11-29 | https://www.bilibili.com/video/BV1Vd15zcErL | views=896543；likes=17673；favorites=12755；replies=569 | 多 Agent / AI 工作流做内容 | 已知背景：长期搭多 agent 与 Codex/AI 工作流；游戏发行和创意方向工作（按已知背景推断，待他确认） | 一致（2026-12-11T20:03:38+08:00） |
| 5 | YouTube | My Multi-Agent Claude Code Setup (steal my workflows!) | AI with Avthar | May 29, 2026 | https://www.youtube.com/watch?v=B8kSsEDk0TQ | views=13424；likes=162 | 多 Agent / AI 工作流做内容 | 已知背景：长期搭多 agent 与 Codex/AI 工作流（按已知背景推断，待他确认） | 一致（2026-12-11T20:04:03+08:00） |
| 6 | YouTube | How to Automate Content Creation With Claude AI (Full Workflow) | AI Master | Sep 18, 2026 | https://www.youtube.com/watch?v=JZ-XHoiyFqI | views=56623；likes=354 | 多 Agent / AI 工作流做内容 | 已知背景：长期搭多 agent 与 Codex/AI 工作流（按已知背景推断，待他确认） | 一致（2026-12-11T20:04:04+08:00） |
| 7 | B站 | Vibe Coding 做出小工具以后，怎样让人愿意天天用？从 Antigravity 的积雪聊软件手感 | 钟钟AIZz | 2026-12-08 | https://www.bilibili.com/video/BV1zjCgzWEYv | views=118；likes=3；favorites=2；replies=0 | 用 AI 做小工具 | 已知背景：副业侧做过小工具探索（按已知背景推断，待他确认） | 一致（2026-12-11T20:03:41+08:00） |
| 8 | B站 | 我把小游戏塞进小红书小工具，部署成功了，审核却把我整不会了 | 陈虾仁AI策划 | 2026-09-02 | https://www.bilibili.com/video/BV1gAtS6aEBy | views=1096；likes=20；favorites=25；replies=2 | 用 AI 做小工具 | 已知背景：副业侧做过小工具探索（按已知背景推断，待他确认） | 一致（2026-12-11T20:03:43+08:00） |
| 9 | YouTube | How to Create and Monetize AI Short Dramas with Dreamina Drama Studio | AI News | Dec 8, 2026 | https://www.youtube.com/watch?v=PXAHoyR6WTM | views=39958；likes=2299 | AI 短剧 / AI 漫剧 | 已知背景：副业侧做过短剧方向探索（按已知背景推断，待他确认） | 一致（2026-12-11T20:04:06+08:00） |
| 10 | YouTube | How to Make Short Dramas Better than 99% of People (with AI) | Thomas Creates | Nov 28, 2026 | https://www.youtube.com/watch?v=sR0UmkyYAr8 | views=28870；likes 页面未显示，留空 | AI 短剧 / AI 漫剧 | 已知背景：副业侧做过短剧方向探索（按已知背景推断，待他确认） | 一致（2026-12-11T20:04:08+08:00） |
| 11 | B站 | 从零做 AI 漫剧全套教程（2026全新内容），剧本+生图+成片全套实操教学，手把手教你4小时快速掌握制作AI漫剧 | PS教程 | 2026-12-10 | https://www.bilibili.com/video/BV1FQC7zCEeg | views=1064；likes=144；favorites=121；replies=1 | AI 短剧 / AI 漫剧 | 已知背景：副业侧做过短剧方向探索（按已知背景推断，待他确认） | 一致（2026-12-11T20:03:46+08:00） |
| 12 | YouTube | The New Rules of Faceless YouTube (From a Channel That's 100% Faceless) | Erik Kos | Nov 30, 2026 | https://www.youtube.com/watch?v=M8BjWicRESo | views=38503；likes=654 | YouTube 不露脸频道 / AI 视频变现 | 已知背景：副业侧做过 YouTube 变现方向探索（按已知背景推断，待他确认） | 一致（2026-12-11T20:04:10+08:00） |
| 13 | YouTube | YouTube Is Demonetizing These 15 Faceless Niches (DON'T Start One) | Arnas St | Dec 5, 2026 | https://www.youtube.com/watch?v=SJtwj_OwU-A | views=220143；likes 页面未显示，留空 | YouTube 不露脸频道 / AI 视频变现 | 已知背景：副业侧做过 YouTube 变现方向探索（按已知背景推断，待他确认） | 一致（2026-12-11T20:04:12+08:00） |
| 14 | YouTube | How To Start a Faceless YouTube Channel in 2027 with Claude | Skai Generated | Nov 29, 2026 | https://www.youtube.com/watch?v=1T0iHZKuebw | views=27589；likes 页面未显示，留空 | YouTube 不露脸频道 / AI 视频变现 | 已知背景：副业侧做过 YouTube 变现方向探索（按已知背景推断，待他确认） | 一致（2026-12-11T20:04:13+08:00） |
| 15 | B站 | 不露脸不出镜，老外靠YouTube月入13万美金，2026年最新玩法全拆解 | 猎者出海 | 2026-07-04 | https://www.bilibili.com/video/BV12gMA6rEw7 | views=6691；likes=259；favorites=779；replies=7 | YouTube 不露脸频道 / AI 视频变现 | 已知背景：副业侧做过 YouTube 变现方向探索（按已知背景推断，待他确认） | 一致（2026-12-11T20:03:49+08:00） |

## 趋势与优势的判断边界

- 市场趋势：每条都是单条线索，topics.gaps 带 `single_clue`、`not_clustered`、`trend_not_confirmed`。可以观察到的相近方向：(1) 2026-10 至 12 月，多位海外独立创作者（Jade Beason、GaryVee 两条、Think Media Podcast、vidIQ、Jun Yuh、Bailey）发布 2027 社媒/YouTube 趋势或策略内容；(2) 2026-09 至 12 月，多位 B 站独立作者（徐兆猛、AI创造加、喘喘猴儿、泉凭感觉）讨论平台内小应用形态，如小红书小工具、抖音兴趣卡、B站 Toy。这只是线索聚集，没有写成「趋势已确认」。
- 自身优势：全部标「按已知背景推断，待他确认」。推断依据：多 Agent / AI 工作流做内容 ← 长期搭多 agent 与 Codex/AI 工作流；用 AI 做小工具 ← 副业侧做过小工具探索；AI 短剧 / AI 漫剧 ← 副业侧做过短剧方向探索；YouTube 不露脸频道 / AI 视频变现 ← 副业侧做过 YouTube 变现方向探索。游戏发行和创意方向的背景没有单独展开成赛道，也没有写入任何公司素材、账号、数据。
- 未写入：演示数据、设计稿示例、租房/做饭/独居/存钱/健身/穿搭等泛生活条目（19:56 口径前搜过，未写入）、公司素材、飞书、DataLens、SLG 创意库、业务总控数据、Obsidian 笔记。

## 仍为空的字段和表

- observations.interaction_delta：28 条全空（只有一次观测，没有增量）。
- topics.reader_question、topics.angle：全空（没有生成读者问题或切入角度）。topics.featured 全为 0。
- issue_versions=0（日报未冻结）、feedback=0、saved=0。
- 没有做跨作者归组，topic_clues 每条都是 seed。

## 文件

- `fill.sql` 写入 SQL；`fill_rows.json` 逐条结构化记录；`verify_bili.json`/`verify_yt.json` 已被复查覆盖，写入前的核对结果在 `recheck/verify_*_before.json`，复查结果在 `recheck/verify_*_after.json`；原始页面在 `raw/` 与 `recheck/raw/`；`counts_before.json`、`counts_after.json`、`db_after_rows.json`、`write_result.json`。
