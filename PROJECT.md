# K2 项目上下文

- `project_key`: `K2`
- `branch`: `project/K2`
- `adclaw_project`: `null`
- `adclaw_mapping_status`: `partially_mapped_not_registered`
- `business_scope_rule`: `verified K2 scope required`
- `data_routes`: `authorized DataLens/K2 single source; AdClaw gamecode=k2 blocked; KOA semantics controlled by ownership`
- `status`: `adclaw_data_query_blocked_registration_pending`
- `shared_baseline_commit`: `a6eeed7ca0195197a80159872513ba65a81618e0`

## 任务职责

- 本项目固定由 K2 独立项目任务处理。
- 只写 K2 的 `PROJECT.md` 与 `runs/`；共享能力由“通用工作流优化”任务在 `main` 维护并下发。
- 每次运行记录 `shared_baseline_commit`；跨项目建议写入本次运行的 `personal-feedback.md`，不直接修改共享策略。

## 隔离规则

- 本分支只承载 K2 的项目事实、Ignis Session、运行记录和结论。
- K2 当前没有独立 AdClaw 项目注册；不得把 K2 别名为 `koa`，不得通过 `koa` 查询 `gamecode=k2`。
- 只有服务确认素材属于 K2 时，才可受控复用 KOA 素材语义能力；不得把 KOA 全量语义结果当成 K2。
- 当前项目数据使用已授权的 DataLens/K2 数据源并明确标记为单源；等待中台注册后再恢复 DataLens × AdClaw 双路复核。
- 每次运行使用一个显式 Ignis Session，记录 Session/Turn/File/Canvas ID，不记录临时授权链接。
- 所有可能计费的生成和外部写操作都需要当次人工批准。

## 当前项目事实

- 2026-09-02 用户确认并由 AdClaw v1.0.1 交接包复核：K2/LOB 暂无独立 AdClaw 项目注册，已知数据 `gamecode=k2`。
- AdClaw 项目数据查询保持阻断；素材语义复用必须逐素材或逐集合核验 K2 归属。
- 除上述路由边界外，其他项目事实仍保持未知，等待具体运行补充。
