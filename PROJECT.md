# K2 项目上下文

- `project_key`: `K2`
- `branch`: `project/K2`
- `adclaw_project`: `null`
- `adclaw_mapping_status`: `usable_confirmed_20261222`
- `business_scope_rule`: `verified K2 scope required`
- `data_routes`: `AdClaw for weekly pulls (confirmed 2026-12-22); DataLens for scale-up cross-check`
- `status`: `active_weekly_loop`
- `project_discovery_status`: `interview_in_progress`
- `shared_baseline_commit`: `95bebb6`

## 任务职责

- 本项目固定由 K2 独立项目任务处理。
- 只写 K2 的 `PROJECT.md` 与 `runs/`；共享能力由“通用工作流优化”任务在 `main` 维护并下发。
- 合并 `main` 后更新 `shared_baseline_commit`；跨项目建议写进 `main` 的 `personal/LEARNING-CANDIDATES.md` 候选，不直接修改共享策略。
- 记录方式按 `main` 的 `workflow/data/projects.md`：`ledger.csv`、`cards/`、`pulls/<YYYY-Www>/`、`weekly/<YYYY-Www>.md`；`runs/` 只读追溯。

## 隔离规则

- 本分支只承载 K2 的项目事实、Ignis Session、运行记录和结论。
- 2026-12-22 浩洋确认：K2 现在可以用 AdClaw 抓数。项目标识以 `adclaw-game-basic-info` 实时解析为准；仍不得把 K2 别名为 `koa`，不得通过 `koa` 查询 K2 数据。
- 只有服务确认素材属于 K2 时，才可受控复用 KOA 素材语义能力；不得把 KOA 全量语义结果当成 K2。
- 每周抓数用 AdClaw 单源；决定放量时，条件允许再用 DataLens 同口径复核。
- 每次运行使用一个显式 Ignis Session，记录 Session/Turn/File/Canvas ID，不记录临时授权链接。
- 所有可能计费的生成和外部写操作都需要当次人工批准。

## 当前项目事实

- 2026-09-02 用户确认并由 AdClaw v1.0.1 交接包复核：K2/LOB 暂无独立 AdClaw 项目注册，已知数据 `gamecode=k2`。
- ~~AdClaw 项目数据查询保持阻断~~（2026-12-22 由浩洋确认取代：AdClaw 已可抓 K2 数据）；素材语义复用必须逐素材或逐集合核验 K2 归属。

### 产品身份与目标

- 2026-09-02 用户访谈确认：K2 本质是 KOA2，是 KOA 项目组的新孵化项目，内部简称 K2。
- 目标玩家同时覆盖核心 SLG + RPG 用户，以及休闲 RPG / 模拟类用户。
- 核心循环是通过休闲 RPG / 搜打撤战斗关卡收集物资，升级英雄和基地，并在大地图上组成联盟对抗敌人。
- 核心乐趣由三部分组成：RPG 关卡战斗体验、英雄与建筑数值成长的成就感、SLG 社交对抗。
- 长期产品目标是以前期更轻度的 RPG 和休闲战斗体验获客，通过英雄成长与基地成长把玩家承接到大地图社交 SLG 框架，形成长期 SLG 用户和长线稳定运营。
- 当前已有相对明确方向；版本阶段正在验证 D7 LTV 增长倍率等核心数据，同时探索素材与题材包装方式，以寻找更大的放量空间。
- 未来 1–3 个月的首要目标是找到具有获客优势的素材方向和包装方向，同时调优游戏体验与核心产品数据。

### 历史方向的当前关系

- “现代战争 + 骷髅末日”是当前项目希望继续用于素材探索的题材包装方向，不等同于全部正式 Canon 已完成。
- “Team RPG + 泛 4X”是素材表达与产品承接思路的核心探索课题。
- `K2-Blender` 话题当前暂时废弃；除非用户重新确认，不得把旧 Blender 管线作为后续默认执行入口。
- 正式 Canon、当前可复用资产与授权、具体包体和数据口径等其余事实仍等待后续访谈或可验证来源补充。
