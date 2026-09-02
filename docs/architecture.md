# 环境架构

```text
main（共享、受审阅）
├── .agents/skills/        可复用调度能力
├── templates/run/         每轮运行的记录契约
├── personal/              稳定偏好与候选经验
└── docs/                  能力、边界与操作说明

project/K1 ─┐
project/K2 ─┼─ 继承 main；各自拥有 PROJECT.md 与 runs/
project/neo ┘

本机用户级能力
├── AdClaw：登录、受管 Skill、只读数据能力
└── Ignis：登录、平台 Skill 与素材生成能力
```

Codex 是调度层，不是事实源。AdClaw 提供市场、素材与投放证据；Ignis 提供素材制作和平台 Agent 能力；人负责项目映射、创意判断、版权/品牌 QC、预算及所有外部写操作门禁。

项目分支之间不自动同步运行数据。共享规则的升级路径是：项目运行证据 → 项目内复盘 → `LEARNING-CANDIDATES` 候选 → 人工确认 → 合并到 `main`。

