# BRIEF｜周一抓数和周报 2026-W52

通知任务号（task_id）：`weekly_pull_2026W52`
执行机：公司 PC BJQJPC-0853
模型：Codex `gpt-6.3-astra`，推理强度 `ultra`
本目录：`D:\orca\playable-studio\weekly_pull_2026W52\`
仓库：`D:\orca\AI-native-workflow`（先 fetch，业务规则以 `origin/main` 为准）

创意单号：无（本轮是抓数，不是制作）
项目：K1、K2、K3
label：按各项目已有 label；K3 只取带 K3 label 的素材
线路：无（抓数）

## 目标

按 main 的 `workflow/weekly-runbook.md`「周一：抓数和周报」第 1 步，以及 `workflow/data/weekly-pull.md`，抓 K1、K2、K3 上周数据，写周报。

派活原文：

> 按 `workflow/data/weekly-pull.md` 抓 K1、K2、K3 上周数据。先按 `workflow/data/material-matching.md` 回填正式编号，再写 `pulls/<YYYY-Www>/` 和 `weekly/<YYYY-Www>.md`，更新 `ledger.csv`。分别提交到 `project/K1`、`project/K2`、`project/K3`。K1 范围：待补。完成后 EXIT。

时间窗：上周一 2026-12-21 00:00 至周日 2026-12-27 24:00（Asia/Shanghai）上线的测试素材，加上仍在观察期的老素材。周目录名用 `2026-W52`。

## 先读

- `origin/main`：`workflow/weekly-runbook.md`、`workflow/data/weekly-pull.md`、`workflow/data/material-matching.md`、`workflow/data/projects.md`、`templates/weekly-report.md`
- `origin/project/K1`、`origin/project/K2`、`origin/project/K3` 的 `PROJECT.md` 和 `ledger.csv`

本机这份克隆停在 2026-12-13 的 main，不要用旧路径 `docs/data/` 当现行规则。用 worktree 或单独检出各项目分支，不要把项目分支的提交做到 main。

## K1 包体范围

K1 范围：待补。

`project/K1` 的 `PROJECT.md` 写明：包体和数据范围不设默认值，每次运行单独确认；可选 Global、当前军团包、历史军团包、PC 或其他明确包体；不默认合并。本轮没有指定其中一个。

因此：

- 不要把多个 K1 包体合并成一份。
- 不要自行选定某一个包体当作本周范围。
- K1 的 `query.md` 和周报写明「包体范围：待补」。
- 若在不合并、不擅自选定的前提下仍能按包体分开留痕，可以分开保存，但结论里仍标待补，不把分开的包体合成一个 K1 结论。
- K2、K3 不受这项影响，照常做。

K2 按项目。K3 没有 AdClaw 项目映射，不发起依赖 K3 项目身份的 AdClaw 调用；只按 label name 取带 K3 label 的素材。K3 素材先不挂靠在任何项目下（2026-12-22）。

## 要交什么

每个项目分支各一份：

1. `pulls/2026-W52/`：原始导出（CSV 或 JSON），以及 `query.md`。`query.md` 必须写：抓取时间、所用 AdClaw 能力和参数、范围、时区、归因窗口、行数、是否被截断或分页没取完。不写凭据、令牌或带授权的链接。
2. `weekly/2026-W52.md`：按 `templates/weekly-report.md`。分三层：线路 → 方向（label）→ 单条素材，再加效率五个数和待回填数量。结论 3 行以内。需要浩洋决定的事最多 3 项。
3. 更新该分支 `ledger.csv`：先按匹配流程回填正式编号。对不上的标「待回填」，不猜编号。台账目前只有表头时，如实写待回填数量，不编造台账行。

门槛没定之前，周报只排名，不判输赢。未成熟或缺失的指标留空，不填 0。

分别提交并推送到 `project/K1`、`project/K2`、`project/K3`。只提交本周的 `pulls/2026-W52/`、`weekly/2026-W52.md` 和 `ledger.csv`。不改 main，不 force push。

另外在本目录写一份 `STATUS.md`，用白话写三个项目各自：周报是否已写上分支、`query.md` 的行数和是否截断、待回填数量、K1 包体范围、提交号。

## 验收

- 三个项目的 `weekly/2026-W52.md` 存在（K1 若因范围待补没有数据，也要有周报文件，并写明待补和原因）。
- 每个 `query.md` 写了行数和是否截断。
- 周报写了待回填数量。
- 提交只在对应项目分支。

## 禁止

- AdClaw 只读。不投放，不改预算，不提交叫号。
- 不改 main。
- 不发飞书。
- 不把缺失数据填 0，不编造正式编号。
- 不默认合并 K1 包体。

## 结束

在本目录写 `EXIT.txt`，单独一行 `result=PASS` 或 `result=FAIL` 或 `result=ASK`，并写 `task_id=weekly_pull_2026W52`。部分完成时写明已完成和缺口，不要把没做成的项目写成已完成。

做完由 runner 调用本机 `notify_exit.py` 通知一次。不要轮询，不要自己再发通知。

决策人：浩洋。本步：抓数和周报。下一步：收到完成通知后，Jarvis 核对周报文件、query.md 行数和截断、待回填数量，再汇总给浩洋。
