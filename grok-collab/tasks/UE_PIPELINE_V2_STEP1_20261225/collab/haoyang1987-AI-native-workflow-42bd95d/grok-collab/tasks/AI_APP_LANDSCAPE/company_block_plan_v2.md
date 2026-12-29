# 公司块推进单 v2 · 「SLG 情报日报」大模块（收集层 + 筛选层 + 日报）

- 起草：2026-11-04 11:05 Asia/Shanghai｜AI 应用专家岗执行器｜状态：草案，待浩洋拍板，Jarvis 落笔｜v1 保留不动：`company_block_plan.md`
- 依据：浩洋 11-04 10:47 改口径（信息收集做成大模块：收集 + 处理筛选；筛选条件可变、信源可加；参考卡兹克；Sensor Tower 是信源；博主/游戏频道在试玩什么也算信息；日报推浩洋）；Jarvis 已对齐的结构与小项；卡兹克做法 `/workspace/echo/reports/khazix_ai_practice_20261103.md`；业务桶试点 `/workspace/echo/reports/digest_pilot_learn_biz_20261103.md`；竞品清单初稿 `/workspace/tasks/AI_APP_LANDSCAPE/competitor_list_draft.md`
- 标记：【事实】有文件/官方页/UX 报告为证｜【假设】推断｜【待验证】需实测或待补

## 0. 结论
1. **只建一个模块级 skill，建议名 `slg-intel-daily`**（SLG 情报日报），不一源一 skill。一源一个插件脚本，筛选条件写在一份配置里。原 `biz-digest-slg` 就是这个模块的「筛选 + 日报」部分，名字不再单独用。
2. **原商店监测降为收集层的一个源**（`store_public`：只看手机 SLG 的 GP + App Store，每周监测清单最多 30 款）。Sensor Tower 按三档接：①经 adclaw-cli（首选）②Sensor Tower 自己的账号 ③公开页降级。
3. **P0 本周只接不需要登录的源**，加筛选配置和日报模板，手动跑 3 天看质量。拍板前不开例程。
4. `playable-slg-hook` 和信息模块无关，维持 v1 结论：并入 `phaser-playable-release`，加共用门脚本和 Stop hook（见 §8）。`creative-brief-from-refs` 是日报的下游消费方，仍然搁置。

```mermaid
flowchart LR
  subgraph 收集层[收集层 · 每源一个插件 · 平级可加减]
    S1[sensortower<br/>应用变化/榜单] --> RAW
    S2[store_public<br/>GP+App Store 公开页] --> RAW
    S3[creator_play<br/>游戏频道/博主试玩] --> RAW
    S4[x_public] --> RAW
    S5[industry_news<br/>RSS/AIHOT] --> RAW
    S6[github] --> RAW
    S7[xiaohongshu] --> RAW
  end
  RAW[raw/ 统一条目 JSONL] --> F1[去重/已入库]
  subgraph 筛选层[筛选层 · 读 filter_rules.yaml]
    F1 --> F2[硬筛+拒收] --> F3[相关度/可行动性评分] --> F4[聚簇] --> F5[分级 S/A/B + TopN]
  end
  F5 --> R[日报 Markdown] --> J[Jarvis 例程] --> H[浩洋飞书私聊]
  R -.下游.-> C[创意/UA/素材<br/>creative-brief 搁置]
  H -.反馈.-> CFG[(filter_rules.yaml)]
  CFG -.-> 筛选层
```

## 1. 前置条件（卡点｜来源：UX 岗 11-04 群内报告【事实】）
> 不单独催登录，随本单一起交浩洋拍。

| # | 卡点 | 影响哪个源 | 拉不到时的降级做法 |
|---|---|---|---|
| P1 | 小红书需浩洋在 Jarvis 私聊登录后才能搜 | `xiaohongshu` | P0 不接；日报写一行「小红书：未登录，未采」 |
| P2 | UX Insights 在 PC Chrome 的单点登录已过期，站内数据拉不到 | 站内竞品读数（并入 `store_public` 的补充字段） | 只用公开商店页；站内字段写「需登录态·未取」 |
| P3 | 浩洋 AdClaw 账号无 KOA 投放数据权限（403） | 竞品素材读数 | 只用 AGG 和公开页；KOA 字段写「无权限（403）·待补」，不推测投放量 |
| P4 | Sensor Tower 走哪条路：公司 PC 第二轮核验 **PASS**（2026-11-05 01:29，见 `adclaw_cli_check.md`）——已装 adclaw-cli 0.3.17，身份 `haoyang.zhao`，版本更新/商店页变化/下载收入明细均可经 `sensortower call` 查到；公开页档保留为降级。Mac 仍可作备份入口 | `sensortower` | 首选 adclaw-cli；异常时降公开页档（见 §2 源表） |

## 2. 源怎么接
**统一条目格式**（每源插件都输出这一种，一行一条 JSONL；对齐卡兹克的「来源/类型/对象/摘要/回链」）：
| 字段 | 说明 |
|---|---|
| `id` | `source:指纹`（canonical_url 优先，没有就用 `平台|归一化标题|日期`） |
| `source` | 插件名，如 `store_public` |
| `type` | `app_update` / `rank_change` / `creative` / `creator_play` / `post` / `news` / `repo` |
| `object` | 对象：游戏名 + 包名/App ID，或账号名、仓库名 |
| `title` / `summary` | 原文标题；摘要（≤200 字，只摘不评） |
| `url` | 证据链接；没有就填 `null` 并标 `unverified=true`，不编 |
| `fetched_at` | 抓取时间，带时区（`+08:00`） |
| `published_at` | 原文时间，没有就填 null |
| `login_required` | true/false；`login_used`：实际用了哪个登录态（不写账号密码） |
| `metrics` | 原文给的数字（热度、排名、评分），只抄不算 |
| `raw_ref` | 快照/截图路径 |
| `lang` / `region` | 语言；商店国家 |

**插件约定**：每源一个目录 `sources/<name>/`，内含 `fetch.(py\|ps1)`（只负责抓，输出 `raw/<name>/YYYYMMDD.jsonl`）、`source.yaml`（启停、频率、登录态、机器、限频、对象清单路径）、`README.md`（≤30 行：信源、限频、常见失败）。插件不做打分，失败时写 `raw/<name>/YYYYMMDD.error` 并跳过，不拖垮整份日报。
**新增源的步骤**：① UX 写 `source.yaml` 草稿，说明能映射到哪条业务线 → ② 交公司 PC Codex 写 `fetch` 脚本，按统一格式自测 20 条 → ③ 在 `sources.yaml` 登记为 `enabled: trial`，试跑 3 天，日报里单列「试用源」→ ④ 浩洋看过日报后转成 `enabled: true`，或删掉。筛选层不用改。

**源清单**
| 源（插件名） | 内容 | 需登录 | 机器 | 频率（Asia/Shanghai） | 卡点 / 降级 | 期 |
|---|---|---|---|---|---|---|
| `store_public` | GP + App Store 手机 SLG 公开页（iOS ID 补齐前只盯 GP，Jarvis 11-04 定；P0 先用 UX 监测清单 v1.1 前 15 款，上限 30 款/28 款确定 SLG，见 `competitor_watchlist_v1.md`）：版本、更新说明、截图/视频区、评分 | 否 | 公司 PC Codex | 每日 06:30 抓，有变化才进日报 | 清单待定（最多 30 款，UX 出、浩洋定；K1 Steam/PC 不进；Tiles Survive! 建议作对照组待定） | P0 |
| `sensortower` ① 经 adclaw-cli（首选） | 下载/收入/榜单；**版本与商店页变化明细【事实：能】**（第二轮 PASS，见 `/workspace/tasks/AI_APP_LANDSCAPE/adclaw_cli_check.md`）；`r`/`u` 单位【待验证】 | 是（浩洋工作账号 haoyang.zhao） | 公司 PC 已可用（BJQJPC-0853，adclaw-cli 0.3.17）；Mac 可作备份 | 每日 06:30 | 见 P4；异常降公开页 | P1 |
| `sensortower` ② 自有账号/API | 见下方核实结果 | 是（API token） | 公司 PC | 每日 | 账号未确认 | P1 备选 |
| `sensortower` ③ 公开页降级 | 官方公开博客、公开报告/榜单文章 | 否 | 公司 PC Codex | 每周一 | 只有趋势，没有逐款明细 | P0 |
| `creator_play` | 各平台游戏频道/博主今天在玩什么（标题、简介、发布时间） | 多数否；部分平台【待验证】 | 公司 PC Codex | 每日 06:30 | 频道/博主名单：UX `creator_sources_v1.md`（42 个，P0 候选 15 个，含采集方式列）；只读标题和简介，不下载、不搬运 | 免登录档（YouTube RSS、X、TapTap 榜单）P0（Jarvis 11-04 定）；Twitch（需注册开发者）、Reddit（需换出口）、B站（风控）、TikTok/抖音/小红书 留 P2 |
| `x_public` | 海外 UA/创意/SLG/playable 公开帖 | 公开可扫；完整时间线可能要登录 | 公司 PC Codex | 每日 | 账号清单待 UX 列 | P0 |
| `industry_news` | AIHOT（API/RSS）+ 行业 newsletter RSS | 否 | 公司 PC Codex | 每日 | RSS 订阅列表待补，不编 | P0 |
| `github` | Trending/指定主题：agent 编排、素材流水线、playable 工具 | 否 | 公司 PC Codex | 每日 | — | P0 |
| `feishu_internal` | 飞书已有定期材料（只读）：KOA 竞品周报（双周）、宋嫣 SLG 新品监控（带评级）、休闲周盘点、UX 新游榜 | 飞书现有权限 | Jarvis 飞书情报链路 | 跟各自原周期 | 已经过一轮人工判断，噪音低（Jarvis 11-04 定） | P0 |
| `datalens_creative` | Datalens 竞品创意精选（每周一期，如 10-21～27 期 17 款原型、201 条视频【事实，UX 报】） | 现有权限 | 公司 PC / Jarvis | 每周 | 直接接「今日素材选题候选」（Jarvis 11-04 定） | P0 |
| `ad_library_public` | Meta Ad Library、TikTok Creative Center 公开网页：竞品在投素材 | 否【待验证：批量抓是否限频】 | 公司 PC Codex | 每日 | 抓不了改手动看 | P0 试一次（浩洋 11-04 11:38 同意） |
| `agg` | AGG（AppGrowing，经 adclaw-cli）竞品在投素材；查询只放公开产品名，不放内部信息 | 是 | 公司 PC（adclaw-cli 已核通，见 `adclaw_cli_check.md`） | 每日 | 可解挂试跑；只查公开产品名 | P1 |
| `own_perf` | 自家素材投放达标回流（经 adclaw-cli/AGG），日报中与竞品同类动作对照 | 是 | 公司 PC（同上） | 每日 | 可随 `agg` 解挂试跑 | P1 |
| `steam_charts` | Steam 新品与热销榜公开数据 | 否 | 公司 PC Codex | 每周 | **单独一条线给孵化**，筛选配置与 SLG 日报分开，不混入 | P1 |
| `xiaohongshu` | 素材形态/钩子灵感、低粉爆文 | 是 | 跟 P1 登录在哪走【待验证】 | 每日 | P1：未登录就不接 | P1 |
| `ux_insights` / `agg` | 站内竞品、AGG 素材读数 | 是 | 公司 PC Chrome | 每周 | P2/P3，见上 | P1 |

**Sensor Tower 核实（2026-11-04 WebSearch/WebFetch）**
- 【事实】官方 Connect 页写明提供 API、Scheduled Data Feed（每日 CSV/Parquet）、Snowflake，还能对指定 app/发行商/品类配邮件或 Slack 提醒：https://sensortower.com/product/connect
- 【事实】官方 MCP Server：2026-07 上线，给有 Sensor Tower **API 订阅**的客户用，凭现有凭据接到 ChatGPT/Claude 等工具：https://sensortower.com/blog/introducing-the-sensor-tower-mcp-server ，https://sensortower.com/mcp-server-demo
- 【事实，第三方】API 文档要登录才能看（`app.sensortower.com/api/docs` 会跳转到登录页），用 token 鉴权：https://trysonar.app/blog/sensor-tower-api 。社区封装列出的端点里有下载/收入估算 `sales_report_estimates`、品类排名、广告素材 `ad_intel/creatives`、**版本/更新历史** `app_update/get_app_update_history`、`apps/version_history`：https://github.com/wfansh/openclaw-skills/blob/main/sensor-tower/SKILL.md ，https://rdrr.io/cran/sensortowerR/src/R/st_sales_report.R
- 【待验证】我们的权限包不包含 API；包含的话，上面这些端点是否都开通（社区资料不代表官方保证）。
- 【事实，公司 PC 核验 2026-11-05】公司 PC 已装 adclaw-cli 0.3.17，身份 `haoyang.zhao`；Sensor Tower 经 adclaw-cli 可查版本更新、商店页变化与下载/收入明细（样例 Whiteout Survival）。详见 `/workspace/tasks/AI_APP_LANDSCAPE/adclaw_cli_check.md`。
- 【待验证】box 上仍没装 adclaw-cli（11-04 10:55）；`get_sales_report_estimates` 返回字段 `r`/`u` 的单位与币种未在原始响应中标注。

## 3. 筛选配置怎么放
- 建议路径：`/workspace/tasks/SLG_INTEL/config/filter_rules.yaml`（主本在 box，跟规则层一样走 git 并同步 GitHub；公司 PC 跑之前拉最新版，并在日报尾部记它的 SHA）。源的启停写在同目录 `sources.yaml`。新目录和任务卡由 Jarvis 建。
- 示例字段：
```yaml
version: 0.1            # 每次改动 +0.1，日报尾部写版本与 SHA
anchor: "用 AI 赋能海外买量 SLG 发行与团队"
topics:                 # 命中至少一个才进评分（硬筛）
  - {key: creative, words: [素材, 钩子, creative, hook, end card]}
  - {key: playable, words: [试玩, playable, interactive ad]}
  - {key: ua, words: [买量, UA, CPI, ROAS, 投放, creative testing]}
  - {key: competitor, words: [版本更新, 新赛季, 榜单, 新品测试]}
  - {key: agent_ops, words: [agent, skill, workflow, 自动化]}
score:                  # 每维 0-2，满分 10（沿用 digest 试点 §4.3 五维）
  dims: [D1_素材试玩下一步, D2_新机制新形态, D3_竞品读数, D4_AI工作流可抄, D5_海外UA语境]
actionable_gate: true   # 写不出一句具体「下一步」就直接降到 C
heat: {min_for_A: null, never_alone_S: true}   # 热度门槛，只作参考
grades: {S: ">=8 且 D1或D4=2", A: "6-7", B: "4-5", C: "<4 不进正文"}
topn: {total: 12, competitor: 5, creator_play: 3, tools: 3}
reject:                 # 拒收规则
  - 大模型八卦/融资新闻
  - 国内短视频带货
  - 非 SLG 品类买量且无可迁移点
  - AI 写作变现、情绪鸡汤
  - 无链接且无法标注来源的转述
cluster: {window_days: 7, same_object_merge: true}
```
- **谁能改**：浩洋可以直接改，或口头交代 Jarvis 落笔；UX 可以提 PR 式改动建议（写进日报「配置建议」栏），浩洋同意后由 Jarvis 合入。我维护评分口径的说明和模型路由。
- **改完怎么生效**：下一次跑筛选时读最新版，不用重抓（raw/ 留 7 天，必要时可以用新配置重筛当天的数据）。
- **去重与聚簇**：先按 `id` 指纹去重，7 天内见过的跳过（`state/seen.jsonl`，沿用试点 §4.6）。聚簇规则：同一个 `object` 的同一类事件（如同款游戏的版本更新 + 博主试玩 + X 讨论）合成一条主条目，其余放进 `also_seen`；聚簇只合并，不改原文。

## 4. 日报格式与推送
- 文件：`<公司PC>\slg_intel\reports\slg_intel_YYYYMMDD.md`，同步回 box `/workspace/tasks/SLG_INTEL/reports/`（路径待 Jarvis 建卡时定）。
- 结构：① 今日 TopN（S 置顶，含负责人建议）② 竞品变化（版本/商店页/榜单）③ 博主和频道在玩什么 ④ 工具与 AI 工作流 ⑤ **今日素材选题候选**（3–5 条，见下）⑥ 待验证与未采（含卡点源一行一个）⑦ 配置建议与统计（采集数/入报数/拒收数，配置版本 SHA）。
- 每条字段：标题｜源｜对象｜级（五维简表）｜【事实】原文摘录｜【假设】对我们的含义｜【待验证】｜证据链接（没有就写「未核实」）｜下一步｜建议交给谁（创意/UA/素材/Web/UX）｜是否用了登录态。
- **今日素材选题候选**（决策栏，11-04 浩洋提「找信息→研究→决策」，Jarvis 定加此栏）：每条写 候选编号 `SEL-YYYYMMDD-n`｜依据（引用上面条目编号与证据链接）｜建议做什么（题材/首 3 秒动作/形式：视频或试玩）｜适用项目（K1/K2/NEO/孵化）｜置信度（高/中/低，低的标【假设】）。浩洋在飞书逐条回「做 / 不做 / 改：…」。
- **回流**：①「做」→ Jarvis 当天转创意策划开任务卡，卡里记 `SEL` 编号和日报链接；②「不做」及原因、未回复的候选，一并记入 `/workspace/tasks/SLG_INTEL/feedback/selection_log.csv`（日期、SEL、决定、原因、源、标签）；③ 每周一由我按 `selection_log` 统计各源/各标签的采纳率，出 `filter_rules.yaml` 权重与拒收规则调整建议，浩洋同意后 Jarvis 合入；样本不足 10 条的不调。原 P2「有用/没用」反馈并入此回流。
- 推送：**每天 09:00**（建议，抓取 06:30，筛选 07:30）推浩洋飞书私聊；跟现有课题汇总分开发、错开时间（课题汇总的现有时间点【待验证】，由 Jarvis 核对）。飞书推送**走 Jarvis 例程**：UX 产出文件，Jarvis 读完私聊浩洋，不发群（AGENTS §5.1）。
- 周报：保留一份轻周报（周一合进日报的末节）：本周 S 级回顾、被采纳的下一步、源的增减建议、配置改动记录。不单独再开一个例程。

## 5. 执行分工
| 角色 | 做什么 |
|---|---|
| UX（主跑） | 维护源清单、对象清单（监测 30 款、待 UX 列的博主/频道）；每天读日报做质量检查；提配置建议；一次报 Jarvis |
| 公司 PC Codex | 抓取和登录态采集（runner 一次跑完写 EXIT，不在会话里轮询，`RUNNING.lock` 防重启，§6.1 第 1、4 条）；**规则清楚的抓取用 6.1 sol/terra max，筛选判断用 astra max，priority 不开**（§6.1 第 3 条）；一会话一阶段：抓取 / 筛选分两次 |
| Jarvis | 编排例程、建任务卡和 BRIEF、推飞书私聊、落笔配置改动 |
| AI 应用专家（我） | 维护模型路由与筛选口径说明；每周去重和规则建议（AGENTS §0） |
| 浩洋 | 定监测清单、改筛选条件、拍板源的增减 |
- 机器口径：v2 按 Jarvis 结构，采集放**公司 PC**（取代 digest 试点原定的家里 PC）。小红书个人号登录放哪台机器另定（见 P1）。

## 6. 原四个 Skill 归位
| 原名 | v2 归位 |
|---|---|
| `competitor-store-watch` | 收集层源 `store_public`（加 Sensor Tower 应用变化作为互补），不单独建 skill |
| `biz-digest-slg` | 本模块的筛选 + 日报，即 `slg-intel-daily`。接手 digest 试点的**业务桶**；**学习桶留在原试点**（英语/MBA/Echo，不进本模块，也不用公司 PC），两边配置和日报文件都分开 |
| `playable-slg-hook` | 和信息模块无关，并入 `phaser-playable-release` + 共用门脚本 + Stop hook（§8） |
| `creative-brief-from-refs` | 日报下游消费方（S 级素材条目 → 创意 brief），仍搁置；P2 跑稳后再评估 |

- 从缺口里拿掉：海外 UA「素材→投放→MMP→自动停预算」公开 SOP **搁置，等浩洋重新做投放再说**（浩洋 11-04 10:50 定）。本模块不收集也不整理这类 SOP。

## 7. 分期（拍板前不开例程）
| 期 | 内容 | 怎么算成 |
|---|---|---|
| **P0（本周）** | 接不需要登录的源：`store_public`（清单定后）、`sensortower` 公开页档、`x_public`、`industry_news`、`github`，以及 `creator_play` 免登录档（YouTube RSS、X、TapTap 榜单）、`feishu_internal`、`datalens_creative`、`ad_library_public`（试一次）；P0 起执行「同对象同天合成一条」；建 `filter_rules.yaml` v0.1 和日报模板；**手动**跑 3 天 | 3 天都出日报；每条有证据链接或标「未核实」；0 编造；浩洋觉得「值得看」的条目 ≥3 条/天；拒收里误杀 ≤2 条/天（UX 抽查） |
| **P1** | 登录态源：adclaw-cli 的 Sensor Tower（或自有账号）、小红书、UX Insights、AGG；开定时例程 | 连续 5 个工作日 09:00 准时推送；登录失效时日报写明降级，不中断 |
| **P2** | `creator_play` 其余平台（Twitch/Reddit/B站/TikTok/抖音/小红书）、跨源聚簇、反馈回流（浩洋在日报上标「有用/没用」→ 每周调 `filter_rules.yaml` 的权重和拒收规则） | 聚簇后重复条目明显下降；配置每周至少一次有据可查的调整；至少 1 条 S 级被创意或 UA 采纳 |

## 8. 试玩硬门（单列，和信息模块无关，保留 v1 结论）
- `playable-slg-hook` 不新建，并入 `/workspace/tasks/_rules/skills/phaser-playable-release/SKILL.md`。
- 第 1 层（主）：把各 runner 里重复的 GATE 段抽成共用门脚本（参考 `/workspace/tasks/INC_B_VID01/runner_incb024_gate/run_incb024_gate.ps1`），补四项：CTA 可点并触发渠道接口、音频策略、bot 改成硬门、包体按 v1.1 §6.1 分档。只有 runner 能写 EXIT，STATUS 不写结论。
- 第 2 层（辅）：Codex `Stop` hook，官方支持（https://developers.openai.com/codex/hooks ），block 的效果是让 Codex 接着干。K2B runner 带 `--disable hooks`，所以只在非 K2B 任务上试。PC 上 `codex exec` 会不会触发 Stop【待验证】。
- 必 FAIL 样本、影响范围、回滚：同 v1 §7。

## 9. 守规则
- 不整仓接入外部 skill 仓（卡兹克/AIHOT 开源引擎只学做法，不复制原文；浩洋 10-30 22:33）。
- 只读采集：不点赞、不评论、不关注；付费墙不贴全文；不把 FunPlus 未公开数据送外部服务。
- 新建模块 skill、建 `SLG_INTEL` 任务卡、开例程、改 `phaser-playable-release`：浩洋拍板，Jarvis 落笔。两阶段审查只用在门脚本这类高风险多文件改动上。

## 【需浩洋决定】
1. ~~**公司 PC 是否装 adclaw-cli 并登录**~~ → 【已核实 2026-11-05】已装 0.3.17 且 `haoyang.zhao` 可用；Sensor Tower 首选档可接（见 `adclaw_cli_check.md`）。是否立刻把 `sensortower`① / `agg` 推进程，仍请拍板。
2. **日报推送时间**：建议每天 09:00 推飞书私聊，跟课题汇总分开发？
3. 模块方案：只建一个 `slg-intel-daily`，原四个按 §6 归位，P0 本周只接不登录的源、手动跑 3 天。同意否？
4. 每周监测清单（最多 30 款手机 SLG，UX 从 `competitor_list_draft.md` 出）由你定稿；Tiles Survive! 作对照组要不要（它是自家包 `com.funplus.ts.global`）？
