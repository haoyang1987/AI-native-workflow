# AI Native Workflow

公司课题从当前目标和验收标准开始。Jarvis 负责全局协调，Codex 主导工程交付，Gemini 负责独立创意和审美判断。公司 PC 主力，Mac 热备。完成凭证触发通知，同一任务只运行一份。

## 从哪里开始

- 日常工作先看 [工作区规则](AGENTS.md)。同一目标在授权内连续推进，只打开本次所需的专业说明。操作与异常处理见 [日常操作](docs/operations.md)。
- 跨岗协作、接续和交付见 [协作与责任](docs/collaboration-pilot.md) 及 [三引擎分工](docs/architecture/tri-engine-grokbot-gemini-codex.md)。旧交接记录只用于追溯。
- `main` 维护共享能力，不承载项目运行。K1、K2、neo 分别在 `project/K1`、`project/K2`、`project/neo` 读自己的 `PROJECT.md` 和 `runs/`。按 [项目路由](docs/project-routing.md) 确定范围，不共享会话、素材或项目结论。
- 修改共享基线后按 [下发契约](docs/task-contract.md#下发契约) 和 [版本交接](docs/github-sync.md) 处理。交接不传凭据、数据库、原生聊天或活动锁。

## 需要时再读

| 任务 | 入口 |
|---|---|
| 选择可用工具与设备 | [能力清单](docs/capability-inventory.md) · [权限边界](docs/security-and-boundaries.md) |
| 批量清单、校验、试玩、视频和数据复核 | [确定性工具](packages/workflow-tools/README.md) · [任务内作业](packages/factoryctl/README.md) |
| 游戏发行、素材分析或市场机会 | [发行判断](docs/publishing-principles.md) · [项目执行](.agents/skills/personal-material-learning-loop/references/project-execution.md) |
| 从创意走到真实效果 | [素材身份](docs/task-contract.md#素材身份契约) · [实验记录](docs/experiment-evidence.md) · [Sozai 接入](docs/sozai-integration.md) |

研究、制作、投放、复盘可分阶段授权。可用结果和待验项分开交付。后续有对应证据时，将失败和反例一并用于下一轮选择。
