# K1 项目上下文

- `project_key`: `K1`
- `branch`: `project/K1`
- `adclaw_project`: `koa`
- `adclaw_mapping_status`: `mapped_scope_required`
- `business_scope_rule`: `required_each_run: Global / current Legion / legacy Legion / PC / explicit other package`
- `data_routes`: `DataLens + AdClaw cross-check when scope and definitions align`
- `status`: `ready_scope_required`
- `shared_baseline_commit`: `95bebb6`

## 任务职责

- 本项目固定由 K1 独立项目任务处理。
- 只写 K1 的 `PROJECT.md` 与 `runs/`；共享能力由“通用工作流优化”任务在 `main` 维护并下发。
- 合并 `main` 后更新 `shared_baseline_commit`；跨项目建议写进 `main` 的 `personal/LEARNING-CANDIDATES.md` 候选，不直接修改共享策略。
- 记录方式按 `main` 的 `workflow/data/projects.md`：`ledger.csv`、`cards/`、`pulls/<YYYY-Www>/`、`weekly/<YYYY-Www>.md`；`runs/` 只读追溯。

## 隔离规则

- 本分支只承载 K1 的项目事实、Ignis Session、运行记录和结论。
- AdClaw 项目固定为 `koa`，但每次项目调用前必须显式冻结 Global、当前军团包、历史军团包、PC 或其他包体；实际身份字段由 `adclaw-game-basic-info` 实时解析，不默认合并。
- DataLens 与 AdClaw 都可回答同一问题时，先对齐业务范围、日期、时区、归因窗口、成熟队列、维度和指标定义，再独立复核；冲突不取平均。
- 每次运行使用一个显式 Ignis Session，记录 Session/Turn/File/Canvas ID，不记录临时授权链接。
- 所有可能计费的生成和外部写操作都需要当次人工批准。

## 当前项目事实

- 2026-09-02 用户确认并由 AdClaw v1.0.1 交接包复核：K1 映射到 AdClaw `koa`。
- 包体和数据范围不设默认值，每次运行在 `business_scope` 中单独确认。
- 2026-12-22 浩洋确认：K1 是老项目，世界观为中世纪写实；目标是在这个框架内持续找能跑赢当前主力素材的新机会。
- 除上述事实外，其他项目事实仍保持未知，等待具体运行补充。

## 测试门槛

用本项目历史数据定。没定之前，周报只排名、不判输赢。

| 指标 | 最低花费或展示 | 赢的线 | 依据 |
|---|---|---|---|
