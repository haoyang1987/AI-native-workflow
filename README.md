# AI Native Workflow

两个账号使用 GitHub 交接时，先读 [轻量同步说明](docs/github-sync.md)。当前采用按需检查、拉取和审阅后推送，不自动同步账号凭据、原生对话或 Taskboard 数据库。

个人素材学习闭环仓库。Codex 调度 DataLens、AdClaw、Ignis 与人工审核，Taskboard 提供任务入口与进度视图，完成：

`市场证据 → 标签级方向 → 概念 → 素材 → 测试计划 → 结果 → 洞察 → 下一轮`

素材编号采用过渡映射：`concept_id → asset_id / generation_id / provider_file_ref → file_id → material_number / material_id`。编号前保留素材草稿和提供方引用，人工选择与质检后再接入自动叫号；`material_number` 是作品容器，获得编号后以具体变体的 `material_id` 串联文件、投放、指标与复盘。

## 分支模型

| 分支 | 用途 | 上下文 |
|---|---|---|
| `main` | 共享 Skill、方法、模板与个人稳定规则 | 不承载项目运行 |
| `project/K1` | K1 独立运行记录 | 只使用 K1 的 `PROJECT.md` 与 `runs/` |
| `project/K2` | K2 独立运行记录 | 只使用 K2 的 `PROJECT.md` 与 `runs/` |
| `project/neo` | neo 独立运行记录 | 只使用 neo 的 `PROJECT.md` 与 `runs/` |

三个项目分支复用已获授权的 CLI 能力与仓库内 Skill，但不共享项目事实、Session、素材记录或实验结论。共享能力更新按 [任务与记忆契约](docs/task-contract.md) 显式下发，不把 `main` 整体合并进正在工作的项目；项目经验只有经过人工确认后才回灌到 `main` 的 `personal/`。

## 任务模型

- Taskboard 的通用工作流、K1、K2、neo 是四个项目层上下文；每一件具体工作单独建立议题。
- 工作可从 Taskboard 拖入“等待认领”，也可在对应项目会话首行输入 `派发任务` 直接建卡并开始；普通聊天不进入面板。
- “通用工作流优化”是通用项目默认 Codex 任务，负责 `main` 与共享基线；K1、K2、neo 各复用一个默认 Codex 项目任务，只处理对应分支中的业务内容。
- Codex 对话之间不依赖隐式记忆共享；能力下发和经验回流遵循 [任务与记忆契约](docs/task-contract.md)。
- Taskboard 的对象关系、自动认领和状态流转见 [Taskboard 推荐工作流](docs/taskboard-workflow.md)；Taskboard、Codex、Obsidian、飞书与 GitHub 的分流和事实源边界遵循 [协作试运行协议](docs/collaboration-pilot.md)。
- 日常使用已配置的「AI 工作台 Taskboard」受控入口；当前安装与回退依据见 [兼容版上线记录](docs/rollouts/2026-09-12-taskboard-compat5-production.md)，不要把历史首次安装步骤当成每次使用都要重启 Codex。

## 仓库与进展入口

- [三引擎架构主本](docs/architecture/tri-engine-grokbot-gemini-codex.md) · [100× 蓝图](docs/architecture/2026-12-08-first-principles-100x-blueprint.md) · [Phase 0 实测与后续门槛](docs/plans/2026-12-08-phase0-to-3-roadmap.md)
- 本仓库：共享工作流、项目契约、Skill、模板和经过审阅的文本记录。
- [AI-codex-taskboard](https://github.com/haoyang1987/AI-codex-taskboard)：独立私有看板软件仓库；候选分支和预览不等于已上线版本。
- [Skill 卡片预览](docs/rollouts/2026-09-12-skill-catalog-cards.md)：类型分组、卡片与详情已完成预览，未作为生产版本启用。
- Obsidian「个人工作台 → AI工作流专项规划和推进」：当前结论、项目进展、议题与规则单向镜像；每周五 22:30 复盘。

## 开始一次运行

1. 在目标项目分支开启独立 Codex 任务。
2. 让 Codex 运行“个人素材学习闭环”，并说明本轮目标。
3. 先按 [项目与数据路由](docs/project-routing.md) 冻结 `business_scope`：K1 选 Global、军团包、PC 或其他明确范围；K2 和 neo 遵守各自阻断条件。
4. Codex 从 `templates/run/` 初始化 `runs/<run-id>/`，先形成证据与测试计划，再在人工门禁后进行素材制作或外部写操作。
5. 将真实结果、失败与主观反馈写回该次运行；可复用规律先作为候选，不自动升级为长期规则。

数据分析在权限和口径允许时使用 DataLens 与 AdClaw 独立取数交叉校验，不预设任一结果为真值。凭据只保存在各 CLI 的用户级安全配置中，不进入 Git。详见 [安全与边界](docs/security-and-boundaries.md)。

K1/K2 使用 Sozai 素材助手时，先按 [Sozai 接入契约](docs/sozai-integration.md) 冻结项目身份、四维标签、参考资产与外部写操作门禁；当前完整 Sozai Web 链路尚未作为 Ignis CLI Skill 暴露，不把网页能力误报为 Codex 已可自动调用。
