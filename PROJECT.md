# neo 项目上下文

- `project_key`: `neo`
- `branch`: `project/neo`
- `adclaw_project`: `null`
- `status`: `mapping_required`
- `shared_baseline_commit`: `e3b902c94035cfa3a034a17f3010108e83b1cba4`

## 任务职责

- 本项目固定由 neo 独立项目任务处理。
- 只写 neo 的 `PROJECT.md` 与 `runs/`；共享能力由“通用工作流优化”任务在 `main` 维护并下发。
- 每次运行记录 `shared_baseline_commit`；跨项目建议写入本次运行的 `personal-feedback.md`，不直接修改共享策略。

## 隔离规则

- 本分支只承载 neo 的项目事实、Ignis Session、运行记录和结论。
- 首次需要项目数据时，通过 `adclaw-game-basic-info` 查看已登记项目，并由用户确认映射；不得猜测。
- 每次运行使用一个显式 Ignis Session，记录 Session/Turn/File/Canvas ID，不记录临时授权链接。
- 所有可能计费的生成和外部写操作都需要当次人工批准。

## 当前项目事实

尚未录入。未知项保持未知，等待首次运行由人工补充。
