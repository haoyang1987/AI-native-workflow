# Taskboard × Codex × Obsidian × 飞书 × GitHub 协作试运行

## 试运行身份

- 状态：`active-pilot`
- 开始：`2026-09-02`
- 首次复盘：`2026-09-09`
- 决策复盘：`2026-09-16`
- 可选延长：仅当第 14 天仍有可验证问题时延长到 `2026-09-30`

目标是在不做全量同步的前提下，让需要 AI 推进的事项可分流、可追踪、可人工审核，并保持唯一事实源。Taskboard 只管理 AI 工作的业务状态与任务绑定，不承载项目正式事实。

## 差距审计

| 能力 | 现有机制 | 差距 | 本次处理 |
|---|---|---|---|
| 项目隔离 | `main / K1 / K2 / neo`、独立任务与分支已存在 | 跨系统事项进入哪个任务没有统一判定 | 增加任务分流规则 |
| 正式事实 | 项目分支、飞书和业务系统已有边界 | Obsidian 摘要与正式事实容易混淆 | 增加事实源表与来源身份字段 |
| 状态可见 | Codex 有运行状态，飞书有组织状态 | 缺少 AI 工作的统一业务状态 | Taskboard 维护 AI 工作状态，Obsidian 只做摘要投影 |
| 人工门禁 | 外部写入和项目运行已有门禁 | 收件、审核与完成缺少统一节点 | 增加六阶段闭环和审核点 |
| 复盘 | 项目运行有 `personal-feedback.md` | 协作机制本身没有指标 | 增加第 7/14 天复盘模板 |
| 自动化 | Codex、飞书、Obsidian 各自可扩展 | 当前没有证明全量同步值得维护 | 试点保持人工触发和轻量投影 |

## 唯一事实源

| 信息类别 | 唯一事实源 | 其他系统保存什么 |
|---|---|---|
| AI 对话、执行过程、即时输出 | 对应 Codex 任务 | Taskboard 保存完整任务绑定；Obsidian 只保存摘要和入口说明 |
| AI 工作状态、优先级、负责人、Codex 绑定 | 本机 Taskboard | Codex 运行态和 Obsidian 投影不得覆盖它 |
| 组织负责人、截止时间、提醒、审批、完成状态 | 飞书原事项 | Obsidian 保存摘要和原始 URL；Codex 只在需要 AI 工作时接收 |
| 稳定规则、Skill、模板、契约 | GitHub `main` | Obsidian 保存说明和仓库路径 |
| 项目事实、素材、运行证据 | 对应项目分支和原业务系统 | Obsidian 保存项目摘要、branch/run_id 和正式来源 |
| 个人知识关系与复盘摘要 | Obsidian | 不反向覆盖 Taskboard 或上述事实源 |

## 最小闭环

1. **收件。** 事项可从用户对话、飞书、Obsidian 收件箱或项目现场进入；先保留原始来源身份。
2. **分流。** 只有需要 AI 分析、生产或连续推进的事项进入 Taskboard/Codex。提醒、审批、组织负责人跟进和纯人工待办留在飞书；知识摘要和关系整理留在 Obsidian。
3. **路由与认领。** 先确定通用工作流、K1、K2 或 neo 项目，再复用同项目、同分支、同长期上下文的 Codex 任务。任务面板入口是把议题拖入 `todo`（等待认领），由调度器在 5 分钟内认领；项目会话入口是让首个非空行使用 `派发任务`，由当前会话在对应项目创建或复用议题并直接认领。两种入口都记录 Issue 标识、完整绑定、分支、派发时间和接收结果；普通聊天不入板。新项目、不同分支或必须独立并行时才创建新 Codex 任务。
4. **执行与回写。** Codex 在绑定任务和分支工作；项目事实仍写入 `PROJECT.md` / `runs/` 或原业务系统。只有在读取实际状态或收到明确完成回执后，才更新 Taskboard；Obsidian 只在需要时刷新摘要投影。
5. **审核。** AI 达到完成标准后进入 `in_review`；用户验证结论、资产、费用、权限和外部写入结果后才能进入 `done`。
6. **复盘。** 第 7 天做运行检查，第 14 天决定保留、调整、延长或停止；稳定规则才进入 GitHub，共享规律仍按学习候选流程晋升。

## Codex 分流判定

按顺序回答：

1. 是否需要 AI 产生可验证输出或连续推进？否：保留在飞书或 Obsidian。
2. 是否属于 K1、K2、neo 或共享工作流？是：在对应 Taskboard 项目创建或复用具体议题；AI 发行工作台优化作为共享项目中的具体议题保留。
3. 是否需要不同 Git 分支、全新项目上下文或独立并行？是：创建新任务并记录新 `thread_id`。
4. 是否只有一次查询、解释或短回复？是：在当前相关任务完成，不创建长期入口。

进入 Codex 前使用 `templates/collaboration-intake.md` 冻结目标、完成标准、事实源和人工门禁。创建新任务本身不代表完成，也不自动授权外部写操作。

## 业务状态映射

| 统一状态 | 含义 | Taskboard | Codex | Obsidian / 飞书 |
|---|---|---|---|---|
| `backlog` | 尚未批准进入执行 | 候选或长期入口 | 可已有绑定任务，但不启动工作 | 只做摘要；组织事项仍由飞书管理 |
| `todo` | 用户已确认开始，等待自动认领 | 等待认领 | 调度到议题自身或所属项目默认绑定任务 | 投影为可执行 |
| `in_progress` | AI 或人工正在推进 | 当前业务状态 | 任务运行或已有连续上下文 | 投影为执行中 |
| `blocked` | 等待用户、外部输入或阻塞解除 | 记录阻塞与下一步 | 任务说明阻塞 | 飞书继续承担提醒和负责人跟进 |
| `in_review` | AI 输出完成，等待人工验收 | 待验收 | 任务给出可审阅结果 | 如需审批，在飞书完成 |
| `done` | 用户已接受，事实源已更新 | 仅在明确验收后设置 | 任务可保留或归档 | 投影为完成 |
| `canceled` | 明确不再继续 | 记录停止原因 | 不再推进 | 依组织规则关闭或保留 |

Taskboard 的 Issue 状态是 AI 工作业务状态；Codex 的 `active`、`idle`、`notLoaded` 只是运行状态。归档是可见性操作，不代替 `done` 或 `canceled`。Obsidian 只在人工或明确同步动作后更新投影。

## 来源身份契约

每个进入 AI 驾驶舱的事项至少保存：

- `source_system`：`codex`、`feishu`、`github`、`obsidian`、`business-system` 或 `manual`；
- `source_url`：存在稳定 URL 时填写，不生成猜测链接；
- `source_of_truth`：权威文档、项目分支、飞书事项或业务系统；
- `taskboard_project_id`、`taskboard_issue_id`：进入 Taskboard 后填写；
- `codex_thread_id`：仅在绑定 Codex 任务后填写；
- `github_branch`、`run_id`：适用时填写；
- `status`、`next_action`、`review_date`、`owner`；
- `updated`：最后一次人工核对日期。

Obsidian 不复制会议原文、项目证据、素材、Token、临时授权链接或完整 Codex 对话。

## 入口与跳转契约

- Taskboard Issue 以 `project_id + issue_identifier` 作为面板身份，并保存完整 Codex 绑定：`thread_id`、Codex project identity、host 与 workspace path。只有完整绑定才能作为跳转依据。
- 本地面板通过 `codex-taskboard` 打开桌面启动器；专用 Codex 实例可显示左侧 Taskboard 入口，普通 Codex 则只能使用原生浏览面板。不把动态 `localhost` 地址当作需要用户点击的长期链接。
- Obsidian 不拼接猜测的 `codex://` 深链。Taskboard 不可用时，每个长期 AI 事项仍保留 `task_open_phrase` 作为人工导航后备。
- Obsidian 笔记使用 vault 内部 Wikilink 导航；从 Codex 回复直接指向 iCloud vault 的本机绝对路径不作为长期入口。需要打开时由 Obsidian CLI 按 vault 名和相对路径执行。
- GitHub URL 只代表远端正式来源。打开失败时先核对分支是否已推送、仓库权限和浏览器登录；本机阅读优先让 Codex 打开当前 checkout 中的对应文件。
- `source_url` 只填写已验证的稳定 URL；`thread_id`、文件路径和打开口令分别存放，不混成一个字段。

## 派发回执与状态回写

进入 Codex 的事项至少留下两类轻量记录：

1. **派发回执：** `intake_id`、Taskboard Issue、目标任务名、完整绑定、分支、派发时间、接收结果和当时业务状态。
2. **状态回写：** 旧状态、新状态、核对时间、下一步、正式来源是否已更新、是否需要人工审核，以及阻塞或失败说明。

使用 `templates/collaboration-intake.md` 记录派发回执，使用 `templates/collaboration-status-update.md` 记录状态回写。Codex 的运行态不能替代 Taskboard 业务状态；没有实际回执时不自动把事项标为 `in_progress` 或 `done`。

## 人工审核点

- 从 `backlog` 进入 `todo`：用户拖入“等待认领”本身就是开始授权，不再另行确认。
- 会话首行触发 `派发任务`：当前会话成功创建或复用议题并保存完整绑定后，可直接进入 `in_progress`，不重复等待调度。
- 创建新 Codex 任务：确认需要新的项目/分支/并行上下文。
- 从 `in_progress` 进入 `in_review`：Codex 必须提供完成标准与验证证据。
- 从 `in_review` 进入 `done`：用户确认结果及正式事实源已经更新。
- 通知、审批、付费、生成、投放、发布、删除和外部写入：执行前取得当次授权。
- 自动认领只授权启动议题已写明的工作；若议题没有明确外部动作的对象、范围和本次执行要求，仍在外部动作前停下等待确认。
- 将试点经验写入稳定规则：按学习候选与人工晋升流程处理。

## 复盘指标

第 7 天和第 14 天只统计本试点产生的事项：

1. `codex_intake_count`：进入 Codex 的事项数。
2. `existing_task_reuse_rate`：进入 Codex 的事项中，复用已有任务的比例。
3. `new_task_justification_rate`：新建任务中，记录了新项目/分支/并行理由的比例。
4. `source_identity_complete_rate`：来源系统、事实源和稳定身份字段完整的比例。
5. `review_backlog_over_3d`：进入 `in_review` 超过 3 天仍未处理的数量。
6. `status_drift_count`：Obsidian 投影与 Taskboard/正式事实源状态不一致的次数。
7. `duplicate_fact_count`：同一正式事实被维护在多个系统并发生冲突的次数。
8. `external_gate_violation_count`：未获当次确认就执行外部写入的次数，目标必须为 0。
9. `dispatch_receipt_complete_rate`：进入 Codex 的事项中，目标任务、`thread_id`、分支、时间和接收结果完整的比例。
10. `navigation_success_rate`：抽查长期入口时，能在 2 分钟内打开正确 Codex 任务、Obsidian 页面或本机正式文件的比例。

每次复盘还记录一个主观指标：找到“当前状态、下一步和正式来源”是否能在 2 分钟内完成。

## 第 14 天决策

- **保留：** 来源完整率高、状态漂移低、长期入口更容易找到，且没有新增明显维护负担。
- **调整：** 只修正被真实使用证明有问题的字段、视图或步骤。
- **延长：** 样本不足但流程可用时延长到 28 天，不增加自动化范围。
- **停止：** Obsidian 成为重复事实源、维护成本高于检索收益，或长期入口仍无实际使用。
- **扩展 Taskboard：** 只有本地试点反复证明任务查找、绑定和审核有效，且确有多人共享需求时，才评估云端或局域网模式。

## 当前实现边界

- 已实现：GitHub 协作协议和模板；Obsidian 轻量摘要；通用工作流、K1、K2、neo 四个 Taskboard 项目；各项目 README 保存默认 Codex 任务、host、workspace 与分支/worktree 路由；macOS 桌面启动器；每 5 分钟跨四个项目检查 `todo` 的自动认领调度；会话首行 `派发任务` 的建卡并直接认领契约。
- 尚未验证：会话派发的第一次真实业务触发、连续 7/14 天真实使用、飞书提醒与状态回写、入口成功率的连续统计。
- 本试点不做：历史会话批量迁移、飞书全量导入、系统间自动双向同步、Taskboard 云端或局域网共享、为无项目绑定议题自动创建替代 Codex 任务。
