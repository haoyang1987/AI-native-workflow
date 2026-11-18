# grok/collab 当前入口

> 2026-11-18 整理。本文件只说明读哪里，不另写规则。
> 2026-10-22 的交接长文（含当时项目状态和旧模型摘要）在 `archive/OVERVIEW_20261022.md`，不执行。

## 两个入口

| 看什么 | 读哪里 |
|---|---|
| 默认分支 `main` 上的工作台（Skill、模板、Taskboard） | 仓库根目录 `README.md`、`AGENTS.md`、`docs/` |
| 本分支的 Grok 协作 | 下面的顺序 |

根目录那套文件不是本目录的现行规则。`docs/model-routing-pilot-v1.md` 管的是工作台子任务试用，不代替这里的 Codex 档位。

`main` 有 3 个提交还没进本分支（可玩参考工作流文档）。本轮不合并。AGENTS C12 说的主本在 `main` 的 `playable_reference_workflow/`。

## 读取顺序

只读这次要用的几份，不读全库历史。

1. 本文件。
2. `tasks/_rules/README.md`（谁读哪几份）。
3. 按那个表读 `tasks/_rules/AGENTS.md` 的对应节。Codex 新会话只读其中 §6。
4. 下一项新任务再读 `tasks/_rules/TRIAL_20261118.md` 里相关的节。在做的任务不改读法、不重开。
5. 项目只读 `tasks/_rules/K2.md` 或 `tasks/_rules/NEO.md`。没有 K1 项目规则文件，不要把 K2/NEO 的内容借过去。
6. 任务只读该编号的 `BRIEF.md`。批准和历史在 `TASK.md`，开工不要通读。
7. 方法只读用到的 `tasks/_rules/skills/<名称>/SKILL.md`。技能里不放业务背景。

不要把这些当现行规则：`archive/`、`tasks/_rules/archive/`、各任务目录里的 runner / `inputs/` / `out_*` 规则快照。

## 其他名单

- 岗位：`roles/README.md`。本轮不撤并，不新开常驻岗位。话题群（K1、K2、NEO、孵化、发行提效、网页试玩原型、创意脑暴）只是话题入口。
- 公司课题和副业短剧分开，不混资料和权限。见 `roles/副业短剧.md`。
- 例程：`ROUTINES.md`。本轮不改例程，不改消息渠道。
- 日报版式副本：`digest/daily/FORMAT.md`。box 上的 `/workspace/digest/daily/FORMAT.md` 本轮没有回写。
- 旧路径对照：`CLEANUP_MAP.md`。下次 box 同步会不会把旧文件带回来：`SYNC_BOUNDARY.md`。

当前做到哪，以各任务 `TASK.md` 为准。本文件不记状态。
