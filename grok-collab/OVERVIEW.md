# grok/collab 当前入口

> 2026-12-04 更新。本文件只说明读哪里，不另写规则，也不记各课题当前状态。
> 2026-10-22 的交接长文（含当时项目状态和旧模型摘要）在 `archive/OVERVIEW_20261022.md`，不执行。
> 长期记忆的精选交接文在 `MEMORY.md`；原始记忆库仍不整份导出；密钥与敏感细节不入库。课题上下文以各任务 `TASK.md` 为准。
> 任务卡上次全量镜像为 2026-11-29；盒子 `_rules/` 已于 2026-12-04 本轮另行更新到本目录，不代表任务卡已同步。

## 两个入口

| 看什么 | 读哪里 |
|---|---|
| 默认分支 `main` 上的工作台（Skill、模板、Taskboard） | 仓库根目录 `README.md`、`AGENTS.md`、`docs/` |
| 本分支的 Grok 协作 | 下面的顺序 |

根目录那套文件不是本目录的现行规则。`docs/model-routing-pilot-v1.md` 管的是工作台子任务试用，不代替这里的 Codex 档位。

截至 2026-11-18 的记录：`main` 有 3 个提交还没进本分支（可玩参考工作流文档）。本轮同步不合并 main。AGENTS C12 说的主本在 `main` 的 `playable_reference_workflow/`。

## 读取顺序

只读这次要用的几份，不读全库历史。

1. `HANDOVER.md`（其他 agent 的第一入口：背景、边界与在途快照；快照会过时）。
2. 需要更完整的长期认知时读 `MEMORY.md`。本文件只说明读哪里。
3. `tasks/_rules/README.md`（谁读哪几份）。
4. 按那个表读 `tasks/_rules/AGENTS.md` 的对应节。Codex 新会话只读其中 §6。课题 owner 制见 §3.1。
5. 做试玩 demo / 可玩素材时，再读 `tasks/_rules/PLAYABLE_DEMO_WORKFLOW.md`（v3，2026-12-01）。不要把该流程写成已验证生产线，除非任务卡上另有收口。
6. 下一项新任务再读 `tasks/_rules/TRIAL_20261118.md` 里相关的节。在做的任务不改读法、不重开。
7. 项目只读 `tasks/_rules/K2.md` 或 `tasks/_rules/NEO.md`。没有 K1 项目规则文件，不要把 K2/NEO 的内容借过去。
8. 任务只读该编号的 `BRIEF.md`。批准和历史在 `TASK.md`，开工不要通读。
9. 方法只读用到的 `tasks/_rules/skills/<名称>/SKILL.md`。技能里不放业务背景。

不要把这些当现行规则：`archive/`、`tasks/_rules/archive/`、各任务目录里的 runner / `inputs/` / `out_*` 规则快照。

## 其他名单

- 岗位与助手：`roles/README.md`。2026-11-25 起，「副业短剧」「新项目孵化」「NEO 铁路」已从侧边栏删除，不再派活；现行个人助手为「副业」「英语老师」，可玩素材线的专责助手为「可玩素材」。话题群在原有名单上增加「英语学习」「AI 应用」。
- 课题 owner（见 `tasks/_rules/AGENTS.md` §3.1）：独立 owner 只用于跨多天、多阶段、要跨岗位配合的在途课题。默认可玩素材（试玩 demo）归可玩素材，组内创意库内容归创意策划，K1、K2、孵化各归对应助手，市场洞察和调研归 UX，指挥台（[board.haoyang-lab.org](https://board.haoyang-lab.org)）归 AI 应用专家，副业归副业，英语学习归英语老师。发行提效、UA 不作为课题 owner。一次性或只需调度某岗交卷的任务由 Jarvis 开线程盯产出。任务卡仍由 Jarvis 落笔。
- 公司课题和个人副业、英语学习分开，不混资料和权限。见 `roles/副业.md`、`roles/英语老师.md`。副业业务细节不写入本目录的交接文。
- 例程：`ROUTINES.md`。名单截至 2026-11-27，2026-12-04 本轮未能刷新。这些例程跑在 Grok 侧，不会随本仓库迁移。
- 日报版式副本：`digest/daily/FORMAT.md`。
- 旧路径对照：`CLEANUP_MAP.md`。同步覆盖规则：`SYNC_BOUNDARY.md`。

当前做到哪，以各任务 `TASK.md` 为准。本文件不记状态。
