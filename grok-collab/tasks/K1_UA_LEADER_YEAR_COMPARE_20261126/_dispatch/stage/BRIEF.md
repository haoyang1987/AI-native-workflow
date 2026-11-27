# BRIEF · K1_UA_LEADER_YEAR_COMPARE_20261126 · s1 只读交叉取数（hop=1，数据分析 2026-11-26）

## 目标一句话
为 UA 撰写给浩洋的「换 UA leader 前后调控策略对比」，只读交叉取最近一年 K1 数，产出可引用的 AdClaw×DataLens 交叉事实与缺口；不写 leader 评语，不改任何真实投放、出价或预算。

## 当前版本与包/CONFIG 锁 SHA
- 规则主本：`/workspace/tasks/_rules/AGENTS.md` sha256 `62a20e2fb0109303223de45dca7b905c019bdee96cb6f3757e47e9ca1a3e3acd`
- 分析口径：`/workspace/k1-ops/analysis_rules_from_history.md` sha256 `3535f8f4c9681f2a36eb851c596855abf08f50b3a154567bdc001d2f693161ad`
- 理论清单：`/workspace/theory/数据分析_theory_checklist.md` sha256 `16cd3375bb1b0d3df223c8e33fb90293c72075183a4e70b448eb7f9a2c0097b9`
- 新任务合格栏参照：`/workspace/tasks/_rules/TRIAL_20261118.md` sha256 `aaf4cd66fe44e664c3ca55658004a2a798a09aafe6629cac17ff2c37610b60e7`
- 本目录规则快照与上列 SHA 一致，供本机只读（Mac 无 /workspace）。
- 包体与口径见已冻结 `SCOPE.md`。执行：优先 Mac（`1c4e281f-300d-4b31-ae1e-6f044a08cd59`）只读 AdClaw + DataLens CLI；Mac 满载同档重试满 6 轮后再换公司 PC 同档，不降档，不开 priority。模型 6.2 astra ultra，service_tier=default，`--ignore-user-config`。

## 冻结项与禁改项
- 见本目录 `SCOPE.md`（取数前必须落盘：project_key、包/路由、时区、安装日字段、as_of、窗口、付费桶、倍率算法）。
- 只读查询。禁止改出价/预算/投放开关，禁止 ignis upload/ask，禁止上传、发消息、写中台。
- 不得把 `/workspace/k1-ops/` 或上一包 `K1_UA_TEACHING_DIAG_20261125` 的数字、as_of、倍率当本轮事实；那些文件只可作 SQL/口径模板。
- 源里没有的调整历史标缺口，不猜测、不补数。冲突只诊断、不取平均。单源须标明。
- 不写 leader 评语；不猜操作人；计划名后缀只作命名标记，不要写成已核对操作人；窗内首见/末见正花费不要写成人工开停原因；不再展开回本课堂。
- 不改 AGENTS.md、分析规则原文、理论清单、既有 k1-ops 报告文件。本会话禁止 resume，禁止接入 thread `01a07190-b4f6-77d1-8dae-fec4f1f4e7c0`，禁止复用上一包会话 `01a21374-42bc-7682-8cc8-4096d94f5925`。

## 硬门与验收
### 交付合格标准
1. 经营与结构：按包×窗口×渠道，全渠道/付费桶花费、安装、CPI、成熟 D3/D7/D30；CPE/Incent 占付费花费；Top5/Top10 计划集中度；新开/停费计划只写窗内首见/末见正花费。
2. 平台功能与计划玩法（从命名和能取到的设置字段，能取到什么算什么）：Facebook 通投/单组/AEM/规则兴趣/地理语言/minROAS/老素材回捞/放量素材测试；Google UAC、IAP/ciap、目标 ROAS vs max转化价值、AS/购物词/YT、优化窗 D3/D7/D14/D28；Test 的 CreativeTest/BAU/撒网。各组合给花费占比和能成熟的 ROI。测试节奏：放量批次间隔、CreativeTest 起停。
3. 计划名后缀仅作命名标记：至少拆 SHQ/ZYX/YY/ZH，未标后缀单列。按后缀×渠道×玩法给花费与前后段变化。
4. 出价/预算/状态操作史：能取尽取；取不到写缺口（Facebook 规则史、Google 30 天回溯、军团 Google 客户未命中等）。不要猜操作人。
5. 各段能成熟的回本展望（全渠道与付费桶分列）：同队列成熟 D30 × 历史直接 D360/D30；能成熟才给，样本不足写尚不能判断。
- 入口 `STATUS.md`（中文 UTF-8）。另须有交叉校对日志（每张表标明双源一致/单源/冲突及诊断）、`raw/`（SQL/命令、拉取时间、行数、截断处理）、已回填 `SCOPE.md`、`EXIT_s1.json`。
- 数值须可复现。证据用语只用：观察到 / 支持 / 尚不能判断。缺口须写明，不得猜测补数。未齐上述事实项不得 EXIT PASS。
- EXIT：`EXIT_s1.json`，字段 result(PASS|FAIL)、session、stage=`s1_readonly_pull`、evidence[{check,path,sha256}]；本阶段每个 PASS 项都要有证据；runner 复算 SHA，mtime 须晚于本会话开始，不符即 FAIL。

### 必须检查项
- HEADER 模型确为 6.2 astra ultra（以目标机可用清单为准，不猜标识、不静默回退）；service_tier=default，priority 不开。
- 取数开头先列出窗内有花费的全部包/路由并回填 SCOPE；3 月前后若军团包切换，历史军团分列纳入主对比，不混加、不丢掉；PC/ROM 只做清单、不进主对比。
- 两包（及须分列的历史军团）分开，不默认合并；付费桶排除 Organic/Untracked；比率先 SUM 后除；全渠道与付费桶都要出。
- 双源同口径格子先对齐再比；DataLens 须显式 `--max-rows`；有截断必须重拉后再比。
- 因主切两段不等长，必须同时出自然月趋势与等长三段；末段 2026-09-01～2026-11-24 为 85 天，不要挪到 8 月拉齐。
- 理论清单在 STATUS 标注至少：1、2、5、7、13、16、17（未用条写明原因）。

### 可选改进项
- 调整历史若源不支持（如 Facebook 规则史、Google 30 天回溯限制、军团 Google 客户未命中），写缺口即可，不必另开系统翻账。
- 设置字段能取到什么算什么，取不到的组合标缺口，不猜。

### 谁能决定
- 口径、包体、切点沿用已冻结 SCOPE；若必须解冻、改数值或改交接日，停并写 ASK，报派活岗转 Jarvis，不得自改。浩洋若改交接日再重切。
- 本包只供 UA 引用事实，不上传 AdClaw、不回填飞书、不写 leader 评语。判断留给 UA。

## 浩洋最新原话（仍生效）
- 判断项目回本看全渠道合计 ROI+倍率；比较渠道/素材投放效果看付费桶 ROI 及付费桶倍率（2026-10-14）。本包按此口径出数，不再展开回本课堂。
- 往 360 天 ROI 最高的地方加量；不以 D7 等短窗 ROI 单独决定加量；CPE 等后期倍率差的渠道不能因早期 ROI 好看就加量（2026-10-14）。
- 倍率=同批成熟队列 dM/dN ROI（先 SUM 后除）；证据用语：观察到/支持/尚不能判断。
- 本任务为 UA 2026-11-26 转述的取数需求；主切默认 2026-03-01 按 UA 要求（UA 称引浩洋 3 月换人），不是已核实的浩洋当场原话。

## 当前一步与下一步
- 当前：落盘并冻结 SCOPE → 只读拉数（先列有花费包/路由并回填）→ 交叉校对 → 写 5 项事实、STATUS/EXIT。
- 下一步：派活岗抽查 EXIT 后一次把 STATUS 路径和缺口清单回 UA。本步 runner 写完即止，不等岗位轮询。

## 已知软注
- 军团 D360/长窗若走链式倍率，须标明可能偏高。
- 出价/预算/状态日志、Facebook 规则史、Google 回溯窗口、军团 Google 客户可能取不到，允许只写缺口。
- 近队列可能尚无成熟 D30/D360，样本不足写尚不能判断。
- hop=1，stage=`s1_readonly_pull`，EXIT=`EXIT_s1.json`。沙盒若用 danger-full-access，只为只读调用需出网的 adclaw-cli / datalens，禁止改投放。

## 截止时间
- 2026-11-26 11:30 Asia/Shanghai。临近截止未齐事实项：写清已完成与缺口，EXIT 不得 PASS，不续旧会话。本阶段收口不得短于自 HEADER_OK 起约 1.5 小时；若 HEADER_OK 过晚导致 11:30 不足 1.5 小时，runner 将截止延至 HEADER_OK+150 分钟。

## 只读范围
只读 AGENTS §6 + 上列规则 SHA + 本 BRIEF + SCOPE.md + 理论清单 + analysis_rules + TRIAL；SQL 模板可参照本目录 `templates/round1/` 与 `templates/multiplier_trend_20261022/` 及上一包 raw 的查询形状，不读其结果数字当事实。不读 TASK 历史。
