# K2 · P0 查询留痕

[返回盘点](p0-data.md)　2026-12-22，公司 PC，数仓只读。17:03 后依据浩洋答复与随后选择继续。仅 `GAMECODE='k2' AND APP_ID='lob.test_01.prod'`，17:07:57 复核 CLI 0.3.17 登录。28 次 AdClaw SQL 中 27 次双层成功，含 3 次结构检查，成功结果均完整。1 次内层失败已修正。没有扣额度的分析、外部写入、素材制作、提交或推送。

## 依据

- 本地 `BRIEF_P0.md`、`plan_entry-to-value.md`（计划来源 `docs/research-entry-value-20261222@c940949`）。
- `main@6b770b3` 的 `AGENTS.md`、`docs/data/projects.md`、`docs/data/weekly-pull.md`、`docs/data/material-matching.md`。
- `project/K2@0a8754f` 的 [AGENTS.md](../../AGENTS.md)、[PROJECT.md](../../PROJECT.md)。该提交的 `pulls/`、`weekly/` 下未找到已跟踪的历史导出或周报，不能据此判断是否投放。

## 首轮身份检查（16:48 交回前）

时刻均为 2026-12-22 上海时间（UTC+8）。下表记录 CLI 或项目目录查询，均不含安装、素材表现或事件数据。参数只列非敏感部分。

| 时间 | 操作 | 实际结果 |
|---|---|---|
| 16:32:12 | `adclaw-cli --version` 和 `auth whoami --json` | 版本 0.3.17，登录检查 `ok=true`。尚未核实 K2 表权限 |
| 16:32:27 | `adclaw-cli skill list` | 目录列出 `shared/adclaw-game-basic-info` R13 |
| 16:32:36 | `adclaw-cli skill info shared/adclaw-game-basic-info` | 发布版本 R13，提交 `9fe9365c`，发布日 2026-12-21 |
| 16:34:08 | `adclaw-cli skill sync --json` | 独立临时目录同步成功，核对服务端版本，未改默认项目 |
| 16:34:14 | 读取 R13 顶层路由及项目资料文件名 | 共 17 个规范项目键，未命中 K2、KOA2、LOB。未取得独立发行视图前缀与游戏范围，当时暂停业务查询 |

## 续办范围

- 浩洋明确了 K2 的独立主视图、游戏和唯一包体。本轮按该入口及同范围已登记的素材、付费视图查询。R13 缺失的 `project_code`、`biz_group` 不自行推定，未查询跨项目库存。仅对明确视图做零行元数据检查。首轮的路由疑问不再作为业务取数前提。
- S01 `rs_dw.ad_tech.v_k2_agg_marketing_roi_test_geo`，S02 `rs_dw.ad_tech.v_k2_agg_fpid_material_roi`，S03 `rs_dw.ad_tech.v_k2_pay_retention_roi_v2`。S 系列为 `SELECT * ... LIMIT 0`，不读业务行。E、A、W 全部精确限定本包和游戏。S02 的 `material_id` 作为变体键，未从编号字面推导归属。仅导出结构、枚举和汇总，无玩家或设备明细。
- **全窗**为安装日 2025-11-04 至 2026-12-21，首日是已知最早的测试花费记录，正式投放起日仍未确认。按 T+1 假设用 `DATEDIFF(DATE '2026-12-22',install_date)>k`，D0 为安装日。D30 至 2026-11-21，D90 至 09-22。D7 完整自然周截止 12-13。均含首尾。查询时区 Asia/Shanghai，源安装日时区、回传水位和额外延迟未证实。
- 全渠道先枚举。Test 唯一有花费，原始渠道名 `Test SourceGroup`，Android、`attr_window=D7`。素材 `data_source=BI`、`category=cost/kpi`、`is_new_user=1`。Facebook 占位为 D7。Organic 与 Untracked 在主表为 `--`，首付表为空串。未核实点击与曝光拆分，归因窗口不能代替留存观察窗。
- E01 只有移动端，未事后按系统删行。基于未校准 `new_installs`。A01、A02、A04 的安装与校准数一致。全窗 Test 主表 AEO 33,908 次、花费 276,414.6640，MAIA 35,447 次、花费 49,672.3141。共 69,355 次、326,086.9781。素材表安装一致，花费合计高 0.0028。D30 和 D7 样本另取，不能混除。
- `adclaw-query-remote-data` R14 与 `adclaw-funplus-data-query` R5。每项执行 `adclaw-cli query funplus-data --file evidence/编号.sql --json`。实际表、参数、字段、条件和分组见逐条 SQL，状态链接经裁剪的同次返回。双层成功要求 `ok=true` 和 `structuredContent.success=true`。行数按 `row_count` 与 `total_row_count` 及实际数组核对。下列上限是响应元数据，结构检查 SQL 本身限定零行。

## 查询明细

| SQL | 上海起止 | 内容 | 状态及聚合 | 行 / 上限 | 列 | 续页 / 截断 |
|---|---|---|---|---|---|---|
| [S01](evidence/S01.sql) | 17:08:33–17:08:36 | 安装主表 · 结构 | [双层成功](evidence/S01.json) | 0 / 2000 | 761 | 否 / 否 |
| [S02](evidence/S02.sql) | 17:08:33–17:08:36 | 素材表 · 结构 | [双层成功](evidence/S02.json) | 0 / 2000 | 216 | 否 / 否 |
| [E01](evidence/E01.sql) | 17:08:42–17:08:45 | 主表渠道、系统、PC、窗口、目标 | [双层成功](evidence/E01.json) | 6 / 800 | 5 | 否 / 否 |
| [E02](evidence/E02.sql) | 17:08:42–17:08:45 | 素材来源、成本及 KPI 类别、目标、新增 | [双层成功](evidence/E02.json) | 4 / 800 | 7 | 否 / 否 |
| [S03](evidence/S03.sql) | 17:08:45–17:08:47 | 首付表 · 结构 | [双层成功](evidence/S03.json) | 0 / 2000 | 289 | 否 / 否 |
| [A01](evidence/A01.sql) | 17:09:32–17:09:35 | 主表全窗渠道、目标及首末花费日 | [双层成功](evidence/A01.json) | 6 / 300 | 14 | 否 / 否 |
| [A02](evidence/A02.sql) | 17:09:32–17:09:35 | 素材全窗目标、变体及首末花费日 | [双层成功](evidence/A02.json) | 2 / 300 | 17 | 否 / 否 |
| [A03](evidence/A03.sql) | 17:09:35–17:09:37 | 素材全窗国家、周、目标，含无花费 | [双层成功](evidence/A03.json) | 812 / 1800 | 11 | 否 / 否 |
| [E03](evidence/E03.sql) | 17:09:35–17:09:38 | 首付渠道、系统、窗口及开关 | [双层成功](evidence/E03.json) | 6 / 200 | 4 | 否 / 否 |
| [A04](evidence/A04.sql) | 17:10:45–17:10:48 | D30 渠道安装、分日留存付费及 D90 子集 | [双层成功](evidence/A04.json) | 4 / 50 | 30 | 否 / 否 |
| [A05](evidence/A05.sql) | 17:10:45–17:10:48 | D30 素材目标、ID 有效性、留存与收入 | [双层成功](evidence/A05.json) | 2 / 60 | 16 | 否 / 否 |
| [A06](evidence/A06.sql) | 17:10:48–17:10:53 | D30 首付，渠道 × 首付日 | [双层成功](evidence/A06.json) | 50 / 300 | 4 | 否 / 否 |
| [A07](evidence/A07.sql) | 17:10:48–17:10:51 | D30 Test 逐格全外连接对账 | [双层成功](evidence/A07.json) | 2 / 20 | 8 | 否 / 否 |
| [W01](evidence/W01.sql) | 17:11:49–17:11:53 | AEO 2025-11-04 至 2026-05-31 | [双层成功](evidence/W01.json) | 1539 / 1900 | 17 | 否 / 否 |
| [W02](evidence/W02.sql) | 17:11:49–17:11:54 | AEO 2026-06-01 至 12-13 | [双层成功](evidence/W02.json) | 1191 / 1900 | 17 | 否 / 否 |
| [W03](evidence/W03.sql) | 17:11:53–17:11:57 | MAIA 2025-11-04 至 2026-05-31 | [双层成功](evidence/W03.json) | 1036 / 1900 | 17 | 否 / 否 |
| [W04](evidence/W04.sql) | 17:11:54–17:11:58 | MAIA 2026-06-01 至 12-13 | [双层成功](evidence/W04.json) | 1399 / 1900 | 17 | 否 / 否 |
| [A08](evidence/A08.sql) | 17:13:26–17:13:29 | D30 变体和变体格分布 | [双层成功](evidence/A08.json) | 2 / 5 | 17 | 否 / 否 |
| [A09](evidence/A09.sql) | 17:13:26–17:13:29 | D30 整格容量和双变体达线 | [双层成功](evidence/A09.json) | 1 / 5 | 17 | 否 / 否 |
| [A10](evidence/A10.sql) | 17:13:29–17:13:32 | D30 变体与 part1 关系 | [双层成功](evidence/A10.json) | 2 / 10 | 6 | 否 / 否 |
| [A11](evidence/A11.sql) | 17:13:29–17:13:40 | D30 主表月付费人数 | [双层成功](evidence/A11.json) | 38 / 100 | 7 | 否 / 否 |
| [A12](evidence/A12.sql) | 17:13:32–17:13:40 | D30 首付月人数 | [双层成功](evidence/A12.json) | 32 / 100 | 5 | 否 / 否 |
| [A13](evidence/A13.sql) | 17:15:17–17:15:21 | 5 月 8–9 日 AEO 分国家 | [双层成功](evidence/A13.json) | 35 / 500 | 7 | 否 / 否 |
| [A14](evidence/A14.sql) | 17:15:17–17:15:21 | D7 分周目标复核 W01–04 | [双层成功](evidence/A14.json) | 76 / 180 | 8 | 否 / 否 |
| [A15](evidence/A15.sql) | 17:15:38–17:15:41 | 7 月 23–25 日六国与其余，D0–3 | [双层成功](evidence/A15.json) | 12 / 40 | 8 | 否 / 否 |
| [A16](evidence/A16.sql) | 17:17:39–17:17:41 | 加量日对，标识符解析失败 | [内层失败](evidence/A16.json) | — | — | — |
| [A17](evidence/A17.sql) | 17:17:39–17:17:42 | 2 月 6–8、5 月 28 至 6 月 7、6 月 26–29 日 AEO | [双层成功](evidence/A17.json) | 25 / 100 | 8 | 否 / 否 |
| [A18](evidence/A18.sql) | 17:17:48–17:17:51 | 加量日对修正，原值与调整分位数 | [双层成功](evidence/A18.json) | 8 / 12 | 12 | 否 / 否 |

A16 的 CLI 外层成功，内层 `INVALID_IDENTIFIER`，表达式将 `h-spend` 解析为未加引号的标识符。A18 给窗口求和表达式加括号并分隔减号，执行成功。仅使用 A18 的配对结果。A16 返回的零行不作数据。A07 用同窗同渠道全外连接，忽略两边安装都为 0 的格。A04 与 A05 汇总的展示、点击、安装、留存、D7/D30 付费及收入一致。D30 窗内 Test 花费主表 262,455.5118、素材表 262,455.5142，差 0.0024。A11 与 A12 同时有 Test 记录的 10 个安装月均有首付人数差额，2026 年 10 月主表付费为 0，首付表没有该月记录。无订单级证据，不解释为未付或退款。

## 行为资料与可复核范围

17:08–17:12 复核本机 PATH、WSL、已安装技能和可用连接器，未取得已登录 DataLens 查询入口。Chrome 处于最小化状态，控制端报 `GetCursorPos 0x80070005`。[项目入口说明](https://funplus.feishu.cn/wiki/AySSwA3DNiiCdckXMUrcIu9pnah)指向的 [DataAI 页面](https://dataai.funplus.com/) 未登录 HEAD 返回 307 到登录页。已获行为主源授权，未实际运行 DataLens 查询，不能由此推断表不存在或权限被拒。未用 AdClaw 直查目录之外的原表。

以下为项目内部历史 SQL、打点和报表的只读摘录。上海时间约 17:12–17:18 检索，并于 17:24–17:25 核部分标题、单元格和条件。`lark-cli docs +search/+fetch`、`sheets +workbook-info`、`sheets +cells-get --url ... --sheet-id ... --range ... --format json` 只取相关区间，非全书扫描。可见行数不代表旧 SQL 的结果规模，原查询的时区、截断和分页状态不可追溯。没有将旧表合并进发行分母。

| 原始资料及页签 | 定位与用途 |
|---|---|
| [九月仪表盘 SQL](https://funplus.feishu.cn/wiki/H9hlwRWn9ibumVk4peGctnMun9g?sheet=lbfvOw) 修订 14 | A44:A96 与 A231:A259。获客字段、问卷连接、日快照。复核 A44:A96 共 53 格，无续页或截断。九月 SQL 仅作结构示例。 |
| [二月成长 SQL](https://funplus.feishu.cn/wiki/HuPLwoAN9ihGrbk50MNcenSOnQb?sheet=qQksMs) 修订 656 | 行 12–16、74–82、141–147、315–316、424–430、468–476、617–618。复查 A1:A680 未见明确包体筛选，未用该表主堡分布。A17 的二月子集只作范围核对。 |
| [打点 V1.1](https://funplus.feishu.cn/sheets/JiiBsywLfhM45YtVsJtcUTc7nkc?sheet=xG8uqG) 修订 9733 | 行 14–32、70–83、127–132、374–396、660–664、724–757。关卡、升级、竞技场、入盟、捐献和帮助。 |
| [打点 V1.4](https://funplus.feishu.cn/sheets/JiiBsywLfhM45YtVsJtcUTc7nkc?sheet=nkfi9K) 与 [V1.7](https://funplus.feishu.cn/sheets/JiiBsywLfhM45YtVsJtcUTc7nkc?sheet=8OJarM) | 前者行 130–213 的行军、集结、攻守与轮次，后者行 90–109 的城池得分。版本覆盖和真人对手枚举待查。 |
| [七月行为页](https://funplus.feishu.cn/wiki/ZB1awByr5iq8L4kyXkAczICrnQf?sheet=3B62G5) 修订 1271 | 行 52–90 比对六国 FB-AEO 的五批注册人数与 D3。A93:J114 另取日活跃和触达，复核 A96:J114 共 190 格，无续页或截断。行 103、104、106、108、113、114。原报率与活跃人数仅用于近似区间。 |
| [五月包体页](https://funplus.feishu.cn/wiki/ZB1awByr5iq8L4kyXkAczICrnQf?sheet=41b9cb)、[七月 SQL](https://funplus.feishu.cn/wiki/Ui5ZwnhMEiO5PykHCwacikaSn4F?sheet=lbfvOw) 与[仪表盘](https://funplus.feishu.cn/wiki/Ui5ZwnhMEiO5PykHCwacikaSn4F?sheet=6cc558) | 五月第 8 行及七月 SQL 第 54–59 行佐证包体与六国。七月仪表盘第 52 行和第 71 行差 3 人。A13、A15、A17 单独按本包复算，六国按 US/GB/FR/AU/DE/CA 取数，七月日活核对用 A15 全国家 AEO。 |

## 最小样本与重算

A08、A09 用 `percentile_disc`，以各变体在对应粒度的汇总安装计数为准，未跨变体复核逐人唯一性。变体及格内每个比较组各 **100** 次作探索，**400** 次作较精确描述。在比例约 50% 且安装独立时，Wilson 95% 区间半宽约 9.6 和 4.9 个百分点。30 次的半宽约 16.8 个百分点，只用于前端和加量诊断。稀有事件需另核分子、聚类与精度。按格子至少两条变体各达线，格内覆盖只计达线变体安装。家族与入口类型样本待核。

| 每组安装下限 | 变体 | 安装及覆盖 | 变体 × 格 | 至少两变体达线的格 | 这些格的达线安装及覆盖 |
|---|---|---|---|---|---|
| 30 | 90 | 59,186 · 98.70% [98.61, 98.79] | 161 | 12 | 57,943 · 96.63% [96.48, 96.77] |
| 50 | 71 | 58,431 · 97.44% [97.31, 97.57] | 138 | 11 | 57,018 · 95.09% [94.91, 95.26] |
| 100 | 53 | 57,172 · 95.34% [95.17, 95.51] | 107 | 11 | 54,744 · 91.29% [91.07, 91.52] |
| 200 | 39 | 55,178 · 92.02% [91.80, 92.23] | 73 | 10 | 49,726 · 82.93% [82.62, 83.23] |
| 400 | 26 | 51,548 · 85.96% [85.68, 86.24] | 47 | 8 | 42,938 · 71.61% [71.24, 71.97] |

### 周测试重算步骤

1. 拼 W01–W04，按 `install_week, country, os, optimization_goal, material_id` 唯一。5,165 行与 A14 的 76 个周目标逐组核对行数、正安装行数、安装、展示、点击、花费。花费保留四位。保留展示和花费同时为正的 3,794 行，排除 2025-11-03 起的残周后 3,481 行。变体 × 国家 × 系统 × 目标首先在 3,794 行内找首周，再排除残周，得 1,598 行。
2. [gate-quantiles.csv](gate-quantiles.csv) 的 `first_all/first30` 为观察首周及其中安装 ≥30 子集，`weekly_all/weekly30/weekly100` 为所有完整周与各自达到安装线的子集。CTR 和 D1/D3 原值单位为百分数，IPM 为千展安装，CPI 为花费/安装，LTV 为 D7 累计收入/安装，`valid` 只计可计算值。分母为零不取比值，收入为零时保留分子。离线周分位数按排序后位置 `(n−1)p` 线性插值，保留六位。
3. `first30` 内 AEO 花费和展示 P25 是 229.573825 和 7,638，MAIA 是 47.757950 和 4,359.75。分别向上取整。在 [gate-sample.csv](gate-sample.csv) 对全部首周按不设线、仅花费、仅展示、两项同时达线计算。`units30/100` 以保留单元总数为分母，百分数及区间为 `pct/lo/hi`。按 2026-08-31 周一分前后两段，沿用全期线，仅作敏感性复看。
4. `weeks_rel30/100` 取所有完整周，`first_rel30/100` 只限制待测对象为首周。同周同国家同系统同目标取不同 ID 中花费最高者，花费相同时按 ID 升序。先选对照，再核双方是否均达花费、展示和安装线。对照缺失或未达标不递补，单项对照非正时跳过该指标。相对值等于待测值/对照值。`units` 为可配对数，`valid` 为该项有效对数，周、变体、安装、付费人数等计待测侧。仅候选分位数，重复对照、双向配对和家族相关性未消除。
5. 第二关独立用 A18 日配对，`percentile_disc`。同期同国家系统目标下，其他有效变体的合计花费/合计安装为基准，排除基准无效日。前后分别满足 1、10、30 或 100 安装的敏感性结果不相加。代理定义不等价于真实加量日志。三秒播放、真实主力、D7 联合行为以及 X 仍待补。

比例区间用 Wilson 双侧 95%，历史行为以原报比例代入，未据此生成整数分子。区间不包含源表缺失、重复对照和系统误差。资料来源、条件和缺口见[盘点](p0-data.md)。本阶段不做研究判断，不变更项目门槛。
