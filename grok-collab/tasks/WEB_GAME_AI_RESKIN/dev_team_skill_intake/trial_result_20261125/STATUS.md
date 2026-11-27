# 投递方块 · 技能隔离试用

**PASS｜SKILL_TRIAL｜hop=1**　启动上下文的可用技能列表中确有 `gameplay-prototype-workflow`。本会话显式调用该技能，通过命令工具读取下列安装原文件，并将操作、状态、空间和分级验证要求用于规划。技能发现与文件读取均已核实。

## 读取证据

| 实际读取路径 | 读取范围与用途 | 实测 SHA-256（整文件） |
| --- | --- | --- |
| `/Users/zhaohaoyang/.codex/skills/gameplay-prototype-workflow/SKILL.md` | 用 `cat` 读取入口原文，确定仅做设计交接 | `7a9cb627e934eb4541329d48b599f2b43d20e0ff18c94737af3b83258cd94f91` |
| `/Users/zhaohaoyang/.codex/skills/gameplay-prototype-workflow/references/workflow-sop.md` | 用 `awk` 读取相关阶段，规划采用 §1–3 与 §7 | `0dd03fdfbc035775aeae861fb17506e844763391068ea6d5ee18749c07f59fe0` |
| `inputs/AGENTS_snapshot.md` | 正文仅读 §6，文件摘要与任务指定值一致 | `62a20e2fb0109303223de45dca7b905c019bdee96cb6f3757e47e9ca1a3e3acd` |
| `inputs/BRIEF_TRIAL.md` | 读取隔离试用任务卡，文件摘要与任务指定值一致 | `95fb5b7ac793e0f1deeb03474baeca88c5503e0f3c2c5e5455e401a8c0fcba47` |

## 范围与交接

本轮只完成规划。未访问 006、市场或其他工程，未更改技能或全局配置，未设置或冻结 CONFIG 与布局数值。未编写游戏代码、运行示例、构建、模拟、实玩或录屏，未调用付费生成、上传或发布。运行环境和操作细节留待正式制作卡核实。

本轮产物目录为 `/Users/zhaohaoyang/Documents/Codex/2026-11-25/gameplay_skill_trial_01/`。按本次限定，读取证据并入本页，仅对上表两份技能原文件计算摘要。runner 启动档位与安装包全量核验不在本次结果内。

| 产物路径（相对本目录） | 用途 | SHA-256 记录位置 |
| --- | --- | --- |
| `PLAN_DRAFT.md` | 四块试用规划 | `59c92a25407b358610e84a20881e45208c390e7dd2a53ad53373f64c897f6dd9` |
| `STATUS.md` | 技能发现、读取和范围记录 | 见 `EXIT_TRIAL.json` 中 `status_utf8.sha256`（按 `evidence[].check` 定位） |
| `EXIT_TRIAL.json` | 本阶段机器回执，`session` 留空供 runner 填写 | 填写会话前的整文件摘要见交付回复。外置摘要避免与本页形成循环引用 |
