# 同步边界（2026-11-18）

本轮只改了 GitHub 上的分支。没有改 box，也没有改浩洋本机。不能把本仓库的更新说成「本地已经同步」。

box 上执行的是 `/workspace/tasks/_sync_github.sh`。它把整个 `/workspace/tasks` 覆盖到 `grok-collab/tasks/`：先删掉这个目录，再从 box 复制。仓库里的 `grok-collab/tools/_sync_github.sh` 只是副本，下次同步会被 box 那份盖掉。本轮没有改这个脚本的覆盖方式。

## 下次同步会盖掉或加回来的

- `grok-collab/tasks/` 里本轮改过的规则（`AGENTS.md`、`README.md`、`TRIAL_20261118.md`、`CHANGELOG.md`、`archive/SUPERSEDED.md`、三份技能、任务目录 `README.md`、归档后的接手说明）。box 上若仍是旧文件，同步后 GitHub 会回到旧文。
- 本轮从 `tasks/_handoff_chatgpt_20261023.md` 移走的文件。box 上若还在原路径，同步会把旧入口加回来。

Jarvis 在跑同步之前，先把上述文件抄回 box，或确认 box 已经是同一内容。box 更旧时不要同步。不要 force push。

工作流技能若还留在 box 的 `/home/box/agent-data/workflows/`，需要另一次按本仓库现行技能更新。本轮改不到那里。

## 这次删除范围以外、同步脚本不会主动删的

这些不在 `grok-collab/tasks/` 里：

- `OVERVIEW.md`
- `archive/OVERVIEW_20261022.md`
- `CLEANUP_MAP.md`
- `SYNC_BOUNDARY.md`（本文件）
- `digest/daily/FORMAT.md`
- `roles/`、`ROUTINES.md`
- `tools/check_collab_docs.py`

同步脚本最后会对整个 `grok-collab/` 做 `git add -A`。已经改过但还没提交的文件会被一并提交。同步的人要看 diff。

## 快照

任务目录里的 `RULES_AGENTS*`、`inputs/_rules/`、runner 中的技能副本，是当时交给会话的快照。同步会按 box 原样保留。不要把它们拷回 `_rules/` 当成现行规则。

## 2026-11-27 本次同步

本次同步前已确认：box 上的 `_rules/` 已包含 2026-11-19 写入本分支的内容，并另有 2026-11-26 课题 owner 与 2026-11-27 试玩 demo 工作流 v2 等更新，因此不是「盒上规则更旧于 GitHub」。本地 clone 已先快进到 `52ade40`，再按脚本用 box 的 `/workspace/tasks` 覆盖 `grok-collab/tasks/`。

同一提交里还刷新了脚本默认不会改写的 `OVERVIEW.md`、`ROUTINES.md`、`roles/`。助手长期记忆未导出。不改 main，不 force push。

同步完成后，11-18 那轮「只改了 GitHub、还没回写 box」的规则文件风险已经关掉；之后仍以 box `/workspace/tasks` 为源，单向覆盖 `grok-collab/tasks/`。

同步脚本现会跳过各任务目录里的 `tasks_snapshot`（派活时对任务树的快照，部分会自我嵌套导致路径过长），并在 `LARGE_FILES.md` 登记。
