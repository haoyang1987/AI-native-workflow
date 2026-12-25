# 归档

2026-12-22 整理仓库时，以下内容从 `main` 移出。原文完整保存在标签 [`archive/pre-reorg-20261222`](https://github.com/haoyang1987/AI-native-workflow/tree/archive/pre-reorg-20261222)，只用于追溯，不作为现行规则。

| 原位置 | 内容 | 现在看哪里 |
|---|---|---|
| `docs/architecture.md`、`docs/architecture/` | 三引擎架构、100× 蓝图 | [业务工作流](../workflow/README.md)、[角色与终端](../workflow/roles.md) |
| `docs/plans/`、`docs/benchmarks/` | Phase 0–3 路线图和 Phase 1–2 验收记录 | 能力状态见[能力登记表](../workflow/capabilities.md) |
| `docs/reviews/20260905-ua-creative-workflow/` | 2026-09 UA × 素材工作流审查和测量来源 | 原文仍有参考价值，按标签查看 |
| `docs/task-contract.md`、`docs/collaboration-pilot.md`、`docs/operations.md` | 旧任务契约、协作分工、日常操作 | [`AGENTS.md`](../AGENTS.md)、[角色与终端](../workflow/roles.md)、[每周操作](../workflow/weekly-runbook.md) |
| `docs/project-routing.md` | 旧项目路由 | [项目与数据路由](../workflow/data/projects.md) |
| `docs/capability-inventory.md` | 2026-09 能力验收快照 | [能力登记表](../workflow/capabilities.md) |
| `docs/rollouts/`、`docs/handoffs/`、`docs/history/`、`docs/shared-baseline-*.md`、`docs/reviews/daily/`、`docs/ai-initiative-weekly-review.md` | 2026-09 Taskboard 时期的上线日志、交接材料和复盘 | 不再使用 |
| `templates/run/`、协作和交接模板、Obsidian 模板 | 旧运行档案模板 | [`templates/`](../templates/) |
| `.agents/skills/personal-material-learning-loop/` | 旧闭环技能 | [`material-weekly-loop`](../.agents/skills/material-weekly-loop/SKILL.md) |
| `runs/` | 总控任务的议题记录 | 不再放在 `main` |
| `output/` | 一次性脚本、补丁、导出的 PDF/HTML、Blender 技能试点源码 | 不再放在 `main`；`output/` 改为本地输出目录，已加入 `.gitignore` |

查看某个旧文件：

```sh
git show archive/pre-reorg-20261222:docs/task-contract.md
```
