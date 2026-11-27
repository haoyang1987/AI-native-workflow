# K1 / KOA（koa）经营与素材分析规则 — 历史检索汇总

- 检索日：2026-10-13（Asia/Shanghai）
- 范围：box `/workspace`、`/home/box/agent-data`、`/workspace/pack`；Mac `~/.agents/skills`、`~/.adclaw`、`~/Documents/Codex`、`~/Documents/ChatGPT/AI 工作台/docs`、`~/.codex/AGENTS.md`
- 原则：只摘规则与流程，不含凭据、Token、Config URL、身份值或原始消耗明细中的敏感配置
- 状态说明：交接包仍记「AdClaw/DataLens 真实数据未完全打通」；下列为浩洋已沉淀的**规则契约**，不等于本轮已成功跑通双源数仓

---

## 1. 检索结论速览

| 主题 | 是否找到 | 位置 |
|---|---|---|
| K1 → AdClaw `koa` 路由 + 业务范围门禁 | 是 | `project-routing.md`、`managed-skills.md` §11 |
| AdClaw ↔ DataLens 双路复核 | 是 | `architecture.md`、`operations.md`、`managed-skills.md` §12 |
| 指标波动 / 经营指标归因规则 | 是 | `adclaw-metric-fluctuation-analysis` + `analysis-policy.md` |
| 游戏发行先验（渠道角色、四维标签、ROI） | 是 | `~/.codex/AGENTS.md`「游戏发行与素材判断先验」 |
| K1 项目记忆 / 标签复盘方法 | 是 | Codex `K1-project-memory-20260920` |
| 素材内容标注轻量规则（经营 vs 建造等） | 是 | `normalization-rules.json`（Top30 候选） |
| 名为 `material-monthly-review` 的 Skill/文档 | **未找到** | 全库无该目录名/文件名；相近能力由 metric-fluctuation + material-evolution + 标签复盘议题覆盖 |

---

## 2. 相关 Codex 会话标题（K1 / 经营 / 素材 / AdClaw）

来源：`~/.codex/session_index.jsonl`（`thread_name`；时间已换算为可读 UTC 日期，报告时按 Asia/Shanghai 理解）

| 更新日 (UTC) | 标题 |
|---|---|
| 2026-06-13 | 初始化 koa-workflow-console |
| 2026-07-24 | 构建轨道城镇经营原型 |
| 2026-07-27 | 制定海外买量素材计划 |
| 2026-07-29 | 真机 QA 复盘 |
| 2026-08-08 | 规划K2买量素材任务线 |
| 2026-08-10 | 规划K2买量素材敏捷测试 |
| 2026-08-24 | 安装升级 AdClaw CLI并同步 Skill |
| 2026-08-31 | KOA短剧衍生工作区 |
| 2026-09-02 | 评估 Codex 素材闭环工作流 |
| 2026-09-02 | K1｜个人素材学习闭环 |
| 2026-09-02 | K2｜个人素材学习闭环 |
| 2026-09-02 | neo｜个人素材学习闭环 |
| 2026-09-02～09-04 | K1 / K1 (2)（多条同名线程） |
| 2026-09-05 | K1｜素材与产品复盘迭代 |
| 2026-09-05 | K1｜市场机会洞察 |
| 2026-10-10 | 设计买量转化ROI链路界面 |

历史产物包：`~/Documents/Codex/2026-09-19/mobile-control/output/20260920-k1-project-memory/`（及 `reports_upload/K1/`）。

---

## 3. 已安装 AdClaw Skills（与经营/素材分析相关）

本机 `~/.agents/skills` → `~/.adclaw/skills/current/`（无单独 `material-monthly-review`）：

- **分析核心**：`adclaw-metric-fluctuation-analysis`、`adclaw-material-evolution`、`adclaw-gameplay-analysis`、`adclaw-aggclaw`
- **素材链路**：`adclaw-material-inventory`、`adclaw-material-understanding`、`adclaw-material-push`
- **数据入口**：`adclaw-query-remote-data`、`adclaw-query-pc-data`、`adclaw-funplus-data-query`、`adclaw-game-basic-info`
- **其他**：`adclaw-sensortower-intelligence`、`adclaw-campaign-naming`、`adclaw-adops-facebook`、`adclaw-mcp-gateway`、`adclaw-sql2api`、`adclaw-sentinel-skill-builder`

DataLens：本机有 `~/.datalens`；工作台规定只配 CLI（不写 Codex MCP）；与 AdClaw 分工见下节。

---

## 4. 顶层规则：AdClaw vs DataLens（交叉校验）

权威表述（AI 工作台 + Codex 托管修正）：

1. **角色**  
   - DataLens：完整数据分析、业务语义、直接只读 SQL  
   - AdClaw：项目 / 市场 / 素材 / 投放专项证据 + 受管 Skill  
   - Codex：调度层，不是事实源  

2. **默认双路复核**（`architecture.md`）  
   - 先冻结：`project_key`、`business_scope`、日期、时区、归因窗口、成熟队列、维度、指标定义  
   - 再分别调用 DataLens 与 AdClaw  
   - 双方一致 → 登记为「交叉支持」  
   - 单侧成功 → 保留来源并标明单源  
   - 冲突 → 口径排查；**不取平均**；不把任一工具自动视为真值  

3. **K1 路由**（`project-routing.md`）  
   - AdClaw：`koa`  
   - 每次调用前明确：Global / 当前军团包 / 历史军团包 / PC / 其他显式包体；**不得默认合并**  
   - 数据分析：DataLens 与 AdClaw 同口径、同范围交叉校验  

4. **K2 / neo 差异**  
   - K2：无独立 AdClaw 项目；`gamecode=k2` 的 AdClaw 查询阻断；已授权 DataLens 结果必须标**单源**  
   - neo：未映射；禁止依赖项目身份的 AdClaw 调用  

5. **托管修正补充**（`managed-skills.md` §12）  
   - 双源复核仅在两侧均获授权、能独立回答同一业务问题且口径可对齐时开展  
   - 保留：只读 SQL、项目隔离视图白名单、双层成功状态、截断检查、成熟队列、同源倍率、证据强度、冲突不取平均  
   - 已有完整查询结果或用户文件：按契约直接分析，不自动进数仓补数  

6. **历史实证（AI-14）**  
   - AdClaw/DataLens **同 SQL 总消耗一致** → 仅证明同底层视图可重现，**不等于**榜单已正式认证  
   - AppLovin 素材报表与 ROI 主视图消耗口径不同；不得补零、取平均或静默补洞  
   - Campaign ROI 主表是投放效果主口径；素材结果只作补充，不能反向覆盖主表（见 `analysis-policy.md`）

---

## 5. 经营/指标分析具体规则（metric-fluctuation + analysis-policy）

### 5.1 自适应路径（不要固定流水线）

优先顺序：

1. 总体值、成熟度、口径正确  
2. 比率指标的分子 / 分母变化  
3. 与问题最相关、基数可控的单一维度  
4. 仅在有交互迹象时做交叉维度  
5. 仅在上层结果集中且可干预时下钻 Campaign / 素材  

若查询未改变判断、也未排除重要替代解释 → **停止枚举维度**。

### 5.2 证据强度三档

- **观察到**：直接描述查询结果  
- **支持**：多个独立证据同向  
- **尚不能判断**：仅相关、交叉严重、量级过小、成熟度不足或缺业务事件  

无实验 / 变更记录 / 因果设计时，禁用「导致」「根因已确认」「证明」。

### 5.3 贡献与分解

- `exact-v2`：维度值对真实整体变化的分配（默认）  
- 比例指标同时报告：组内率、权重结构、新增/消失；勿把结构迁移写成组内表现  
- `fixed-base-v1`：仅反事实诊断；`normalization_sign_mismatch` 或贡献空时不得排行  
- `lmdi-v1`：仅当可验证恒等式；先过残差校验  
- 高贡献低权重 ≠ 可行动；高权重低贡献可能只是规模大  
- 单项贡献 >100% 可能是反向抵消，不是算错  
- **无跨指标统一硬阈值**（如一律 30%/10%）

### 5.4 比率指标交叉核对

- ROI = revenue / cost；CPI = cost / installs；ARPU = revenue / installs  
- 必要时分别提交 revenue、cost、installs 等基础指标请求  
- 比例指标必须保留可加分子分母，不能只传最终比率  

### 5.5 素材边界（经营复盘默认不下钻素材）

- 仅用户明确问素材，或 Campaign 证据集中且业务资料允许时才做素材分析  
- Google 素材表可能组合记账、重复分摊 cost → 不能声称精确单素材 ROI  
- AppLovin 素材 ID 可能多对多 / 粗粒度 → 仅弱证据  
- 无精确映射时，不给「关闭某个素材」的确定性动作  

### 5.6 收敛条件

满足任一即可停：已有 2–5 条稳定证据；贡献分散无头部；剩余绝对效果很小；成熟度/权限/粒度不够；继续下钻会把相关写成因果。停止时说明「已回答到什么程度」与「仍缺什么」，不以填满固定报告章节为完成标准。

### 5.7 数据契约要点（数仓适配器）

- 聚合在数仓完成；禁止基于截断结果重新归因  
- `as_of_date` 必填；`period.end + cohort_days <= as_of_date`  
- 表/字段/公式/cohort 必须来自已登记业务资料，禁止猜测  
- 查询失败、截断或闭合失败 → 不得使用部分结果  

### 5.8 UA 展示（insight-fragment）

- 输出可嵌入的 `ua-metric-insight/v1` 块，不强制整份日报模板  
- 不向 UA 展示算法名、公式名、英文状态码  
- `status=limited` 时外层不得从诊断字段自行恢复贡献排行  

---

## 6. 游戏发行与素材判断先验（AGENTS.md，2026-09-05 认可）

仅适用于 KOA/其他游戏发行、素材方向、竞品、渠道、ROI/承接：

1. **渠道按角色**：ROI 渠道看 D3 ROI/回本；生态看活跃与止损；曝光/冲榜看首发打穿；不用同一把尺子  
2. **生命周期**：新品可重视曝光；成熟期优先可量化可回本 ROI 渠道  
3. **决策**：既不划算又难量化的投入优先放弃  
4. **四维标签**：画风、题材、战斗、玩法；归因到标签权重组合，不笼统「某方向」  
5. **方向三分法**：成熟可抄 / 拓荒跨界 / 纯空白独占；首测优先「成熟打底 × 拓荒/独占钩子」  
6. **世界观独占表达层**：贯穿战斗/动线/经营/建造/成长的核心循环  
7. **探索闭环**：撒网 → 胜出拆到标签 → 回灌优先级 → 下一批  
8. **口径**：不用前期 ROI 硬门槛误杀慢热高倍率；倍率必须成熟队列且**分子分母同源**  
9. **前端 ROI 好 ≠ 可放量**：还要看后端承接、留存、D30/D3 倍率与产品目标  
10. **标签映射**：优先结构化字段，勿从 caption 硬正则  

---

## 7. K1 项目记忆中的经营/复盘方法（截至 2026-09-20）

来源：`K1-project-memory-20260920/01-项目记忆摘要.md` 等（历史整理，非本轮新查数）。

- K1 = KOA 多包共享生态（Global、军团包、ROM、PC）；素材跨包共享成本，但**分析不能把包体混为一榜**  
- 业务目标表述（需按实际范围再核验）：约 12 个月回本底线下扩大获客/消耗、稳定或增长流水  
- 表现同时看：获客、ROI 绝对值、成熟队列倍率、产品承接、留存、规模与持续时间  
- 可复用方向标准：「单片达标 → 拆解优势 → 扩展素材仍有达标机会」，不是一条低 CPI 就成立  
- 中台算法可辅助诊断，不能把总分/阈值直接当预算/放量/停投决策  
- 标签长期目标三步：找得准 → 比得清（标签 + 中台评分 + 同口径投放）→ 改得有依据；高消耗不能单独证明方向有效  
- AI-14/AI-17：词典与校准是内容采样，不能直接转成效果或因果验证  

### Top30 内容标注候选规则（normalization-rules，review_candidate）

与「经营」直接相关的条目：

- **R1 建造成型 ≠ 经营循环**：见到投入→产出→回收/再投入才可标经营；工程图/资源数字不足  
- R2 角色展示 ≠ 获取/养成操作  
- R3 军队/图鉴 ≠ 策略机制  
- R4 表达形式与玩法分开（AI故事等不进已核玩法）  
- （文件内另有 R5+ 别名规范化等；状态均为审阅候选，未宣称生产生效）

---

## 8. 素材演进分析规则（adclaw-material-evolution，摘要）

- 证据链：game-basic-info → inventory → embedding → query-remote-data / SensorTower  
- 禁止把相似性或时间先后表述为已证实因果  
- 不擅自选 Top1；本地文件不支持直接输入；禁止绕过 CLI 直连 embedding  
- 多 `query_game_codes` 查我方表现时必须选定具体游戏  

---

## 9. Box / 交接包中的现状规则

来源：`/workspace/pack/HANDOFF_20261013.md`、agent 交接附件：

- K1 目标含「观察运营状况和目标达成」+ 必要时打通 AdClaw/DataLens  
- **任何 ROI/目标结论**：只能引用用户提供的初步判断或标记待核验（当时真实内部数据未闭环）  
- 最小排查：CLI 存在性 → health → 账号权限 → 小范围只读 → 记录字段/错误 → 再最小写入  
- 架构偏好：主对话协调；专题工作区保研究史；Taskboard 执行重复任务；飞书承载长期库  

用户侧初步经营背景（交接包，非双源验证）：2026-10 初另一新包测试 ROI 低于预期、继续投入收益不大 → 倾向保留老包基础、探索新中世纪写实素材。

---

## 10. 给 Jarvis 的「Top 规则」清单（落地优先）

1. **先冻结范围**：K1=`koa`；显式 Global/军团/PC 等；禁止默合并包体。  
2. **双路复核**：DataLens + AdClaw 同口径；冲突不取平均；单源必须标明。  
3. **成熟队列 + 同源倍率**：未成熟队列不证明长线回收；分子分母同源。  
4. **自适应归因**：总体→分量→相关单维→必要时交叉→再 Campaign/素材；勿固定五级流水线。  
5. **证据三档语言**：观察到 / 支持 / 尚不能判断；禁止无因果设计的「根因」。  
6. **主口径 vs 素材**：Campaign ROI 主表优先；素材补充且注意 Google/AppLovin 映射陷阱。  
7. **渠道角色尺子**：ROI / 生态 / 曝光冲榜分开；前端 ROI 好还要看承接与倍率。  
8. **四维标签归因**：画风×题材×战斗×玩法；方向用成熟/拓荒/空白三分法。  
9. **经营内容标注**：建造成型 ≠ 经营循环（R1）；标签质量与投放效果分开验收。  
10. **无 `material-monthly-review` Skill**：月度/复盘类报告应组合 metric-fluctuation 洞察块 + 项目路由双源 + 标签/创意复盘议题产出，而不是调用不存在的同名 Skill。

---

## 11. 本机摘录副本（便于复核，无 secrets）

已复制到 `/workspace/k1-ops/sources/` 的关键文件：

- `AGENTS.md`, `managed-skills.md`
- `architecture.md`, `project-routing.md`, `operations.md`
- `analysis-policy.md`, `data-contract.md`, `insight-fragment.md`
- `metric-fluctuation-SKILL.md`, `adclaw-material-evolution-SKILL.md`, `adclaw-query-remote-data-SKILL.md`, `adclaw-aggclaw-SKILL.md`
- `01-项目记忆摘要.md`, `00-先读我.md`, `长期目标与当前阶段.md`
- `label-validation-report.md`, `top30-scope.md`, `normalization-rules.json`
- `internal-workflow.md`, `worldx-roi.md`, `security-and-boundaries.md`

Mac 原始权威路径仍以 `~/.codex/`、`~/.adclaw/skills/current/`、`~/Documents/ChatGPT/AI 工作台/docs/`、`K1-project-memory-20260920` 为准。

---

## 12. 未覆盖 / 缺口

- 未找到名为 **material-monthly-review** 的 Skill、脚本或独立「月度经营分析规则」文档  
- 交接包仍提示真实 AdClaw/DataLens 运行闭环未完成；规则齐全 ≠ 本环境已可查数  
- 正式四维标签定义表在 AI-14 时仍待业务方提供权威版本；当前词典多为候选/观察快照  
- 本摘要未重跑任何数仓查询，未包含新的 ROI 数字结论  
