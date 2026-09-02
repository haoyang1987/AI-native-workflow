# neo 项目上下文

- `project_key`: `neo`
- `branch`: `project/neo`
- `adclaw_project`: `null`
- `adclaw_mapping_status`: `unmapped`
- `business_scope_rule`: `unresolved`
- `data_routes`: `project-dependent AdClaw calls blocked`
- `status`: `mapping_required`
- `shared_baseline_commit`: `d7008cbc6dab2cfba3bc94915cf1b78dbbc44ae2`

## 任务职责

- 本项目固定由 neo 独立项目任务处理。
- 只写 neo 的 `PROJECT.md` 与 `runs/`；共享能力由“通用工作流优化”任务在 `main` 维护并下发。
- 每次运行记录 `shared_baseline_commit`；跨项目建议写入本次运行的 `personal-feedback.md`，不直接修改共享策略。

## 隔离规则

- 本分支只承载 neo 的项目事实、Ignis Session、运行记录和结论。
- neo 尚未映射；所有依赖项目身份的 AdClaw 调用保持阻断，等待正式项目注册、数据范围与权限确认。
- 不继承 K1/K2 的项目映射、业务范围、标签、阈值或数据结论。
- 每次运行使用一个显式 Ignis Session，记录 Session/Turn/File/Canvas ID，不记录临时授权链接。
- 所有可能计费的生成和外部写操作都需要当次人工批准。

## 当前项目事实

- 2026-09-02 用户确认并由 AdClaw v1.0.1 交接包复核：neo 尚未映射。
- 其他项目事实仍保持未知，等待项目发现与具体运行补充。
