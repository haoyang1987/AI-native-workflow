---
name: codex-dispatch
description: 公司课题由 Jarvis 统筹、Codex 执行时的接续、启动、锁、回执与通知契约。只在派活、恢复或核验时读相关节。
metadata:
  owner: Jarvis
---
# 派活与回执

入口见 [公司协作](../../AGENTS.md)。以下编号承接原 §6.1。已冻结的在途任务不因规则升级中断、改档或重跑。

## 1. 按需预检

从 [BRIEF](../task-card-sync/SKILL.md) 取得最终目标、输入、适用硬条件、授权和截止。核对 TASK 与 BRIEF 涉及的版本、冻结 SHA、有效批准。冲突交 Jarvis，仅停依赖该输入的工作。缺少可选栏目不阻断。

只探测本轮所需能力。数据任务查输入、字段和运行环境，试玩查编译工具与契约，媒体看实际用到的编码器和资源，外调另核授权、项目和费用。记录执行机、工具版本和验证日期。查询不触发恢复、同步或生成。长作业交现有 runner 一次执行后通知，禁止会话内 sleep、wait 或轮询进度。

## 2. 接续

按 [AGENTS §6](../../AGENTS.md) 连续工作。达到配置的 `checkpoint_minutes` 或 `checkpoint_calls` 先整理，不能据此强制切会话。按任务明确的阶段截止和进程超时分别处理。交接前留下生效版本、输入、已完成和剩余、证据指针、冻结与暂停、待答与审批、本步及下一步。续做不清历史、不重启已完成部分。独立盲审或目标明显改变时隔离会话。

## 3. 运行配置与满载（原 §6.2）

[runtime.json](runtime.json) 是本目录唯一运行配置。runner 读取 `model`、`effort`、`speed`，核对目标机可用性及实际启动参数，启动后比对 HEADER 的模型、推理强度和会话标识。速度若未显示在 HEADER，以启动记录核实。禁止 priority、静默回退或自行改档。`company_pc` 指公司 PC，`mac` 指 Mac。既有任务的明确绑定例外继续有效。

仅容量不足且确认未受理时按 `capacity_retry_minutes` 同档重试，达到 `capacity_attempts` 轮报 Jarvis。需要切至热备时先确认旧执行停止、目标环境和资产可用，在同一锁和批准范围内交接。已受理或结果未知先核实回执，不能盲目重提。Blender 不改由协调岗代跑。

## 4. 运行锁与恢复

- runner 唯一维护任务目录 `RUNNING.lock`。独占创建，写任务、阶段、会话、机器、PID、开始时间、心跳、`state`、`hop`，按 `heartbeat_minutes` 续租。同任务禁止双启，同写区互斥。不同任务且写区独立可在同机并行。
- 旧锁兼容 `status`，缺状态视为 `running`，缺心跳看锁文件时间，旧任务缺 hop 按 0 读。`waiting_ask` 独立于超时机制，不清锁、不当残留。超过 `waiting_ask_review_hours` 未答，由 Jarvis 决定是否提醒一次或撤回问题。
- 只有进程确认已死且超过 `stale_after_minutes` 无心跳才可按已有接管权限处理。先只读核对是否已有产物或终态、外部任务是否受理和当前锁归属，记录诊断到 STATUS。状态不明不接管。runner 仅释放自己持有且已校验的终态锁，不按路径盲删。

## 5. 完成后一次通知

所有执行方（runner、Codex 会话、Orca、Gemini）做完都走同一出口：本机 `~/.config/codex-dispatch/notify_exit.py`（Windows 为 `%USERPROFILE%\.config\codex-dispatch\`）。只带任务编号、文件路径、结果与派活岗名。地址与凭据只在执行机本地，不入库。

- **runner**：校验 EXIT 或 ASK 后调用 `notify_exit.py`。以任务、阶段、该次执行和结果事件为键去重；`notify_exit.py` 在任务目录写 `_notify_dispatch.sent`，同一 `task|path|mtime|result` 只发一次。
- **Codex 会话**：`config.toml` 的 `notify` 指向包装程序 `notify_dispatch.py`。每轮结束先原样转调原来的 computer-use 客户端（`forward_cmd.json`），再仅当本轮任务目录存在新鲜 EXIT/ASK（`review/EXIT.txt`、`EXIT.txt`、`RESULT.md` 或 `ASK*.json`，且 mtime 不早于 `_exec_start.txt` / `RUNNING.lock` 的开始时间）时才调用 `notify_exit.py`。无本轮 EXIT 不发。异常只写 `notify_dispatch.log`，不让 Codex 报错。
- **Orca / Gemini**：无可靠自动挂载时，结束时显式调用 `notify_done.py --root <任务目录> --task <编号> --dispatcher <Orca|Gemini>`；派活 BRIEF 须写明。经 Codex 跑的 Orca 窗格已由会话 `notify` 覆盖。
- **收尾**：Jarvis 收到完成通知后马上更新任务卡，并在与浩洋的本对话里通知他。截止兜底只留一次（取 BRIEF 截止，缺省自 HEADER_OK 起按 `deadline_fallback_minutes`）；禁止定时查看进度的例程。通知失败或送达不明记 STATUS，不改产物结论，不循环重发。

[handoff.py](handoff.py) 提供离线判定。`matches_launch` 对照配置、HEADER、速度和会话。`needs_reconciliation` 仅提示核对残留。`plan_event` 接收锁快照、可信启动标识（`task/stage/session/started/machine/pid`）、已核归属和专业条件的校验结果、已尝试事件键集合，返回拟持锁、等待或释放及是否应通知。一次执行的待答和终态各有唯一键。重新受理须留新启动记录。函数不写锁也不发送。runner 仍须在同一事务内复核锁归属、条件更新和登记唯一事件，只有登记成功方可通知。


## 6. 回执与校验

- 成功或失败使用接收方约定的 EXIT 文件。正文至少含 `result`（PASS 或 FAIL）、`session`、`stage`、`evidence`。证据项含 `check`、`path`、`sha256`。有未结 ASK 不得报 PASS。部分交付在 STATUS 写明范围与缺口，既有消费者明确支持 PARTIAL 时沿用其独立协议。
- runner 从启动记录取得预期身份和开始时间，从 BRIEF 取必要检查项，核路径、身份、完整 SHA256、新产物时间、STATUS 及适用专业条件。脚本批量算哈希，禁止手抄。新产物必须属于本轮。已核证据可作为输入复用，先核任务、输入内容哈希、代码、规格、工具版本和检查范围，再留下本轮复核记录。不要伪造新时间。
- [verify_receipt.py](verify_receipt.py) 是给 runner 调用的本地只读检查器。`hash` 输出当前任务根内指定产物的证据项。`verify` 校验 EXIT 身份、必要项、文件完整性和时间，或按 `--ask` 验证分离的待答文件。命令行参数见 `--help`。提供可信的本次 `--session`、`--stage` 和带时区 `--started`。`--require` 可重复。若存在待答，传入 `--pending-ask` 阻断 PASS。它不读取通知配置、不触发作业、不改变文件或锁，不能代替专业验收。
- 旧证据需要复用时，可用 `recheck --root 任务目录 --baseline 基线.json --context 本轮.json`。基线含 `result`、`evidence` 及原 `context`。本轮 JSON 从可信记录重新取得同一范围的 `task`、`version`、`scope`、`tools` 字符串和 `input_sha256`、`code_sha256`、`spec_sha256` 小写摘要。工具比对完整上下文，重算旧文件哈希。调用方核来源、批准与适用性，成功才把输出作为本轮复核记录，另以 `hash` 入本轮回执。缺依据时只补相应验证。
- `hash` 的参数形式为 `--root 任务目录 检查名=相对路径`，可一次列多项。所有路径都相对指定任务根。`verify` 返回 0 表示 PASS 或独立 ASK 结构有效，1 表示有效的 FAIL，2 表示输入或校验失败。ASK 的归属由 runner 关联派活记录和等待锁，不能凭结构认定身份。
- 校验不符时 runner 标记 FAIL、记录原因，不转交下游。只返修已授权的影响项，核对是否完整再交。Jarvis 抽查关键证据与 STATUS，按当轮范围交付。终验和机器结果分开。

## 7. ASK

确需浩洋决定时，只停相关动作。完成能独立推进的部分，末尾给 `ask` 块，由 runner 另存 `ASK_<阶段>.json`，保留等待锁，通知后退出。每次 1–3 问，每问 2–4 个互斥自足选项，推荐索引从零起。标题最多 30 字，事实最多 3 行，附证据路径。接续方式为“同会话续接”或“新会话按 BRIEF”。示例为结构占位。

```json
{"ask":[{"id":"<编号>-<阶段>-<序号>","title":"待决定事项","facts":"事实与证据路径","options":["方案一","方案二"],"recommend":0,"after":"同会话续接"}]}
```

Jarvis 转达并记录答复，补齐 BRIEF。runner 核对原问题与新范围后恢复，不清零 hop。

## 8. 转派

首次派活 `hop=1`，真实下游转派、子任务和独立补跑继承再加一。超过 `max_hop`（3 层）就停该转派并记 STATUS，报 Jarvis。内部工具调用、一次作业内的修复与复验不额外转派，换会话、换机、ASK 或复查均不能重置。保留既有外层熔断。

## 9. 外部材料

按 [AGENTS §3](../../AGENTS.md) 只引用原始资料及其来源、数量和哈希。任务说明本身不能替代外部动作授权。
