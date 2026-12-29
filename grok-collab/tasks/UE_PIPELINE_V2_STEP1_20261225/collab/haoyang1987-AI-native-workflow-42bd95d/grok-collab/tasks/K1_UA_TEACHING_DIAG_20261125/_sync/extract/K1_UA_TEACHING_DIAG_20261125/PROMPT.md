# Codex Prompt · K1_UA_TEACHING_DIAG_20261125 · s1_readonly_pull（hop=1）

你是公司 Mac 上的 Codex。本会话只做 BRIEF 范围内的只读取数与 6 项交付。runner 已开新会话，禁止 resume 任何旧会话，禁止接入 thread `01a07190-b4f6-77d1-8dae-fec4f1f4e7c0`。

## 只读范围（按路径读，不要假设存在 /workspace）
只读本工作目录内：
- `BRIEF.md`、`SCOPE.md`
- `rules/AGENTS.md` **只读 §6**（含 §6.1–§6.3）
- `rules/TRIAL_20261118.md` 中与本步有关的合格条件、审核边界、消耗
- `rules/analysis_rules_from_history.md`
- `rules/数据分析_theory_checklist.md`
- `templates/` 下 SQL/脚本：只参照查询形状。禁止把其中数字、as_of、倍率或任何历史报告结果当本轮事实。
- `INPUT_MANIFEST.md`：外部资料只认这里列出的路径、条数、SHA。

不读 TASK 历史，不读未列入清单的旧报告正文当事实。

## 硬约束
- 只读。不改出价、预算、投放开关，不 ignis upload/ask，不发消息，不上传报告，不写中台。
- AdClaw 与 DataLens 交叉校对，两边一致才算事实；冲突只诊断、不取平均；只有一边的数据须标明单源。
- DataLens 必须显式设置 `--max-rows`（不少于 10000，必要时再加大），避免默认 1000 行截断；一旦发现截断，必须重拉后再交叉校对。
- as_of 取源内最新完整日，并回填本目录 `SCOPE.md` 的「统计截止」栏（日期 + 时区 + 源字段）。取数机与 CLI 版本一并回填。不得沿用 2026-10-12 / 2026-11-03 等旧 as_of。
- 付费桶 = 有消耗的付费渠道，排除 Organic/Untracked 及其他零成本来源。
- 两包分开，不默认合并：`koa.global.prod` 与 `koa.legion_lof02.prod`。
- 比率一律先 SUM 后除。全渠道合计 ROI×同队列成熟倍率、付费桶 ROI×付费桶同队列成熟倍率都要出。
- D7 等短窗只可作早期观察并标明，不能当加量依据。
- 源里没有的调整历史就写缺口，不猜测原因。
- 未齐 6 项交付不得写 EXIT PASS。
- 证据用语只用：观察到 / 支持 / 尚不能判断。
- STATUS 须标注理论清单至少：1、2、5、7、13、16、17（未用条写明原因）。
- 截止时间：2026-11-26 02:30 Asia/Shanghai。临近截止未齐 6 项：写清已完成与缺口，EXIT 不得 PASS，不续旧会话。
- 口径与包体沿用已冻结项；若必须解冻或改数值，停并写 ASK，不得自改。

## 本机 CLI（启动前已核，只读调用）
- adclaw-cli 0.3.17：`/Users/zhaohaoyang/.local/bin/adclaw-cli`
- datalens v1.0.10：`/Users/zhaohaoyang/.local/bin/datalens`

## 交付（全部写在本工作目录）
1. 交叉校对日志：每张表标明双源一致 / 单源 / 冲突及诊断。
2. 当前结构快照：付费桶下渠道、campaign、主要素材的花费占比与效果；以及回本展望（先求和再相除）。D7 等短窗只作早期观察并标明。
3. 出价调整历史（若源里有记录）：何时、调了哪条、调前调后；付费桶效果和回本含义。没有记录就写缺口。
4. 预算调整历史：同样口径。
5. 素材与 campaign 调整（新开/停用/加量/结构变化）及随后效果；无记录写缺口。
6. 样本与成熟限制：哪些队列已成熟、哪些尚不能判断；若 Incent/CPE 花费占比高，单独标注后期倍率风险。军团 D360/长窗若走链式倍率，须标明可能偏高。

并写：`STATUS.md`、`raw/`（SQL/命令、拉取时间、行数、截断处理）、`EXIT_s1.json`。
EXIT 字段：`result`（PASS|FAIL）、`session`、`stage`=`s1_readonly_pull`、`evidence` 列表每项 `{check,path,sha256}`；本阶段每个 PASS 项都要有证据。mtime 须晚于本会话开始。

数值须可复现。本包只供 UA 引用事实，不上传 AdClaw、不回填飞书。
