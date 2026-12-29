# 孵化 2026-11-16～11-22 投测只读核查（内部记录，非用户报告）

- 核查时间：2026-11-23（Asia/Shanghai）
- 窗口：2026-11-16～11-22（Asia/Shanghai）
- 约束：只读已有文件；未启动 Codex、远端机器、投放操作或新的大范围取数；未对外发消息
- 结论档位：**C 未找到记录，无法核实本窗口是否实际投测**
  - 不是 A：未找到本窗口「已实际投测」的原始花费/安装/曝光证据，也没有 AdClaw×DataLens 交叉校对结果
  - 不是 B：未找到针对本窗口的明确「未测」原话或当轮书面结论
  - 没有校对数据 ≠ 未投测（本记录遵守此条）
  - 历史某轮「未测」不得沿用到本窗口

## 1. 搜索范围

| 范围 | 结果摘要 |
|---|---|
| `/workspace/incubate/`、`/workspace/incubation/`（周候选、周表/原型库导出、写回日志、剪切片、衔接记录） | 有筛选/切片/写表记录，无本窗口投测读数 |
| `/workspace/k1-ops/`、`/workspace/board/`、`/workspace/reports/`、`/workspace/creative-output/` | 无孵化本窗口双源校对或测试读数 |
| `/workspace/tasks/` 下数据分析相关目录（含 K1_CLIP_WINRATE 以外的 mid-Nov 分析件） | 无本课题投测包；未发现 `INC_W6_TEST_READOUT_*` 既有包（本目录为本次新建） |
| `/workspace/feishu-digest/` 2026-11-16～11-20 飞书梳理，`/workspace/digest/daily/` 11-16～11-23 topic/card | 有孵化群/竞品/W6 候选进展，无本窗口「已投测/未投测」或读数 |
| `/workspace/feishu-digest-tmp/` | 未检出「投测/测试读数/未测/没投」 |
| `/workspace/theory/数据分析_theory_checklist.md`、说明表 UA 口径备份 | 用于标注口径与样本限制（规则本身，非本窗口数据） |
| SearchTranscripts | 本子代理 session 无历史；Jarvis（`5e70bd5f-a81f-454e-ae5d-468c4aafcecc`，after 2026-10-20，最新 2000 条）与 UA（`a6535671-3f13-4307-822e-73c28dc541be`，after 2026-11-01）按「孵化/投测/未测/测试读数」等词未命中。数据分析岗父会话 ID 在本环境未取得，未能检索 |
| RecallMemory | 无「本窗口孵化投测/浩洋确认未测」条目 |

未打开飞书在线表做新拉取，未跑 AdClaw/DataLens 查询。

## 2. 发现（按证据档）

### 2.1 本窗口：无已测原始证据（因此不能判 A）

1. **原型库测试结论列，最近一次全量可读快照在窗口之前，且结论列全空。**
   - 文件：`/workspace/incubate/w5_round_20261113/proto.json`
   - 时间：2026-11-13 10:26 Asia/Shanghai（早于窗口；也早于当日 10:33–10:45 的 W5 产品写表）
   - 快照：spreadsheet revision **336**，range `A1:AE120`，`has_more=false`，`truncated=false`
   - 表头 AD=`测试轮次`，AE=`测试结论（达标/未达标/尚不能判断）`。有产品行 **73** 条（编号 1–73）。
   - **AE 已填行数 = 0。**
   - AD 有值 34 行，全部是入表批次标签，不是投放读数：`W2补充 10-27` 14 行、`W3例程 10-30` 10 行、`W4例程 11-06` 10 行。
   - 本快照无「曝光/安装/CTR/IPM/CPI/花费」列（与 10-16 原型库备份的列集不同，见 2.4）。

2. **窗口内最近一次表抽取（2026-11-20 11:03，revision 338）没有覆盖测试结论列的全表。**
   - `/workspace/incubate/w6_round_20261120/feishu_io/proto_header.json`：`A1:AF4`。第 2–4 行（编号 1 王之凝视、14 Bullet Heroes、12 Backpack Battles）AD/AE 为空。Bullet Heroes 的「本周状态」仍为「本周可测-Top10」，这是 W1（10/19）筛选状态，不能当作本窗口已投测。
   - 同目录 `proto_ab_70_100.json` 仅 `A70:B100`（编号+名称）；`w5_header.json`（`A1:AF4`）旧 W5 行 23/26/27 的 AD/AE 为空；`w5_ab.json` 仅 `A5:B20`（74–83 的编号+名称）。**74 号及以后各行的 AD/AE 在已有文件中没有窗口内取值。**
   - `/workspace/incubate/w6_round_20261120/existing_proto_rev336.tsv` 只有 id/name/status/week/weekstat/link，无测试指标。

3. **2026-11-20 11:08 的飞书写回是 W6 候选入库，不是测试读数。**
   - `/workspace/incubate/w6_round_20261120/feishu_write_log.json`：表 `ASXqstRTIh6YK2t2uuxcETLLnCE`，revision 338→（行写入）343→（LQ）344；写入 W6 页 `C4ioyB` 的 `A5:AE14` 与原型库 `4f1f16!A85:AE94`，编号 **84–93**；另写 L/Q（状态、学习门槛）。
   - `/workspace/incubate/w6_round_20261120/feishu_io/writes_LQ.json` 可核 L/Q 值，无花费/曝光/安装/测试结论。

4. **窗口内其他「测试/切片」记录不是投放。**
   - W5 切片：`/workspace/incubate/w5_clip_20261116/`（11-16），衔接记录写「74–80 共 21 条，结果均为 OK」——是参考片下载/切片，不是投放。见 `/workspace/incubate/HANDOFF_TRIAL_20261118_t1113.md` 第 14 行。
   - W6 切片：`/workspace/incubate/w6_clip_20261120/`（11-20），同样是参考片。
   - Sensor Tower / YouTube oembed / Steam 探测（`w6_round_20261120/raw/` 等）是竞品量级，不是我方投放。

5. **未找到本窗口 AdClaw×DataLens 交叉校对结果路径，也未找到孵化素材编号（如 KOA_*）与花费表。**
   - 11 月以后、K1_CLIP_WINRATE 以外的 `dual_source`/`crosscheck` 文件，与孵化投测无关（如 SLG_CREATIVE_TREND、K2 灰模 QA）。
   - `/workspace/k1-ops/`、`/workspace/board/` 无本窗口孵化读数。

6. **流程记录说明「可投测素材」在 11-18 仍未走完批准，但不能单独据此判 B。**
   - `/workspace/incubate/HANDOFF_TRIAL_20261118_t1113.md` 第 8、12、15、34 行（2026-11-18 21:23 Asia/Shanghai）：W4 剪法 11-10 已交，记录仍是「待浩洋看剪法」；W5 抽席「查遍孵化目录与日报：没有 W5 抽席或选方向的批准记录」。
   - W4 抽席本身（保留 64/65/67/70/71 等）在 `/workspace/incubate/w4_round_20261106/DECISION.md` 第 2–4 行，时间为 2026-11-06，不是本窗口投测证据。
   - 11-16～11-20 飞书梳理与 11-21 topic（`/workspace/digest/daily/topic_20261121.md` 第 9 行）只提到 W6 候选 84–93 写入原型库，未写投放或读数。

### 2.2 不能判 B：没有「本窗口明确未测」证据

未找到浩洋或其他岗位针对 **2026-11-16～11-22** 的「未测/没投/没有投放」书面原话或当轮测试结论文档。

飞书梳理与日报在该窗口也没有把「本轮未测」写成事实。

### 2.3 历史「未测」——只登记，禁止沿用到本窗口

- `/workspace/incubate/inc_b_proto_setting_20261102/Inc-B_原型设定_v1_20261102.html` 第 107、109 行（文件 mtime 2026-11-02 13:51 Asia/Shanghai）：
  - G6：「没有素材就没有读数（上周就是这样）」
  - G8：「上周没投、没读数（**Jarvis 转述**）」
- 这是 Inc-B / 约 11-02 之前那一周的转述，不是浩洋针对 11-16～11-22 的原话；本次检索也未在已搜文件和 Jarvis/UA 转录中找到浩洋本人确认该句的原文。
- **不得作为本窗口「未测」结论。** 11-18 衔接记录还写明本轮不恢复 Inc-B（`HANDOFF_TRIAL_20261118_t1113.md` 第 4、23 行）。

另：`/workspace/incubation/devour_candidates_v2.md` 第 12 行只说浩洋曾提 K2 做过 Monsters are Coming! 换皮测试、撒网表未取得，「不编测试结论」——与本窗口无关。

### 2.4 样本/成熟限制（规则在，本窗口无数据可套用）

来源：`/workspace/incubation/backup_说明_QI66SS_before_w2_20261023.csv` 第 6–8 行（备份于 2026-10-23 流程前；文件 mtime 2026-10-28 12:20 Asia/Shanghai）：

- UA 只填经数据分析核实的数字（测试轮次、素材版本、曝光、安装、CTR、IPM、CPI、对比同轮中位数、测试结论、下一步）
- **安装 <30 或曝光 <15000 = 样本不足，测试结论填「尚不能判断」**
- **首轮没有可玩版本，D1 留存 / 回本一律「尚不能判断」**

注意：11-13 原型库/周表快照已不再包含曝光/安装等指标列，只保留 AD/AE。该口径仍是表说明里的既有规则，但本窗口没有可应用的样本。

## 3. 数据截止与缺口

| 项 | 状态 |
|---|---|
| 原型库测试结论全量快照截止 | **2026-11-13 10:26 Asia/Shanghai**，revision 336（窗口开始前） |
| 表局部抽取截止 | **2026-11-20 11:03 Asia/Shanghai**，revision 338（缺 74+ 行的 AD/AE；22 日不在快照内） |
| 最近一次已知写表 | **2026-11-20 11:08 Asia/Shanghai**，revision 344（W6 候选 84–93，非读数）；其后至 11-22 无本地新快照 |
| AdClaw×DataLens 校对 | **未找到本窗口结果路径**，无统计截止时间、无素材编号、无双源差异表 |
| 交叉校对 / 花费查询 | **缺口**：若要核实是否实际产生消耗，需要（1）11-22 或之后的原型库+周表 AD/AE（及若仍存在的曝光/安装列）全量回读；（2）按本轮候选/已抽席编号做**小范围** AdClaw 与 DataLens 花费/曝光/安装查询并交叉校对。本次按任务未执行 |

## 4. 理论清单标注（`/workspace/theory/数据分析_theory_checklist.md`）

本次是有无投测的证据核查，不算读数报告，没有编造或计算任何投放数值。

| # | 条目 | 本次 |
|---|---|---|
| 1 | 多源交叉验证（必过） | 过：本窗口未找到 AdClaw 与 DataLens 校对件，**不能当作已交叉事实**；已标明无双源结果 |
| 2 | 冲突诊断不取平均（必过） | 过：无两源数据，无冲突，未取平均 |
| 5 | 数据成熟度 | 规则层：说明表写明首轮无试玩则 D1 留存/回本尚不能判断；本窗口无队列数据可套 |
| 7 | 先求和后相除（必过） | 不适用：未计算比率 |
| 13 | 小样本（必过） | 过：无本窗口样本；说明表门槛见 2.4，未对空数据下达标/未达标结论 |
| 16 | 证据措辞（必过） | 过：本窗口投测与否 **尚不能判断**（档 C）；不写「证明未测」或「证明已测」 |
| 17 | 可复现 | 过：搜索范围、路径、revision、文件时间均已记录；未新跑取数 |

未用到 3、4、6、8–12、14、15、18：无本窗口清洗/cohort/可视化分析。

## 5. 可转 UA 的结论（不虚构数值）

见同目录外的父级回报正文。本文件只作内部底稿。
