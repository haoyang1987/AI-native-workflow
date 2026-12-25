# K1 / KOA（koa）经营复盘可复用 Playbook（整合版）

- 整理日：2026-10-13（Asia/Shanghai）
- 目的：把浩洋已沉淀的 AdClaw 分析规则、报告口径、算法逻辑，与 DataLens 语义层可核事实，整合成后续经营复盘可直接套用的 playbook。
- **本文件不含第一轮数仓经营数字结论**；不编造消耗/ROI/安装等业务数值。
- 证据分级约定：
  - **事实**：可追溯到 Skill/工作台契约/本机探活原文的规则或结构。
  - **单源**：仅一侧工具或仅历史记忆支持。
  - **冲突/待核实**：多源表述不一致，或历史映射未正式冻结。
  - **禁止**：把猜测、用户初步判断、未冻结 scope 的数字写成事实。

权威路径优先级（冲突时自上而下排查，不取平均）：

1. AdClaw 当前 Skill：`~/.adclaw/skills/current/`（尤其 `adclaw-query-remote-data`、`adclaw-metric-fluctuation-analysis`、`adclaw-game-basic-info`）
2. AI 工作台路由：`~/Documents/ChatGPT/AI 工作台/docs/`（`architecture.md` / `project-routing.md` / `operations.md`）与 Codex `AGENTS.md`、`managed-skills.md`
3. DataLens 语义：`datalens semantic "<kw>" --game koa`（本轮摘要见 `/workspace/k1-ops/sources/datalens_semantic_koa_20261013.txt`）
4. 历史项目记忆：`~/Documents/Codex/.../K1-project-memory-20260920`（截至 2026-09-20，非本轮重查数）
5. Box 摘录副本：`/workspace/k1-ops/sources/`、`analysis_rules_from_history.md`、`mac_cli_probe_20261013.md`

---

## 0. 关键语义契约（用户确认）

| 术语 | 定义 | 报告写法 |
|---|---|---|
| **付费桶** | **所有有预算消耗的付费投放渠道**（不限单一平台）；排除 Organic / Untracked **及其他零成本来源**；**不是**包级含自然量口径 | 一律写「付费桶（paid）」；过滤通常为 `COST>0` 或等价 paid 渠道组，并排除零成本；主表 `INSTALL_SOURCE_GROUP` / 素材表 `source_group` |
| **包级** | 含该 `app_id` 下全部归因（含 Organic/Untracked）的汇总 | 与付费桶分列，禁止混称 |

口径与标识仍须对齐：`koa` 项目码、每轮冻结包体、渠道角色尺子、成熟队列、同源倍率（见下文与 `analysis_rules_from_history.md` / `sources/`）。

---

## 1. 数据源与角色

| 角色 | 职责 | 本机入口（2026-10-13 探活） | 边界 |
|---|---|---|---|
| **DataLens** | 完整数据分析、业务语义、直接只读 SQL | `datalens` v1.0.10；`whoami` / `sql` / `semantic` 可用；endpoint=`https://dataai.funplus.com` | 工作台规定只配 CLI，不写 Codex MCP；不把 URL/Token 写入记录 |
| **AdClaw** | 项目/市场/素材/投放专项证据 + 受管 Skill | `adclaw-cli` 0.3.17（**无** `adclaw` 别名）；`auth whoami`、`skill list`、`query funplus-data` 可用；默认偏好 `koa` | 只查 Skill 登记的项目隔离视图；外层 `.ok` + 内层 `success` 双层成功才算查询成功 |
| **Codex / 调度层** | 编排 Skill、冻结范围、写运行记录 | 非事实源 | 不得用对话记忆冒充数仓真值 |
| **人** | 项目映射、业务 scope、创意 QC、预算与一切外部写操作 | — | 投放/上传/对外发送需当轮明确授权 |

**默认双路复核（事实，architecture + managed-skills §12）**

1. 先冻结：`project_key`、`business_scope`、日期、时区、归因窗口、成熟队列、维度、指标定义。
2. 再分别用 DataLens 与 AdClaw 独立回答同一问题。
3. 双方一致 → 登记「交叉支持」；单侧成功 → **标明单源**；冲突 → 口径排查，**不取平均**，不把任一工具自动当真值。
4. 仅当两侧均获授权、能独立回答且口径可对齐时才开展双源；否则说明单源原因。
5. 已有完整查询结果或用户文件：按契约直接分析，不自动进数仓补数。

**历史实证提醒（单源/记忆，AI-14）：** 同 SQL 总消耗一致只证明同底层视图可重现，**不等于**榜单已正式认证；AppLovin 素材报表与 ROI 主视图消耗口径不同，不得补零/取平均/静默补洞。

---

## 2. 项目路由与包体门禁

### 2.1 K1 → AdClaw `koa`（事实）

来源：`project-routing.md`；`~/.adclaw/skills/current/adclaw-game-basic-info/references/games/koa.md`；本机偏好 `default_project: "koa"`。

| 字段 | 值 |
|---|---|
| 运行上下文项目 | `koa` |
| `game_code` / `project_code` | `koa` |
| `payback_family` / `biz_group` | `KOA` |
| Databricks 前缀 | `v_koa_` |
| `query_view_prefix`（移动端发行） | `koa` |
| `query_game_codes` | **仅** `koa`（单值；无需多游戏二选一） |
| `pc_view_prefix`（PC） | `koapc` |

- 移动端默认 ROI 视图：`rs_dw.ad_tech.v_koa_agg_marketing_roi_test_geo`
- PC：**不得**与移动端视图混用；走 `adclaw-query-pc-data`，允许视图仅为：
  - `rs_dw.ad_tech.v_koapc_agg_pc_fpid_roi`
  - `rs_dw.ad_tech.v_koapc_agg_pc_fpid_ad_roi`
- 回本分析：Skill 侧用 `project_code` + `payback_family=KOA`；视图通常 `v_<project_code>_payback_`（未在本轮证实具体表内容）。

### 2.2 业务范围门禁（事实）

每次分析前显式冻结其一（或「未知/不适用」也要写明），**不得默认合并**：

- Global
- 当前军团包
- 历史军团包
- PC
- 其他显式包体

解析顺序：`PROJECT.md` 的 `project_key` → 冻结 `business_scope` → 再选 DataLens / AdClaw / 双路。不从表名、Campaign 名、`material_id` 前缀或历史对话推断项目归属。

### 2.3 观测到的 `app_id`（单源：Mac 只读 DISTINCT，2026-09 安装窗，LIMIT 50）

来源：`mac_cli_probe_20261013.md`。**这是观测枚举，不是正式包体契约。**

```
coe.global.ptr
koa.amazon.prod
koa.android_flexion.prod
koa.android_newbirth.prod
koa.dk.prod
koa.flexion_samsung.prod
koa.global.prod
koa.huawei.prod
koa.lds.prod
koa.legion_lof.prod
koa.legion_lof02.prod
koa.onestore.prod
koa.onestoreus.prod
koa.rom.prod
koa.ros.prod
koa.rustore.prod
koa.sep.prod
koa.xiaomi.prod
tod.global.ptr
```

历史工作映射（AI-14 议题记忆，**非正式登记 / 待核实**）：

| 业务说法 | 曾观测 `app_id` |
|---|---|
| Global | `koa.global.prod` |
| 现行军团 | `koa.legion_lof02.prod` |
| 历史军团 | `koa.legion_lof.prod` |
| ROM / 其他 / PTR | 见上表；PC 用 `koapc` 前缀视图 |

**本轮已冻结（2026-10-13，用户确认）：** Global=`koa.global.prod`、现行军团=`koa.legion_lof02.prod`；两包分开分析、不合并。PC/历史军团/ROM 本轮不纳入。正式包体契约仍待业务方书面登记（观测映射 ≠ 官方契约）。

### 2.4 K2 / neo（事实，路由边界）

| 项目 | AdClaw | 数据 |
|---|---|---|
| K2 | 无独立项目；`gamecode=k2` AdClaw 查询阻断 | 已授权 DataLens 必须标**单源** |
| neo | 未映射；禁止依赖项目身份的 AdClaw 调用 | 等待正式映射 |

---

## 3. 核心指标与口径（事实 vs 待核验）

### 3.1 默认主口径（事实，AdClaw schema-reference）

| 项 | 约定 |
|---|---|
| 默认视图 | `v_koa_agg_marketing_roi_test_geo`（FPID 默认；T+1） |
| 时间字段 | `INSTALL_DATE`（必须过滤） |
| 统计默认 | 校准字段 `_C`（融合归因 2.5）；未指定归因时优先 `_C` |
| 粒度（常用） | gamecode × install_date × source_group × country × campaign |
| 渠道大类字段 | 主表：`INSTALL_SOURCE_GROUP`；素材表：`source_group`（**字段名不同**） |
| 除法 | 一律 `NULLIF(..., 0)`；分母为 0 → 不可计算，**不得显示为 ROI=0 冒充** |

**常用公式（AdClaw 登记）：**

| 指标 | 公式要点 |
|---|---|
| cost | `SUM(COST)` |
| installs | `SUM(NEW_INSTALLS_C)` |
| CPI | `SUM(COST) / NULLIF(SUM(NEW_INSTALLS_C), 0)` |
| D{N} ROI | `SUM(D{N}_REVENUE_C) / NULLIF(成熟队列 COST, 0)` |
| 付费率 | 主表 `D{N}_PAYERS_C / NEW_INSTALLS_C`（**禁止**用 pay_retention 视图的 `NEW_INSTALLS`） |

支持的 D{N} 窗口（主表校准序列，摘自 schema）：  
`0,1,2,3,4,5,6,7,9,11,13,15,17,20,25,30,45,…,360`（另有更长序列视视图而定）。**无 D8/D14 等未列出窗口，不得邻近天数冒充。**

### 3.2 成熟队列规则（事实，AdClaw；与 DataLens metric 条目大体同向）

**问题：** 若 `as_of` / `current_date` 距安装日不足 N+1 天，DN 收入未关窗，分母若仍含未成熟 cost，会低估 ROI。

**正确做法：** 分母（以及比例指标的分子侧成熟约束）只纳入窗口已关闭的 install_date。

| 指标 | 分母成熟条件 |
|---|---|
| D0 ROI | `TODAY >= install_date + 1` |
| D1 ROI | `TODAY >= install_date + 2` |
| D3 ROI | `TODAY >= install_date + 4` |
| D7 ROI | `TODAY >= install_date + 8` |
| D30 ROI | `TODAY >= install_date + 31` |

metric-fluctuation 契约补充：`as_of_date` 必填；每个指标显式 `cohort_days`，且 `period.end + cohort_days <= as_of_date`，否则发 SQL 前失败。

PC 查询契约强调：跨多安装日聚合时，**分子和分母都只纳入成熟 cohort**，不能只过滤成本分母。

### 3.3 同源倍率（事实 + DataLens 语义）

| 来源 | 表述 |
|---|---|
| AGENTS 先验 / managed-skills | 倍率必须用**成熟队列**且**分子分母同源**；不用未成熟队列证明长线回收 |
| DataLens `metric-dM_dN_roi` | ROI 倍率（如 d7_d3、d30_d7、d30_d3）；成熟度取**较大窗口 M**；本质等价收入增长倍率 `dM_revenue/dN_revenue`（同批次 cost 抵消） |
| DataLens `metric-dN_dM_ltv` | LTV 倍率；先 SUM 再相除，禁止按行算再平均 |

常见组合（语义层）：`d7_d3_roi`、`d30_d7_roi`、`d30_d3_roi`；LTV 常见 `D60:D30`、`D30:D10`、`D7:D3` 等。

业务先验补充（事实：AGENTS）：前端 ROI 好 ≠ 可放量；还要看后端承接、留存、D30/D3 倍率与产品目标。不用前期 ROI 硬门槛误杀慢热高倍率。

### 3.4 归因口径（事实，DataLens `all-info-dsp-C` + AdClaw 视图路由）

| 用户意图 | 指标 | 底表 |
|---|---|---|
| 未指定 / `-C` / 融合归因 2.5 | `_C` 字段 | 默认 ROI 表 |
| 非-C / MMP | 无 `_C` | 默认 ROI 表 |
| `-C 3.0` / 融合归因 3.0 | 3.0 口径 | AdClaw：`v_<prefix>_agg_marketing_roi_test_geo_fpid3`；DataLens 另记模板 `v_{gamecode}_agg_marketing_roi_test_geo_0424`（**冲突/待核实**：两套 3.0 表名是否对 koa 等价，分析前需 LIMIT 0 / 业务确认） |
| 明确「device 口径」 | 无 `_C` 的 device 字段 | `v_<prefix>_agg_marketing_roi_test_geo_device` |

### 3.5 Campaign vs 素材边界（事实，analysis-policy + query-remote-data）

- **Campaign ROI 主表**是投放效果主口径；素材结果只作补充，**不能反向覆盖主表**。
- 经营复盘**默认不下钻素材**；仅用户明确问素材，或 Campaign 证据集中且业务资料允许时才做。
- Google 素材表可能组合记账、重复分摊 cost → **不能声称精确单素材 ROI**。
- AppLovin 素材 ID 可能多对多/粗粒度 → 弱证据；APL 主投素材（语义：APL 花费占比 >70%）媒体侧 cost/click/impression 以 APL 专用报表为准，转化侧再关联素材 ROI 表（DataLens `all-info-apl-creative-analysis`）。
- 素材聚合主键：`material_id`；禁止用可能为空且一对多的 `material_name` 做 GROUP BY。
- 无精确映射时，不给「关闭某个素材」的确定性动作。

### 3.6 再归因 / 付费留存 / SKAN（事实，domain-terms）

| 场景 | 视图 | 硬规则 |
|---|---|---|
| 再归因报表（须用户明确要求） | `v_koa_agg_attribution_roi` | `CATEGORY=cost/kpi` 分行；组合指标**禁止** `WHERE COST>0` 或只留一类 |
| 付费留存 / 付费 LTV | `v_koa_pay_retention_roi_v2` | 该表 `NEW_INSTALLS`=**付费安装用户**；默认分子 `D{N}_RETAINED`；成熟守卫 `DATEDIFF(current_date(), INSTALL_DATE)-1 >= N`；**禁止**用主表 `D{N}_PAYERS_C/D0_PAYERS_C` 冒充付费留存 |
| 付费率 | 主 ROI 表 | `D{N}_PAYERS_C / NEW_INSTALLS_C` |
| SKAN 汇总 ROI | 主 ROI 表 SKAN 字段 | — |
| SKAN CV 明细/对账 | `v_koa_skan_detai_data_moniter` | 严禁 `WHERE COST>0`（会滤掉 SKAN 行） |

### 3.7 冲突 / 待核实清单（必读）

| # | 主题 | 说明 |
|---|---|---|
| C1 | **D{N} ROI 成熟过滤是否作用于分子** | AdClaw schema「Cohort ROI」示例对**分母 cost** 加成熟 CASE；WorldX 参考与 PC Skill 要求分子分母**同时**成熟。DataLens `metric-dN_roi` 示例分子为 `SUM(dN_revenue)`、分母成熟 cost。倍率语义要求同批次。→ 经营复盘默认采用**同源成熟队列**（分子分母同一成熟集合）；若只过滤分母，须在报告标明并与对侧交叉核。 |
| C2 | **DataLens 系统提示 5.3 简写公式** | 同次 semantic 返回的系统上下文写 `D{N} ROI = SUM(D{N}_REVENUE_C)/NULLIF(SUM(COST),0)` **未写成熟过滤**，与同库 `metric-dN_roi` 及 AdClaw schema **冲突**。→ **以带成熟度的 metric/schema 为准**，系统提示简写不得单独作为生产口径。 |
| C3 | **融合归因 3.0 底表名** | DataLens：`v_{gamecode}_agg_marketing_roi_test_geo_0424`；AdClaw：`…_fpid3`。koa 应用哪张 → **待核实**。 |
| C4 | **包体正式登记** | `app_id` 列表为观测值；Global/军团映射来自议题记忆 → **待用户冻结**。 |
| C5 | **「约 12 个月回本」业务目标** | 来自 K1 项目记忆 / PROJECT.md 整理 → **需按实际范围再核验**；本 playbook 不将其当已认证契约数字。 |
| C6 | **「回本」语义检索噪音** | `datalens semantic "回本" --game koa` 大量命中游戏内「回流活动」custom 事件，而非 UA 回本模型 → 回本分析应走 `payback_family`/专用 Skill，勿盲信该关键词语义命中。 |
| C7 | **`app_id` 语义检索** | `--game koa` 下「app_id」关键词**未**返回清晰的广告包字段定义（命中 PA/APL/custom）→ 包体含义以探活 DISTINCT + 用户冻结为准。 |
| C8 | **WorldX vs koa 字段模型** | `worldx-roi.md` 无 `_C`、用 `category` 分行、可含当日暂计；**仅 worldx 项目适用**。koa 走通用 FPID/`_C`/T+1，禁止套用 WorldX 规则。 |

### 3.8 业务先验（事实：AGENTS，非数仓数字）

渠道按角色：ROI 看 D3/回本；生态看活跃与止损；曝光冲榜看首发打穿。生命周期：新品可重曝光，成熟期优先可量化 ROI。四维标签：画风×题材×战斗×玩法。方向三分：成熟可抄 / 拓荒跨界 / 纯空白独占。

---

## 4. 算法 / 归因逻辑摘要

来源：`adclaw-metric-fluctuation-analysis`（analysis-policy、data-contract、insight-fragment）。

### 4.1 自适应路径（不要固定「包体—渠道—国家—Campaign—素材」流水线）

1. 总体值、成熟度、口径正确  
2. 比率指标的分子 / 分母变化  
3. 与问题最相关、基数可控的单一维度  
4. 仅有交互迹象时做交叉维度  
5. 仅上层结果集中且可干预时下钻 Campaign / 素材  

查询未改变判断、也未排除重要替代解释 → **停止枚举维度**。

### 4.2 证据三档

| 档 | 用法 |
|---|---|
| **观察到** | 直接描述查询结果 |
| **支持** | 多个独立证据同向 |
| **尚不能判断** | 仅相关、交叉严重、量级过小、成熟不足或缺业务事件 |

无实验/变更记录/因果设计时，禁用「导致」「根因已确认」「证明」。

### 4.3 贡献分解算法

| 算法 | 用途 | 要点 |
|---|---|---|
| **exact-v2**（默认） | 维度值对真实整体变化的分配 | 比例指标拆 `within_rate` / `mix` / `entry_exit`；须闭合到总体变化 |
| **fixed-base-v1** | 仅反事实诊断 | `normalization_sign_mismatch` 或贡献空时**不得排行**；洞察块强制 `status=limited` |
| **lmdi-v1** | 可验证乘除恒等式的因子分解 | 先过残差/恒等式校验；与维度贡献分字段，不混写 |

其他：

- 高贡献低权重 ≠ 可行动；高权重低贡献可能只是规模大。  
- 单项贡献 >100% 可能是反向抵消，不是算错。  
- **无**跨指标统一硬阈值（如一律 30%/10%）。  
- 截断/`has_more`/闭合失败 → **不得使用部分结果**。  
- 聚合在数仓完成；禁止基于截断结果重新归因。

### 4.4 报告形态（事实：无整份固定日报模板）

- metric-fluctuation 产出可嵌入的 **`ua-metric-insight/v1`** 块（headline / contributors / related_metrics / notices），外层报告决定版式。  
- **不向 UA 展示**算法名、公式名、英文状态码。  
- `status=limited` 时外层**不得**从诊断字段自行恢复贡献排行。  
- `~/.adclaw` **无**独立 `reports/` 目录（本轮只读确认）；报告产物主要在 Codex `reports_upload/`、议题 runs、insight 块组合。

收敛条件（任一即可停）：2–5 条稳定证据；贡献分散无头部；剩余绝对效果很小；成熟度/权限/粒度不够；继续下钻会把相关写成因果。停止时说明「已答到什么程度」与「仍缺什么」。

---

## 5. 常用视图 / 语义字段对照表

### 5.1 AdClaw 移动端（koa，`query_view_prefix=koa`）

| 用途 | 视图 | 来源路径 |
|---|---|---|
| 默认 ROI / CPI / 趋势 | `rs_dw.ad_tech.v_koa_agg_marketing_roi_test_geo` | `adclaw-query-remote-data/references/schema-reference.md`；探活 LIMIT 0 成功（760 列） |
| 再归因 | `…v_koa_agg_attribution_roi` | 同上；须明确触发 |
| device 口径 | `…_geo_device` | 须明确要求 |
| FPID 3.0 | `…_geo_fpid3` | 须明确要求 |
| 素材 ROI | `…v_koa_agg_fpid_material_roi` | 仅明确下钻素材 |
| 素材 Label | `…v_koa_material_label_list` | Label name 场景 |
| 创意效能（仅 cost） | `…v_koa_agg_material_roi_credit_with_creator_v2` | 制作人/大类消耗；APL 为 media 口径 |
| 付费留存 | `…v_koa_pay_retention_roi_v2` | domain-terms |
| Playable 指标 | `…v_koa_dws_applovin_playablemetrics_report` | PA 行为 |
| SKAN 明细 | `…v_koa_skan_detai_data_moniter` | CV/对账 |

### 5.2 PC（`pc_view_prefix=koapc`）

| 视图 | 粒度 | 注意 |
|---|---|---|
| `v_koapc_agg_pc_fpid_roi` | 渠道/国家/Campaign/Adset | Dn 收入字段为 `D{N}_REVENUE`（无 `_C`）；新用户 `PC_NEWUSER` |
| `v_koapc_agg_pc_fpid_ad_roi` | Ad/素材 | 不得与上一张指标直接相加 |

### 5.3 字段速查（主表大写 vs 素材表小写）

| 含义 | 主 ROI 表 | 素材表 |
|---|---|---|
| 渠道组 | `INSTALL_SOURCE_GROUP` | `source_group` |
| 优化目标 | `OPTIMIZE_TARGET` | `optimize_goal` |
| 安装（校准） | `NEW_INSTALLS_C` | `new_installs_c` |
| DN 收入 | `D{N}_REVENUE_C` | `d{n}_revenue_c` |
| 消耗 | `COST` | `cost` |

### 5.4 DataLens 语义层（本轮 `datalens semantic --game koa`，成功条目摘要）

原始：`/workspace/k1-ops/sources/datalens_semantic_koa_20261013.txt`

| 关键词 | 高相关 semantic_id | 字段含义摘要 |
|---|---|---|
| ROI | `metric-dN_roi` | 第 N 天 ROI；分母只累加已过 N+1 天的花费 |
| ROI | `metric-dM_dN_roi` | ROI 倍率；成熟取较大窗；≈ 收入倍率 |
| ROI | `metric-all_roi` | 总体 ROI，**不带**成熟度条件 |
| ROI | `all-info-material-roi-table-info` | 素材 ROI 表纵向拆分；禁 `COST>0`/`CATEGORY` 过滤后再多指标聚合 |
| cost | `metric-cost` / `metric-cpi` / `metric-dN_cpp` / `metric-cost_percent` / `metric-ecpm` | 花费、CPI、单付费成本、花费占比、eCPM |
| install | `metric-cpi` / `metric-bi_installs` / `metric-skan_install` / `metric-cc` | 安装相关；系统提示强调默认 `_C` 与必须滤 `INSTALL_DATE` |
| 成熟 | 同 ROI/倍率/CPP 条目 | 与成熟度条件绑定 |
| 倍率 | `metric-dN_dM_ltv` + `metric-dM_dN_roi` | LTV/ROI 倍率定义 |
| 回本 | **低相关**（多为回流活动 custom） | 见冲突 C6 |
| app_id | **未给出清晰广告 app_id 定义** | 见冲突 C7 |
| revenue | `metric-all_roi` / `metric-arpu` 等 | ARPU 另有 standard vs weighted 分支（语义层） |

DataLens 系统级提示中与买量相关的硬规则（摘录，**单源 DataLens**）：时区默认 UTC+0、金额 USD；游戏别名 `k2/koa2→lob`（**注意：这与工作台「K2 无独立 AdClaw、DataLens 单源」并存——别名用于 DataLens 表路由，不授权把 K2 当 koa**）；广告指标计算不加 `cost>0`；禁止把 `D{N}_PAYERS/D0_PAYERS` 命名为付费留存。

---

## 6. 历史报告 / 产物索引（路径 + 用途；不复制敏感数）

| 路径 | 用途 |
|---|---|
| `/workspace/k1-ops/analysis_rules_from_history.md` | 本轮之前的规则汇总入口 |
| `/workspace/k1-ops/mac_cli_probe_20261013.md` | Mac CLI/身份/`app_id` 探活 |
| `/workspace/k1-ops/sources/*` | 契约与 Skill 摘录副本（无 secrets） |
| `/workspace/k1-ops/sources/datalens_semantic_koa_20261013.txt` | 本轮 DataLens semantic 原始输出 |
| `~/.adclaw/skills/current/adclaw-*` | AdClaw 权威 Skill（metric-fluctuation / query-remote-data / game-basic-info / query-pc-data / material-* 等 17 个） |
| `~/.adclaw/project-preferences.json` | 默认项目 `koa`（非 secret） |
| `~/Documents/ChatGPT/AI 工作台/docs/{architecture,project-routing,operations}.md` | 双源架构与日常操作 |
| `~/.codex/AGENTS.md` + `…/managed-skills.md` | 发行先验与托管 Skill 修正 |
| `~/Documents/Codex/2026-09-19/mobile-control/output/20260920-k1-project-memory/K1-project-memory-20260920/` | K1 项目记忆包（`00-先读我`、`01-项目记忆摘要`、taskboard AI-2/13/14/17/43、project-sources 等） |
| `~/Documents/Codex/reports_upload/K1/` | HTML 报告：`K1_siege_report.html`、`K1_kingdom_two_crowns.html`（内容向/题材参考，**非**本轮经营数仓结论） |
| `~/Documents/Codex/reports_upload/孵化/` | 孵化评审与 AGG 报告（跨题材，慎与 K1 经营混用） |
| `~/Documents/Codex/transfers/adclaw_rules_extract_20261013/` | 规则抽取中转 |

**不存在：** 名为 `material-monthly-review` 的 Skill；月度/经营复盘应组合 metric-fluctuation 洞察块 + 项目路由双源 + 标签/创意议题产物。

相关 Codex 会话标题索引见 `analysis_rules_from_history.md` §2 / `mac_cli_probe` §5（含「个人素材学习闭环」已归档提醒）。

---

## 7. 第一轮分析推荐检查清单（不含未冻结 scope 的数字结论）

执行前逐项勾选；**任一项未满足则停止下钻或标单源/待核实**。

1. **身份**：`adclaw-cli auth whoami --json`、`datalens whoami` 成功；命令名用 `adclaw-cli`。  
2. **项目**：确认 `koa` 资料字段（`query_view_prefix` / `query_game_codes` / `pc_view_prefix`）；不从别名推导。  
3. **冻结 scope**：用户选定 Global / 军团 / ROM / PC 等；写出确切 `app_id` 或 PC 视图；**禁止默合并**。  
4. **冻结窗口**：安装日区间、时区解释、`as_of_date`、目标 DN、是否含「今日暂计」（koa 默认 T+1，通常最新到昨天）。  
5. **冻结指标定义**：ROI/CPI/倍率/付费率所用字段（默认 `_C` 与否）、成熟队列写法、同源约束。  
6. **选表**：移动默认 `v_koa_agg_marketing_roi_test_geo`；PC 走 `koapc`；素材/再归因/付费留存/SKAN 仅在明确意图时切换。  
7. **Schema 探活**：目标视图 `LIMIT 0`；核对字段大小写与真实列。  
8. **枚举**：全渠道/未知枚举先 `SELECT DISTINCT`（带日期+gamecode），不猜简称。  
9. **SQL 自检**：单条只读 SELECT；`NULLIF`；DN ROI 成熟分母；组合指标不滤掉 cost/kpi 行；双层 success；检查 `truncated`/`has_more`。  
10. **双源**：DataLens 与 AdClaw 同 SQL/同口径交叉；冲突记入口径排查，不取平均。  
11. **分析路径**：先总体与分量，再单维；Campaign 主口径优先；素材默认不做。  
12. **语言**：证据三档；无因果设计不写根因；输出 insight 块时不泄露算法内部名。  
13. **交付**：写明已答程度与缺口；不把未冻结 scope 的用户初步判断写成数仓结论。

最小命令骨架（日期与 `app_id` 须用户确认后替换；此处不给业务数字）：

```bash
adclaw-cli auth whoami --json
datalens whoami
# 读 ~/.adclaw/skills/current/adclaw-game-basic-info/references/games/koa.md
printf '%s\n' 'SELECT * FROM rs_dw.ad_tech.v_koa_agg_marketing_roi_test_geo LIMIT 0' > /tmp/koa_schema.sql
adclaw-cli query funplus-data --file /tmp/koa_schema.sql --json
# 聚合查询：gamecode='koa' AND app_id='<已冻结>' AND INSTALL_DATE 区间
# DN ROI 使用成熟队列 + NULLIF；同时 datalens sql 同语句交叉校验
```

---

## 8. 快速对照：本 playbook 覆盖的 Skill / 文档

| 主题 | 主要来源 |
|---|---|
| 双源架构 | `architecture.md`、`operations.md`、`managed-skills.md` §12 |
| 路由门禁 | `project-routing.md`、`koa.md`、`adclaw-game-basic-info` |
| 查数与公式 | `adclaw-query-remote-data`（schema / domain-terms / execution） |
| PC | `adclaw-query-pc-data` |
| 波动归因 | `adclaw-metric-fluctuation-analysis`（analysis-policy / data-contract / insight-fragment） |
| 发行先验 | `AGENTS.md`「游戏发行与素材判断先验」 |
| 项目方法记忆 | `K1-project-memory-20260920` / `01-项目记忆摘要.md` |
| 语义层 | DataLens `semantic` 本轮抓取 |

---

## 9. 明确不在本文件范围

- 任何未冻结 scope 的消耗、ROI、CPI、安装、流水等**经营数字结论**  
- credentials / token / Config URL / 身份密钥内容  
- 把 DataLens 对 K2 的表别名解释成「可把 K2 当 koa 查 AdClaw」  
- 把 WorldX 当日暂计规则套到 koa  
- 编造正式包体契约或 12 个月回本已认证阈值  

---

*整合完成。后续第一轮复盘：先完成 §7 检查清单，再跑只读聚合；数字结论另开运行记录，并引用本 playbook 的口径版本。*

## 素材编号类型字母（2026-10-16 查证，数据分析）
出处：`v_koa_creativeplus_material_category_config`（biz_group=KOA），AdClaw 与 DataLens 双源一致。
- A=UE原创，B=UE二创，D=迭代，G=AI素材，K=KOL口播，P=Playable，S=撒网测试，V=图片（material_type 全为 image），Z=真人
- U：仅在 ALL_PROJECT 行，=AI拟真玩法（production_pipeline=ai）
- 「D/B 基于胜出素材」为浩洋口径，字典未记载
- 2026-09 起图片改用 KOAV_ 前缀登记，统计 V 类须包含 KOAV_
- 新素材计数口径：v_koa_creativeplus_material_id，未删除，按 applicant_time 落月
