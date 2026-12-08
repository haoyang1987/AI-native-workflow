# 环境架构

2026-12-08 批准的[三引擎架构主本](architecture/tri-engine-grokbot-gemini-codex.md)定义 Grok Bot、Gemini 与 Codex 的分工。[迁移路线图](plans/2026-12-08-phase0-to-3-roadmap.md)记录已验收的本机变更与现网切流条件。以下为现行工作区和数据路由。

```text
main（共享、受审阅）
├── .agents/skills/        可复用调度能力
├── templates/run/         每轮运行的记录契约
├── personal/              稳定偏好与候选经验
└── docs/                  能力、边界、任务与操作说明

project/K1 ─┐
project/K2 ─┼─ 继承 main；各自拥有 PROJECT.md 与 runs/
project/neo ┘

本机用户级能力
├── DataLens：登录、完整数据分析 CLI、直接语义与只读 SQL
├── AdClaw：登录、受管 Skill、项目/素材/投放专项数据能力
└── Ignis：登录、平台 Skill 与素材生成能力
```

Codex 是调度层，不是事实源。DataLens 提供完整数据分析、业务语义与直接 SQL 路径；AdClaw 提供项目、市场、素材与投放专项证据；Ignis 提供素材制作和平台 Agent 能力；人负责项目映射、创意判断、版权/品牌 QC、预算及所有外部写操作门禁。

数据分析默认采用可审计的双路复核：先冻结 `project_key`、`business_scope`、日期、时区、归因窗口、成熟队列、维度和指标定义，再分别调用 DataLens 与 AdClaw。双方一致部分登记为交叉支持；单侧结果保留来源；冲突进入口径排查，不取平均，也不把任一工具自动视为真值。项目级路由见 [项目与数据路由](project-routing.md)。

Taskboard 项目与分支一一对应：通用工作流项目的默认 Codex 任务维护 `main`，K1、K2、neo 项目的默认 Codex 任务分别维护对应项目分支。每件实际工作是项目内议题，不再用父议题模拟项目。共享能力通过 `main` 的提交下发；项目事实不通过对话记忆或分支互相复制。

素材身份链路为：

```text
direction_id → concept_id → asset_id
                              ├─ generation_id
                              ├─ provider_file_ref（Ignis 等）
                              └─ 人工选择与 QC → file_id + checksum
                                                     ↓ 自动叫号
                                          material_number（作品）
                                                     ↓
                                          material_id（可投放变体）
                                                     ├─ 多个文件角色/编码
                                                     ├─ 投放对象与指标
                                                     └─ 标签级复盘
```

Ignis `file_id` 等提供方句柄在跨系统账本中记录为 `provider_file_ref`，不直接冒充企业稳定 `file_id`。`material_id` 是正式编号后的可投放变体主键，不在素材生成阶段虚构。项目分支之间不自动同步运行数据。共享规则的升级路径是：项目运行证据 → 项目内复盘 → 总控任务登记 `LEARNING-CANDIDATES` → 人工确认 → 晋升到共享基线。

详细的任务职责、记忆分层与同步协议见 [任务与记忆契约](task-contract.md)。
