---
name: codex-dispatch
description: Grok 岗位把任何执行活（改包、Blender、出图、探针、批量导出）交给公司 PC / Mac 上的 Codex 时用：选档、上锁、写 BRIEF、runner 跑、收结果。高风险或多文件（如多阶段改包+自测、多目录产物）时，先规格对照再质量审查；无本轮 EXIT/STATUS 新鲜证据不得向 Jarvis 宣称完成。
metadata:
  risk: high
  pilot: "2026-10-30"
  owner: Jarvis
---
# Codex 派活（试点 v0.1，2026-10-30 落笔）
> 规则依据：AGENTS §6.1 第 1–9 条与「分层规则文件」、§6.2、§6.3 C14/C16/C19、§4.2。
> 归纳自：PC runner 进度文件、KOA_18149U01 r2.1 STATUS（会话分段）、各卡「满载每 600s 重试」记录。
> 试点补充：计划→任务模板、两阶段审查、完成前新鲜证据门（浩洋 22:33：仅本高风险 skill 试点，不升全局规则）。
> 占位符：`<编号>` `<阶段>` `<会话id>` `<runner目录>` `<EXIT文件>` `<档位>`。

## 谁做
- 步骤 1–7：Grok 岗位选档/上锁/写 BRIEF/启 runner/收结果；公司 PC/Mac Codex 执行 BRIEF 范围内活；长活由 runner 写结果再唤醒（§6.1 第 1 条）。
- 步骤 0 / 两阶段审查 / 新鲜证据：派活岗自填计划与清单；父端（Jarvis 或岗位收口）核证 diff/STATUS/EXIT/证据，不以 agent「success」当 PASS。
- 报 Jarvis：Grok 岗位一次报（§6.1 第 5 条），不在 Grok 上逐个核文件。

## 0. 计划→任务模板（可挂 BRIEF / 本 skill 步骤）
多阶段（改 / 出包 / 自检分开）、或多目录产物、或本轮同时动锁+BRIEF+runner+下游门时启用；单阶段小修可省略长表，但仍须写清停止条件。
每个可独立验收的子任务写清（可嵌 BRIEF「当前一步」或 STATUS 开头）：
- **文件/产物**：将读改路径与预期产出（如 STATUS、`<EXIT文件>`、进度文件、下游包/灰模路径）。
- **owner**：Grok 派活岗 / Codex 父会话 / runner / Jarvis。
- **输入**：BRIEF 固定栏目与冻结项；上一步 EXIT/证据路径；所用流程 skill 名。
- **输出**：本步产物路径与拟写 STATUS / BRIEF 三栏字段。
- **通过条件**：与下列步骤「通过」对齐的可核对条目（档位、锁、HEADER、EXIT、中文 UTF-8）。
- **失败/停止条件**：有锁且进程活不得开第二份；BRIEF 缺栏先停请 Jarvis 修；满载不降级；长时间无 EXIT 不偷偷重启；EXIT FAIL 不交下游门。
- **验证命令/动作**：本步自证（读 EXIT、回读 STATUS 中文、核会话头模型=`<档位>`）；完成后留下输出路径。

## 步骤
### 1. 选档（§6.1 第 3 条）
| 活 | 档 |
|---|---|
| 规划方案、视觉判断门、原因不明的返工、修穿墙等要重新设计的 | astra ultra |
| 其余需要 astra 的 | astra max |
| 核 SHA、截图、自测、按清单小修、同 brief 重渲、参数改动 | 6.1 sol max 或 6.1 terra max |
- 速度：priority 一律不开，只用 default（2026-10-30 18:01 浩洋定）。
- 拿不准归哪档 → 报 Jarvis 定，写进 BRIEF。

### 2. 查锁、上锁（§6.1 第 4 条）
- 动作：看 `/workspace/tasks/<编号>/RUNNING.lock`（以及 PC 上 runner 的 wrapper PID 是否还活）。
- 通过：无锁 → 写 `RUNNING.lock`：`<会话id>`、开始时间（Asia/Shanghai）、`<阶段>`、执行机、`hop`、`state: running`（§6.1 第 4、8 条）。
- 失败：有锁且进程活 → 不开第二份，等结果；锁在但进程已死 → 锁 90 分钟无心跳（2026-10-30 18:01 浩洋定） → 记一行到 STATUS 后清锁重开（README §9-7）；锁 `state: waiting_ask` → 在等浩洋回答，不接管、不重开（§6.1 第 4 条）。

### 3. 备 BRIEF / prompt
- 输入：Jarvis 写好的 BRIEF（固定栏目见 §6.1「分层规则文件」）。
- 动作：本次 prompt 只写一个阶段（改 / 出包 / 自检 分开，§6.1 第 2 条）；附产物清单、STATUS 路径、`<EXIT文件>` 名；写明「只读 AGENTS §6 + 项目规则 + BRIEF + 本流程 skill，不读 TASK 历史（除 BRIEF 指定节）」；写明禁改项（CONFIG 锁、母版不回写、不覆盖旧包）与「不得真实上传/提交/发布」（C14）；写明本次 `hop`，超过 3 层不派（§6.1 第 8 条）；外部资料只给 `raw/` 路径、条数、SHA，不贴原文（§6.1 第 9 条）。
- 通过：prompt 不超出 BRIEF 范围。
- 失败：BRIEF 缺栏或与 TASK 冲突 → 先请 Jarvis 修 BRIEF（以 TASK 为准）。

### 4. runner 启动
- 动作：preflight：核 CONFIG/底座 SHA、记脚本 SHA、旧 EXIT 改名 `prev_`；启动后核会话头（模型 = `<档位>`、推理强度）。长活（Blender 渲染、截图、打包、bot 跑局）由 runner 一次跑完写结果文件，再唤醒 Codex（§6.1 第 1 条）。
- 通过：HEADER 核对通过；进度文件写清工程目录、runner 目录、PID、怎么重启。
- runner 退出时检查：最后输出里有 ask 块 → 另存 `ASK_<阶段>.json`，锁改 `state: waiting_ask`，按 §6.1 第 7 条送达；这种情况不算失败，不触发满载重试。
- 失败：满载 → 同档每 10 分钟重试，不降级（§6.2）；Blender 不改手工自跑（C16）。

### 5. 等待（不轮询）
- 动作：Codex 不在会话里 wait/sleep；Grok 岗位不反复追问进度（§6.1 第 1、5 条），等 EXIT 或 ASK 唤醒。
- 失败：长时间无 EXIT → 看 runner 日志判断卡死，再报 Jarvis；不偷偷重启。

### 6. 会话分段
- 动作：单会话约 1.5 小时或约 150 次调用就收尾：更新 BRIEF「当前一步/下一步/软注」，开新会话接（§6.1 第 2 条），不续旧长会话。
- 通过：新会话只靠 BRIEF 能接上。

### 6b. 两阶段审查（高风险 / 多文件时必做）
适用：多阶段改包+自测、多目录产物、本轮同时动锁与 BRIEF 与下游交付门。单阶段核 SHA/截图小修可跳过长审查，但仍受步骤 7 新鲜证据门约束。
父端只读：本轮 BRIEF、任务计划表、diff（若有脚本/配置变更）、STATUS 草稿、`<EXIT文件>`、证据路径。不把执行岗口头「过了」或 agent「success」当 PASS。
1. **规格对照（spec）**：步骤 1–6 的「通过」是否逐条有对应证据；档位=会话头；锁与阶段一致；prompt 未越 BRIEF；不读 TASK 历史（除指定节）；priority 未开；EXIT 文件名与 BRIEF 一致；`hop` 没超 3、没被改小；prompt 和 BRIEF 里没有外部原文；ask 只用在 §6.1 第 7 条列的必须浩洋批范围内。
2. **质量（quality）**：会话是否按阶段切开（未把改/出包/自检糊成一轮）；runner 是否代替轮询；分段后 BRIEF 三栏能否独立接上；已知问题是否按事实/假设/待验证分开（C8）；不得真实上传/发布（C14）。
- 通过：两阶段均有父端核对记录（可写在 STATUS「审查」栏或报 Jarvis 正文）。
- 失败：缺项回对应步骤；不得向 Jarvis 宣称本轮派活完成。

### 7. 收结果、解锁、报一次 + 完成前新鲜证据门
- 动作：读 `<EXIT文件>` 与 STATUS（只读需要的部分，大文件不整份读，§6.1）；核 STATUS 为中文 UTF-8（C19）；删 `RUNNING.lock`；Grok 岗位一次报 Jarvis（§6.1 第 5 条）。
- **新鲜证据 checklist（向 Jarvis 宣称完成前必须全勾）**：
  1. 能指出本轮实际读到的 EXIT / STATUS / 进度文件路径（非「上次做过」）。
  2. 证据针对的是**当前会话与当前产物**（会话 id、阶段、产物路径与 BRIEF/STATUS 一致；旧 `prev_` EXIT 不算）。
  3. 已读 EXIT 结果与 STATUS 关键段，不只看成功字样或 agent 自报。
  4. EXIT 为预期 PASS（或 FAIL 已按项开下一会话，不假装完成）；STATUS 中文 UTF-8 回读无 `?`。
  5. 报 Jarvis 的每个 PASS 都挂**本轮**证据路径（C9）；旧日志、局部抽查、口头「过了」**不算**。
  6. 本轮所有 ASK 都已有回答并写进 BRIEF，或已明确作废；有未结案的 ASK 时，不得宣称完成。
- 通过：checklist 全勾且 EXIT PASS + STATUS 证据齐 → 进对应流程下一步（出包 / 灰模交付等）。
- 失败：缺任一项 → **不得向 Jarvis 宣称完成**；EXIT FAIL → 按 FAIL 项开下一会话修，不交下游门。
