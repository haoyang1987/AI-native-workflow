# 双工作台优化方案 v3（业务总控工作台 + 个人选题台）

> **编制依据**：基于 2026-12-11 双工作台只读交叉评审定稿（覆盖业务总控工作台拆分版 `01_业务总控工作台/d_拆分改版_20261211/`、正式部署版 `c_正式部署_20261210/`、个人选题台 `02_个人选题台/b_实现源码/` 及全部基线文档 `浩洋原话时间线.md`、`orca_revised_scheme_20261210.md`、`sources.yaml`、`competitor_watchlist_v1.csv`、`video_sources_v1.md`、`creator_sources_v1.csv`）。
> **定位**：面向工程实现与上线的可执行 v3 技术与产品规范，明确区分 **已定约束（严格遵循）** 与 **待浩洋拍板项（D1–D8）**，不越权假设未确认的业务口径。  
> **配套评审报告**：详见 [workbench_review_report_20261211.md](file:///Users/zhaohaoyang/.gemini/antigravity/brain/082b0f4f-695d-4176-b887-bbb5fb50c821/workbench_review_report_20261211.md)。

---

## 0. 执行红线：已定约束 vs 待拍板项总览

### 0.1 已定约束（严格遵循，实施阶段不得违背）

| 约束维度 | 已定基线（源自浩洋原话与有效方案） | v3 强制执行方式 |
|---|---|---|
| **三端物理隔离** | 公司业务台（`10.83.30.27:8789` / SQLite）、个人选题台（CF Worker + D1 + Access）、本地 Obsidian（`认知边界`）严格物理与数据隔离 | 零共享代码仓/运行时/数据库/凭证；公司台无个人副业数据与 Obsidian 原文；个人台无 FunPlus/内网/SLG 痕迹；8788 与 8090 端口不触碰 |
| **Obsidian 边界覆盖** | 12-10 ~15:24 覆盖 `orca_revised_scheme_20261210.md:62, 73` 原文展示条款：个人笔记与每日学习只存本地 Obsidian | 公司台 `每日学习` 保持 `mode="obsidian_only"` 仅渲染本地 `obsidian://` 链接；`POST /api/ingest` 强制 `lane` 白名单；同步在 `orca_revised_scheme:62,73` 顶部标注已被覆盖 |
| **12-11 三方拆分与增长优先** | 12-11 16:17–18:29 拍板：`市场头部产品追踪`、`新品追踪`、`创意灵感` 拆开；产品优先看**增长**（下载/收入为主，曝光份额/广告量/素材量为低权二级指标），周期用**周/月**；素材趋势用**估算曝光**，周期用 **48h / 7d**；缺主指标时权重向剩余指标再分配 | 保留全部三个独立入口；产品增长表引入 Tier A / Tier B 分轨防倒挂；素材趋势补全 48h/7d 与估算曝光展示 |
| **四项反馈枚举** | 严格沿用飞书「浩洋反馈」4 态：`理解一致` / `不一致` / `换方向` / `已用过` | 双台统一 4 态标准枚举与中文标签，支持持久化与撤销，禁止自定义替代选项 |
| **数据诚实与零伪造** | 当前库 `observations=0`、`metric_points=0`、`feedback=0`；严禁在无观测时伪造演示分数或榜单；内部周报引用与公开素材热度分离 | 零观测一律诚实降级为冷启动态；内部周报仅挂 `有印证` 徽章，绝不计入公开素材热度榜 `热点榜` |
| **12-10 七点瘦身约束** | 已明确删去月报、明细表冗余设计与已废弃评测基准模块，不再回流 | v3 聚焦日报/周报与四项反馈轻量校准，不引入已删去模块 |
| **多模态可降级** | Gemini 多模态视频拆解失败时不得阻塞日报/主流程发布 | 异步拆解 + 失败保留原始元数据与降级状态标识 |

### 0.2 待浩洋拍板项索引（D1–D8，详情见第 7 节）

实施中遇到下列 8 项边界时，必须按**安全降级默认项**先落地，不得未经确认越权改写口径：
- **D1**：个人选题台子域名是否保留 `topics.haoyang-lab.org`
- **D2**：个人选题台登录后线上验收执行时机（建议 P0 修复后执行）
- **D3**：个人选题台首批 1–2 个小红书主赛道与是否启用 Access Service Token 快捷投喂
- **D4**：业务台产品榜默认权重池 `0.8 / 0.2`（vs `0.7 / 0.3`）、Tier A/B 双轨与 `meta.heat_metric` 迁移确认
- **D5（口径扩展拍板项）**：是否授权只读解析公司已有内部 `KOA 周报` / 飞书发行日历 / 飞书周盘点进入内网 `metric_points`，及 48h 估算曝光商业导出源选择（广大大 / DataEye / SensorTower）
- **D6**：市场头部产品准入门槛（如月收入 >= \$1M 或月下载 >= 500k）与 `Tiles Survive!` 置顶对照行规则
- **D7**：Cloudflare 共享 API 令牌按项目拆权与轮换
- **D8**：公司内网业务台（`10.83.30.27:8789`）认证姿态选择（反代+会话认证 vs 内网受信任只读+写接口认证）

---

## 1. 总体架构与三端隔离蓝图

### 1.1 三端物理隔离总体架构图

```mermaid
flowchart LR
  subgraph LAN["公司内网域 (10.83.30.27)"]
    PROXY["反向代理与访问控制 (Nginx/Caddy + TLS/Session)"]
    BIZ_WEB["业务总控工作台前端 (/static/app.css + app.js)"]
    BIZ_API["业务总控后端 (app/ FastAPI + Uvicorn :8789)"]
    BIZ_DB[("公司 SQLite WAL (data/workbench.sqlite)")]
    BIZ_MEDIA["静态媒体缓存 (/media/*.webp)"]
    BIZ_BAK["WAL 安全定时备份 (systemd timer + sqlite3 .backup)"]
    COLLECTOR["公司侧采集器 (PC Codex / systemd timer + Bearer Token)"]
    PROXY --> BIZ_WEB
    PROXY --> BIZ_API
    BIZ_WEB --> BIZ_API
    BIZ_API --> BIZ_DB
    BIZ_API --> BIZ_MEDIA
    BIZ_DB --> BIZ_BAK
    COLLECTOR --> BIZ_API
  end

  subgraph CLOUD["个人公网云端域 (Cloudflare 账号隔离)"]
    CF_ACC["Cloudflare Access (Email OTP + /api/intake Service Token)"]
    SIDE_W["个人选题台 Worker (topics.haoyang-lab.org)"]
    SIDE_UI["个人选题台 SPA (CSP + 安全响应头)"]
    SIDE_D1[("Cloudflare D1 (side-topics-db)")]
    CAPTURE["手机与桌面剪藏 (iOS 快捷指令 / 浏览器书签)"]
    CF_ACC --> SIDE_W
    SIDE_W --> SIDE_UI
    SIDE_W --> SIDE_D1
    CAPTURE --> CF_ACC
  end

  subgraph LOCAL["浩洋本机私密域 (Mac / 本地磁盘)"]
    OBS[("Obsidian 本地库 (认知边界 / 每日学习原文)")]
    BROWSER["本地浏览器"]
    BROWSER --> PROXY
    BROWSER --> CF_ACC
    BROWSER -.->|"仅本地协议唤起 (obsidian://)"| OBS
  end

  CONTRACT["轻量架构契约文档 (WORKBENCH_CONTRACT.md 仅规范不共享代码)"]
  CONTRACT -.->|"API/时间/枚举规范对齐"| BIZ_API
  CONTRACT -.->|"API/时间/枚举规范对齐"| SIDE_W
```

### 1.2 三端隔离审计与强制边界规则

1. **公司业务总控工作台（`10.83.30.27:8789`）**：
   - 仅承载 SLG 竞品监控、市场头部产品追踪、新品追踪、创意灵感、行业资讯、日报/周报与竞对目录。
   - **禁止**：写入任何个人小红书/副业选题数据、Cloudflare 账号/令牌、或任何 Obsidian 笔记原文。
   - 端口隔离：仅使用 `:8789`（若前置反代监听内网 HTTPS 端口，后端服务仅绑定 `127.0.0.1:8789`），严格不改动 `:8788` 与 `:8090`。
2. **个人选题台（`topics.haoyang-lab.org`，名称待 D1 确认）**：
   - 独立仓库、独立 `package.json`（声明 `devDependencies.wrangler`，解除对 `eng-echo` 的路径耦合）、独立 Cloudflare Worker + D1（`side-topics-db`）+ Access 应用。
   - **禁止**：包含任何 FunPlus 资产、内网 IP、SLG 竞品列表、飞书/DataLens/AdClaw 接口或 Obsidian 同步逻辑。
   - 所有出链强制 `rel="noopener noreferrer"` 且响应头加 `Referrer-Policy: no-referrer`，防止向外部站点泄漏个人台域名。
3. **本地 Obsidian（`认知边界`）**：
   - 所有个人笔记与 Codex 每日学习原文**仅存储于本机 Obsidian**。
   - 公司台 `每日学习` 页面只保留 `obsidian://choose-vault`、`obsidian://open`、`obsidian://search` 本地协议链接；可选库名记忆仅存浏览器 `localStorage`，**严禁**发往公司服务器。
   - **文档纠偏动作（P1）**：必须在 `03_共同方案与需求/orca_revised_scheme_20261210.md` 顶部与 `L62, L73` 旁补充醒目批注，声明「“只读展示原文”已被 12-10 ~15:24 浩洋原话覆盖，Obsidian 笔记正文禁止上公司服务器」，防止后续工程 Agent 误实现服务端同步。

### 1.3 轻量化跨台复用契约：`WORKBENCH_CONTRACT.md`

贯彻 12-10 14:29「基于同样的架构、同样的逻辑」指示，沉淀一份**只统一接口与交互约定、绝不共享代码库/运行时/数据库**的 `WORKBENCH_CONTRACT.md`：

| 统一维度 | 双台一致规范 | 刻意保留的差异（不可强行统一） |
|---|---|---|
| **API 路由与信封** | 统一 `/api/*` 前缀（个人台废弃无前缀重复路由）；标准响应 `{ "ok": true, "data": ..., "meta": ... }` 与 `{ "ok": false, "error": { "code": "...", "message": "..." } }` | 业务台面向量化多指标与媒体缓存；个人台面向线索归组与选题工坊 |
| **四项反馈契约** | 标准枚举键 `agree` / `disagree` / `pivot` / `used`，固定映射中文 `理解一致` / `不一致` / `换方向` / `已用过`；`PUT /api/feedback/:id` + `DELETE /api/feedback/:id` + 404 存在性校验 | 个人台额外关联 `issue_version_id` 与可选 `note` 并在 Feed 压低 `used` 权重 |
| **服务端持久化** | 双台均提供 `PUT/DELETE /api/saved/:id` 服务端收藏，以及 `is_test` + `DELETE` 测试数据清理能力 | 业务台以 SQLite WAL 持久化；个人台以 D1 持久化 |
| **时间与时区** | 数据库与 API 全部存/传规范 UTC ISO-8601（`YYYY-MM-DDTHH:MM:SSZ`），非法时间一律 `400` 拒绝；展示与日刊/周刊自然日切分在 `Asia/Shanghai` 边界执行 | 业务台自然周期为 `ISO 周 (YYYY-Www)` 与 `自然月 (YYYY-MM)`；个人台为 48h/7d 热点窗与自然日刊 |
| **URL 校验与去重** | 仅允许 `http:`/`https:` 且拒绝内嵌 `username/password`；小写 scheme/host、去 `#fragment`、清追踪参数；数据库索引级去重 | 个人台额外剥离小红书易变参数（`xsec_token` 等）并按 `(platform, content_id)` 去重 |
| **审计与健康检查** | 结构化 `audit_log(at_utc, actor, action, target_id, detail_json)`；脱敏 `/api/health`（禁泄服务器路径与异常栈） | 业务台额外汇报 WAL 体积与采集运行状态；个人台汇报 D1 连通与 Cron 心跳 |
| **视觉交互骨架** | AIHOT 极简浅色体系（左固定侧栏 + 详情抽屉 + 筛选 chip + 反馈/收藏条 + 诚实冷启动条 + `/` 快捷搜索） | 业务台保留 12-11 三方拆分与 `每日学习` 外链；个人台无 `每日学习`，增设小红书选题工坊 |

---

## 2. 业务总控工作台 v3：信息架构与样式交互方案

### 2.1 精简 4 分组侧栏与信息架构（严格遵循 12-11 拆分）

现有侧栏（12 项堆叠、总高 ~877px、8 字菜单项 `"市场头部产品追踪"` 在 `160–181px` 侧栏内折行截断）在 v3 中保持三大逻辑边界不变，将原 9 项扁平「业务主模块」细分为**「信息流」**与**「追踪与趋势」**两组，形成视觉清晰的 **4 分组侧栏**；紧凑节奏（`.brand` `60px` + `.nav-link` `32px` 高/`2px` 间距 + 分组标题 `24px` + 底部账户栏 `56px` = **总高 ~630px**），13"/14" 笔记本（768–860px）一屏完整容纳、零滚动条，且全部导航标签 **≤6 个汉字**，彻底消除折行截断。

| 侧栏分组 | 路由 | 侧栏短标签（≤6 字） | 页面 H1 全称 | 核心任务与最佳组件形态 |
|---|---|---|---|---|
| **1. 业务主模块 · 信息流** | `#featured` | `精选` | `今日精选` | 晨间高信号总览：单行冷启动/热度摘要条 + AIHOT 式单栏高信号卡片（恢复 `创意灵感` 与 `行业资讯` 双 chip） |
| | `#inspire` | `创意灵感` | `创意灵感` | **视觉画廊卡片网格**：视频缩略图 + Hook 摘要 + 播放 CTA + 子筛（`全部/试玩原型/买量素材/竞品新品`）+ 页内可用搜索 + 四项反馈 |
| | `#stream` | `全部动态` | `全部动态` | 全量可检索流（支持 `全部/行业资讯/创意灵感/待核验`、标签 facet 与分页加载） |
| | `#editions` | `日报 / 周报` | `日报 / 周报` | 三栏杂志版式摘要（动态读取 `db.date` 与 `db.dates`，修复 2026-12-10 硬编码） |
| | `#saved` | `收藏` | `我的收藏` | 服务端持久化收藏列表（接入 `PUT/DELETE /api/saved/:id`，恢复 `创意灵感` 筛选 chip） |
| **2. 业务主模块 · 追踪与趋势** *(12-11 确认拆分)* | `#trends` | `素材趋势` | `热点榜 · 素材趋势` | 48h / 7d 素材估算曝光趋势：AIHOT 白色左右分栏 No.1 头卡 + 流式趋势表（含微折线、`估算曝光`、`趋势 %`、按公司汇总切换、独立「有印证」徽章） |
| | `#head-products` | `头部产品追踪` | `市场头部产品追踪` | **可排序量化增长数据表**：周（WoW）/ 月（MoM）切换（修复死按钮）+ Tier A/B 双层分轨 + 覆盖度徽章 + `0.8/0.2` 权重透明说明条 + `Tiles Survive!` 置顶对照行 |
| | `#new-products` | `新品追踪` | `新品追踪` | **发行阶段卡 / 表**：按测试/软启动/起量突破（中文阶段标签）追踪新品 `first_seen`、`scale_flag` 与自动起量信号 |
| | `#rivals` | `竞对与产品` | `竞对与产品` | **真实 `products` 目录表**：30 款监控 SLG + `Tiles Survive!` 置顶对照行（对接 `/api/products`，彻底解耦空 `db.trends`） |
| **3. 相对独立模块** *(严格隔离)* | `#learning` | `每日学习` | `每日学习 · 认知边界` | 本地 Obsidian 协议启动器（`obsidian://` 链接；可选库名仅存浏览器 `localStorage`，零服务器存储，隐藏全局业务搜索） |
| **4. 运维与总控区** | `#sources` | `信源与诊断` | `信源与诊断` | 实时对接 `/api/sources` 与 `/api/runs`（诚实暴露 Meta 403 / TikTok 未读 / X 待接入缺口；提供结构化手动补录与 CSV 导入入口；移除硬编码 `110`） |
| | `#settings` | `设置 / 后台` | `设置与运行状态` | 服务端状态、权重配置只读预览、审计日志查看与反馈存储状态（彻底移除「本地原型」标签） |

### 2.2 核心视图交互与透明性详细规范

#### (1) `市场头部产品追踪`（`#head-products`）—— 量化数据表 + 双层分轨
- **顶部工具栏**：左侧 `按周 (WoW) / 按月 (MoM)` 分段切换（补齐 `onAction()` 中的 `case "product-period":` 并请求 `/api/product-rankings?period=w1|m1`）；右侧期次选择器（如 `2026-W50` / `2026-11`）与「仅看 Tier A / 含 Tier B」开关。
- **权重透明说明条（可折叠，默认单行展开）**：
  - 明确展示：`当前采用实现默认权重（待确认 D4）：主指标 [下载 + 收入] 80% / 二级指标 [曝光份额 + 广告量 + 素材量] 20%；缺失主指标时降入下方「买量代偿榜 (Tier B)」按可用二级指标等比再分配，不与核心榜混排。`
- **表格列规范**（支持表头排序，无套娃双边框、无内联 `style` 覆盖响应式断点）：
  1. `排名`（Tier A 独立编号 `#1..N`；自研对照行 `Tiles Survive!` 置顶标注 `对照`，不占竞对名次）
  2. `产品 / 公司`（点击整行展开详情抽屉，展示历史期次曲线与关联素材）
  3. `综合增长分`（显示标准化分值 / 有界增长指数；小样本 $N<5$ 附 `小样本` 徽章）
  4. `下载增幅 (现值)`（例如 `+32.4%` 与副行 `120k → 159k`，缺数显示 `—`）
  5. `收入增幅 (现值)`（例如 `+18.7%` 与副行 \$2.1M → \$2.5M，缺数显示 `—`）
  6. `二级买量变化`（紧凑三元组：`曝光份额 Δ` / `广告量 Δ` / `素材量 Δ`）
  7. `覆盖度与来源`：**覆盖度徽章**（`5/5 完整` / `3/5 含主指标` / `1/5 仅买量代偿`）+ 中文缺口提示（`缺下载`、`缺收入`，禁止暴露 `ad_share`/`metric_points` 等英文表字段）+ 来源标签（如 `ST` / `广大大` / `KOA周报(只读)`）。
- **双层分轨视觉区分**：上方主表为 **Tier A · 核心增长榜**（至少具备下载或收入之一）；下方独立折叠/分区表为 **Tier B · 买量代偿榜**（缺失全部主指标，仅依据买量二级指标排序，醒目标注 `仅买量代偿 · 不参与核心排名`）。

#### (2) `热点榜 · 素材趋势`（`#trends`）
- **No.1 头卡（AIHOT 白色左右分栏）**：白色卡片左侧放排名徽章、标题、产品/公司、估算曝光、趋势 `%` 与核心 Hook；右侧放干净 16:9 缩略图，彻底杜绝文字压在游戏资源栏 HUD 上。
- **趋势表列宽与格式修复**：采用流式列网格 `32px minmax(0,1fr) 88px 84px 82px`，分别渲染 `排名 | 素材摘要与标签 | 微折线 (sparkline) | 估算曝光 | 趋势 %`。修复两处原版缺陷：
  1. 消除 `trendPage()` 同时打印 `heat*100%` 与 `delta(r)` 导致的重复百分比；
  2. 明确渲染 `r.exposure`（估算曝光量级与平台标，如 `~420k · AppLovin`）；
  3. `spark()` 增加空数组与 1 点数组保护（0 点渲染占位虚线、1 点渲染居中单圆点，基于真实 min/max 动态留白，避免 `TypeError` 与 `NaN`）。
- **引用分离**：若某热门素材在公司内部周报中被提及，仅在标签位挂独立灰色徽章 `内部周报有印证`，绝不参与趋势数值计算。

#### (3) `新品追踪`（`#new-products`）与 `创意灵感`（`#inspire`）
- **`新品追踪`**：采用发行阶段表/卡（支持筛选 `全部 / 测试中 / 软启动 / 起量突破 / 新晋头部`），展示 `首次发现日期`、`当前阶段`、`关键信号`（如 `近14天起量` / `商店首曝` / `买量放量`）与关联首曝素材预览，全部使用中文业务术语。
- **`创意灵感`**：从纯文本列表升级为 **2–3 列视觉画廊卡片网格**（响应式 `grid-template-columns: repeat(auto-fill, minmax(300px, 1fr))`）：顶部 16:9 缩略图（通过 `/api/media/:id` 懒加载）+ 播放/来源跳转按钮 + Hook 提炼 + 平台/题材标签 + 四项反馈条 + 收藏按钮。修复 `searchInput` 强制跳转 `#stream` 的 Bug：当用户处于 `#inspire`、`#rivals`、`#head-products` 等支持搜索的视图时，输入搜索词仅在当前视图原地过滤，不再重置路由。

#### (4) `精选`（`#featured`）与冷启动诚实体验
- **恢复核心筛选与动态日期**：`精选` 与 `收藏` 的 `facets` 恢复 `全部 / 创意灵感 / 行业资讯`；顶部日期从后端 `db.date` 动态格式化，移除 `2026 年 12 月 10 日 · 星期四` 硬编码。
- **单栏高信号摘要卡**：参照 AIHOT 节奏，采用单栏高可读性摘要卡（左侧信息主干 + 右侧固定宽 136px 缩略图，底部单行收拢来源链接、收藏按钮与 4 项反馈），解决双列挤压下 `<=1250px` 隐藏「浩洋反馈」文字、缩略图被压到 67px 的问题。
- **单行冷启动条**：当 `exposure_point_count === 0` 时，`#featured` 顶部不再占据 230px 空盒，而是收拢为单行浅暖灰提示条（`素材趋势待接入估算曝光观测 · 查看信源缺口与补录 →`），首屏立即展示当日高信号资讯与创意。
- **`#trends` / `#head-products` / `#new-products` 空态引导卡**：当无真实观测数据时，展示清晰的 3 步中文冷启动说明卡（所需真实指标说明 + 当前真实观测条数 `0` + 跳转「信源与诊断 / CSV 批量导入」按钮），严禁渲染伪造榜单。

#### (5) 反馈与原型残留彻底清零
- **四项反馈体验闭环**：点击任意反馈项调用 `PUT /api/feedback/:item_id`，**必须检查 `res.ok`**；失败时回滚高亮并弹出明确错误提示（删除 `index.html:2951` 的 `.catch(()=>{})` 静默吞错）；再次点击已选中的同一状态调用 `DELETE /api/feedback/:item_id` 撤销反馈。
- **彻底清零残留文案**：
  - 删除全部 3 处「本地原型」：`index.html:2494`（侧栏圆点 title）、`L2501`（顶部栏标签）、`L2854`（设置页反馈存储标签），替换为真实服务状态（如 `内网正式运行 · SQLite 持久化`）。
  - 删除旧「独立频道」残留：`index.html:2683-2689`（重复遮蔽的旧 `delta()`/`topPanel()`，直接根治 `#featured` 崩屏）、`L2911`（详情页脚注）、`L2507`（废弃内联 snapshot）、`L2912`（「本机保存」）、`L2805/2824/2831-2835`（「本地包未附」）。

### 2.3 前端工程拆解与性能 / CSP 加固方案

| 指标 | 现状（`d_拆分改版_20261211`） | v3 拆解目标 | 优化手段 |
|---|---|---|---|
| **HTML 体积** | 1,218 KB（含 1.06 MiB `#snapshot` 与 922.5 KB base64 图片） | **6–8 KB** | 移除内联 `<script id="snapshot">` 与内联 base64 |
| **CSS / JS** | 41.3 KB 内联 CSS（含 20 重复选择器、14 废弃类）+ 53.9 KB 内联 JS | `/static/app.css`（~18 KB）+ `/static/app.js`（~25 KB） | 去重清理、按模块拆文件、支持内容哈希/版本号缓存（`?v=<hash>`）与 gzip |
| **媒体加载** | 随 HTML 与 `/api/snapshot` 双重下发 922.5 KB base64 | `GET /api/media/:id`（WebP 静态流） | `Cache-Control: public, max-age=86400, immutable` + `ETag` + `<img loading="lazy">` |
| **首屏传输量** | **~2.34 MB**（未缓存，双重 `JSON.parse`） | **<150 KB** | 按视图懒加载分页接口（`/api/items`、`/api/product-rankings` 等），不再拉取全库 `/api/snapshot` |
| **二次访问传输** | **~2.34 MB**（`no-store`） | **<40 KB** | 静态资源与媒体命中强缓存，仅拉取当页增量 JSON |
| **状态响应性** | `snapshotDate`/`weekMap`/`directoryIds` 启动期冻结 | 全响应式 state getter | 每次接口返回后触发纯函数重算，绝不缓存空初始值 |

**收紧后的 CSP 响应头**（由后端 HTTP 响应头下发，取代弱 `<meta>` 中的 `'unsafe-inline'`）：
```http
Content-Security-Policy: default-src 'self'; img-src 'self'; style-src 'self'; script-src 'self'; connect-src 'self'; base-uri 'none'; form-action 'self'; frame-ancestors 'none'
X-Content-Type-Options: nosniff
X-Frame-Options: DENY
Referrer-Policy: no-referrer
```
*(说明：移除内联 base64 与内联脚本/样式后，无需 `'unsafe-inline'` 与 `img-src data:`，大幅降低 XSS 面。)*

---

## 3. 业务总控工作台 v3：热度与增长评分模型 v2（数学规范）

本节完全取代 `d_拆分改版_20261211/server.py:200-452` 中存在小基数爆炸、零基线跳变、二级指标倒挂、未按 `period` 排序与时间错乱的旧逻辑，严格落实浩洋 12-11「增长优先、下载/收入为主、买量二级、周/月产品窗、48h/7d 素材估算曝光、缺失重分配、零观测不伪造」的全部原则。

### 3.1 阻尼对数增长率（消除小基数爆炸与 `prev == 0` 跳变）

对产品指标 $m \in \{\text{downloads}, \text{revenue}, \text{ad\_share}, \text{ad\_count}, \text{creative\_count}\}$，给定当期值 $x_{i,m}^{(t)} \ge 0$ 与上期值 $x_{i,m}^{(t-1)} \ge 0$（写入阶段校验非负且有限），定义**阻尼有界对数增长率** $g_{i,m}$：

$$g_{i,m} = \operatorname{clip}\!\left(\ln\frac{x_{i,m}^{(t)} + c_m}{x_{i,m}^{(t-1)} + c_m},\; -2.0,\; +2.0\right)$$

其中 $c_m > 0$ 为分指标、分周期的贝叶斯先验平滑常数（量级锚点）：

| 指标 $m$ | 池归属 | 周周期 $c_m$（`w1`） | 月周期 $c_m$（`m1`） | 数值性质验证 |
|---|---|---:|---:|---|
| `downloads` | 主指标池 | `10,000` | `40,000` | `10 → 100` 得 `+0.009`；`100k → 150k` 得 `+0.375`（大基数真实增长不再被小基数碾压） |
| `revenue` | 主指标池 | \$50,000 | \$200,000 | `w1`（`c` = \$50,000）下 0 → \$1M 得 `+3.04` 截断 `+2.0`（`m1` 下 `c` = \$200,000 得 `+1.79`），严格单调优于 0 → \$1（`+0.00002`） |
| `ad_share` | 二级指标池 | `0.005`（0.5% SOV） | `0.005` | 防止 `0.001 → 0.003` 产生 `+200%` 噪声放大 |
| `ad_count` | 二级指标池 | `20` | `50` | 平滑小额投流启停波动 |
| `creative_count` | 二级指标池 | `15` | `40` | 避免 `2 → 6`（+200%）主导总分 |

> [!NOTE]
> 对数比率天然满足增长/下跌对称性（翻倍与腰斩互为相反数），且彻底消除 `prev == 0` 强行返回 `+1.0` 的非单调与负值符号 Bug。前端界面仍同时展示人类可读的原始值 `prev → curr`、绝对增量 $\Delta_{\text{abs}}$ 与百分比变化，确保完全可解释。

### 3.2 跨指标稳健标准化（消除量纲与方差失衡）

因为收入波动通常在 $\pm 5\%\text{–}20\%$，而素材量易出现 $+200\%$ 尖峰，直接线性加权会让高方差二级指标反向主导总分。在同周期、同榜单（Tier）有效样本集合 $\mathcal{I}_m$ 上：

- **当样本量 $|\mathcal{I}_m| \ge 5$**：计算跨截面稳健 Z 分数（基于中位数与绝对中位差 MAD）：

$$z_{i,m} = \operatorname{clip}\!\left(\frac{g_{i,m} - \operatorname{median}_{j \in \mathcal{I}_m}(g_{j,m})}{1.4826 \cdot \operatorname{MAD}_{j \in \mathcal{I}_m}(g_{j,m}) + \varepsilon},\; -3.0,\; +3.0\right), \quad \varepsilon = 10^{-6}$$

- **当样本量 $|\mathcal{I}_m| < 5$（早期冷启动小样本）**：跳过截面标准化，直接令 $z_{i,m} = g_{i,m}$，同时在 API 与前端打上 `小样本` 标识，避免少样本统计失真。

### 3.3 主/二级权重池与 Tier A / Tier B 隔离重分配机制

定义主指标集合 $P = \{\text{downloads}, \text{revenue}\}$ 与二级指标集合 $S = \{\text{ad\_share}, \text{ad\_count}, \text{creative\_count}\}$。默认权重池为（**实现默认值，待浩洋拍板 D4**，持久化于 `scoring_config` 表而非硬编码）：

$$W_P = 0.80, \qquad W_S = 0.20$$

设产品 $i$ 在当期与上期同时具备有效观测的可用主指标集合为 $P_i \subseteq P$、可用二级指标集合为 $S_i \subseteq S$。严格执行**双层分轨与池内重分配**：

1. **Tier A（`核心增长榜`）：满足 $|P_i| \ge 1$**
   - 若 $|P_i| \ge 1$ 且 $|S_i| \ge 1$：

$$w_{i,m} = \begin{cases} \dfrac{W_P}{|P_i|}, & m \in P_i \\ \dfrac{W_S}{|S_i|}, & m \in S_i \end{cases}$$

   - 若 $|P_i| \ge 1$ 且 $|S_i| = 0$（仅具备主指标）：主指标池承接全部权重 $w_{i,m} = \dfrac{1}{|P_i|}$。
   - 综合增长分：

$$\text{Score}_i^{(A)} = \sum_{m \in P_i \cup S_i} w_{i,m} \cdot z_{i,m}$$

2. **Tier B（`买量代偿榜`）：满足 $|P_i| = 0$ 且 $|S_i| \ge 1$**
   - 遵循浩洋 12-11 18:10「缺失下载/收入时权重向剩余指标再分配」原则，令二级指标承接全部权重 $w_{i,m} = \dfrac{1}{|S_i|}$：

$$\text{Score}_i^{(B)} = \sum_{m \in S_i} \frac{1}{|S_i|} \cdot z_{i,m}$$

   - **隔离硬约束**：Tier B 仅在独立分区表内排序，**严禁与 Tier A 混排**，彻底杜绝「仅靠素材量翻倍的无收入产品反超核心头部大作」的数学倒挂。
3. **指标覆盖度徽章（随每行返回）**：
   - `coverage_ratio = (|P_i| + |S_i|) / 5`
   - 徽章分级：`5/5 完整`、`含主指标 (k/5)`（如 `2/5 仅主指标`）、`仅买量代偿 (k/5)`。

### 3.4 自然周期口径与时间一致性约束

- **周期分桶（`period_bucket`）**：
  - 周增长（`w1`，WoW）：采用标准 ISO 周 `YYYY-Www`（周一至周日，以 `Asia/Shanghai` 划定归属周），默认对比**最近一个已完整结束的 ISO 周** $W_t$ 与上一周 $W_{t-1}$；若明确勾选「含本周进度」，则按已过天数折算进度并标注 `进行中`。
  - 月增长（`m1`，MoM）：采用自然月 `YYYY-MM`，取代原 `720h` 滚动窗口，默认对比最近完整自然月 $M_t$ 与 $M_{t-1}$。
- **时间与边界铁律**：
  - 所有写入 `observed_at_utc` 强制规范为 UTC ISO-8601（`YYYY-MM-DDTHH:MM:SSZ`），非法格式直接返回 `HTTP 400`，彻底删除 `parse_obs_time()` 静默回退 `datetime.now()` 的缺陷。
  - 时间窗查询统一采用**左闭右开区间** $[t_{\text{start}}, t_{\text{end}})$，彻底消除交界点双计数。
  - 同一 `(subject_type, subject_id, metric, platform, region, period_bucket)` 桶内取最新点时，按规范化 UTC 毫秒/ISO 字符串排序（杜绝 `Asia/Shanghai` 空格串与 `Z` 串字典序错位覆写）。

### 3.5 素材 48h / 7d 估算曝光趋势与跨平台归一化

针对 `热点榜 · 素材趋势`（窗口 $W \in \{\text{h48}, \text{w1}\}$）：

1. **区分流量型与累计型指标**：`metric_points` 强制声明 `metric_kind`（`flow_daily` 日增量 / `cumulative` 累计曝光）。
   - 将窗口 $[t_{\text{now}} - W,\; t_{\text{now}})$ 均分为前半窗 $H_1 = [t_{\text{now}} - W,\; t_{\text{now}} - W/2)$ 与后半窗 $H_2 = [t_{\text{now}} - W/2,\; t_{\text{now}})$。
   - 查询严格执行 `ORDER BY observed_at_utc ASC`。
   - 对 `flow_daily` 指标，分别求两半窗区间和 $\Delta E_1 = \sum_{t \in H_1} v_t$、$\Delta E_2 = \sum_{t \in H_2} v_t$；对 `cumulative` 指标，取各半窗内末点减起点差分（非负截断）得 $\Delta E_1, \Delta E_2$。
2. **阻尼增速公式（修复 `start_v == 0` 输出 `0.0` 的爆款漏算 Bug）**：

$$\text{trend}_{k,W} = \operatorname{clip}\!\left(\ln\frac{\Delta E_{2,k} + c_{\text{plat}}}{\Delta E_{1,k} + c_{\text{plat}}},\; -3.0,\; +3.0\right)$$

   其中 $c_{\text{plat}}$ 为按平台校准的先验曝光基线（如 Meta/AppLovin/Google 买量曝光默认 `c = 5,000`）。新品素材由 `0 → 500,000` 估算曝光时稳定输出高正趋势，不再错误归零。
3. **跨平台归一化与代理隔离**：
   - 不同广告平台（Meta / AppLovin / Google / TikTok）的估算曝光量纲存在系统偏差，趋势分 $\text{trend}_{k,W}$ 仅在**同平台**内做分位/稳健对比，不把裸平台曝光直接跨平台相加。
   - 若过渡期使用 YouTube 播放量增量观察视频热度，必须单独标注 `metric = 'yt_views_proxy'` 并在独立标签/子视图呈现，绝不与买量估算曝光 `est_exposure` 混淆。
4. **查询与渲染解耦**：
   - `GET /api/trends?period=h48|w1` 严格依据 `period` 参数分别按 `(-trend_h48, -est_exposure_h48)` 或 `(-trend_w1, -est_exposure_w1)` 排序。
   - 素材趋势实体主键关联 `creatives.id`，`item_id` 允许为空，前端直接渲染 `creatives` 元数据，不再因 `items` 表未入库而静默丢弃观测。

### 3.6 头部产品与新品准入门槛及生命周期流转（待确认 D6）

| 视图 / 阶段 | 准入门槛（推荐默认值，待 D6 拍板） | 特殊规则与流转 |
|---|---|---|
| **`市场头部产品追踪`** | `products.tier = 'head'` **或** 近 30 天月收入 >= \$1,000,000 **或** 月下载 >= 500,000 | `Tiles Survive!` 标记 `is_control = 1`，**置顶为固定对照行**，不占用竞对排名位次 |
| **`新品追踪`** | `lifecycle_stage IN ('testing', 'soft_launch')` **或** `first_seen_at >= now - 90d` **或** `scale_flag = 1` **或** 自动起量触发（过去 4 周周均下载 `< 100k` 且本周 `>= 100k`） | 补全原 `compute_new_products()` 缺失的 `downloads` 自动起量逻辑，消除「有下载点却返回空表」的矛盾 |
| **新品 → 头部自动晋级** | 连续 **2 个完整周期** 满足头部产品门槛 | 自动升级 `tier = 'head'` 并挂 30 天 `新晋头部` 徽章；历史指标轨迹无缝保留 |

### 3.7 零观测冷启动诚实降级规则

- 当某视图对应真实观测条数为 `0`（或有效对比期次 `< 2`）时，后端返回：
  ```json
  { "ok": true, "data": { "status": "cold_start", "tier_a": [], "tier_b": [], "observation_count": 0, "required_metrics": ["downloads", "revenue"] } }
  ```
- **铁律**：严禁使用 `items.score`（编辑人工筛选分）、`items` 数量或静态示例数据充当增长分/热度分；前端统一渲染诚实空态（单行条或 3 步接入引导卡）。

---

## 4. 业务总控工作台 v3：后端架构、数据模型与三层采集闭环

### 4.1 模块化后端改造与并发/运维加固

将当前 901 行单体 `server.py`（基于无界线程 `ThreadingHTTPServer`、无 gzip、无优雅停机、每请求重复执行 DDL）重构为清晰模块化工程：

```text
total-workbench/
├── app/
│   ├── main.py          # FastAPI/Starlette 入口 + 中间件（安全头/gzip/认证/异常脱敏）
│   ├── db.py            # SQLite 连接管理（WAL + busy_timeout=15000 + synchronous=NORMAL + foreign_keys=ON）
│   ├── migrations.py    # 启动期单次执行 PRAGMA user_version 版本化迁移（含迁移 meta.heat_metric）
│   ├── scoring.py       # 评分模型 v2（阻尼对数增长、MAD 标准化、Tier A/B、48h/7d 趋势、准入门槛）
│   ├── routes/
│   │   ├── feed.py      # /api/items, /api/editions, /api/saved, /api/feedback
│   │   ├── tracking.py  # /api/products, /api/product-rankings, /api/new-products, /api/trends
│   │   ├── ingest.py    # /api/ingest, /api/ingest/batch, /api/metrics, /api/metrics/batch, /api/runs
│   │   └── ops.py       # /api/health, /api/sources, /api/audit-log, /api/media/:id
│   └── cli.py           # 种子导入、CSV 批量导入、完整性校验 CLI
├── static/              # index.html (~7KB), app.css (~18KB), app.js (~25KB)
├── media/               # 从 SQLite 导出的 WebP 静态图（/api/media/:id 服务）
├── collectors/          # 独立采集脚本（YouTube RSS / 行业资讯 RSS / 商业 CSV 适配器）
└── ops/                 # systemd service + backup.timer + collect.timer + smoke_test.py
```

**必须同步修复的 P0 运维与数据库隐患**：
1. **根除每请求 DDL 锁争用**：`migrations.py` 仅在服务启动阶段运行一次，彻底删除全部 12 个请求处理器内的 `init_schema(conn)` 调用。
2. **SQLite 连接参数标准化**：`timeout=15.0`、`PRAGMA busy_timeout=15000`、`PRAGMA synchronous=NORMAL`、`PRAGMA foreign_keys=ON`（原 `server.py:40` 已启用该 PRAGMA，但 `feedback` 与 `metric_points` 缺失外键 DDL 约束——本次迁移重建表补齐 `FOREIGN KEY(item_id) REFERENCES items(id) ON DELETE CASCADE` 及索引 `idx_metric_item_id`）。
3. **WAL `(2, 2)` 在线安全备份**：已查明 `d_拆分改版_20261211/data/workbench.sqlite` 磁盘头部字节 `[18:20]` 为 `(2, 2)`（WAL 模式），严禁直接 `cp` 拷贝。部署 `total-workbench-backup.timer`（每日 03:30 执行）：
   ```bash
   sqlite3 /path/to/data/workbench.sqlite ".timeout 15000" ".backup '/path/to/backups/workbench-$(date +%F).sqlite'"
   find /path/to/backups -name 'workbench-*.sqlite' -mtime +14 -delete
   ```
4. **Systemd 安全与资源加固**：在 `total-workbench.service` 补充 `TimeoutStopSec=15`、`MemoryMax=512M`、`LimitNOFILE=4096`、`PrivateTmp=true`、`ProtectHome=read-only`、`ReadWritePaths=%h/total-workbench/data %h/total-workbench/media %h/total-workbench/backups`，使用 Uvicorn 监听 `127.0.0.1:8789`（或按 D8 决定）并响应 `SIGTERM` 优雅退出。
5. **废弃脆弱正则构建脚本**：废弃 `c_正式部署_20261210/scripts/build_assets.py`（其正则替换是导致 `#featured` 重复函数崩屏的根因），改用静态源码直接部署 + 部署后自动化烟测脚本（检查 `/api/health` 200 及 `#featured`、`#head-products`、`#new-products`、`#trends`、`#rivals`、`#learning` 零控制台错误）。

### 4.2 SQLite 实体模型升级（Schema v2）

在保留 `items`、`events`、`dates`、`runs`、`meta`、`audit_log`、`feedback`、`observations` 的基础上，新增/升级核心实体表（通过 `PRAGMA user_version` 幂等迁移，同步补全 `dates` 中缺失的 `2026-11-09` 并更新 `meta.heat_metric = 'est_exposure_trend'`）：

```sql
-- 1. 发行商 / 公司主表
CREATE TABLE IF NOT EXISTS companies (
  id TEXT PRIMARY KEY,
  name TEXT NOT NULL UNIQUE,
  aliases_json TEXT NOT NULL DEFAULT '[]',
  is_self INTEGER NOT NULL DEFAULT 0,
  created_at_utc TEXT NOT NULL
);

-- 2. 产品主表（由 competitor_watchlist_v1.csv 30+1 种子初始化）
CREATE TABLE IF NOT EXISTS products (
  id TEXT PRIMARY KEY,
  name TEXT NOT NULL,
  aliases_json TEXT NOT NULL DEFAULT '[]',
  company_id TEXT REFERENCES companies(id),
  gp_package TEXT,
  ios_app_id TEXT,
  st_unified_id TEXT,
  tier TEXT NOT NULL CHECK(tier IN ('head','new_scaling','testing','control','watchlist')),
  lifecycle_stage TEXT NOT NULL CHECK(lifecycle_stage IN ('testing','soft_launch','scaling','mature','paused')),
  first_seen_at TEXT,
  is_control INTEGER NOT NULL DEFAULT 0,
  updated_at_utc TEXT NOT NULL
);

-- 3. 买量 / 视频素材实体表（解耦素材趋势与 items 强依赖）
CREATE TABLE IF NOT EXISTS creatives (
  id TEXT PRIMARY KEY,
  product_id TEXT REFERENCES products(id),
  item_id TEXT REFERENCES items(id) ON DELETE SET NULL,
  platform TEXT NOT NULL,
  ad_network_id TEXT,
  format TEXT,
  hook_type TEXT,
  title TEXT,
  media_id TEXT,
  source_url TEXT,
  first_seen_at_utc TEXT NOT NULL,
  UNIQUE(platform, ad_network_id)
);

-- 4. 升级 metric_points（口径、平台、分桶、来源与唯一约束）
CREATE TABLE IF NOT EXISTS metric_points_v2 (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  subject_type TEXT NOT NULL CHECK(subject_type IN ('product','creative','company')),
  subject_id TEXT NOT NULL,
  metric TEXT NOT NULL CHECK(metric IN (
    'downloads','revenue','ad_share','ad_count','creative_count',
    'est_exposure','yt_views_proxy','first_seen','scale_flag'
  )),
  metric_kind TEXT NOT NULL CHECK(metric_kind IN ('flow_daily','flow_period','cumulative','snapshot','flag')),
  platform TEXT NOT NULL DEFAULT 'all',
  region TEXT NOT NULL DEFAULT 'global',
  granularity TEXT NOT NULL CHECK(granularity IN ('h48','w1','m1','point')),
  period_bucket TEXT NOT NULL,
  value REAL NOT NULL,
  observed_at_utc TEXT NOT NULL,
  source_name TEXT NOT NULL,
  confidence TEXT NOT NULL DEFAULT 'medium' CHECK(confidence IN ('high','medium','estimated','internal_readonly')),
  item_id TEXT REFERENCES items(id) ON DELETE CASCADE,
  UNIQUE(subject_type, subject_id, metric, platform, region, period_bucket, observed_at_utc, source_name)
);
CREATE INDEX IF NOT EXISTS idx_mp2_subject_metric ON metric_points_v2(subject_type, subject_id, metric, period_bucket);
CREATE INDEX IF NOT EXISTS idx_mp2_item_id ON metric_points_v2(item_id);

-- 5. 事件-条目关联表（取代静态 event_clusters_v2.py JSON 块）
CREATE TABLE IF NOT EXISTS event_items (
  event_id TEXT NOT NULL REFERENCES events(id) ON DELETE CASCADE,
  item_id TEXT NOT NULL REFERENCES items(id) ON DELETE CASCADE,
  confidence REAL NOT NULL DEFAULT 1.0,
  method TEXT NOT NULL DEFAULT 'rule',
  PRIMARY KEY (event_id, item_id)
);

-- 6. 服务端持久化收藏、已读与 URL 索引去重表
CREATE TABLE IF NOT EXISTS saved (
  item_id TEXT PRIMARY KEY REFERENCES items(id) ON DELETE CASCADE,
  saved_at_utc TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS read_state (
  item_id TEXT PRIMARY KEY REFERENCES items(id) ON DELETE CASCADE,
  read_at_utc TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS item_urls (
  url_norm TEXT PRIMARY KEY,
  item_id TEXT NOT NULL REFERENCES items(id) ON DELETE CASCADE
);

-- 7. 真实信源注册表（取代 index.html:2830-2841 硬编码数组）与可配置权重表
CREATE TABLE IF NOT EXISTS sources_registry (
  id TEXT PRIMARY KEY,
  name TEXT NOT NULL,
  kind TEXT NOT NULL,
  url TEXT,
  status TEXT NOT NULL CHECK(status IN ('active','degraded','blocked','stale_90d','disabled')),
  active_90d INTEGER NOT NULL DEFAULT 1,
  last_fetched_at_utc TEXT,
  last_item_at_utc TEXT,
  error_note TEXT
);

CREATE TABLE IF NOT EXISTS scoring_config (
  key TEXT PRIMARY KEY,
  value_json TEXT NOT NULL,
  confirmed_by_owner INTEGER NOT NULL DEFAULT 0,
  updated_at_utc TEXT NOT NULL
);
```

### 4.3 统一 API 契约与双轨认证安全方案

| 端点 | 方法 | 职责与关键校验 | 认证路径 |
|---|---|---|---|
| `/api/health` | `GET` | 返回 `ok`, `schema_version`, 各表计数, `wal_size_bytes`, `last_run_at`, `last_ingest_at`（禁泄 `DB_PATH`） | 受控内网/反代会话 |
| `/api/items` | `GET` | 支持 `lane`/`tag`/`q`/`date`/`saved`/`unverified`/`cursor`/`limit` 分页过滤 | 浏览器会话 |
| `/api/items/:id` | `GET / DELETE` | 单条详情；删除按 `ON DELETE CASCADE` 级联清理 `feedback`/`metric_points`/`saved`/`item_urls` | 写需认证 |
| `/api/products` | `GET` | 返回 `products` + `companies` 监控目录（含 `Tiles Survive!` 对照标识），支撑 `#rivals` | 浏览器会话 |
| `/api/product-rankings` | `GET` | `?period=w1\|m1&bucket=...` 返回 Tier A / Tier B、覆盖度徽章、`weight_policy`、`growths`/`current`/`previous` | 浏览器会话 |
| `/api/new-products` | `GET` | `?window=14d\|90d` 返回测试/软启动/起量突破新品 | 浏览器会话 |
| `/api/trends` | `GET` | `?period=h48\|w1&view=material\|company` 返回估算曝光趋势 + 独立 `corroborated`（有印证）标记 | 浏览器会话 |
| `/api/editions` & `/api/editions/:date` | `GET` | 返回日报/周报三栏摘要与动态期次列表（替代硬编码日期） | 浏览器会话 |
| `/api/media/:id` | `GET` | 输出本地 WebP/图片，带 `Cache-Control: public, max-age=86400, immutable` 与 `ETag` | 浏览器会话 |
| `/api/ingest` & `/api/ingest/batch` | `POST` | 强制 `lane IN ("创意灵感","行业资讯")`；支持全结构化字段；`item_urls` O(1) 幂等去重；自动更新 `dates` 与 `meta.snapshot_date` | 浏览器会话或采集器 Bearer Token |
| `/api/metrics` & `/api/metrics/batch` & `/api/metrics/:id` | `POST / DELETE` | 单条与 CSV/JSON 批量导入（广大大/DataEye/SensorTower）及测试指标清理；校验 `math.isfinite`、`allow_nan=False`、UTC ISO 时间、`UNIQUE` 幂等 Upsert | 浏览器会话或采集器 Bearer Token |
| `/api/feedback/:item_id` | `PUT / DELETE` | 严格 4 项枚举 + 404 校验 + 撤销；兼容旧 `POST /api/feedback` | 浏览器会话 |
| `/api/saved/:item_id` | `PUT / DELETE` | 服务端持久化收藏与取消收藏 + 404 校验 | 浏览器会话 |
| `/api/sources` & `/api/runs` & `/api/audit-log` | `GET / POST` | 实时信源健康、`POST /api/runs` 采集遥测汇报、结构化审计日志 | 读会话 / 写 Token |

**双轨认证与输入防御铁律（消除无认证内网写面，且严禁前端硬编码 Token）**：
- **轨道 1（浏览器 UI）**：通过 Nginx/Caddy 反代提供 TLS + 会话 Cookie / 内网 SSO（备选见 D8），所有浏览器写请求额外校验 `Origin` 与 `Content-Type: application/json`。**严禁**将 `TWB_API_TOKEN` 写进 `app.js` 或 HTML！
- **轨道 2（无头采集器 / CLI / CSV 导入脚本）**：使用 `Authorization: Bearer ${TWB_API_TOKEN}`（服务端从权限 `0600` 的 `EnvironmentFile` 读取），**不校验 `Origin`**。
- **输入防御**：请求体硬上限 `1 MB`（批量导入 `5 MB`）；非法 JSON/字段统一返回 `HTTP 400`、冲突返回 `409`，绝不返回 `500` 裸异常栈；JSON 序列化强制 `allow_nan=False`。

### 4.4 三层渐进数据采集闭环

```mermaid
flowchart LR
  subgraph T1["Tier 1: P0 立即执行 (零口径变更)"]
    WL["竞品监控清单 (competitor_watchlist_v1.csv 30+1)"]
    YT["26 个活跃 YouTube RSS (剔除 11 个超90天失活源)"]
    NEWS["行业资讯 RSS (mobilegamer / PocketGamer / DoF / Naavik / GameLook)"]
    CLEAN["存量清洗脚本 (修正9条PC错标 + 补齐107条空company)"]
  end

  subgraph T1B["Tier 1B: 待浩洋拍板 D5 (口径扩展门禁)"]
    KOA["KOA 竞品周报 ST 月收入 (只读解析)"]
    CAL["飞书 SLG 发行跟踪日历 (只读解析)"]
    FWC["飞书周盘点素材数 (只读解析)"]
  end

  subgraph T2["Tier 2: P1 常规运行 (商业 CLI + CSV 批量导入)"]
    ST_CLI["adclaw-cli sensortower + UX Insights (补齐13 iOS ID / 2 GP包名)"]
    CSV_IMP["广大大 / DataEye / ST CSV 导入器 (/api/metrics/batch)"]
    G_ADS["Google Ads Transparency 已认证广告主"]
  end

  subgraph T3["Tier 3: P2 增强闭环"]
    CLUST["增量事件聚簇 (替代 event_clusters_v2.py)"]
    FB_CAL["飞书四项反馈轻量校准"]
  end

  API_ING["业务台写入接口 (/api/ingest/batch + /api/metrics/batch)"]
  PROD_VIEW["市场头部产品追踪 / 新品追踪 / 竞对目录"]
  HOT_VIEW["热点榜 · 素材趋势 (严格隔离内部周报数值)"]
  FEED_VIEW["精选 / 创意灵感 / 行业资讯"]

  WL --> API_ING
  YT --> API_ING
  NEWS --> API_ING
  CLEAN --> API_ING
  KOA -.->|"需 D5 批准 · 打 internal_readonly 标签"| API_ING
  CAL -.->|"需 D5 批准 · 打 internal_readonly 标签"| API_ING
  FWC -.->|"需 D5 批准 · 打 internal_readonly 标签"| API_ING
  ST_CLI --> API_ING
  CSV_IMP --> API_ING
  G_ADS --> API_ING

  API_ING --> PROD_VIEW
  API_ING --> HOT_VIEW
  API_ING --> FEED_VIEW
  FEED_VIEW --> CLUST
  FEED_VIEW --> FB_CAL
  KOA -.->|"仅作 有印证 徽章 · 绝不计入公开热度"| HOT_VIEW
```

#### 分层执行说明
- **Tier 1（P0 立即执行，无需改口径）**：
  1. 导入 `competitor_watchlist_v1.csv`（30 监控 SLG + 1 自研对照 `Tiles Survive!`）至 `companies` / `products` 表，立刻将 `竞对与产品` 从 1 条恢复为 31 条。
  2. 激活 `video_sources_v1.md` 中 **26 个活跃 YouTube RSS**，剔除 11 个超 90 天未更新源（如 TouchArcade、Lilith、Voodoo、Homa 等），写入 `sources_registry`。
  3. 填补 `sources.yaml:13` 空缺，接入 5+ 公开 `industry_news` RSS（`mobilegamer.biz`、`PocketGamer.biz`、`Deconstructor of Fun`、`Naavik`、`GameLook`、`SensorTower Blog`），彻底解决当前「0 条真行业资讯、3 条均为自写重复 URL」的问题。
  4. 清洗存量 119 条记录：修正 15 条 `竞品新品` 中的 9 条 PC/Steam 错标与 2 条老牌 SLG，回填 107 条空 `company` 字段，规范化 `Last War: Survival` 等产品名，修复 `daily-20261124-04` 的 `gap` Markdown 残留与 5 组重复 URL。
- **Tier 1B（需浩洋拍板 D5，扩展既有周报引用口径）**：
  - 现有规则（`orca_revised_scheme_20261210.md:72`、`sources.yaml:15, 22`）仅允许将飞书/DataLens/KOA 周报「只读引用进周报」。
  - **若浩洋批准 D5**：开发只读解析器，将 `KOA 周报` ST 月收入（13+ 款监控 SLG）、`飞书《SLG产品及发行跟踪日历》`（11+ 款在测/SL/GL 新品及关注度）与 `飞书周盘点` 周活素材数导入公司内网 `metric_points`，强制标记 `confidence='internal_readonly'` 与 `source_name`。**铁律**：上述数据**严格不计入公开素材热度榜 `热点榜`**，在 `热点榜` 中仅保留独立的「有印证」标识。
  - **若浩洋暂不批准 D5**：跳过 Tier 1B，产品量化指标完全等待 Tier 2 的 SensorTower / 广大大 / DataEye 入口，页面保持诚实冷启动态。
- **Tier 2（P1 常规运行）**：
  1. 补全 `competitor_watchlist_v1.csv` 中 13 个 `待补` iOS App ID 与 2 个缺失 GP 包名（Total Battle、Puzzles & Survival）。
  2. 启用 `sources.yaml:23` 预留的 P1 `adclaw-cli sensortower` 与 `UX Insights` 定时拉取周/月 `downloads` 与 `revenue`。
  3. 上线 `POST /api/metrics/batch` 及前端 CSV 批量导入模板（适配 **广大大 / DataEye / SensorTower Ad Intel** 导出列），承载产品 `ad_share`/`ad_count`/`creative_count` 与素材 48h/7d `est_exposure`（48h 窗口需日频拉取/导入）。
- **Tier 3（P2 增强）**：
  1. 用增量向量/规则事件聚簇替代静态手写 `event_clusters_v2.py`，自动写入 `events` + `event_items`。
  2. 严格基于飞书四项反馈（`理解一致 / 不一致 / 换方向 / 已用过`）做来源与题材权重轻量校准（提高 `理解一致` 信源优先级、对 `不一致/换方向` 降权、标记 `已用过` 避免重复推优；绝不引入已删去的评测基准/月报模块）。

---

## 5. 个人选题台（`side-topics`）v2 闭环与安全加固方案

### 5.1 安全底线加固（P0 阻塞，必须在任何二次部署或日常录入前完成）

1. **Worker 侧原生验证 Cloudflare Access JWT（根除 edge 误配 fail-open）**：
   - 在 `src/worker.js` 入口中间件强制校验请求头 `Cf-Access-Jwt-Assertion`（浏览器会话）或 Access Service Token（仅限 `/api/intake`）。
   - 拉取并内存/Cache API 缓存 `https://<team-domain>.cloudflareaccess.com/cdn-cgi/access/certs` 公钥（JWKS），通过 Web Crypto API 验证 RS256 签名、`exp`/`nbf`、`aud === env.POLICY_AUD` 以及 `email` 白名单（`env.ALLOWED_EMAIL`）。任意校验失败直接返回 `HTTP 401`。
2. **修复 `normalizeUrl()` Stored XSS 与补齐安全响应头**：
   - `normalizeUrl()` 强制校验 `u.protocol === "http:" || u.protocol === "https:"`，并拒绝 `u.username || u.password`（拦截 `javascript:`、`data:`、`vbscript:` 协议注入）；前端 `escUrl()` 二次校验协议白名单。
   - 所有出链添加 `rel="noopener noreferrer"`；Worker 全部 HTML/JSON 响应统一附带：
     ```http
     Content-Security-Policy: default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' https:; connect-src 'self'; base-uri 'none'; form-action 'self'; frame-ancestors 'none'
     X-Content-Type-Options: nosniff
     X-Frame-Options: DENY
     Referrer-Policy: no-referrer
     ```
3. **双轨写认证与 CSRF 防护（兼顾浏览器安全与手机快捷指令）**：
   - **浏览器写请求**（`POST /api/intake`、`PATCH/DELETE /api/topics/:id`、`PUT/DELETE /api/feedback/:id`、`PUT/DELETE /api/saved/:id`）：通过 **Access JWT** 认证，强制校验 `Origin === "https://topics.haoyang-lab.org"`（按 D1 动态读取 `env.ALLOWED_ORIGIN`）且 `Content-Type` 为 `application/json`。
   - **无头采集 / iOS 快捷指令 / 书签剪藏**（仅限 `POST /api/intake`）：在 Cloudflare Access 配置独立 **Service Token** 策略（`CF-Access-Client-Id` + `CF-Access-Client-Secret`），Worker 识别已验签的 Service Token 主体后**不做 `Origin` 校验**（因为 iOS 快捷指令不发送 `Origin`），同时按分钟做轻量限流（如 30 次/分钟）防误刷 D1。
   - 清理 `src/worker.js:440-449` 无 `Access-Control-Allow-Origin` 的半成品 `OPTIONS` 死代码；脱敏异常响应，停止向客户端泄漏 D1 原始报错文本（`worker.js:390, 452`）。
4. **重写 `scripts/deploy.sh`、消除 `wrangler.jsonc` 漂移与解耦 `eng-echo`**：
   - 删除 `deploy.sh:40` 硬编码的 `TOKEN="FAKESECRET_..."`，强制 `${CLOUDFLARE_API_TOKEN:?missing token}`；按 D7 拆分最小权限令牌并轮换当前共享令牌（`7e91f3bc...`）。
   - **部署顺序强制反转（安全优先）**：
     1. 先执行幂等 `GET /access/apps` 查域名是否已有 Access App；不存在才 `POST` 创建，并检查 `.success == true`；
     2. 幂等 `PUT` 绑定邮箱 OTP Policy（及可选 Service Token Policy），校验 `.success == true` 后才继续；失败直接 `exit 1`，**绝不触发会解绑生产域名的破坏性回滚**；
     3. 将线上自定义域名 `routes` 正式写入 `wrangler.jsonc`（合法静态 JSONC，彻底删去 `deploy.sh:26-29` 在注释后拼接逗号的语法破坏脚本），再执行本地 `npx wrangler deploy`；
     4. 部署后执行匿名 `curl -sI https://topics.haoyang-lab.org/`，脚本**强制断言** `HTTP 302` 且 `Location` 指向 `cloudflareaccess.com`，否则非零退出。
   - 在 `02_个人选题台/b_实现源码/package.json` 显式声明 `devDependencies.wrangler`，移除对 `/workspace/side-tools/eng-echo/...` 的硬编码耦合。
5. **修复 Trends SQL 窗口泄漏与 `authors_half` 语义（`src/worker.js:265-310`）**：
   - `LEFT JOIN observations` 改为按窗口时间过滤（`WHERE o.observed_at >= ?start`），杜绝全历史旧选题泄漏进 48h/7d 榜。
   - 将 `authors_half` 修正为「在 `[start, mid)` 未出现、在 `[mid, now)` **首次出现**的独立原作者数」（通过 `GROUP BY topic_id, author_key HAVING MIN(observed_at) >= ?mid` 实现，忠实还原设计稿口径）。
   - 仅在同平台、同窗口观测时计算 `interaction_delta` 作为平局项，跨平台仅汇总独立作者数并保留平台分布；返回 `feedback` 与 `saved` 字段，修复 Trends 卡片高亮缺失与点击后误刷 `loadFeed()` 的 Bug。

### 5.2 产品闭环与小红书工作流升级（P1 闭环 → P2 工坊）

1. **打通前后端全部断链（P1）**：
   - **解封永久空置 `#/featured`**：新增 `PATCH /api/topics/:id`（支持编辑 `title`、`reader_question`、`angle`、`track`、`featured` 0/1 与线索合并），并在卡片/抽屉提供「置入精选」操作。
   - **打通 `#/saved` 与详情抽屉**：卡片补齐「收藏」按钮对接 `PUT/DELETE /api/saved/:id`；点击卡片打开**选题详情抽屉**对接 `GET /api/topics/:id`（查看全部归组线索、转载溯源、窗口观测记录与缺口）。
   - **补全手动录入与验收清理**：`#intake-form` 补齐 `title`、`author_key`、`track` 字段，支持直接粘贴小红书 App 分享整段文案由前端自动抽取链接；`topics`/`clues` 增加 `is_test` 标记并补齐 `DELETE /api/topics/:id`（级联清理测试条目）。
   - **真实化 `#/daily` 与 `#/topics`**：`#/daily` 替换裸 `<pre>JSON.stringify</pre>` 为三栏杂志卡片 + 日期选择，补 `POST /api/issues/:date/freeze` 冻结往期版本；`#/topics` 改为按 `track` 与对标 `author_key` 聚合看板（不再复制 `#/feed`）。
   - **边界与会话容错**：`api()` 检测到 `302` / 非 JSON HTML 响应（Access 720h 会话过期）时友好提示「登录已过期，点击刷新重新验证」；`handleFeed` 修复 `limit` 的 `NaN`/负数边界、消除未转义 `LIKE '%...%'`、改用 `(updated_at, id)` 复合游标防漏行、压低 `choice='used'` 排序权重；`handleFeedback`/`handleSaved` 补齐 `decodeURIComponent`、404 存在性校验与 `issue_versions` 关联。
2. **小红书链接去重与原子写入（P1）**：
   - `normalizeUrl()` 针对小红书剥离全部易变分享参数：`xsec_token`、`xsec_source`、`xhsshare`、`appuid`、`apptime`、`share_id`、`share_from_user_hidden`（同时保留去 `utm_*`）；对 `xhslink.com` 短链在入库前或异步解析其最终 `/explore/<note_id>`（失败则保守按短链码入库并标 `待解析`）。
   - D1 `schema.sql` 为 `clues` 新增唯一索引 `CREATE UNIQUE INDEX idx_clues_platform_cid ON clues(platform, content_id) WHERE content_id IS NOT NULL;`；`handleIntake` 同时按 `canonical_url = ? OR (platform = ? AND content_id = ?)` 查重，确保同一篇小红书笔记重复粘贴返回幂等 `200 { "duplicate": true }`。
   - 将 `handleIntake` 的 5 次串行 `.run()` 合并为单次 `env.DB.batch([...])` 原子事务，根除中途失败产生孤儿 `clues` 永久卡死去重的问题。
3. **演进为小红书选题工作室（P2）**：
   - `topics` 表扩展 `stage`（`inbox | angle | shoot | published | archived`）与 `script_meta_json`（读者痛点、3 个备选标题/Hook、首图构图思路、补拍与自验清单、发布后 24h–72h 互动复盘）。
   - 接入个人独立模型 Key（仅存 Cloudflare Worker Secret，与公司完全隔离）自动生成切入角度，调用失败自动降级为人工编辑；6 小时 Cron 心跳增加 `audit_log` 90 天滚动清理，防止 D1 无限膨胀。

---

## 6. 分阶段落地路线图与验收标准

### Phase 0（P0 紧急止血：Day 1–3，目标：可上线、不崩屏、无高危安全/数学硬伤）

| 归属 | 关键交付项 | 验收标准（DoD） |
|---|---|---|
| **业务台** | 1. 删除 `index.html:2683-2689` 重复 `delta()`/`topPanel()`，修好 `#featured` 崩屏；补齐 `case "product-period"`；解耦 `#rivals` 对空 `db.trends` 依赖；删 3 处「本地原型」与旧「独立频道」；修复反馈静默吞错<br>2. `server.py` 启动期单次建表/迁移（移除 12 处 per-request DDL）、补齐 FK DDL、设 `busy_timeout=15000`/`synchronous=NORMAL`、迁移 `meta.heat_metric` 与缺失 `2026-11-09`、修复 `NaN`/400/脱敏错误、部署 WAL `.backup` 定时任务<br>3. 评分模型 v2 上线（阻尼对数增长、MAD 标准化、Tier A/B、自然周/月分桶、UTC 时间严格校验、修复 `compute_new_products` `downloads` 分支与 `compute_material_trends` 4 大 Bug）<br>4. 执行 **Tier 1（零口径变更）**：导入 30+1 监控清单、激活 26 活跃 YT RSS（剔 11 失活源）、接入 5+ 行业资讯 RSS、清洗 9 条 PC 错标与 107 条空 `company` | - 无头浏览器访问 `#featured`/`#head-products`/`#new-products`/`#trends`/`#rivals`/`#learning` 全量 200 且 **0 JS 报错**<br>- 点击 `按周 / 按月` 正常切换；`竞对与产品` 展示 31 款产品（`Tiles Survive!` 置顶）<br>- 评分单元测试覆盖小基数、`prev==0`、Tier B 不反超 Tier A、48h/7d 排序与 `0→500k` 爆发用例全通过<br>- `行业资讯` 出现真实外部资讯；WAL 备份文件可用 `mode=ro` 正常只读打开<br>- 全站零「本地原型」/「独立频道」残留 |
| **个人台** | 1. Worker 侧实现 Cloudflare Access JWT 原生验签（JWKS + `POLICY_AUD` + 邮箱白名单）<br>2. 修复 `normalizeUrl()` 协议 XSS + 全套安全响应头 + 浏览器写 `Origin` 校验（保留 Service Token 免 `Origin` 路径）<br>3. 重写 `scripts/deploy.sh`（先幂等 Access 后绑域、移除 `FAKESECRET_...`、无破坏性回退、302 断言）并将 `routes` 写回 `wrangler.jsonc`<br>4. 修复 Trends SQL 窗口泄漏与 `authors_half` 语义 | - 绕过 edge 或伪造 JWT 直打 Worker 均返回 `401`<br>- 提交 `javascript:alert(1)` 返回 `400`<br>- 连续两次运行 `scripts/deploy.sh` 均成功且生产域名不掉线，匿名 `curl` 断言 `302 -> cloudflareaccess.com`<br>- 历史超窗观测不再出现在 48h/7d 榜单中 |

### Phase 1（P1 闭环上线：Week 1–2，目标：业务持续供数 + 个人台真实可用）

| 归属 | 关键交付项 | 验收标准（DoD） |
|---|---|---|
| **业务台** | 1. 前端工程拆解（HTML 壳 + `/static/app.{css,js}` + `/api/media/:id` 缓存 + 严 CSP）与后端模块化重构（`app/` + 双轨认证）<br>2. 落地精简 4 分组侧栏（≤6 字无折行、高 ~630px）、量化增长表（含 Tier A/B + 覆盖度徽章 + `0.8/0.2` 透明条）、`创意灵感` 视觉画廊与页内搜索、`收藏` 服务端持久化与反馈撤销<br>3. 落地 Schema v2 全表与 `/api/ingest/batch`、`/api/metrics/batch`（广大大/DataEye/ST CSV 批量导入器）、`/api/runs`、`/api/sources`<br>4. 补齐 13 缺失 iOS ID + 2 GP 包名，启用 `adclaw-cli sensortower`（**若 D5 获批**，同步启用 Tier 1B 只读内部周报/日历解析，保持与公开热度榜隔离）；在 `orca_revised_scheme:62,73` 补覆盖批注 | - 首屏网络传输 **<150 KB**，二次访问 **<40 KB**；CSP 无 `'unsafe-inline'`<br>- 导入一份真实周/月 CSV 后，`市场头部产品追踪`、`新品追踪`、`热点榜` 正确渲染真实增幅、覆盖度徽章与来源标签<br>- 跨浏览器登录 `收藏` 与 4 项反馈（含撤销）持久化一致<br>- 采集器凭 Bearer Token 推数成功，前端代码中零静态 Token |
| **个人台** | 1. 打通卡片 Save（`#/saved`）、详情抽屉、`PATCH /api/topics/:id`（解封 `#/featured`）、完整录入表单、小红书文案提链、`is_test` + `DELETE` 清理<br>2. 实现小红书动态参数剥离 + `(platform, content_id)` 唯一去重 + `env.DB.batch()` 原子写入<br>3. 真实化 `#/daily`（杂志排版 + 冻结接口）与 `#/topics`（赛道/作者聚合）；`api()` 支持 Access-302 过期重登提示；`package.json` 独立声明 `wrangler`<br>4. 若 D3 批准，开通 `/api/intake` 的 Access Service Token 支持 iOS 快捷指令一键剪藏 | - 重复粘贴带不同 `xsec_token` 的同一小红书链接返回 `duplicate: true` 且不产生重复线索/选题<br>- 个人台完成 **§6.1 登录后验收清单（6 步）** 全部通过<br>- iOS 快捷指令或脚本凭 Service Token 成功写入 `/api/intake`，无 `302` 拦截 |

### Phase 2（P2 体验与自动化：Week 3+，目标：低噪高产与长期治理）

| 归属 | 关键交付项 | 验收标准（DoD） |
|---|---|---|
| **业务台** | AIHOT 白色分栏头卡与单栏摘要卡打磨、单行冷启动条、清理 20 重复 CSS 选择器与 14 废弃类、systemd 资源隔离与结构化日志、`scoring_config` 动态权重管理、增量事件聚簇 + 飞书四项反馈轻量校准、浏览器 `localStorage` 记忆 Obsidian 库名 | - 视觉与交互密度对齐 AIHOT 基准；无任何文本遮挡素材画面<br>- 连续 7 天无人值守采集与 WAL 定时备份零失败 |
| **个人台与跨台** | 小红书选题工坊看板（`stage` 流转 + 标题/首图/复盘元数据 + 可降级 AI 拆角）、Cron 90 天 `audit_log` 清理、沉淀 `WORKBENCH_CONTRACT.md` 跨台轻量契约 | - 从剪藏 → 拆角 → 拍摄 → 24h/72h 复盘全链路在个人台内闭合<br>- 两台三端隔离自动化扫描持续 0 违例 |

### 6.1 个人选题台（`topics.haoyang-lab.org`）登录后验收清单（D2）

> 建议在完成 Phase 0 安全/脚本修复并合入 `is_test` + `DELETE` 清理接口后执行一次完整验收：

1. **匿名拦截验证**：无痕浏览器打开 `https://topics.haoyang-lab.org/`，确认收到 `302` 跳转至 Cloudflare Access 登录页；用非授权邮箱测试确认被拒。
2. **OTP 登录与首屏验证**：使用 `zhaohaoyang1987@gmail.com` 完成邮箱验证码登录，确认页面返回 HTTP `200`、控制台 0 报错、无未预期外链请求。
3. **健康与 Cron 验证**：访问 `/api/health` 确认 `{"ok":true,"service":"side-topics","db":true,...}`；打开 `#/sources` 确认 6h Cron 心跳 `last_status: "ok"`。
4. **录入、去重与编辑闭环**：提交 1 条带 `is_test=true` 的测试小红书链接（含 `xsec_token`），更换 `xsec_token` 再次提交确认返回「已存在」且无重复；在详情抽屉编辑并置为 `featured=1`，确认 `#/featured` 正常展示。
5. **反馈、收藏与持久化验证**：点击 4 项反馈之一与「收藏」按钮，刷新页面确认 `#/feed`、`#/saved` 状态保持，再次点击可取消/切换。
6. **无痕清理**：调用 `DELETE /api/topics/:id`（或 P0 前通过 `wrangler d1 execute --remote`）清除该条测试数据，确认线上库恢复干净状态。

---

## 7. 待浩洋拍板决策清单（D1–D8）

| 编号 | 决策事项 | 当前状态 | 推荐默认选项 | 影响范围 | 暂未拍板时的安全降级策略 |
|---|---|---|---|---|---|
| **D1** | **个人选题台子域名确认** | 助手暂定 `topics.haoyang-lab.org`（已绑定未确认） | 保留 `topics.haoyang-lab.org`（简短语义清晰） | 个人台 Access 配置、`wrangler.jsonc`、`ALLOWED_ORIGIN` | 暂沿用 `topics.haoyang-lab.org`，待确认后再固定最终域名与快捷指令地址 |
| **D2** | **个人选题台登录后线上验收时机** | 仅验匿名 302，登录后 UI/D1 读写未验 | **先合入 P0 修复（JWT/XSS/`deploy.sh`/Trends SQL），再按 §6.1 清单一次性验收** | 个人台正式启用前质量门禁 | 保持 Access 锁定状态，不对外使用也不做第二次旧脚本部署 |
| **D3** | **小红书首批主赛道与手机快捷投喂** | 空库、`track` 枚举未定、手机快捷指令被 OTP 拦截 | 拍板 1–2 个主赛道枚举；开启 `/api/intake` 的 **Cloudflare Access Service Token** 供 iOS 快捷指令一键剪藏 | 个人台日常录入效率与 `#/topics` 聚合维度 | 仅保留网页端手动录入，`track` 暂用自由文本 + `默认赛道` |
| **D4** | **产品增长榜权重比例与旧元数据迁移** | `server.py:202-203` 实现默认 `0.8 / 0.2`（未确认）；DB `meta.heat_metric` 仍为旧 `independent_channels` | 确认 `PRIMARY_POOL=0.8 / SECONDARY_POOL=0.2`（或改 `0.7 / 0.3`）、同意 Tier A/B 双轨分表，并批准将 `meta.heat_metric` 迁移为 `est_exposure_trend` | `市场头部产品追踪` 排序逻辑、UI 透明说明条、`scoring_config` | 暂按 `0.8 / 0.2` + Tier A/B 运行，UI 醒目标注「实现默认权重（待确认 D4）」 |
| **D5（口径扩展）** | **公司内部周报/日历只读入库 + 48h 商业导出源** | 现行规则仅限周报只读引用，不可自动写入 `metric_points`；无 48h 曝光商业源 | **批准 Tier 1B**：只读解析 KOA 周报 ST 收入 / 飞书发行日历 / 飞书周盘点进入内网 `metric_points`（强制来源标签，**严禁计入公开 `热点榜`**）；并指定 1 家商业导表源（推荐广大大或 DataEye）供应 48h `est_exposure` | 能否在 1 周内消除 `市场头部产品追踪` / `新品追踪` / `热点榜` 的 0 观测空态 | **严格不启用 Tier 1B**；仅执行零口径变更的 Tier 1（监控名单 + 26 YT RSS + 行业资讯 RSS），榜单保持诚实冷启动态 |
| **D6** | **市场头部产品准入门槛与 `Tiles Survive!` 对照规则** | 当前无准入门槛，小测试品可直接冲榜首；`Tiles Survive!` 无置顶对照逻辑 | 采用推荐门槛：`tier='head'` 或近 30 天月收入 >= \$1M 或月下载 >= 500k；连续 2 期达标由新品自动晋级头部；`Tiles Survive!` 固定置顶对照行，不占竞对排名 | `市场头部产品追踪` 与 `新品追踪` 样本边界 | 暂以 `competitor_watchlist_v1.csv` 静态 `tier` 字段区隔头部与新品，`Tiles Survive!` 固定置顶对照 |
| **D7** | **Cloudflare 共享 API 令牌拆分与轮换** | 单枚令牌 `7e91f3bc...` 跨越 4 个 CF 项目，且旧 `deploy.sh:40` 曾出现占位硬编码位 | 为 `side-topics` 单独签发仅限单 Worker + 单 D1 + 单 Access App 的最小权限 Token，并轮换旧共享令牌 | 个人云端三端/多应用安全隔离 | 绝不再执行旧 `deploy.sh`，所有操作改用临时环境变量注入直至完成轮换 |
| **D8** | **公司内网业务台（`:8789`）认证姿态** | 纯 HTTP 明文开放全内网，写接口零认证 | **方案 A（推荐）**：前置 Nginx/Caddy（TLS + 会话认证）保护浏览器，采集器走 Bearer Token；备选 **方案 B**：内网受信任只读 + 全部写接口强制登录/Bearer Token | 防止公司内网任意主机误写/污染反馈、榜单或删除数据 | P0 阶段至少立即为全部 `POST/PUT/DELETE` 接口启用认证与 `1 MB` 体积限制，消除无保护写面 |
