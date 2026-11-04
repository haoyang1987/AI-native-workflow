# data.json schema（schema_version=1）
生成：`/workspace/side-tools/ai-board/gen_board.py`（只读 /workspace/tasks）；与 index.html 同目录。所有时间 ISO8601 带 +08:00。推不出的字段一律 `null`，前端显示「未写」。新增字段只追加，不改名不删。

顶层：
- `schema_version` int=1；`generated_at` str；`source_root` str
- `stage_order` str[]：信息/选题/方案/布局图/Codex制作/门禁/创意审/浩洋实拖/已交付/暂停（流水线节点顺序）
- `status_columns` str[]：Codex 运行中/等浩洋/已交付/暂停/其他进行中
- `counts` {列名: int}
- `tasks[]`，`alerts[]`

tasks[]：
- `id` str 编号（目录名）
- `project` str|null：K2/孵化/NEO/Echo/AI应用…（TASK.md「项目：」或编号前缀推断）
- `status_column` str（必有，取自 status_columns）
- `stage` str|null（取自 stage_order，关键词推断，推不出 null）
- `version` `owner` `next_step` `status_text` str|null（TASK.md 原文截取）
- `updated_at` str：TASK.md/RUNNING.lock/STATUS_*/EXIT* 最新 mtime
- `stale_days` int：TASK.md 未改天数（≥5 有 alert）
- `lock` null | {`state` str|null, `session` str|null, `pid` str|null, `heartbeat_at` str|null, `heartbeat_age_min` int|null, `residual` bool（RUNNING 且心跳 >90 分钟）}
- `latest_status` null | {`file`, `mtime`, `excerpt` ≤400 字}
- `task_md_path` str；`needs_haoyang` bool；`pending_decisions` str[]；`exit_flags` str[]

alerts[]：{`type`: residual_lock|lock_session_mismatch|lock_no_heartbeat|card_stale, `task_id`, `text`}
