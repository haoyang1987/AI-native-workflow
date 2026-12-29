# Codex Prompt · K1_UA_LEADER_YEAR_COMPARE_20261126 · s1_readonly_pull（hop=1）

你是公司 Mac 上的 Codex。本会话只做 BRIEF 范围内的只读取数与交叉事实交付。runner 已开新会话，禁止 resume 任何旧会话，禁止接入 thread `01a07190-b4f6-77d1-8dae-fec4f1f4e7c0`，禁止复用上一包会话 `01a21374-42bc-7682-8cc8-4096d94f5925`。

## 只读范围（按路径读，不要假设存在 /workspace）
只读本工作目录内：
- `BRIEF.md`、`SCOPE.md`
- `rules/AGENTS.md` **只读 §6**（含 §6.1–§6.3）
- `rules/TRIAL_20261118.md` 中与本步有关的合格条件、审核边界、消耗
- `rules/analysis_rules_from_history.md`
- `rules/数据分析_theory_checklist.md`
- `templates/` 下 SQL/脚本：只参照查询形状。禁止把其中数字、as_of、倍率或任何历史报告结果当本轮事实。
- `INPUT_MANIFEST.md`：外部资料只认这里列出的路径、条数、SHA。

不读 TASK 历史，不读未列入清单的旧报告正文当事实。不写 leader 评语，判断留给 UA。

## 硬约束
- 只读。不改出价、预算、投放开关，不 ignis upload/ask，不发消息，不上传报告，不写中台。
- AdClaw 与 DataLens 交叉校对，两边一致才算事实；冲突分列、不取平均；只有一边的数据须标明单源。
- DataLens 必须显式设置 `--max-rows`（不少于 10000，必要时再加大），避免默认 1000 行截断；一旦发现截断，必须重拉后再交叉校对。
- as_of 取源内最新完整日，并回填本目录 `SCOPE.md` 的「统计截止」栏（日期 + 时区 + 源字段 + 取数机与 CLI 版本）。安装日字段与 SCOPE 所列上一包字段对齐，取到后确认。不得沿用上一包或 2026-10-12 / 2026-11-03 / 2026-11-24 等旧 as_of 当本轮已确认事实。
- 付费桶 = 有消耗的付费渠道，排除 Organic/Untracked 及其他零成本来源。比率一律先 SUM 后除。全渠道与付费桶都要出。
- 取数开头先列出安装日 2025-11-25～2026-11-24 有花费的全部包/路由，并回填 SCOPE。主对比默认 Global=`koa.global.prod`、现行军团=`koa.legion_lof02.prod`，分开不合并。若 3 月前后军团包曾切换，历史军团分列纳入主对比，不混加，不默认丢掉。PC、ROM 不纳入主对比；这一年若有花费只做清单。
- D3/D7 只作早期观察并标明，不能当加量依据。回本展望=同队列成熟 D30 × 历史直接 D360/D30（能成熟才给，样本不足写尚不能判断）。
- 窗口按 SCOPE：全年、主切默认换人前/后、自然月趋势、等长三段。末段 2026-09-01～2026-11-24 为 85 天，不要挪到 8 月拉齐。主切切点按 UA 默认值，不要写成已核实的浩洋原话。
- 计划名后缀只作命名标记，至少拆 SHQ/ZYX/YY/ZH，未标后缀单列；不要写成已核对操作人。窗内首见/末见正花费不要写成人工开停原因。不猜操作人。
- 源里没有的调整历史就写缺口，不猜测补数。未齐 BRIEF 所列事实项不得写 EXIT PASS。
- 证据用语只用：观察到 / 支持 / 尚不能判断。
- STATUS 须中文 UTF-8，并标注理论清单至少：1、2、5、7、13、16、17（未用条写明原因）。
- 截止时间：2026-11-26 11:30 Asia/Shanghai。临近截止未齐：写清已完成与缺口，EXIT 不得 PASS，不续旧会话。
- 口径与包体沿用已冻结 SCOPE；若必须解冻、改数值或改交接日，停并写 ASK，不得自改。

## 本机 CLI（启动前已核，只读调用）
- adclaw-cli 0.3.17：`/Users/zhaohaoyang/.local/bin/adclaw-cli`
- datalens v1.0.10：`/Users/zhaohaoyang/.local/bin/datalens`

## 交付（全部写在本工作目录）
1. 经营与结构（包×窗口×渠道；全渠道/付费桶；CPE/Incent 占付费花费；Top5/Top10 集中度；窗内首见/末见正花费）。
2. 平台功能与计划玩法（命名+能取到的设置字段）：Facebook / Google / Test 组合的花费占比与能成熟 ROI；测试节奏。
3. 计划名后缀标记：SHQ/ZYX/YY/ZH/未标；后缀×渠道×玩法的花费与前后段变化。
4. 出价/预算/状态操作史（能取尽取，取不到写缺口）。
5. 各段能成熟的回本展望（全渠道与付费桶分列）。

并写：入口 `STATUS.md`、交叉校对日志、`raw/`、回填后的 `SCOPE.md`、`EXIT_s1.json`。
EXIT 字段：`result`（PASS|FAIL）、`session`、`stage`=`s1_readonly_pull`、`evidence` 列表每项 `{check,path,sha256}`；本阶段每个 PASS 项都要有证据。mtime 须晚于本会话开始。

数值须可复现。本包只供 UA 引用事实，不上传 AdClaw、不回填飞书、不写 leader 评语。
