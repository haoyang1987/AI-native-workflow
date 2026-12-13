# 环境架构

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

Jarvis 协调全局，Codex 组织本任务执行。任务状态以盒子主本和执行证据为准。项目范围由分支、PROJECT 和路由契约共同确定。只下发已授权的能力版本，不交叉复制项目事实。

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
