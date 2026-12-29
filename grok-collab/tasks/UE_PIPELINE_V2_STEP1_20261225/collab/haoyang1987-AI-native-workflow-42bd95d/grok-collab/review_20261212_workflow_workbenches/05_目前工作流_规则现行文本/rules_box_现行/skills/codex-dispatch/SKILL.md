---
name: codex-dispatch
description: Grok 岗位把任何执行活（改包、Blender、出图、探针、批量导出）交给公司 PC / Mac 上的 Codex 时用：选档、上锁、写 BRIEF、runner 跑、收结果。完成与否只认 EXIT 机器门（EXIT 写证据路径+SHA、runner 校验、父端只抽查）；满载同档重试，满 6 轮换机。
metadata:
  risk: high
  pilot: "2026-10-30"
  owner: Jarvis
---
# Codex 派活（试点 v0.1，2026-10-30 落笔）
> 规则依据：AGENTS §6.1 第 1–9 条与「分层规则文件」、§6.2、§6.3 C14/C16/C19、§4.2。
> 归纳自：PC runner 进度文件、KOA_18149U01 r2.1 STATUS（会话分段）、各卡「满载每 600s 重试」记录。
> 试点补充：计划→任务模板（浩洋 10-30 22:33 试点）；原「两阶段审查」与「新鲜证据 checklist」已合并为步骤 7 的 EXIT 机器门（2026-11-04 23:19｜浩洋批门禁精简②）。
> 占位符：`<编号>` `<阶段>` `<会话id>` `<runner目录>` `<EXIT文件>` `<档位>`。

## 谁做
- 步骤 1–7：Grok 岗位选档/上锁/写 BRIEF/启 runner/收结果；公司 PC/Mac Codex 执行 BRIEF 范围内活；长活由 runner 写结果再唤醒（§6.1 第 1 条）。
- 步骤 0：派活岗自填计划。步骤 7 EXIT 机器门：Codex 写证据路径+SHA，runner 校验，父端（Jarvis 或岗位收口）只抽查，不逐条勾选；不以 agent「success」当 PASS（2026-11-04 23:19｜浩洋批门禁精简②）。
- 报 Jarvis：Grok 岗位一次报（§6.1 第 5 条），不在 Grok 上逐个核文件。

## 0. 计划→任务模板（可挂 BRIEF / 本 skill 步骤）
多阶段（改 / 出包 / 自检分开）、或多目录产物、或本轮同时动锁+BRIEF+runner+下游门时启用；单阶段小修可省略长表，但仍须写清停止条件。
每个可独立验收的子任务写清（可嵌 BRIEF「当前一步」或 STATUS 开头）：
- **文件/产物**：将读改路径与预期产出（如 STATUS、`<EXIT文件>`、进度文件、下游包/灰模路径）。
- **owner**：Grok 派活岗 / Codex 父会话 / runner / Jarvis。
- **输入**：BRIEF 固定栏目与冻结项；上一步 EXIT/证据路径；所用流程 skill 名。
- **输出**：本步产物路径与拟写 STATUS / BRIEF 三栏字段。
- **通过条件**：与下列步骤「通过」对齐的可核对条目（档位、锁、HEADER、EXIT、中文 UTF-8）。
- **失败/停止条件**：有锁且进程活不得开第二份；BRIEF 缺栏先停请 Jarvis 修；满载不降级、满 6 轮换机同档（§6.2）；长时间无 EXIT 不偷偷重启；EXIT FAIL 不交下游门。
- **验证命令/动作**：本步自证（核会话头模型=`<档位>`、回读 STATUS 中文）；证据路径+SHA 写进 `<EXIT文件>`（步骤 7）。

## 步骤
### 1. 选档（§6.1 第 3 条）
> 2026-11-18 浩洋定：Codex 仅选 6.2 astra / 6.2 sol；新启动会话生效，不中断在跑会话。实际模型标识以目标机可用清单为准，HEADER 必须核实，不猜标识或静默回退旧型号。本表与 §6.1 第 3 条冲突时以 AGENTS 为准。能用现成脚本完成的，不另开模型会话（见 `../../TRIAL_20261118.md`）。

| 活 | 档 |
|---|---|
| 规划方案、视觉判断门、原因不明的返工、修穿墙等要重新设计的 | 6.2 astra ultra |
| 其余需要 astra 的 | 6.2 astra max |
| 核 SHA、截图、自测、按清单小修、同 brief 重渲、参数改动 | 6.2 sol max |
- 速度：priority 一律不开，只用 default（2026-10-30 18:01 浩洋定）。
- 拿不准归哪档 → 报 Jarvis 定，写进 BRIEF。

### 2. 查锁、上锁（§6.1 第 4 条）
- 动作：看 `/workspace/tasks/<编号>/RUNNING.lock`（以及 PC 上 runner 的 wrapper PID 是否还活）。
- 通过：无锁 → 写 `RUNNING.lock`：`<会话id>`、开始时间（Asia/Shanghai）、`<阶段>`、执行机、`hop`、`state: running`（§6.1 第 4、8 条）。
- 锁格式（2026-11-04 Jarvis 定，AGENTS.md §0）：新开锁状态键一律写 `state`，不再写 `status`；必须带 PID 与心跳时间。旧锁不回补，读取时兼容 status/state，缺心跳按锁文件修改时间判。
- 失败：有锁且进程活 → 不开第二份，等结果；锁在但进程已死 → 锁 90 分钟无心跳（2026-10-30 18:01 浩洋定） → 记一行到 STATUS 后清锁重开（README §9-7）；锁 `state: waiting_ask` → 在等浩洋回答，不接管、不重开（§6.1 第 4 条）。

### 3. 备 BRIEF / prompt
- 输入：Jarvis 写好的 BRIEF（固定栏目见 §6.1「分层规则文件」）。BRIEF 必须写本阶段截止时间（Asia/Shanghai）；未写则按 §6.1 第 2 条约 1.5 小时，自 HEADER_OK 起算。
- 动作：本次 prompt 只写一个阶段（改 / 出包 / 自检 分开，§6.1 第 2 条）；附产物清单、STATUS 路径、`<EXIT文件>` 名；写明「只读 AGENTS §6 + 项目规则 + BRIEF + 本流程 skill，不读 TASK 历史（除 BRIEF 指定节）」；写明禁改项（CONFIG 锁、母版不回写、不覆盖旧包）与「不得真实上传/提交/发布」（C14）；写明本次 `hop`，超过 3 层不派（§6.1 第 8 条）；外部资料只给 `raw/` 路径、条数、SHA，不贴原文（§6.1 第 9 条）。
- 通过：prompt 不超出 BRIEF 范围。
- 失败：BRIEF 缺栏或与 TASK 冲突 → 先请 Jarvis 修 BRIEF（以 TASK 为准）。

### 4. runner 启动
- 动作：preflight：核 CONFIG/底座 SHA、记脚本 SHA、旧 EXIT 改名 `prev_`；启动后核会话头（模型 = `<档位>`、推理强度）。长活（Blender 渲染、截图、打包、bot 跑局）由 runner 一次跑完写结果文件，再唤醒 Codex（§6.1 第 1 条）。
- 通过：HEADER 核对通过；进度文件写清工程目录、runner 目录、PID、怎么重启。
- runner 退出时检查：最后输出里有 ask 块 → 另存 `ASK_<阶段>.json`，锁改 `state: waiting_ask`，按 §6.1 第 7 条送达；这种情况不算失败，不触发满载重试。
- 失败：满载 → 同档每 10 分钟重试，不降级（§6.2）；满 6 轮（约 1 小时）仍未起 → 一对一报 Jarvis，换另一台机同档继续，不再空等（旧机 runner 停掉、`RUNNING.lock` 改写新执行机，同一任务仍只跑一份）（2026-11-04 23:19｜浩洋批门禁精简③）；Blender 不改手工自跑（C16）。

### 5. 等待（不轮询）
- 动作：Codex 不在会话里 wait/sleep；Grok 岗位不反复追问进度（§6.1 第 1、5 条）。**禁止**为查 EXIT、ASK 或进度而建周期性例程（例如每 15/20 分钟一次）；已有的立即暂停或删除。等待只靠 runner 通知，或派活时建的**一个**截止一次性例程（时刻=BRIEF 截止时间，未写则自 HEADER_OK 起约 1.5 小时）。到点后不续期、不改成轮询，例程自删。
- 通知通道（2026-12-03 已验通，§6.1 第 5 条）：主路径是 runner 写出并校验完 EXIT 或 ASK 后，立刻调用本机 `~/.config/codex-dispatch/notify_exit.py`（Windows 为 `%USERPROFILE%\.config\codex-dispatch\notify_exit.py`）POST 一次，叫醒 Jarvis 收口。载荷只含任务编号、EXIT 或 ASK 路径、结果、派活岗位名，不附正文、不含凭据。密钥和 webhook URL 只放在执行机本地配置目录，不写入仓库、规则层、任务卡或聊天。通知失败时在 STATUS 记「通知失败、改走截止兜底」，不把通知失败当成产物失败，也不重试成轮询。
- 失败：到点仍无 EXIT → 一对一报 Jarvis「超时未见 EXIT」；不偷偷重启、不把兜底改成轮询。`RUNNING.lock` 90 分钟无心跳仍是接管规则，不是让岗位轮询心跳。

### 6. 会话分段
- 动作：单会话约 1.5 小时或约 150 次调用就收尾：更新 BRIEF「当前一步/下一步/软注」，开新会话接（§6.1 第 2 条），不续旧长会话。
- 通过：新会话只靠 BRIEF 能接上。

### 7. 收结果、解锁、报一次（EXIT 机器门）
- 动作：Codex 收尾时在 `<EXIT文件>` 写 `result`（PASS | FAIL）、`session`（`<会话id>`）、`stage`（`<阶段>`），以及 `evidence` 列表，每项 `{"check":"检查名","path":"证据文件路径","sha256":"全长"}`；本阶段每个 PASS 都要有一项（C9）。runner 校验完 EXIT（或写出 ASK）后必须立刻调用本机 `notify_exit.py` 通知一次（§6.1 第 5 条）；载荷只含任务编号、EXIT 或 ASK 路径、结果、派活岗位名，不附正文、不含凭据。通知失败则在 STATUS 记一笔并改走截止兜底，不阻塞已写出的 EXIT，不轮询重试。runner 超时或退出前必须先写 EXIT，不得只杀进程不留旗。
- runner 退出前校验 `evidence`：文件都在、SHA256 重算一致、修改时间晚于本会话开始（旧 `prev_` 不算）、产物路径/SHA 与 STATUS 所列一致；本轮有未结 ASK 时不得写 PASS。任一不符 → runner 把 EXIT 改写为 FAIL，写明哪一项没过。
- 父端只抽查：读 EXIT 结果，任抽 1 项证据核路径与 SHA，回读 STATUS 中文 UTF-8（C19）；不做规格/质量两轮审查，不逐条勾选；删 `RUNNING.lock`；Grok 岗位一次报 Jarvis（§6.1 第 5 条），报文挂 `<EXIT文件>` 路径。（2026-11-04 23:19｜浩洋批门禁精简②）
- 通过：runner 校验后 EXIT = PASS 且抽查无误 → 进对应流程下一步（出包 / 灰模交付等）。
- 失败：EXIT FAIL（含证据校验没过）或抽查对不上 → **不得向 Jarvis 宣称完成**；按 FAIL 项开下一会话修，不交下游门。
