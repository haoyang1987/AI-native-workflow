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
├── AdClaw：登录、受管 Skill、只读数据能力
└── Ignis：登录、平台 Skill 与素材生成能力
```

Codex 是调度层，不是事实源。AdClaw 提供市场、素材与投放证据；Ignis 提供素材制作和平台 Agent 能力；人负责项目映射、创意判断、版权/品牌 QC、预算及所有外部写操作门禁。

任务与分支一一对应：总控任务维护 `main`，三个项目任务分别维护 K1、K2、neo。共享能力通过 `main` 的提交下发；项目事实不通过对话记忆或分支互相复制。

素材身份链路为：

```text
direction_id → concept_id → asset_id
                              ├─ generation_id / Ignis IDs
                              ├─ file_id（可多文件）
                              └─ 人工选择与 QC → material_id
                                                     ├─ 投放对象
                                                     ├─ 指标结果
                                                     └─ 标签级复盘
```

`material_id` 是正式编号后的跨系统聚合键，不在素材生成阶段虚构。项目分支之间不自动同步运行数据。共享规则的升级路径是：项目运行证据 → 项目内复盘 → 总控任务登记 `LEARNING-CANDIDATES` → 人工确认 → 晋升到共享基线。

详细的任务职责、记忆分层与同步协议见 [任务与记忆契约](task-contract.md)。
