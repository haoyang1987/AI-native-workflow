# BRIEF · K1_UA_TEACHING_DIAG_20261125 · s1 只读交叉取数（hop=1，数据分析 2026-11-25）

## 目标一句话
为 UA 撰写给浩洋的教学向诊断，重新只读交叉取数，产出可引用的 AdClaw×DataLens 事实与缺口，不改任何真实投放、出价或预算。

## 当前版本与包/CONFIG 锁 SHA
- 规则主本：`/workspace/tasks/_rules/AGENTS.md` sha256 `62a20e2fb0109303223de45dca7b905c019bdee96cb6f3757e47e9ca1a3e3acd`
- 分析口径：`/workspace/k1-ops/analysis_rules_from_history.md` sha256 `3535f8f4c9681f2a36eb851c596855abf08f50b3a154567bdc001d2f693161ad`
- 理论清单：`/workspace/theory/数据分析_theory_checklist.md` sha256 `16cd3375bb1b0d3df223c8e33fb90293c72075183a4e70b448eb7f9a2c0097b9`
- 新任务合格栏参照：`/workspace/tasks/_rules/TRIAL_20261118.md` sha256 `aaf4cd66fe44e664c3ca55658004a2a798a09aafe6629cac17ff2c37610b60e7`
- 包体沿用浩洋 2026-10-13 冻结（本轮未收到改包指令），详见 SCOPE.md。
- 执行：优先 Mac（`1c4e281f-300d-4b31-ae1e-6f044a08cd59`）只读 AdClaw + DataLens CLI；不可用再换公司 PC 同档。模型 6.2 astra ultra，priority 不开。

## 冻结项与禁改项
- 见本目录 `SCOPE.md`（取数前必须落盘：project_key、包、时区、归因窗口、as_of、观察窗、付费桶）。
- 只读查询。禁止改出价/预算/投放开关，禁止 ignis upload/ask，禁止上传、发消息、写中台。
- 不得把 `/workspace/k1-ops/` 10 月中下旬报告中的数字、as_of、倍率当本轮事实；那些文件只可作 SQL/口径模板。
- 源里没有的调整历史标缺口，不猜测原因。冲突只诊断、不取平均。单源须标明。
- 不改 AGENTS.md、分析规则原文、理论清单、既有 k1-ops 报告文件。

## 硬门与验收
### 交付合格标准
1. 交叉校对日志：每张表标明双源一致 / 单源 / 冲突及诊断。
2. 当前结构快照：付费桶下渠道、campaign、主要素材的花费占比与效果；以及全渠道 ROI×同队列成熟倍率、付费桶 ROI×付费桶同队列成熟倍率的回本展望（先求和再相除）。D7 等短窗只可作早期观察并标明，不能当加量依据。
3. 出价调整历史（若源里有记录）：何时、调了哪条、调前调后；付费桶效果和回本含义。没有记录就写缺口。
4. 预算调整历史：同样口径。
5. 素材与 campaign 调整（新开/停用/加量/结构变化）及随后效果。
6. 样本与成熟限制：哪些队列已成熟、哪些尚不能判断；若 Incent/CPE 花费占比高，单独标注后期倍率风险。
- 产物目录：本目录。建议文件：`SCOPE.md`、`STATUS.md`、`crosscheck_log.csv`（或 md）、结构/回本表、bid/budget/campaign 调整表或缺口说明、`EXIT_s1.json`。
- 数值须可复现：SQL/命令、raw 拉取时间、行数、截断处理（DataLens 注意 `--max-rows`）写入 raw/ 与 STATUS。
- 证据用语只用：观察到 / 支持 / 尚不能判断。
- EXIT：`EXIT_s1.json`，字段 result(PASS|FAIL)、session、stage=`s1_readonly_pull`、evidence[{check,path,sha256}]；本阶段每个 PASS 项都要有证据；runner 复算 SHA，mtime 须晚于本会话开始，不符即 FAIL。未齐 6 项不得 PASS。

### 必须检查项
- HEADER 模型确为 6.2 astra ultra（以目标机可用清单为准，不猜标识、不静默回退）。
- 两包分开，不默认合并；付费桶排除 Organic/Untracked。
- 双源同口径格子先对齐再比；有截断必须重拉后再比。
- 理论清单在 STATUS 标注至少：1、2、5、7、13、16、17（未用条写明原因）。

### 可选改进项
- 调整历史若源不支持，不必另开系统翻账。
- 素材表只作弱补充，campaign 主表优先。

### 谁能决定
- 口径与包体沿用已冻结项；若必须解冻或改数值，停并写 ASK，报派活岗转 Jarvis，不得自改。
- 本包只供 UA 引用事实，不上传 AdClaw、不回填飞书。

## 浩洋最新原话（仍生效）
- 判断项目回本看全渠道合计 ROI+倍率；比较渠道/素材投放效果看付费桶 ROI 及付费桶倍率（2026-10-14）。
- 往 360 天 ROI 最高的地方加量；不以 D7 等短窗 ROI 单独决定加量；CPE 等后期倍率差的渠道不能因早期 ROI 好看就加量（2026-10-14）。
- 倍率=同批成熟队列 dM/dN ROI（先 SUM 后除）；证据用语：观察到/支持/尚不能判断。
- 本任务为 UA 2026-11-25 转述的取数需求；不是浩洋当场原话。

## 当前一步与下一步
- 当前：落盘 SCOPE（as_of 取源内最新完整日）→ 只读拉数 → 交叉校对 → 写 6 项产物与 STATUS/EXIT。
- 下一步：派活岗抽查 EXIT 后一次把路径、截止时间、主要缺口回 UA。

## 已知软注
- 军团 D360/长窗若走链式倍率，须标明可能偏高。
- 出价/预算日志可能不在 AdClaw/DataLens，允许只写缺口。
- 截止时间：2026-11-26 02:30 Asia/Shanghai。临近截止未齐 6 项：写清已完成与缺口，EXIT 不得 PASS，不续旧会话。

## 只读范围
只读 AGENTS §6 + 项目规则（上列 SHA）+ 本 BRIEF + SCOPE.md + 理论清单 + `/workspace/k1-ops/analysis_rules_from_history.md`；SQL 模板可参照 `/workspace/k1-ops/round1/` 与 `multiplier_trend_20261022/` 的查询形状，不读其结果数字当事实。不读 TASK 历史。
