# 双工作台全面评审报告（业务总控工作台 + 个人选题台）

> **评审范围**：只读核查交接包 `handoff_two_workbenches_20261211_v2` 全部源码、SQLite 线上库副本、部署脚本、设计方案与浩洋原话时间线（覆盖业务总控工作台拆分版 `01_业务总控工作台/d_拆分改版_20261211/` 与个人选题台 `02_个人选题台/b_实现源码/`）。  
> **评审原则**：独立判断、逐行取证、只出结论与可执行建议，不修改原文件，不将当前实现默认项视为既定同意。  
> **核验基线**：业务台 `index.html` SHA-256 `aa0a074b…0bb92b0e`、`server.py` SHA-256 `3c1f5f16…515ed1f453d98a`；个人台 Worker 版本 `eac5f135-fe9f-4ba9-9bb5-0763036bcd18`、D1 `side-topics-db`（`4cce5249…ca8fc5f1a1f2`）。  
> **配套优化方案**：详见 [workbench_optimized_scheme_v3.md](file:///Users/zhaohaoyang/.gemini/antigravity/brain/082b0f4f-695d-4176-b887-bbb5fb50c821/workbench_optimized_scheme_v3.md)。

---

## 一页总览（Executive Summary）

### 总体评审结论

| 评审对象 | 当前线上状态 | 总体评级 | 需求还原度 | 三端隔离合规 | P0 阻塞 | P1 高优 | P2 增强 | 上线 / 验收放行判定 |
|---|---|---:|---|---:|---:|---:|---:|---|
| **业务总控工作台**<br>`01_业务总控工作台/d_拆分改版_20261211/`<br>`http://10.83.30.27:8789/` | 已部署，待浩洋验收；`items=119`，正式观测 `0` | **不通过（存在 P0 崩屏与算法缺陷）** | 方向与三方拆分已对齐；细节存在严重回归（默认首页崩屏、按周/按月失效、权重说明缺失） | **通过（PASS）**<br>零个人/副业混入；每日学习仅 Obsidian 本机链接 | **8** | **6** | **3** | **暂缓验收**；必须先修完 P0 崩屏、死按钮、评分/查询缺陷、每请求 DDL 与 WAL 备份风险 |
| **个人选题台（`side-topics`）**<br>`02_个人选题台/b_实现源码/`<br>`https://topics.haoyang-lab.org` | 已部署，匿名 `302` 验过；登录后未验，空库 | **不通过（存在 P0 安全与部署隐患）** | 架构落地到位但前后端未闭合（`#/featured` 永久为空、无收藏/详情、部署脚本存在破坏性故障） | **通过（PASS）**<br>零公司资产/内网/Obsidian 混入；需收敛共享 CF 令牌 | **4** | **3** | **1** | **禁止重跑 `deploy.sh`**；先修 Worker JWT 校验、Stored XSS、Trends SQL 与部署脚本后再做登录后验收 |
| **双台共性治理** | — | — | 同构复逻辑方向正确，接口/时间/去重存在不必要分叉 | **通过（PASS）** | **0** | **0** | **1** | 沉淀轻量共享契约文档（严禁共享代码仓、库或运行时） |
| **合计** | — | — | — | **三端物理隔离全部通过** | **12** | **9** | **5** | **共 26 项问题；8 项未决事项待浩洋拍板（D1–D8）** |

### 核心摘要（5 个最关键事实）

1. **业务总控台默认首页上线即崩屏**：拆分版 `index.html:2683-2689` 遗留了旧版重复声明的 `delta()` 与 `topPanel()`，覆盖了 `L2659-2674` 的新版实现；当正式观测为 `0` 时，访问首页 `#featured` 直接抛出 `TypeError: Cannot read properties of undefined (reading 'item')`，主内容区白屏。同时 `市场头部产品追踪` 的「按周 / 按月」切换按钮完全未接线（缺 `case "product-period"`），`竞对与产品` 页面因依赖空 `db.trends` 塌缩为仅剩 1 条自身对照项。
2. **产品与素材评分公式在真实数据进入后即会产生严重排序失真**：无界相对增幅 `(curr-prev)/|prev|` 导致小基数爆炸（`10→100` 碾压 `100k→150k` 达 **18 倍**），`prev==0` 强行返回 `+1.0`（`0→100万` 不如 `1→10`），二级指标扁平重分配让缺失下载/收入的稀疏产品反超头部产品 **9.1 倍**；素材趋势 `compute_material_trends` 忽略 `?period=w1`、`0→50万` 爆款素材计为 `0.0`、SQL 未排序且 UI 会静默丢弃未挂 `item_id` 的素材。
3. **业务库数据冷启动与持续补录断层**：库内 119 条记录中 89% 为 PC/Steam 独立游戏视频、仅 10.9% 与移动/SLG 相关、真实行业资讯为 **0 条**（3 条 `行业资讯` 均复用创意库 URL）、30 个监控竞品有 25 个（83.3%）为 0 条；`POST /api/ingest` 硬编码大量字段且不更新 `dates`/`snapshot_date`，人工补录条目**永远无法出现在今日精选或日报/周报**。
4. **运维与安全双隐患**：业务台 `server.py` 在全部 12 个请求处理器内逐请求执行建表 DDL，且磁盘 SQLite 为 WAL 模式 `(2,2)`（纯文件 `cp` 备份有丢失 `-wal` 帧和损坏风险），内网写面无认证且未拦 `NaN`/`Infinity`；个人台 Worker 未自行校验 Cloudflare Access JWT（边缘误配即裸奔），`normalizeUrl` 放行 `javascript:` 形成 Stored XSS，`scripts/deploy.sh` 不仅顺序倒置（先绑域后建 Access）且二次运行会直接触发回退**解绑生产域名**。
5. **合规底线守得住**：三端物理与数据隔离（公司内网 `:8789` / 个人 Cloudflare / 本机 Obsidian `认知边界`）、零伪造演示排名、飞书四项反馈口径、12-11 三方拆分方向均得到落实，无跨端数据混流。

---

## 一、需求还原与三端隔离核查

### 1.1 对照浩洋原话时间线与修订版方案的逐项核查

对照 `浩洋原话时间线.md`（含 12-11 17:16–18:29 定稿口径）、`03_共同方案与需求/orca_revised_scheme_20261210.md`、`README.md` §3 及 `04_评审材料/REVIEW_BRIEF.md`，核查结果如下：

| 需求维度与原话依据 | 预期约束 / 已定口径 | 当前实现核查结果 | 还原判定 |
|---|---|---|---|
| **双台定位与 AIHOT 逻辑**<br>（12-10 11:11–14:38） | 公司台 =「工作和信息梳理的总控页面」（区别于 `board.haoyang-lab.org`）；借 AIHOT 阅读与后台逻辑，`创意灵感` + `行业资讯` 并列；个人台复刻同一套架构逻辑用于小红书/社媒选题 | 两台整体框架成立；但业务台 97.5% 为创意归档、真实 `行业资讯` 为 `0` 条；个人台仅为可访问骨架，前端核心交互大面积未闭合 | **部分还原** |
| **12-11 三方拆分与热度优先增长**<br>（12-11 16:17–18:29） | 优先看增长；产品主指标 = 下载量/收入增幅，二级指标 = 曝光份额/广告量/素材量；产品窗口 = 周/月；素材曝光用估算、看 48h/周趋势；缺下载/收入时重分配权重；拆分 `市场头部产品追踪` / `新品追踪` / `创意灵感` | 拆分入口与数据结构已建；但存在 4 处实质偏离：① `#featured` 崩屏且恢复旧「独立频道」逻辑；② 头部产品「按周/按月」死按钮、`m1` 为滚动 720h 非自然月；③ 素材 `?period=w1` 在后端被忽略；④ `REVIEW_BRIEF.md:21` 声称「实现默认权重，页面有说明」，但 `index.html` 中 **`0.8`/`0.2` 出现次数为 0** | **未闭环（存在回归）** |
| **实现默认项声明**<br>（`README.md:72-74`） | `PRIMARY_POOL = 0.8` / `SECONDARY_POOL = 0.2` 为实现默认值，非浩洋确认数字；无正式观测不展示演示排名 | 零伪造排名遵守严格（`observations=0`、`metric_points=0`）；但 `0.8/0.2` 未在页面展示且未获确认；库内 `meta.heat_metric` 仍为过时的 `independent_channels` | **诚实度 PASS / 透明性 FAIL** |
| **每日学习 Obsidian 纯链接边界**<br>（12-10 ~15:24 覆盖修订版 L62/L73） | 笔记原文只留本机 Obsidian `认知边界`，绝不落盘或从公司服务器返回；公司页只展示本机 `obsidian://` 链接；个人台不包含 Obsidian | **严格达标**。业务台 `server.py:491-495` 固定返回 `mode: "obsidian_only", items: []`，SQLite 零学习表与笔记行，`index.html:2826-2829, 3009-3014` 仅生成本机 `obsidian://` 链接；个人台零 Obsidian 功能。**遗留风险**：`orca_revised_scheme_20261210.md:62, 73` 仍残留旧「展示原文」文案未标作废；`POST /api/ingest` 未限制 `lane` 白名单 | **通过（需补文档标注与接口白名单）** |
| **个人选题台正式上线**<br>（12-10 21:08 / 21:52 覆盖暂不上线） | 比照英语站方式正式部署：独立 Cloudflare Worker + `haoyang-lab.org` 子域 + Cloudflare Access 登录锁 + D1 `side-topics-db` | 已部署上线，匿名访问 3 次均返回 `302` 跳转 Access；但 `topics.haoyang-lab.org` 尚未获浩洋单独确认，登录后页面与接口从未实测，`deploy.sh` 存在上线顺序倒置与二次运行解绑风险 | **部分还原（缺登录后验收）** |
| **飞书四项反馈闭环**<br>（`orca_revised_scheme_20261210.md`） | 严格沿用 `理解一致` / `不一致` / `换方向` / `已用过` 四项，禁止自创替换，且需真实落库并驱动列表排序 | 两台枚举值与四项文案一致；但**业务台**前端 `index.html:2951` `.catch(()=>{})` 静默吞掉一切失败仍提示「反馈已保存」，不支持取消反馈，`feedback` 表缺 FK；**个人台** Trends 页未回显当前反馈且点击误刷新 Feed，`handleFeed` 未压低 `used` 条目，无 404 校验且未关联 `issue_versions` | **部分还原** |
| **日/周分层与公开/内部热度隔离**<br>（`orca_revised_scheme_20261210.md:72`; `README.md:90`） | 飞书/DataLens/KOA 周报只读引用进周报；公开素材热度与内部周报「有印证」严格分开，内部引用不计入公开热度 | 现状无内部周报混入公开热度；后续若需将 KOA 周报 ST 收入或飞书跟踪表解析进入公司内网 `metric_points`，属于**口径扩展**，须由浩洋通过 **D5 决策门**单独拍板，且即便批准也必须严格排除出公开素材热度榜 `热点榜` | **通过（须守住 D5 决策门）** |

### 1.2 三端物理与逻辑隔离核查

对 `02_个人选题台/**`、`01_业务总控工作台/d_拆分改版_20261211/**`、`01_业务总控工作台/c_正式部署_20261210/**` 及业务 SQLite 全部 11 张表执行了只读全量检索与字段核查：

| 隔离边界 | 核查结论 | 证据摘要 | 残余风险与治理动作 |
|---|---|---|---|
| **(a) 公司业务台** (`10.83.30.27:8789` / SQLite) **vs (b) 个人选题台** (`topics.haoyang-lab.org` / CF Worker+D1) | **PASS（零泄漏）** | `02_个人选题台/**` 中 FunPlus、`10.83.30.27`、`8789/8788/8090`、SLG 竞品名、DataLens、AdClaw、飞书、`haoyang.zhao` 均为 **0 命中**；业务台代码与 SQLite（119 items / 16 events / 12 media / 4 runs / 4 meta / 1 audit_log）中 `haoyang-lab.org`、`gmail.com`、小红书、副业、`side-topics`、Cloudflare/D1 均为 **0 命中** | ① 个人侧单枚 CF 令牌（`7e91f3bc…`，`DEPLOY_STATUS.md:17`）同时管辖 `echo-learn` / `ai-board` / `side-topics` 且脚本曾现占位符，需按应用拆权并轮换（**D7**）；② `deploy.sh:8` 硬耦合 `eng-echo` 的 `wrangler` 路径；③ 个人台缺 `Referrer-Policy: no-referrer` 与 `rel="noreferrer"`，出链会泄露 `topics.haoyang-lab.org` |
| **(c) 本机 Obsidian (`认知边界`) vs 公司服务器** | **PASS（严格合规）** | `server.py:491-495` 固定 `obsidian_only` 空列表；零学习表与接口；页面仅生成本机 URI（`index.html:2826-2829`）；库内 2 处 `Codex` 字样（`desk-1210-ai`、`run-slg20261210-write`）均为业务归档日志，非个人学习笔记 | 在 `orca_revised_scheme_20261210.md:62, 73` 顶部标注已被 12-10 ~15:24 口径覆盖；给业务台 `POST /api/ingest` 增加 `lane` 白名单（仅允许 `创意灵感` / `行业资讯`） |
| **(c) 本机 Obsidian vs 个人选题台** | **PASS（严格合规）** | `02_个人选题台/b_实现源码/**` 零 Obsidian 导航、表或连接器；`02_个人选题台/b_实现源码/README.md:23` 明确记录「Obsidian 笔记不进库」 | 无 |

### 1.3 双工作台「同构复逻辑 vs 物理隔离」对比

| 维度 | 业务总控台（Python + SQLite） | 个人选题台（CF Worker + D1） | 评审建议 |
|---|---|---|---|
| **API 形态** | 单体 `/api/snapshot` + `POST /api/feedback` + `DELETE /api/items/{id}`，无 `/api/saved` | 细粒度 `/api/feed`、`/api/topics/{id}`、`PUT /api/feedback/{id}`、`PUT /api/saved/{id}`（前端未接），无 `DELETE` | **应通过轻量契约文档统一**：`/api/*` 前缀、响应信封、`PUT /api/feedback` & `/api/saved`、`is_test` + `DELETE` 清理 |
| **反馈编码** | 中文原串（`server.py:24`），有 404 校验 | 英文枚举（`agree/disagree/pivot/used`，`worker.js:334-343`）+ `note`，无 404 校验 | **应统一**：规范英文枚举 + 相同四项中文展示 + 可选 `note` + 目标存在校验 |
| **时间与 URL** | 非标 `YYYY-MM-DD HH:MM:SS Asia/Shanghai`；校验 `http/https` 但 O(N) 扫描去重 | 标准 UTC ISO-8601；索引去重但**未校验协议（XSS）**且忽略 `content_id` | **应取长补短**：统一 UTC ISO-8601 存储 + 严格 `http/https` 校验 + 平台规范化与唯一索引去重 |
| **基础设施与领域模型** | 公司内网 `:8789` + `Company → Product → Creative` + 定量 `metric_points` + `每日学习` 纯链接 | Serverless Cloudflare Access + `Clue → Topic → Observation → Frozen Issue`（小红书选题工坊） | **必须保持独立**：严禁共享代码仓、数据库、凭证或运行时 |

---

## 二、样式、信息架构与前端质量评审（业务总控工作台）

### 2.1 1.22 MB `index.html` 体积解剖与性能瓶颈

`d_拆分改版_20261211/index.html` 总计 **1,218,012 B（3,062 行）**（对比 `c_20261210` 1,212,136 B / 3,007 行、`b_原型` 1,255,327 B / 7,632 行），完全沿用了离线单文件原型的打包模式：

| 组成区块 | 行号范围 | 体积（字节 / 占比） | 关键问题 |
|---|---|---|---|
| 内联 `<script type="application/json" id="snapshot">` | `L2507` | **1,116,663 B**（约 `1.06 MiB`；含标签 1,116,719 B，占 **91.68%**） | 其中 `db.media` 12 张 base64 WebP 占 **922,546 B（75.74%）**（单张 `orcs` 达 283,951 字符、`whiteout` 135,691 字符、`age` 87,759 字符）；`db.items`（119 条）占 180,903 B（14.85%）；`db.events`（16 条）占 17,084 B（1.40%） |
| 内联 `<script>` 业务脚本 | `L2508–3062` | 53,941 B（4.43%，555 行） | 存在重复顶层函数遮蔽、冻结启动变量、未接专用接口 |
| 内联 `<style>` 样式表 | `L9–2454` | 41,272 B（3.39%，2,446 行，500 条规则块） | 单属性换行膨胀、后期补丁 `L1909-1993` 造成 **20 个重复顶层选择器**覆盖 `L553-1532`，另有 **14 个未使用 CSS 类**（如 `date-stamp`、`ghost`、`market-tags`、`product-image`、`report-tools`、`stat-line`、`text-input` 等） |
| HTML 主体 + SVG 图标雪碧 | `L2455–2506` | 5,656 B（0.46%） | 残留 2 处「本地原型」标签 |

**首屏双倍传输与主线程阻塞**：
1. `GET /` 每次从磁盘直出 1.22 MB 且带 `Cache-Control: no-store`（`server.py:524, 546-548`）。
2. 页面加载完毕瞬间，`index.html:3045` 立即请求 `GET /api/snapshot`（`cache: "no-store"`），`server.py:455-500` 重新查询 SQLite 并再次下发全部 119 条目 + 922.5 KB base64 图片（约 **1.12 MB**）。单次打开页面累计传输 **~2.34 MB 无缓存载荷**，并触发两次 `>1.1 MB` 主线程 `JSON.parse()`。
3. 每次提交手动补录（`index.html:3032`）都会再次全量拉取 `~1.12 MB` `/api/snapshot`。
4. `poster()` 将巨型 base64 URI 直接拼入 `main.innerHTML`，导致 `editions` 视图单次 DOM 字符串高达 **293,949 字符**。
5. CSP 元标签（`index.html:7`）写死 `img-src data:; style-src 'unsafe-inline'; script-src 'unsafe-inline'`，在收紧并开放 `'self'` 前反而阻塞了拆出独立 `/static/*` 与 `/api/media/*` 静态缓存资源的演进。

### 2.2 致命前端缺陷（经代码与 Node 运行时实测复现）

1. **[P0 阻塞] 默认首页 `#featured` 加载即崩屏**：
   - 根因：`c_正式部署_20261210/scripts/build_assets.py:159-185, 273-279` 使用正则替换在 `spark()` 之前插入了新版 `delta()` 和 `topPanel()`，但未删除 `spark()` 之后原有的旧版函数，缺陷直接带入 `d_拆分改版_20261211/index.html`。
   - 现状：新版 `delta()`（`L2659-2662`）与带空值保护的新版 `topPanel()`（`L2663-2674`）被后声明的旧版 `delta()`（`L2683`，`后半窗口新增独立发布频道数`）与无空值保护的旧版 `topPanel()`（`L2684-2689`）**静默覆盖**。
   - 复现：因 `exposure_point_count === 0` 导致 `ranking("d2")` 返回 `[]`，`L2685` 执行 `const list=ranking("d2").slice(0,5), first=list[0], item=first.item;` 直接抛出 **`TypeError: Cannot read properties of undefined (reading 'item')`**。`render()`（`L3059`）外无 `try/catch`，导致访问 `http://10.83.30.27:8789/` 主内容区完全空白；且即便日后灌入数据，首页和热点榜也会错误执行旧版「独立频道」文案与逻辑。
2. **[P0 阻塞] `市场头部产品追踪`「按周 / 按月」切换完全失效**：
   - `headProductsPage()`（`L2876`）渲染了 `segmented("product-period", [["w1","按周"],["m1","按月"]], ...)`，但 `onAction()`（`L2934-2971`）中**缺失 `case "product-period":` 分支**，点击「按月」直接落入 `default: return;`（`L2970`），月度趋势 `m1` 在界面上 100% 不可达。
3. **[P0 阻塞] `竞对与产品` 目录塌缩为 0 市场样本**：
   - `L2811` 在脚本解析期执行一次 `const directoryIds=[...db.trends.map(t=>t.id),"ref-tiles"];`，彼时 `db.trends` 为空数组，导致页面永久塌缩为 `["ref-tiles"]`（**0 个市场竞品 + 1 个自身对照**），且 `/api/snapshot` 返回后（`L3050`）从不重算。
4. **[P1 高优] 拆分期筛选错位与 `创意灵感` 搜索成死代码**：
   - 全局 `facets`（`L2519`）移除 `"创意灵感"` 后，连带移除了 `精选`（`L2704`，其标题明确写着「4 条创意灵感 · 3 条行业资讯」）与 `收藏`（`L2719`）上的「创意灵感」筛选芯片；同时 `全部动态`（`L2711-2720`）依然展示全部 116 条创意灵感却无法筛选。
   - `inspirePage()`（`L2860-2868`）虽编写了站内搜索逻辑，但搜索框监听（`L2999-3002`）强制跳转 `#stream`，且 `hashchange`（`L2996`）在 `view !== "stream"` 时清空 `query`，使 `创意灵感` 页搜索完全不可达。
5. **[P1 高优] 冻结变量、硬编码日期/计数与有数据后的渲染缺陷**：
   - `home()` 硬编码 `'2026 年 12 月 10 日 · 星期四'`（`L2703`）；`snapshotDate`（`L2543`）与 `weekMap`（`L2746`）在拉取 `/api/snapshot` 前即冻结；`diagnosticsPage()` 硬编码 `<strong>110</strong>`（`L2846`）。
   - **百分比列宽溢出**：`.top-row`（`L592` 仅 `34px`，窄屏 `L2044`/`L2096` 缩至 `28px`/`26px`）与 `.rank-row`（`L1224` 仅 `32px` + `54px`）是按旧两位整数演示分设计的，灌入 `125.4%` / `↑ +125.4%` 时会挤压折线图。
   - **指标重复且隐藏曝光**：`trendPage()`（`L2742`）同时打印 `((r.heat||0)*100).toFixed(1)+'%'` 与 `delta(r)`（移除旧函数后二者同为 `heat*100%`），重复展示同一百分比却从未展示 `r.exposure`（`L2654`）。
   - **`spark()` 边界崩溃与畸变**（`L2675-2681`）：空数组抛 `TypeError`（`coords.at(-1)` 为 `undefined`），单点数组因除以 `values.length - 1 === 0` 产生 `NaN`，固定 `-4/+3` 边距把小数比例趋势压成直线。
   - **产品行套娃与英文字段直出**（`L2881, L2893`）：`.list-panel` 内套内联 `style="display:grid;..."` 的 `.panel.rank-row` 产生双边框并覆盖移动端 `@media`（`L2308`），行不可点击，且直接向高管视图暴露 `downloads`、`ad_share`、`first_seen`、`scale_flag`、`metric_points`、`creative/est_exposure` 等原始库字段名。

### 2.3 导航膨胀、AIHOT 审美基准差距与文案/透明性缺陷

- **9+1+2 = 12 项导航栏溢出与概念重叠**：
  - 左侧栏当前含 9 个业务主模块 + 1 个每日学习 + 2 个运维入口（`L2513-2517`），总高度约 **877px**，超出常规 14"/15" 笔记本视口（768–860px），将运维区挤出首屏。
  - 8 汉字标签「市场头部产品追踪」在 `--rail-width: 181px`（`<=1250px`）与 `160px`（`<=1040px`）断点下超出文本可用宽度，在固定 `height: 38px` 内发生折行裁剪。
  - `创意灵感`（`L2858`）与 `全部动态`（`L2711`）均用完全相同的纯文本 `listRow()` 展示几乎相同的 116/119 条目，毫无视频/试玩视觉差异化；4 个追踪入口（`热点榜`、`市场头部产品追踪`、`新品追踪`、`竞对与产品`）平铺在同一列表，当前 3 空 1 坏。
- **对照 AIHOT 基准（`aihot_精选.png` / `aihot_热点榜.png` vs `01-featured.png` / `02-trends.png`）**：
  - **应保留**：暖米灰/鼠尾草绿编辑系配色（`--bg: #f7f8f4`、`--green: #176650`、`--amber: #995921`、等宽数字 IBM Plex Mono）清爽克制，有效区分 `创意灵感` 与 `行业资讯`。
  - **明显差距**：① 首屏冷启动时 `topPanel()` 空态占用 ~230px 黄金区域，而 AIHOT 紧凑表让 2 条以上核心内容直接露出；② 业务台双栏故事卡（`.timeline-cards`, `L749`）在每张卡内堆叠 5 层 10+ 元素，`<=1250px` 时被迫隐藏「浩洋反馈」并把缩略图压至 67px，阅读扫视效率远逊 AIHOT 单栏摘要流；③ 热点榜 No.1（`.leader`）将白字徽章直接叠在满幅游戏画面（`Whiteout Survival` 资源栏文字）之上导致可读性受损，不如 AIHOT 白底左文右图分栏清晰；④ 任务与布局错配——多维增长追踪需要**可排序量化数据表**，视频素材灵感需要**视觉画廊卡片**。
- **3 处「本地原型」与旧口径文案残留（全部精确定位）**：
  1. `index.html:2494`：`<span class="local-dot" title="本地原型"></span>`（侧栏底部账号区）
  2. `index.html:2501`：`<span class="local-label"><i></i>本地原型</span>`（顶部工具栏）
  3. `index.html:2854`：`tag(storageOK?"本地原型":"仅本次会话","neutral")`（设置页 → 反馈存储）
  - 另存多处过时文案：`L2507`（内联 `heat_note` 仍写「独立发布频道数」）、`L2687`（「独立频道」+「官方 Press Kit 画面 · 点点互动」）、`L2911`（「按独立频道数排序」）、`L2912`（详情弹窗页脚写「本机保存」与服务端落库自相矛盾）、`L2805/2824/2831-2835`（「本地包未附」/「未随包提供」）。
- **`0.8 / 0.2` 权重透明性缺失**：
  - `server.py:202-203` 定义 `PRIMARY_POOL = 0.8`、`SECONDARY_POOL = 0.2`（代码注明为未确认实现默认），但 `server.py:280, 333` 返回的 `weight_policy` 未带出具体数值，且 `index.html` 中 **`0.8`/`0.2` 出现 0 次**，直接推翻 `REVIEW_BRIEF.md:21` 中「实现默认权重，页面有说明」的表述。更严重的是，`headProductsPage()`（`L2881-2883`）丢弃了后端已返回的 `r.growths`、`r.current`、`r.previous` 与 `empty_skipped`，用户根本无法判断排名由哪项指标驱动、缺失了哪些主指标。

---

## 三、后端架构、运维与安全评审（业务总控工作台）

### 3.1 `d_拆分改版_20261211` vs `c_正式部署_20261210` 差异与工程回归

- **新增能力（`server.py` +266 行至 901 行）**：新增 `metric_points` 表与 `idx_metric_subject`（`L110-121`）；扩展 `h48/w1/m1` 窗口（`L156`）；引入 `PRIMARY_POOL/SECONDARY_POOL` 与 `redistribute_weights`（`L200-227`）；新增 `compute_product_rankings`、`compute_new_products`、`compute_material_trends`（`L264-447`）及 `GET /api/product-rankings`、`GET /api/new-products`、`POST /api/metrics` 路由（`L604, 616, 804`）。
- **工程退化与脱节**：
  - `d_拆分改版_20261211/` **缺失 `scripts/` 目录**（`index.html` 是在线上就地修补的）；`c/scripts/build_assets.py` 已失效且具破坏性（`L28-29` 直接删除重建 `workbench.sqlite` 且不含 `metric_points`，`L91` 写入过时 `independent_channels`，正则补丁更直接制造了 P0 首页崩屏）。
  - 后端新增的细粒度路由（`/api/product-rankings`、`/api/new-products`、`/api/trends`、`/api/items*`、`/api/metrics`、`/api/observations`）几乎完全未被前端调用，前端所有视图仍耦合在单体 `/api/snapshot` 上。

### 3.2 并发、每请求 DDL、外键缺口与 WAL `(2,2)` 备份风险

- **HTTP 运行时脆弱（`server.py:888-898`）**：标准库 `ThreadingHTTPServer` 直接监听内网 `10.83.30.27:8789`（`L21-22`），每连接无限开线程，无 socket 读写超时、无 `SIGTERM` 优雅停机、无 HTTP gzip 压缩、无 `ETag`。
- **[P0] 每请求执行建表 DDL（`server.py:35-41, 44-124`）**：`connect()` 未设 `PRAGMA busy_timeout` 和 `PRAGMA synchronous=NORMAL`；更致命的是 **`init_schema(conn)`（内含 10 条 `CREATE TABLE` + 3 条 `CREATE INDEX` + `commit()` 的 `executescript`）在全部 12 个 GET/POST/DELETE 请求处理器内反复执行**（`L553, 573, 585, 611, 619, 627, 637, 670, 758, 790, 820, 862`），尽管启动时（`L891`）已初始化过。只读请求无谓争抢写/DDL 锁，一旦后台采集并发写入必然频繁触发 `database is locked`。
- **[P0] SQLite WAL `(2,2)` 纯文件拷贝备份损坏风险（`DEPLOY_REPORT_20261211_split.md:6-9`）**：直接读取二进制文件头字节 `[18:20]` 确认：`d_拆分改版_20261211/data/workbench.sqlite` 磁盘状态为 **`(2, 2)`（WAL 模式）**（而 `c_正式部署_20261210` 为 `(1, 1)` 传统回滚日志模式）。沿用普通 `cp` / 目录拷贝备份而不使用 `sqlite3 .backup` 或 `PRAGMA wal_checkpoint(TRUNCATE)`，极易丢失尚未 checkpoint 的 `-wal` 帧，且拷出的单文件在只读打开（未带 `immutable=1`）时会报错。
- **外键 DDL 缺失与级联孤儿**：虽然 `connect()` 已在 `server.py:40` 开启 `PRAGMA foreign_keys=ON`，但建表语句中 **`feedback` 与 `metric_points` 根本未定义 `FOREIGN KEY(item_id)` 约束**，且 `metric_points.item_id`（`L119`）既无索引，`DELETE /api/items/:id`（`L870-872`）也遗漏了 `DELETE FROM metric_points WHERE item_id=?`；同时缺失 `DELETE /api/metrics/:id`，测试指标无法通过接口清理。
- **systemd 单元缺口（`total-workbench.service:1-16`）**：已具备用户级 linger、`Restart=on-failure`、`NoNewPrivileges=true`；缺少 `TimeoutStopSec`、`MemoryMax`、`LimitNOFILE`、`PrivateTmp=true`、`ProtectHome=read-only` 以及采集与 WAL 安全备份的 `.timer` 单元。

### 3.3 内网写面安全、输入校验与错误泄密

- **SQL 注入与路径穿越**：**通过（PASS）**——所有 SQL 均使用 `?` 参数绑定，静态文件仅精确匹配 `("/", "/index.html")`（`L546-548`）。
- **[P0] 内网无认证写面**：明文 HTTP 暴露在公司局域网 `10.83.30.27:8789`，**零认证、零 CSRF/Origin 校验、零速率限制、零安全响应头**（`_send` `L520-529` 缺少 `X-Content-Type-Options`、`X-Frame-Options`、`Referrer-Policy`）。局域网内任意主机均可注入条目（`POST /api/ingest`）、灌入假指标污染榜单（`POST /api/metrics`）、覆写浩洋反馈（`POST /api/feedback`）或删除 `test-*` 条目。
  - *认证改造红线（见 D8）*：若启用内网写鉴权，**浏览器前端绝不可硬编码静态 `TWB_API_TOKEN`**——浏览器 UI 必须走反向代理（Nginx/Caddy）或会话 Cookie 认证，静态 Bearer Token 仅限公司 PC/服务端采集脚本通过 `0600` 权限 `EnvironmentFile` 调用。
- **[P0] 无限请求体、`NaN`/`Infinity` 破坏 JSON 与 500 泄密**：
  - `_read_json()`（`L535-540`）直接按 `int(Content-Length)` 读取，**无大小上限**（内存 DoS 风险）；格式错误 JSON、非对象体（`[]`/`null`）或重复主键 `IntegrityError`（`L665, L817`）全部跌入 `except Exception`（`L647-649, 849-851, 883-885`），返回 **HTTP 500 并直出 `detail: str(exc)`**，`/api/health`（`L563`）还泄露了服务器物理路径 `"db": str(DB_PATH)`。
  - `POST /api/metrics`（`L810`）调用 `float(payload.get("value"))` 未校验 `math.isfinite()`，且 `_json()`（`L532`）未设 `allow_nan=False`。写入 `NaN`/`Infinity` 会成功入库并输出非法 JSON `NaN`，直接导致前端 `JSON.parse()` 崩溃。
- **输入校验漏洞**：`safe_url()`（`L502-511`）接受无主机名 URL（如 `http:///foo`）且不剥离 `#fragment`/统一大小写；`POST /api/ingest` 未限制 `lane` 枚举（`L706`）且允许调用方自定 `id="test-..."` 绕过删除保护（`L665, L867`）；`POST /api/metrics` 接受任意 `metric` 字符串与未校验的 `item_id`（`L814, L836`）。

### 3.4 持续补录 API 短板与过时元数据

- **`POST /api/ingest`（`server.py:655-748`）无法承载持续采集与有效补录**：
  - 后端硬编码了 `source="人工补录"`、`product=host`、`company=""`、`tags=["待核验"]`、`source_key="manual"`、`time=""`、`verified=0`、`date=today_sh()`（`L700-722`），自动化采集器无法传入结构化字段；前端表单（`index.html:2848`）也仅有 `title` + `url` 两个输入框。
  - 写入时**既不更新 `dates` 表也不更新 `meta.snapshot_date`**。而首页 `home()` 强制筛选 `i.date === snapshotDate && i.time`（`index.html:2699`），日报 `issueRows()` 强制匹配 `/^(daily-|desk-)/`（`index.html:2748`），导致**通过 `/api/ingest` 补录的任何条目都永远不会出现在「今日精选」或「日报 / 周报」中**。
  - URL 去重（`L672-680`）在 Python 中全表扫描解析 `items` JSON（O(N)）；缺失 `/api/ingest/batch`、`/api/metrics/batch`（CSV 导入）与 `POST /api/runs`。
- **服务端持久化缺失**：`saved`（收藏）、`read`、信源开关与前端操作日志均只存在浏览器 `localStorage`（`index.html:2527-2534, 2939-2946`），换电脑或清缓存即丢失；SQLite 内虽有 `audit_log` 表（`L103-107`），却没有对应的 `GET` 接口。
- **过时元数据与占位状态**：线上库 `meta` 表仍存 `heat_metric = 'independent_channels'`（与 `server.py:486` 硬编码 `est_exposure_trend` 冲突）、`snapshot_date = '2026-12-10'`；`collector_placeholder = 'ready'`（`L740-742`）只是静态文本行，实际无采集脚本、无定时任务、无 `sources` 表（`index.html:2830-2841` 的诊断状态系前端硬编码数组）。

---

## 四、数据现状、热度/增长评分模型与信源可行性评审

### 4.1 SQLite 真实库况与严重数据偏斜

`01_业务总控工作台/d_拆分改版_20261211/data/workbench.sqlite` 大小 **1,249,280 B**（SQLite 3.51.0，305 页 × 4096 B，磁盘头字节 `[18:20] = (2, 2)` WAL 模式）：

| 数据表 | 行数 | 核查发现 |
|---|---:|---|
| `items` | **119** | 日期覆盖 `2026-11-09`–`2026-12-10`（20 天）；全部 `created_at='2026-12-10 22:00:00 Asia/Shanghai'`、`verified=1`、`is_test=0` |
| `events` | **16** | 源自 `a_旧SLG创意库工作台_v2/event_clusters_v2.py` 的静态手工 JSON 聚簇（78/110 条日报入簇，41 条 `group_name IS NULL`） |
| `dates` | **19** | 漏掉 `2026-11-09`（该日有 4 条研究卡条目） |
| `media` | **12** | 922,380 字符内联 base64 WebP（均约 76.9 KB），直接造成页面与快照体积膨胀 |
| `runs` | **4** | 2026-12-10 本地历史归档日志（`model_calls: false`） |
| `meta` | **4** | `collector_placeholder=ready`、`demo_trends_removed=true`、`snapshot_date=2026-12-10`、**过时 `heat_metric=independent_channels`** |
| `audit_log` | **1** | 仅 1 条种子导入记录 |
| `observations` / `metric_points` / `feedback` | **0 / 0 / 0** | 零正式热度/增长/曝光观测，零持久化反馈 |
| `saved` / `products` / `companies` / `sources` | **表不存在** | 收藏仅存 `localStorage`；产品、公司与信源均未实体化 |

**四大结构性数据偏斜与质量问题**：
1. **[P0] 真实行业资讯为 0 条**：`lane` 分布为 `创意灵感 116`（97.5%）vs `行业资讯 3`（`desk-1210-market`、`desk-1210-release`、`desk-1210-ai`），且这 3 条均为自写摘要，**原样复用创意库中已存在的 URL**（全库共 5 处重复 URL）。
2. **[P0] ~89% 为 PC/Steam 独立游戏视频，移动/SLG 仅占 10.9%**：高频来源为 GameTrailers（31）、Wanderbots（23）、Splattercatgaming（14）、Nookrium（13）、IGN（13）、Retromation（6）、quill18（4）；外链域名中 `youtube.com` 115、`store.steampowered.com` **48**、`play.google.com` **1**、`apps.apple.com` **0**，真正与移动/SLG 相关的条目仅 **13 / 119（10.9%）**。
3. **[P0] 83.3% 监控竞品零覆盖 & 实体字段缺失**：`competitor_watchlist_v1.csv` 30 个监控竞品中仅 **5 个**（`Whiteout Survival`、`Kingshot`、`Last War: Survival`、`Rise of Kingdoms`、`Call of Dragons`）加自身对照 `Tiles Survive!` 在库中有记录，**25 / 30 个为 0 条**；**107 / 119（89.9%）** 条目的 `company` 字段为空；产品名未归一化（如 `Last War: Survival Game` 与清单 `Last War: Survival`、复合名 `Whiteout Survival / Kingshot`）。
4. **[P1] 标签污染与字段瑕疵**：15 条标为 `竞品新品` 的条目中，**9 条为 PC/Steam 游戏**（如 `State of Decay 3`、`Victory Banner` ×2、`Reboop` 等）、2 条为老牌 SLG（RoK、CoD）；`items.score` 仅在 `daily-20261210-01..04` 上存在（8/9/10/10，系编辑筛选分而非热度）；`daily-20261124-04` 的 `gap` 字段存在 Markdown 解析泄漏（`"**我们能怎么用**：..."`）。

### 4.2 逐公式数学反例与评分逻辑缺陷（`d_拆分改版_20261211/server.py`）

#### 缺陷 1：扁平二级权重重分配导致「缺数据反超头部」（`server.py:200-227, 298-327`）
- 当前 `PRIMARY_POOL = 0.8`（`downloads`、`revenue`）、`SECONDARY_POOL = 0.2`（`ad_share`、`ad_count`、`creative_count`）属于**未获浩洋确认的实现默认值（见 D4）**。
- 当某产品同时缺失下载量与收入时，`redistribute_weights()`（`L223-226`）将 100% 权重均分给二级指标，并与拥有主指标的头部产品放入**同一扁平榜单直接排序**（`L324-327`），既无分层也无置信度惩罚。
- **数学反例**：
  - 头部产品 A：`downloads` `+30%`、`revenue` `+20%`、`ad_count` `+10%`：
    $$S_A = 0.4 \times 0.30 + 0.4 \times 0.20 + 0.2 \times 0.10 = 0.2200$$
  - 稀疏产品 B：缺失下载量与收入，仅 `creative_count` 从 `2 → 6`（`+200%`），权重重分配为 `1.0`：
    $$S_B = 1.0 \times 2.00 = 2.0000$$
  - **结论**：产品 B 仅因缺失主指标，总分反超头部产品 A 高达 **9.1 倍**；同理仅具备单一主指标的产品权重也会跳升至 `1.0`（`L218-222`），1 指标与 5 指标条目无法同榜可比。

#### 缺陷 2：无界小基数爆炸、`prev==0 → +1.0` 跳变与量纲方差混加（`server.py:256-261`）
- 当前增幅函数：
  $$g(\text{curr}, \text{prev}) = \begin{cases} \text{None (跳过)} & \text{prev}=0 \land \text{curr}=0 \\ 1.0 & \text{prev}=0 \land \text{curr}\neq 0 \\ \dfrac{\text{curr}-\text{prev}}{|\text{prev}|} & \text{prev}\neq 0 \end{cases}$$
- **三大数学反例**：
  1. **小基数爆炸**：下载量 `10 → 100`（净增 `90`）得 `g = 9.0`（`+900%`），碾压下载量 `100,000 → 150,000`（净增 `50,000`，`g = 0.5`）达 **18 倍**。
  2. **零基线非单调与符号 Bug（`L259-260`）**：`0 → 1,000,000` 与 `0 → 1` 同得 `1.0`，均被 `1 → 10`（`9.0`）碾压 9 倍；甚至 `0 → -5` 也会错误返回 `+1.0`。
  3. **量纲方差失衡**：收入（周环比通常 `±5%–20%`）与极小小数 `ad_share`（`0.005 → 0.015 = +200%`）及突发整数 `creative_count`（易达 `+500%–1000%`）直接线性加权，即使二级单指标权重仅 `0.067`，其贡献仍远超主指标：
     $$0.067 \times 10.0 = 0.67 \gg 0.4 \times 0.20 = 0.08$$

#### 缺陷 3：头部产品与新品无准入门槛隔离 + `compute_new_products` 实现残缺（`server.py:264-384`）
- `compute_product_rankings()`（`L282-284`）收录**全部** `subject_type='product'`，未设头部准入门槛（如月收入 ≥ \$1M/mo 或月下载 ≥ 500k/mo）也未隔离自身对照 `Tiles Survive!`，任何小基数软测新游都能空降「市场头部产品追踪」第 1 名。
- `compute_new_products()` 存在**代码与注释自相矛盾**：`L341` 统计 `metric IN ('first_seen','scale_flag','downloads')` 计入 `metric_point_count`，`L349` 注释写明「否则取近 14 天首次出现 `downloads` 的产品」，但 `L356` SQL **仅查询 `metric IN ('first_seen','scale_flag')`**。实测写入一条新游 `downloads` 观测，接口返回 `metric_point_count=1` 但 `rows=[]`；且缺少自动化破圈检测与「新品 → 头部」晋级流转机制。

#### 缺陷 4：素材 48h / 7d 趋势 `compute_material_trends` 四大 Bug（`server.py:386-452, 578-603`; `index.html:2656-2657`）
1. **后端忽略 `?period=w1` 参数**：`GET /api/trends?period=w1`（`L586`）与 `compute_trends(conn, period)`（`L450-452`）未向 `compute_material_trends()` 传参，后者写死按 `(-trend_h48, -est_exposure_h48, id)` 排序（`L445`），导致 7 天大涨但 48h 无新点的爆款素材沉底。
2. **零起点爆款被抹杀为 `0.0`**：`L417` 写为 `trend = 0.0 if start_v == 0 else ...`，一条新素材从 `0 → 500,000` 估算曝光竟然得 `0.0`（与 `_growth()` `L260` 行为相反）。
3. **未排序取值与流量/累计混用**：SQL（`L388-394`）无 `ORDER BY`，`L412-415` 对 `entries` 未排序即取 `first_half[0]` 与 `second_half[-1]`，乱序写入即算错；单点窗口恒得 `0.0`；未区分日增流量（flow）与累计曝光（cumulative），且 Meta / AppLovin / Google / TikTok / YouTube 跨平台曝光量无平台归一化。
4. **未挂 `item_id` 的素材被前端静默丢弃**：`POST /api/metrics`（`L836`）允许 `item_id=None`，此时后端以 `subject_key` 作为 `id` 返回（`L421`），而前端 `index.html:2656-2657` 执行 `.filter(r => r.item)` 对照 `items` 表映射，将所有未预入 `items` 的素材观测静默过滤掉。

#### 缺陷 5：时间解析、文本排序覆盖与滚动窗口 Bug（`server.py:155-183, 230-254`）
1. **静默污染当前时间窗口（`L174`）**：`parse_obs_time()` 遇到无法解析的格式（如 `2026/12/01` 或带毫秒 ISO `.123Z`）时**静默回退返回 `datetime.now(TZ_SH)`**，把脏数据或历史数据错灌进当前窗口，而非返回 HTTP 400 拒绝。
2. **文本排序覆盖新值（`L241, L252`）**：`_latest_metric_map()` 在 SQL 中按 `TEXT` 排序 `observed_at ASC` 并盲目覆盖 `slot[metric]`。实测混合格式时，较新的 `'2026-12-11 15:00:00 Asia/Shanghai'`（空格 ASCII 小于 `'T'`）排在较旧的 `'2026-12-11T01:00:00Z'`（北京时间 09:00）之前，导致 **09:00 旧读数覆盖 15:00 新读数**。
3. **边界双计与滚动窗口失配**：`L249` 采用闭区间判断（`ts < start or ts > end`），恰好落在 `curr_start == prev_end`（`L268-269`）的观测同时进入本期与上期；`m1` 硬编码滚动 `720h`（`L156`）并非页面宣称的自然月「这个月和上个月比」（`index.html:2877`）；`period_bucket` 已入库（`L117, L834`）却从未参与查询，导致周一发布的周报数据在周中因滚动 168h 滑窗错位而被跳过；`_spark_buckets`（`L192`）缺下界 `max(0, ...)` 钳位。

### 4.3 四份信源清单健康度与「指标 → 信源」可行性矩阵

对 `sources.yaml`（v0.4）、`video_sources_v1.md`（41 行 → 39 个核验项：37 个 YouTube + 2 个公开页）、`competitor_watchlist_v1.csv`（30 监控 + 1 对照 + 6 备选 + 4 候选）、`creator_sources_v1.csv`（42 个账号跨 9 平台：15 P0 / 27 P1）逐一审计：

- **信源健康度体检**：
  - `video_sources_v1.md`：**11 / 37 个 YouTube 频道超 90 天未更新**（违背 `sources.yaml:7` 的 90 天活源红线，含 TouchArcade 2023-09、Lilith 2023-05、Voodoo 2019-01、Homa 2022-07、Whiteout Survival 2026-07、Age of Apes 2026-08、Puzzles & Survival 2026-07 等）；26 个活跃频道严重偏向 PC/Steam；`Kingshot` RSS 为空；First Fun / 37 / IGG / Evony / Last Z 无可用官方 YT；Meta Ad Library `403`、TikTok Ad Library 空 SPA、Google Ads Transparency 仅落地页 200（检索未通）、Steam Next Fest 需等到 2027-02。
  - `competitor_watchlist_v1.csv`：30 个监控 SLG 中，Google Play 200 达 `28/30`（缺 Total Battle、Puzzles & Survival），**iOS App ID 标「待补」高达 `13/30`（43.3%）**（主要集中在 11 款在测新游），双端齐备仅 `15/30`。
  - `creator_sources_v1.csv` 与 `sources.yaml`：`12/42` 创作者源受阻或未验证（Reddit 5×403、TikTok 3×、抖音 2×、小红书 2×）；`sources.yaml:13` 的 `industry_news` 与 `L12` 的 `x_public` 仍为空占位，商业 P1 工具（`adclaw-cli sensortower`、`UX Insights`、`agg`）全部被注释（`L23`）。

| 12-11 目标指标 | 公开免费源（`sources.yaml` P0） | 公司既有内部/半自动资产（须区分口径边界） | 全自动所需商业源 / 导表 | 可行性结论与落位 |
|---|---|---|---|---|
| **产品 `downloads`（周/月）** | **0% 可行**（GP 仅给 `50M+` 粗量级，App Store 无） | `UX Insights mobile-top-charts.json` + P1 `adclaw-cli sensortower`（`sources.yaml:23`） | SensorTower / AppMagic API 或周度 CSV 导表 | **Tier 2**：启用 P1 ST CLI 或周度 CSV 批量导入 |
| **产品 `revenue`（周/月）** | **0% 可行**（ST 博客仅偶尔发 Top10） | `KOA 竞品分析周报` 已有 13+ 款监控 SLG 的 ST 月流水（`competitor_watchlist_v1.csv:2-19`） | SensorTower / AppMagic API（补齐周度与全量 30 款） | **决策门 D5**：现行规则仅限周报只读引用；须浩洋拍板后方可结构化入 `metric_points`（并严格排除出公开素材榜） |
| **产品 `ad_share`（SOV）** | **0% 可行**（公开广告库不提供 SOV） | `datalens_creative`（已有登录，`sources.yaml:16`，视导出字段定） | 广大大（SocialPeta）/ DataEye / SensorTower Pathmatics | **强依赖商业广告情报导表/API**（Tier 2） |
| **产品 `ad_count` / `creative_count`** | **低/脆弱**（Meta 403、TikTok 空、Google 检索未通） | `飞书周盘点`（如 Kingshot 343、Dark War 144）+ `datalens_creative` | 广大大 / DataEye / SensorTower Ad Intel | **决策门 D5**（飞书周盘点入库需拍板）+ **Tier 2** 商业导表 |
| **素材 `est_exposure`（48h / 7d）** | **0% 可行**（YouTube 播放量≠广告曝光，不可混算） | `datalens_creative` 仅为周粒度，无法支撑 48h | **广大大 / DataEye / AppGrowing / ST Ad Intel**（唯一能给 48h/7d 估算曝光的来源，48h 需日频拉取） | **硬依赖商业广告情报导出/API**（D5 选型） |
| **新品追踪（`first_seen` / `scale_flag`）** | **部分**：TapTap 预约榜（当前在 `sources.yaml:19` 禁用）+ 商店新品 | `飞书《SLG产品及发行跟踪日历》`（已追踪 11+ 款在测/SL/GL SLG 及关注等级） | SensorTower / AppMagic 软测异动 | **决策门 D5**（飞书日历同步入 `products`/`metric_points` 需浩洋确认扩展口径） |
| **行业资讯（`行业资讯`）** | **高**：`mobilegamer.biz`、`PocketGamer.biz`、`Deconstructor of Fun`、`Naavik`、`GameLook`、`SensorTower blog` | 已验证的 X 行业账号（`creator_sources:25-31`） | 无需付费 | **立即可做（P0 Tier 1）**：仅因 `sources.yaml:13` 留空而为 0 |
| **创意灵感（`创意灵感`）** | **高**：26 个活跃 YouTube RSS + Steam/GP 预告片 | 既有 SLG 创意库 + 可降级 Gemini 多模态拆解 | 可选商业广告素材流 | **立即可做（P0 Tier 1）**：剔除 11 个失活频道并分离 PC/移动 SLG 标签 |

> **口径边界声明**：上述「立即可做 P0 Tier 1」仅涵盖导入 `competitor_watchlist_v1.csv`（30+1 产品与公司种子）、启用 26 个活跃 YouTube RSS、补齐公开 `industry_news` RSS 与清理标签/空公司字段；将公司内部 `KOA 周报` / `飞书产品日历` / `飞书周盘点` 结构化解析写入内网 `metric_points` 突破了 `orca_revised_scheme_20261210.md:72` 与 `sources.yaml:15, 22` 的「周报只读引用」原范围，故单列为 **待浩洋拍板决策门 D5**，而非默认预批项。

---

## 五、个人选题台（`side-topics`）专项评审

核查对象：`02_个人选题台/b_实现源码/`（`src/worker.js`、`schema.sql`、`public/index.html`、`scripts/deploy.sh`、`wrangler.jsonc`、`package.json`、`DEPLOY_STATUS.md`）对照 `02_个人选题台/a_设计说明/side-project-design.html`。

### 5.1 安全与部署脚本高危缺陷（P0 阻塞）

1. **[P0] Worker 侧完全未校验 Cloudflare Access JWT（`src/worker.js:406-454`）**：
   - 全程未验证 `Cf-Access-Jwt-Assertion` 签名（JWKS）与 `POLICY_AUD`，认证 100% 依赖外层 Cloudflare Access（`DEPLOY_STATUS.md:31`）。一旦 Access 规则被误删/解绑、`wrangler.jsonc:6-7` 的 `workers_dev`/`preview_urls` 被误开，或部署脚本先绑域，全部读写接口立即 **fail-open 裸奔**。
2. **[P0] Stored XSS 与安全响应头/CSRF 缺口（`src/worker.js:4-14, 38-48, 95, 414-415, 440-449`; `public/index.html:1-9, 158`）**：
   - `normalizeUrl()` 仅调用 `new URL(raw)` 而**未限制 `u.protocol` 必须为 `http:` 或 `https:`**（业务台 `server.py:507` 反而做了校验）。提交 `javascript:alert(1)` 可通过校验并落库 `clues.url`，前端直接拼入 `<a href="${esc(it.primary_url)}">`（`public/index.html:158`），HTML 实体转义无法拦截 `javascript:`/`data:` 协议，构成 **Stored XSS**。
   - `public/index.html:1-9` 缺失 CSP（设计说明 `side-project-design.html:6` 明确具备）与 `Referrer-Policy`/`rel="noreferrer"`；Worker 未输出 `X-Content-Type-Options: nosniff`、`X-Frame-Options: DENY`、`Referrer-Policy: no-referrer`。
   - `OPTIONS` 处理器返回了 `Allow-Methods`/`Allow-Headers` 却遗漏 `Access-Control-Allow-Origin`，`json()` 无 CORS 头（半成品死代码）；写接口（`POST /intake`、`PUT /feedback/*`、`PUT /saved/*`）未做 `Origin` 校验。
   - *CSRF 与无头投喂区分规则*：**浏览器 Access Cookie / JWT 写请求**必须校验 `Origin` + `Content-Type: application/json` 防跨站请求伪造；而面向 iOS 快捷指令 / 书签栏 / 外部采集的 **Cloudflare Access Service Token（`CF-Access-Client-Id` + `CF-Access-Client-Secret`）无头 `/api/intake` 调用**不会带 `Origin`，**不可对其强制校验 `Origin`**，应改用 Service Token 校验 + 速率限制。当前 Access 应用（`0976c36f…`）仅配置邮箱 OTP 策略，导致手机一键投喂全部撞 `302` 被阻断。
3. **[P0] `scripts/deploy.sh` 四重致命故障与 `wrangler.jsonc` 路由漂移（`scripts/deploy.sh:26-69`; `wrangler.jsonc:24-26`）**：
   - **上线顺序倒置**：虽然 12-11 16:35 手工部署遵循了「先 Access 后绑域」（`README.md:102`），但仓库内 `deploy.sh` 却是先注入 `"routes"`（`L26-29`）并执行 `$WR deploy`（`L37`），**之后才创建 Access 应用（`L43-45`）和策略（`L63-65`）**，在间隙（以及策略失败时永久）把 `topics.haoyang-lab.org` 暴露在公网。
   - **非法 JSONC 拼接**：`L26-29` 将 `,\n "routes"...` 追加在 `// custom domain routes...` 注释行之后，缺少 `"triggers"` 后的逗号导致语法非法；且 `L28` 的 `replace('$DOMAIN', '''$DOMAIN''')` 在 bash 展开后是无效空操作。
   - **二次运行破坏性停服（非幂等）**：`L43` 无条件 `POST /access/apps`，第二次运行遇到域名已存在报错导致 `APP_ID=""`，触发 `L48-60` 所谓「回退逻辑」——**剥离 `"routes"` 并重部署，直接把生产域名 `topics.haoyang-lab.org` 下线**。
   - **硬编码令牌占位符与策略检查缺失**：`L40` 硬编码 `TOKEN="FAKESECRET_u1v2w3x4y5z6a7b8c9d0"` 而非读取 `${CLOUDFLARE_API_TOKEN:?}`，违背 `README.md:140`（「只含环境变量名，无令牌值」），且暗示打包前曾有真实令牌落盘于脚本，需核查并轮换令牌 `7e91f3bc…`（`DEPLOY_STATUS.md:17`，见 **D7**）；`L63-66` 未校验 Policy `PUT` 返回是否成功，`L69` 匿名 `curl` 未断言 `302`。
   - **配置漂移与跨项目耦合**：`wrangler.jsonc:25` 未回写已上线的 `routes`（`DEPLOY_STATUS.md:32`），直接跑 `npm run deploy` 存在解绑域名风险；`deploy.sh:8` 与 `b_实现源码/README.md:11-12` 硬编码指向 `/workspace/side-tools/eng-echo/echo-type-cf/node_modules/.bin/wrangler`，`package.json` 零 `devDependencies`，违背 `side-project-design.html:39`「独立个人仓库与构建产物」约束。

### 5.2 Trends SQL 缺陷、数据去重漏洞与前后端断链

1. **[P0] Trends SQL 窗口泄漏与作者语义错误（`src/worker.js:265-310`）**：
   - `LEFT JOIN observations o ON o.topic_id = t.id`（`L281`）**未加时间窗口过滤**，配合 `HAVING authors_full > 0 OR latest_obs IS NOT NULL`（`L283`），导致历史上所有旧观测的话题永久滞留在 `48h` 和 `7d` 榜单中；`interaction_sum`/`missing_interaction`（`L278-279`）跨全时段、跨平台粗暴求和，违背 `side-project-design.html:30, 40` 验收标准 #2（单窗证据 + 仅同平台同跨度平局项）。
   - `authors_half`（`L276`）统计的是后半窗口出现过的**任意**作者，而非「前半窗未出现、后半窗**首次新增**的独立原作者」（与 `L272` 注释及设计说明矛盾）。
2. **[P1] 小红书链接去重失效与非原子写入（`src/worker.js:38-48, 100-155`; `schema.sql:18`）**：
   - `contentIdFromUrl()` 虽能提取小红书 `/explore/<id>` 与 YouTube ID，但 `handleIntake` **从未按 `(platform, content_id)` 去重**，仅按 `canonical_url` 去重。
   - `normalizeUrl()` 仅剥离 `utm_*` 与 `share_token`，漏掉小红书高频易变参数（`xsec_token`、`xsec_source`、`xhsshare`、`appuid`、`apptime`、`share_id`）及 `xhslink.com` 短链，导致同一篇小红书笔记贴两次即生成重复线索与重复选题（未通过 `side-project-design.html:40` 验收标准 #1）。
   - `handleIntake`（`L122-155`）串行执行 5 次 D1 `.run()` 而未用 `env.DB.batch([...])`，中途失败会留下孤儿 `clues`，导致该链接此后永久返回 `duplicate: true` 却没有对应 `topic`。
3. **[P1] 前后端严重未闭合（已建后端能力未接前端、多视图空死）**：
   - **默认首屏 `#/featured` 永久为空**：手动投喂默认写入 `featured = 0`（`worker.js:134`），全站无任何 UI 或 `PATCH /api/topics/{id}` 可将选题置为精选。
   - **`#/saved` 永远不可达**：后端已实现 `PUT /api/saved/{id}`（`worker.js:362-374`），但前端卡片 `itemCard()`（`public/index.html:155-166`）**无收藏按钮**，事件处理（`L288-300`）从未调用该接口。
   - **选题详情缺失**：后端已实现 `GET /api/topics/{id}`（`worker.js:217-250`），前端从未调用，无法查看归组线索、转载溯源与观测记录。
   - **`#/topics` 与 `#/daily` 为占位桩**：`#/topics` 仅为 `#/feed` 的复制（`public/index.html:197`）；`#/daily` 直接把 JSON 塞进 `<pre>JSON.stringify</pre>`（`L223`），无日期选择与版本冻结接口。
   - **Trends 反馈与表单/会话缺陷**：Trends 视图传 `feedbackBar(it.id, null)`（`L217`），后端 `handleTrends` 未返回 `feedback`，点击后误调 `loadFeed()` 而非 `loadTrends()`（`L296`）；`#intake-form`（`L239-250`）缺 `title`、`author_key`、`track`，导致全部投喂标题沦为 `手动投喂 · <platform>` 且 `author_key=NULL`；`api()`（`L137-142`）不识别 Access 720h 会话过期后的 302 HTML 响应，只报 `invalid json`。
   - **其余 API 边界缺陷**：`handleFeed` 的 `limit` 未防 `NaN`/负数（`worker.js:170`）、`platform` 使用未转义 `LIKE '%...%'`（`L184`）、单列 `updated_at` 游标会跳过同时间戳条目（`L188, 213`）、未压低 `choice='used'`；`worker.js:390, 452` 泄露原始 D1 异常；无 `DELETE` 清理接口；每 6 小时 cron 心跳（`worker.js:395-404`, `wrangler.jsonc:23`）只向 `audit_log` 追加日志从不清理，且不做任何实质采集。
4. **子域名确认与登录后验收清单（见 D1、D2）**：
   - 子域名 `topics.haoyang-lab.org` 系助手暂定、未经浩洋确认（`README.md:35, 165`）。建议**在完成 P0 修复后**，按以下 6 步做登录后验收：① 确认子域名；② 无痕访问验 302 → 用 `zhaohaoyang1987@gmail.com` OTP 登录验 HTTP 200 无控制台报错；③ 检查 `/api/health` 返回 `db: true`；④ 检查 `#/sources` 6h 心跳状态；⑤ 投喂 1 条 `[TEST]` 链接验重复投喂返回 `已存在`、列表可见、反馈跨刷新持久化并调用清理接口删除；⑥ 若有备用邮箱，验证未授权邮箱被 Access 拦截。

---

## 六、全量问题分级清单（P0 阻塞 / P1 高优 / P2 增强）与待拍板索引

### 6.1 P0 阻塞清单（12 项：必须先修再做验收 / 灌入正式数据 / 二次部署）

| ID | 归属 | 严重级 | 问题概述 | 精确文件:行号证据 | 影响 | 可执行修复动作 |
|---|---|---|---|---|---|---|
| **P0-01** | 业务总控台 | P0 阻塞 | 默认首页 `#featured` 加载即崩屏（重复函数遮蔽） | `d/index.html:2659-2689`；根因 `c/scripts/build_assets.py:159-185, 273-279` | 访问首页主区白屏抛 `TypeError`；有数据后也会回退执行旧「独立频道」逻辑 | 删除 `d/index.html:2683-2689` 旧 `delta()`/`topPanel()`；给 `render()` 加错误边界；补自动化无头冒烟测试覆盖全部视图 |
| **P0-02** | 业务总控台 | P0 阻塞 | `市场头部产品追踪`「按周/按月」死按钮 & `竞对与产品` 塌缩 | `d/index.html:2876, 2934-2971, 2811` | 月度产品增长 100% 不可达；竞对目录从 30+1 塌缩为仅剩 `ref-tiles` 1 项 | 在 `onAction()` 补全 `case "product-period":` 切换 `w1`/`m1` 并重绘；将 `rivalPage()` 解耦 `db.trends`，改由独立 `/api/products` 驱动 |
| **P0-03** | 业务总控台 | P0 阻塞 | 产品增长评分数学缺陷、扁平重分配倒挂与新品漏查 `downloads` | `d/server.py:200-227, 256-261, 264-384` | 小基数爆炸 18×、`prev==0` 非单调且符号错、缺主指标者反超头部 9.1×、软测进头部榜、`compute_new_products` 查不到 `downloads` | 改用平滑对数增幅 + 截面稳健标准化；实行 **Tier A（核心增长榜） / Tier B（买量代偿榜）** 分轨 + 覆盖度徽章；落实头部/新品准入门槛并补齐 `downloads` 破圈查询 |
| **P0-04** | 业务总控台 | P0 阻塞 | 素材趋势四大 Bug 与时间解析/窗口完整性缺陷 | `d/server.py:155-183, 230-254, 386-452, 578-603`；`d/index.html:2656-2657` | `?period=w1` 被忽略、`0→50万` 爆款计 `0.0`、SQL 无序算错、未挂 `item_id` 素材被 UI 丢弃；脏时间静默回退 `now()`、文本排序旧值覆盖新值、边界双计、滚动 720h 偏离自然月 | 按 `?period=h48\|w1` 排序；平滑速度修复 `start_v==0`；按解析后 UTC 时间排序并区分流量/累计与平台归一化；解除 UI 对 `items` 的强绑定；写接口严格校验并归一 UTC ISO-8601（非法返回 400），改半开区间 `[start, end)` 与 `period_bucket` 对齐 |
| **P0-05** | 业务总控台 | P0 阻塞 | SQLite 每请求执行 DDL 锁竞争 & WAL `(2,2)` 纯拷贝备份损坏风险 | `d/server.py:35-41, 44-124, 553-862`（12 处）；`d/data/workbench.sqlite` 头字节 `[18:20]=(2,2)`；`DEPLOY_REPORT_20261211_split.md:6-9` | 并发采集写入时高频 `database is locked`；普通 `cp` 备份会丢失 `-wal` 帧或导致只读打开失败 | 移出请求内 `init_schema()`，改为启动期基于 `PRAGMA user_version` 单次迁移；设 `timeout=15.0`、`busy_timeout=15000`、`synchronous=NORMAL`；停用纯 `cp`，改用 `sqlite3 .backup` |
| **P0-06** | 业务总控台 | P0 阻塞 | 内网无鉴权写面、无限请求体、`NaN`/`Infinity` 破坏 JSON 与 500 泄密 | `d/server.py:502-540, 563, 647-649, 665, 706, 810, 849-851, 867, 883-885` | 局域网任意主机可篡改榜单/反馈；大包 DoS；`NaN` 致前端 `JSON.parse()` 崩溃；报错泄露异常细节与磁盘路径 | 落地双轨认证（浏览器走反代/会话 Cookie、采集器走 `0600` 环境变量 Bearer Token，严禁前端内嵌静态 Token，见 D8）；限制 `_read_json()` ≤1 MB；校验 `math.isfinite()` 且设 `allow_nan=False`；规范 400/409 错误、隐藏 `str(exc)` 与 `DB_PATH`、补安全头、`lane`/`metric` 白名单与 URL 校验 |
| **P0-07** | 业务总控台 | P0 阻塞 | 3 处「本地原型」与旧「独立频道」残留、过时 `meta.heat_metric` 及反馈静默吞错 | `d/index.html:2494, 2501, 2507, 2687, 2854, 2911, 2951`；`workbench.sqlite` `meta` vs `d/server.py:486` | 正式站仍标「本地原型」与废弃口径；反馈提交失败前端却误报「已保存」造成反馈静默丢失 | 清理全部 3 处「本地原型」与旧「独立频道」文案；启动迁移更新 `meta.heat_metric='est_exposure_trend'`；检查 `/api/feedback` 的 `res.ok`，失败明确提示并回滚按钮态 |
| **P0-08** | 业务总控台 | P0 阻塞 | 数据严重偏斜（0 观测、0 条真实行业资讯、89% PC、25/30 竞品缺席） | `d/data/workbench.sqlite`；`sources.yaml:13`；`video_sources_v1.md`；`competitor_watchlist_v1.csv` | 4 个核心页面空置、行业资讯为空壳、竞品大盘缺失 83.3%，工作台失去日常参考价值 | 立即执行已获批 **Tier 1**：导入 `competitor_watchlist_v1.csv`（30+1 种子）、启用 26 个活跃 YT RSS（停用 11 个 >90d 失活源）、补齐公开 `industry_news` RSS（内部 KOA/飞书入库则等待 **D5** 拍板） |
| **P0-09** | 个人选题台 | P0 阻塞 | Worker 未自行验证 Cloudflare Access JWT | `02_个人选题台/b_实现源码/src/worker.js:406-454`；`DEPLOY_STATUS.md:31` | Edge Access 规则一旦误配或解绑，个人选题库与写接口直接公网裸奔（fail-open） | 在 Worker 入口强制验证 `Cf-Access-Jwt-Assertion` 签名（缓存 Access JWKS）、`POLICY_AUD` 与邮箱白名单，缺失或无效直接返回 `401` |
| **P0-10** | 个人选题台 | P0 阻塞 | Stored XSS（`normalizeUrl` 放行非 HTTP 协议）与安全头/CORS/CSRF 缺陷 | `src/worker.js:4-14, 38-48, 95, 414-415, 440-449`；`public/index.html:1-9, 158` | 粘贴 `javascript:` 链接即可持久化执行任意脚本；出链泄露私域域名；跨站写请求存在 CSRF 风险 | `normalizeUrl()` 仅允许 `http:`/`https:` 且拒绝含 userinfo URL；加 `CSP`、`X-Content-Type-Options`、`X-Frame-Options`、`Referrer-Policy: no-referrer`、`rel="noopener noreferrer"`；对**浏览器 Cookie/JWT 写请求**校验 `Origin` + `Content-Type`（无头 Service Token 豁免 `Origin`） |
| **P0-11** | 个人选题台 | P0 阻塞 | `scripts/deploy.sh` 顺序倒置、非法 JSONC、二次运行解绑生产域、硬编码占位符与 `wrangler.jsonc` 漂移 | `scripts/deploy.sh:26-66, 69`；`wrangler.jsonc:24-26`；`DEPLOY_STATUS.md:17, 32` | 重跑脚本会报错或直接下线 `topics.haoyang-lab.org`；先绑域后建 Access 存在公网暴露窗口；疑似真实令牌曾落盘脚本 | 重写 `deploy.sh`：强制 `${CLOUDFLARE_API_TOKEN:?}`、先幂等 `GET-or-CREATE` Access 应用并校验 Policy 成功再部署 Worker、删除破坏性解绑回退、匿名请求断言 `302`；将线上 `routes` 同步写回 `wrangler.jsonc`；检查并轮换共享令牌（**D7**） |
| **P0-12** | 个人选题台 | P0 阻塞 | Trends SQL 时间窗口泄漏与 `authors_half` 口径错误 | `src/worker.js:265-310`；`side-project-design.html:30, 40` | 历史陈旧话题永久霸占 48h/7d 热点榜、跨平台乱加互动数、重复发帖作者被误算为后半窗新增作者 | 在 `observations` 连接增加 `observed_at >= start` 过滤；将 `authors_half` 修正为 `[start, mid)` 未出现且 `[mid, now]` 首次出现的独立原作者数；仅在同平台观测时计算互动平局项并补返 `feedback`/`saved` |

### 6.2 P1 高优清单（9 项：生产可用性、架构解耦与闭环上线）

| ID | 归属 | 严重级 | 问题概述 | 精确文件:行号证据 | 影响 | 可执行修复动作 |
|---|---|---|---|---|---|---|
| **P1-01** | 业务总控台 | P1 高优 | 1.22 MB 单体 HTML + 双次 2.34 MB 未缓存传输与 CSP 锁死 | `d/index.html:7, 2507, 3032, 3045`；`d/server.py:455-500, 524, 546-548` | 首屏与每次补录反复下载 >1.1 MB 含 922.5 KB base64 图片，双次主线程 `JSON.parse()`，DOM 膨胀 | 拆出 HTML 壳（<8 KB）+ `/static/app.{css,js}` + 缓存媒体接口 `/api/media/:id`（`max-age=86400, immutable`），首屏降至 <150 KB、复访 <40 KB；收紧 CSP 去除 `'unsafe-inline'` |
| **P1-02** | 业务总控台 | P1 高优 | 12 项导航溢出折行、产品追踪表与 `0.8/0.2` 透明性缺失、`创意灵感` 体验断层 | `d/index.html:201-211, 2513-2519, 2704, 2719, 2858-2893, 2996-3002`；`REVIEW_BRIEF.md:21` | 侧栏超出 14" 屏、8 字标签截断；产品榜看不到分项增幅与 `0.8/0.2` 规则；`创意灵感` 搜索死代码且 `精选`/`收藏` 丢筛选芯片 | 收敛为紧凑 4 分组侧栏（`信息流` 含 `收藏` / `追踪与趋势` / `每日学习` / `运维与总控`，高度 ~620px、标签 ≤6 字）；头部产品追踪改可排序量化表 + Tier A/B + 权重说明条；`创意灵感` 改视觉画廊并修通站内搜索；恢复 `精选`/`收藏` 筛选芯片 |
| **P1-03** | 业务总控台 | P1 高优 | 启动期冻结绑定与数据灌入后的渲染缺陷 | `d/index.html:592, 1224, 2044, 2096, 2543, 2654, 2675-2681, 2703, 2742, 2746, 2846, 2881-2893` | 跨日后日期/周报映射滞后；有真实指标后百分比列宽溢出、重复显示 `%` 却隐藏估算曝光、`spark()` 空/单点崩溃、页面直出英文库字段 | 改用动态响应式 getter 读取 `db.date`/`db.dates`/计数；加宽百分比列并补展示 `r.exposure`、去重 `%`；为 `spark()` 加空数组与单点保护；产品行去双边框并中文化全部字段标签 |
| **P1-04** | 业务总控台 | P1 高优 | 单体 `server.py` 耦合、收藏/撤销反馈未落库、FK DDL 缺失与构建链路断裂 | `d/server.py:40, 45-123, 870-872`；`d/index.html:2527-2534, 2939-2946`；`c/scripts/build_assets.py:28-29, 91` | 收藏换端即丢、反馈无法取消、删条目留孤儿指标、前端不调专用接口、线上改版无可靠构建流水线 | 将 `server.py` 拆分为 `app/` 模块（配 Uvicorn/FastAPI 或有界线程 + gzip + `SIGTERM`）；新增 `saved`/`read_state` 表与 `PUT/DELETE /api/saved/:id`、`DELETE /api/feedback/:id`、`DELETE /api/metrics/:id`；补齐 `FOREIGN KEY … ON DELETE CASCADE` 与 `idx_metric_item_id`；前端分视图按需调用 `/api/items`、`/api/products` 等专用端点；废弃破坏性 `build_assets.py` |
| **P1-05** | 业务总控台 | P1 高优 | `POST /api/ingest` 过度硬编码致补录条目隐身、无批量导入与定时运维任务 | `d/server.py:655-748`；`d/index.html:2699, 2748, 2830-2841, 2848`；`total-workbench.service:1-16` | 手动补录条目进不了精选与日报；无法自动化推送或导入商业 CSV；无定时采集与自动备份 | 升级 `POST /api/ingest` 并新增 `/api/ingest/batch`、`/api/metrics/batch`（支持广大大/DataEye/ST CSV 导入）与 `POST /api/runs`，写入同步更新 `dates`/`snapshot_date`；建 `item_urls` 唯一索引替代 O(N) 扫描；补 `systemd` 采集与 `sqlite3 .backup` 定时任务（留存 14 天） |
| **P1-06** | 业务总控台 | P1 高优 | 缺失实体表与 `metric_points` 唯一约束、数据标签污染及竞品/信源缺口 | `d/server.py:45-123`；`d/data/workbench.sqlite`；`competitor_watchlist_v1.csv`；`video_sources_v1.md`；`sources.yaml:23` | 重复导入产生脏指标；9/15 `竞品新品` 为 PC/Steam 污染 SLG 视图；107 条 `company` 空缺；13/30 竞品缺 iOS ID | 新增 `companies`、`products`、`creatives`、`event_items`、`sources_registry` 表及 `metric_points` 来源/粒度/唯一约束；补 `dates` 缺失的 `2026-11-09`；清洗 PC vs 移动 SLG 标签与 107 条空 `company`；补齐 13 个 iOS ID + 2 个 GP 包名并启用 P1 `adclaw-cli sensortower` |
| **P1-07** | 个人选题台 | P1 高优 | 前后端多处断链（`#/featured` 永久空置、无收藏/详情/删除、日报直出 JSON、过期未提示） | `src/worker.js:134, 170, 184, 188, 213, 217-250, 345-374, 390, 452`；`public/index.html:137-142, 155-166, 196-250, 288-300` | 除空壳外几乎无法完成选题筛选、收藏、精选、详情溯源与验收清理全链路 | 补 `PATCH /api/topics/{id}`（解封 `#/featured` 与标题/角度编辑）、卡片收藏按钮、详情抽屉（接 `GET /api/topics/{id}`）、`is_test` + `DELETE /api/topics/{id}`、完整 `#intake-form` 字段；改造 `#/daily` 杂志排版 + 冻结接口与 `#/topics` 赛道/作者聚合；修复 `api()` 识别 Access 302 过期、`handleFeed` 压低 `used` 与 `limit`/游标/`LIKE` 边界、隐藏原始 D1 异常 |
| **P1-08** | 个人选题台 | P1 高优 | 小红书 URL 去重失败、5 步非原子 D1 写入与移动端无头投喂受阻 | `src/worker.js:38-48, 100-155`；`schema.sql:18`；`DEPLOY_STATUS.md:31` | 同一篇小红书笔记重复建题；中途失败留永久孤儿线索；iOS 快捷指令一键剪藏撞 302 失败 | 剥离 `xsec_token`/`xsec_source`/`xhsshare`/`appuid`/`apptime`/`share_id` 并处理 `xhslink.com`；建 `(platform, content_id)` 唯一索引并联合去重；`handleIntake` 改用 `env.DB.batch([...])`；在 Access 为 `/api/intake` 新增 Service Token 策略（见 **D3**）并加 Worker 速率限制 |
| **P1-09** | 个人台 / 文档 | P1 高优 | 跨项目耦合 `eng-echo` `wrangler` 与修订版文档残留已作废 Obsidian 条款 | `scripts/deploy.sh:8`；`02_个人选题台/b_实现源码/README.md:11-12`；`package.json`；`orca_revised_scheme_20261210.md:62, 73` | 个人台无法独立构建部署；旧文档条款误导后续开发把 Obsidian 原文搬上公司服务器 | 在 `side-topics/package.json` 显式声明 `devDependencies.wrangler` 解除跨项目路径依赖；在 `orca_revised_scheme_20261210.md` 顶部显著标注 L62/L73 已被 12-10 ~15:24 口径覆盖 |

### 6.3 P2 增强清单（5 项：视觉打磨、运维加固与长期演进）

| ID | 归属 | 严重级 | 问题概述 | 精确文件:行号证据 | 影响 | 可执行修复动作 |
|---|---|---|---|---|---|---|
| **P2-01** | 业务总控台 | P2 增强 | 对齐 AIHOT 阅读密度与 CSS 精简 | `d/index.html:9-2454, 749, 1909-1993, 2666-2668, 2826-2829` | 双栏卡信息拥挤、No.1 游戏底图遮字、冷启动浪费 230px、CSS 含 20 处重复规则与 14 个废类 | 故事流改单栏高信号摘要卡、No.1 改 AIHOT 白底左文右图 Hero、首屏空态压为单行提示条；清理冗余 CSS；仅在浏览器 `localStorage` 记忆 Obsidian Vault 名（不上传服务器） |
| **P2-02** | 业务总控台 | P2 增强 | 健康检查可观测性与 `systemd` 运行时加固 | `d/server.py:550-569`；`total-workbench.service:1-16` | 运维排障缺少库容、WAL 体积与采集时效指标；服务缺少内存与文件系统边界 | 扩展 `/api/health` 输出 `schema_version`、各表计数、`wal_size_bytes`、`last_run_at`、信源健康摘要；给 service 增配 `TimeoutStopSec=15`、`MemoryMax=512M`、`LimitNOFILE=4096`、`PrivateTmp=true`、`ProtectHome=read-only` + `ReadWritePaths` 与结构化审计日志 |
| **P2-03** | 业务总控台 | P2 增强 | 评分权重配置化、增量事件聚簇与四项反馈轻量校准 | `d/server.py:202-203`；`a_旧SLG创意库工作台_v2/event_clusters_v2.py` | 权重改调需改代码；事件聚簇停留在静态手工脚本；反馈尚未反哺排序 | 将权重迁入带审计的 `scoring_config` 表并支持自然月切换；用增量事件聚簇替代静态脚本；严格基于飞书四项反馈（`理解一致 / 不一致 / 换方向 / 已用过`）做轻量排序校准 |
| **P2-04** | 个人选题台 | P2 增强 | 演进为小红书选题工坊（生产流转与复盘） | `02_个人选题台/b_实现源码/schema.sql`、`public/index.html` | 当前仅停留在链接收录，未覆盖选题改写、拍摄清单与发布后 24h–72h 复盘 | 在 `topics` 增 `stage`（`inbox \| angle \| shoot \| published \| archived`）与 `script_meta_json`（痛点/3 备选标题/首图构图/复盘数据），对接个人侧独立 API Key 自动拆解角度且支持降级手工编辑 |
| **P2-05** | 双台共性 | P2 增强 | 沉淀轻量共享契约与个人台 cron 留存清理 | `d/server.py`；`src/worker.js:395-404`；`wrangler.jsonc:23` | 双台接口与时间规范持续漂移；个人台 6h 心跳无限累积 `audit_log` | 维护轻量《双工作台共享契约》`WORKBENCH_CONTRACT.md`（仅统一 API 信封、四项反馈、UTC 时间、URL 校验与审计格式，零共享代码/库/运行时）；个人台 cron 增加 `audit_log` 90 天清理与公开源扩展 |

### 6.4 待浩洋拍板决策索引（D1–D8，与优化方案 v3 1:1 对齐）

| 编号 | 待拍板项 | 现状与风险 | 建议默认选项（详见《双工作台优化方案 v3》） |
|---|---|---|---|
| **D1** | 个人选题台子域名 | 助手暂定 `topics.haoyang-lab.org`（已上线、未确认） | 确认保留 `topics.haoyang-lab.org`，或指定新子域并重绑 Access |
| **D2** | 个人选题台登录后线上验收 | 仅匿名 302 验过，登录后 UI/D1 读写从未实测 | 建议先合入个人台 P0 修复，再按 §5.2 6 步清单完成邮箱登录验收 |
| **D3** | 个人台首批小红书赛道与快捷投喂 | 空库、`track` 未定、手机一键剪藏被 OTP 阻断 | 拍板 1–2 个主赛道，并批准为 `/api/intake` 开通 Cloudflare Access Service Token |
| **D4** | 业务台主/二级权重比例与分轨展示 | `0.8 / 0.2` 系未确认实现默认；`meta.heat_metric` 过时 | 确认 `0.8 / 0.2`（或 `0.7 / 0.3`）+ **Tier A / Tier B** 双轨防倒挂，并同步迁移 `meta.heat_metric` |
| **D5** | **（范围扩展决策门）** 内部 KOA/飞书周报入 `metric_points` 与商业广告情报源选型 | 现行规则限周报只读引用；公开源对下载/收入/48h 广告曝光 0% 可行 | 拍板是否允许将内部 `KOA 周报` ST 收入、`飞书 SLG 发行跟踪日历`、`飞书周盘点` 只读解析入公司内网 `metric_points`（打来源标签，且**严格排除出公开素材热度榜 `热点榜`**），并明确 48h `est_exposure` 商业导出源（广大大 / DataEye / SensorTower） |
| **D6** | 头部产品准入门槛与 `Tiles Survive!` 处理 | 无门槛导致小基数新游冲顶头部榜 | 确认头部准入门槛（推荐近 30 天收入 ≥ \$1M/mo 或下载 ≥ 500k/mo）并将 `Tiles Survive!` 作为置顶对照行不占竞品名次 |
| **D7** | 个人 Cloudflare API 令牌拆权与轮换 | 单枚令牌 `7e91f3bc…` 覆盖多个个人应用且 `deploy.sh` 曾现占位符 | 按应用拆分最小权限令牌并轮换当前共享令牌 |
| **D8** | 公司内网业务台写鉴权姿态 | 当前 `:8789` 明文无认证，局域网任意主机可写 | 在「Nginx/Caddy 反代 + 会话认证（推荐）」与「内网只读开放 + 采集器独立 Bearer Token」间拍板（均严禁前端硬编码静态 Token） |
