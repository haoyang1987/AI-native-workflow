# AI 事项分流

- `intake_id`:
- `received_at`:
- `source_system`:
- `source_title`:
- `source_url`:
- `source_of_truth`:
- `project_scope`: `shared | K1 | K2 | neo | AI发行工作台 | other`
- `needs_ai_continuous_work`: `yes | no`
- `taskboard_project_id`:
- `taskboard_issue_id`:
- `target_existing_task`:
- `codex_thread_id`:
- `codex_project_id`:
- `codex_project_kind`: `local | remote | null`
- `codex_host_id`:
- `workspace_path`:
- `github_branch`:
- `task_open_phrase`:
- `new_task_required`: `yes | no`
- `new_task_reason`: `new_project | different_branch | independent_parallel | null`
- `status`: `backlog`
- `review_date`:
- `owner`:

## 派发回执

- `dispatched_at`:
- `dispatch_result`: `accepted | rejected | not-sent`
- `target_status_after_dispatch`: `todo | in_progress | blocked | null`
- `receipt_verified_at`:

## 目标


## 完成标准


## 必要上下文与正式来源


## 人工门禁

- 外部写入：`not-authorized`
- 通知或审批：`not-authorized`
- 费用或付费能力：`not-authorized`
- 投放或发布：`not-authorized`

## 分流结论

只记录一个结论：留在来源系统、复用已有 Taskboard Issue/Codex 任务，或以明确理由创建新 Issue/任务。不得把本机文件路径或 `thread_id` 猜测为可点击的 Codex 深链；进入 Taskboard 的事项必须保存完整绑定。
