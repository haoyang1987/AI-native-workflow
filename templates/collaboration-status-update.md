# AI 事项状态回写

- `intake_id`:
- `taskboard_project_id`:
- `taskboard_issue_id`:
- `codex_task_title`:
- `codex_thread_id`:
- `github_branch`:
- `previous_status`:
- `new_status`: `backlog | todo | in_progress | blocked | in_review | done | canceled`
- `verified_at`:
- `verified_from`: `taskboard | codex-task | project-branch | feishu | business-system | user-confirmation`
- `source_of_truth_updated`: `yes | no | not-applicable`
- `human_review_required`: `yes | no`
- `next_action`:
- `blocker_or_failure`:

## 回写规则

- 只根据实际任务回执、正式来源或用户确认更新业务状态。
- Taskboard 是 AI 工作业务状态源；`active`、`idle`、`notLoaded` 只是 Codex 运行状态，不直接映射为业务状态。
- 没有人工验收时，AI 产出最多进入 `in_review`，不得自动进入 `done`。
- 回写失败或来源冲突时保留旧状态并记录原因，不静默覆盖。
