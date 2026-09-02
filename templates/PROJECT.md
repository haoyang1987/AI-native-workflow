# 项目上下文

- `project_key`: `REPLACE_ME`
- `branch`: `project/REPLACE_ME`
- `adclaw_project`: `null`
- `adclaw_mapping_status`: `mapping_required`
- `business_scope_rule`: `required_each_run`
- `data_routes`: `unresolved`
- `status`: `mapping_required`

## 任务职责

- 使用与 `project_key` 对应的独立 Codex 项目任务。
- 只写本项目的 `PROJECT.md` 与 `runs/`；共享 Skill、模板和个人规则由“通用工作流优化”任务在 `main` 维护。
- 每次运行记录 `shared_baseline_commit`，项目反馈按 `docs/task-contract.md` 回流。

## 隔离规则

- 本分支只承载当前项目的事实、Session、运行记录和结论。
- 项目路由按 `docs/project-routing.md` 解析；`adclaw_project` 未映射或数据路由被阻断时，只能做不依赖项目身份的准备。
- 一次运行使用一个显式 Ignis Session；所有 Session/Turn/File/Canvas ID 写入对应 `runs/<run-id>/run.md`。
- 外部写操作和可能计费的生成在每次执行前取得人工批准。

## 当前项目事实

首次运行时由人工补充；未知项保留为未知，不用推断填充。
