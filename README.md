# AI Native Workflow

以 AI 为核心的游戏买量素材工作流。

- **K1**（老项目，中世纪写实）：持续找能跑赢主力素材的新机会。
- **K2、K3**（新项目）：找用户群够大、吸量够强的素材方向。K3 在验证移动堡垒玩法。

两条制作线：网页试玩录屏（Mac）和 UE（公司 PC）。每周一抓上周测试数据，选方向，制作，质检，浩洋提交叫号，UA 上线。日常统筹由 Grok Bot 负责，重活交 Codex，Opus 不定期评审。

## 从哪里开始

所有 AI 先读 [`AGENTS.md`](AGENTS.md)，里面按角色列了接着读什么。术语见 [`CONTEXT.md`](CONTEXT.md)。

| 想知道 | 看 |
|---|---|
| 工作流怎么跑 | [业务工作流](docs/workflow.md) |
| 谁在哪台机器做什么 | [角色与终端](docs/orchestration/roles.md) |
| 每周具体做什么 | [每周操作](docs/orchestration/weekly-runbook.md) |
| Grok 怎么接手 | [接手说明](docs/orchestration/grok-handoff.md) |
| 两条制作线 | [网页试玩录屏线](docs/lines/web-playable.md) · [UE 线](docs/lines/ue.md) |
| 素材模板怎么做、参数怎么预批 | [素材模板规范](docs/lines/templates.md) · [外部经验与渠道规格](docs/reference/template-practices.md) |
| 数据怎么抓、编号怎么对 | [每周抓数](docs/data/weekly-pull.md) · [编号匹配](docs/data/material-matching.md) · [项目路由](docs/data/projects.md) |
| 用了哪些 AI 能力、怎么接新的 | [能力登记表与接入](docs/orchestration/capabilities.md) |
| 专题研究计划 | [入口兴趣到长期价值](docs/research/entry-to-value.md) |
| 不定期评审 | [评审](docs/orchestration/review.md) |
| 工具的已知问题 | [待办](docs/backlog.md) |
| 为什么这样设计 | [`docs/adr/`](docs/adr/) |

## 目录

```text
AGENTS.md        所有 AI 共用的硬规则
CONTEXT.md       术语
docs/            工作流、线路、数据、统筹、研究计划、参考资料、决定记录
templates/       创意单、台账、周报、能力卡、项目事实
.agents/skills/  Codex 用的技能
personal/        浩洋确认过的长期偏好和候选
material-templates/  两条线的素材模板（web/、ue/）
packages/        制作和质检工具
examples/        试玩样例
integrations/    同步、发布、执行器
playable_reference_workflow/  竞品试玩和视频的拆解方法
```

项目分支 `project/K1`、`project/K2`、`project/K3` 放各项目的事实、台账、创意单、抓数记录和周报。2026-12-22 之前的历史材料见[归档](docs/archive.md)。

## 测试

从仓库根目录运行 `npm test`。它会依次执行 `node --test`、Python 单测和 Markdown 相对链接检查。Python 单测需要 `fastjsonschema`；`packages/factoryctl/nodes/test_gate.py` 还需要 Pillow。
