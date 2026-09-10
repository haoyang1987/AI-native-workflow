# AI Native Workflow

两个账号使用 GitHub 交接时，先读 [轻量同步说明](docs/github-sync.md)。当前采用按需检查、拉取和审阅后推送，不自动同步账号凭据、原生对话或 Taskboard 数据库。

个人素材学习闭环仓库。它不提供统一前端，而是让 Codex 调度 DataLens、AdClaw、Ignis 与人工审核，完成：

`市场证据 → 标签级方向 → 概念 → 素材 → 测试计划 → 结果 → 洞察 → 下一轮`

素材编号采用过渡映射：`concept_id → asset_id / generation_id / provider_file_ref → file_id → material_number / material_id`。编号前保留素材草稿和提供方引用，人工选择与质检后再接入自动叫号；`material_number` 是作品容器，获得编号后以具体变体的 `material_id` 串联文件、投放、指标与复盘。

## 分支模型

| 分支 | 用途 | 上下文 |
|---|---|---|
| `main` | 共享 Skill、方法、模板与个人稳定规则 | 不承载项目运行 |
| `project/K1` | K1 独立运行记录 | 只使用 K1 的 `PROJECT.md` 与 `runs/` |
| `project/K2` | K2 独立运行记录 | 只使用 K2 的 `PROJECT.md` 与 `runs/` |
| `project/neo` | neo 独立运行记录 | 只使用 neo 的 `PROJECT.md` 与 `runs/` |

三个项目分支共享本机已登录的 DataLens / AdClaw / Ignis CLI 能力与仓库内 Skill，但不共享项目事实、Session、素材记录或实验结论。项目分支需要共享能力更新时，从 `main` 合并；项目经验只有经过人工确认后才回灌到 `main` 的 `personal/`。

## 任务模型

- “通用工作流优化”是总控任务，负责 `main` 与共享基线。
- K1、K2、neo 各有独立项目任务，只处理对应分支中的业务内容。
- Codex 对话之间不依赖隐式记忆共享；能力下发和经验回流遵循 [任务与记忆契约](docs/task-contract.md)。
- Taskboard、Codex、Obsidian、飞书与 GitHub 的最小分流、状态投影和人工审核遵循 [协作试运行协议](docs/collaboration-pilot.md)。Taskboard 只管理 AI 工作状态和任务绑定，不替代项目事实源。
- 本机运行 `codex-taskboard` 打开桌面启动器；首次显示左侧入口需要完全退出普通 Codex，再由 Codex Taskboard App 重新启动。

## 开始一次运行

1. 在目标项目分支开启独立 Codex 任务。
2. 让 Codex 运行“个人素材学习闭环”，并说明本轮目标。
3. 先按 [项目与数据路由](docs/project-routing.md) 冻结 `business_scope`：K1 选 Global、军团包、PC 或其他明确范围；K2 和 neo 遵守各自阻断条件。
4. Codex 从 `templates/run/` 初始化 `runs/<run-id>/`，先形成证据与测试计划，再在人工门禁后进行素材制作或外部写操作。
5. 将真实结果、失败与主观反馈写回该次运行；可复用规律先作为候选，不自动升级为长期规则。

数据分析在权限和口径允许时使用 DataLens 与 AdClaw 独立取数交叉校验，不预设任一结果为真值。凭据只保存在各 CLI 的用户级安全配置中，不进入 Git。详见 [安全与边界](docs/security-and-boundaries.md)。
