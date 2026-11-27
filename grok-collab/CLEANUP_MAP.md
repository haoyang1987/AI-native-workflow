# 清理对照（2026-11-18）

只列本轮动过的路径。任务卡、BRIEF、冻结 CONFIG、runner 证据和真实批准记录都留在原处。Git 历史不改。

| 旧路径 | 现在 | 原因 |
|---|---|---|
| `grok-collab/OVERVIEW.md`（2026-10-22 长文） | 原文在 `archive/OVERVIEW_20261022.md`，标明不执行。原路径改为短入口 | 长文把 10 月的状态和旧模型写成接手步骤，和现行 `tasks/_rules/AGENTS.md` 并列冲突 |
| `grok-collab/tasks/_handoff_chatgpt_20261023.md` | `tasks/_rules/archive/handoff_chatgpt_20261023.md`，标明不执行 | 硬规矩第 2 条仍要求 6.1 sol + ultra fast，且待办是 10-23 快照。`archive/NEO_task_specific.md` 仍引用其中「无独立 TASK」这句 |
| `tasks/_rules/README.md` §9 第 3、4 条里的档位和满载复述 | 改为指向 AGENTS §6.1 第 3 条、§6.2。旧档位句在 `archive/SUPERSEDED.md` S3 | 和 §6.1 并列，且型号已旧 |
| `tasks/_rules/README.md` 把 `_rules/refs/` 写成规则引用图 | 改为说明图片未进文本镜像，见 `LARGE_FILES.md` | box 上有红框图，但本仓库没有这个目录，不能当规则入口 |
| `skills/layout-first` 自列的 6.1 型号 | 改为指向 §6.1 第 3 条 | 活技能里的旧型号会在下次派活时被当成现行 |
| `skills/codex-dispatch` 选档表 | 与 §6.1 第 3 条对齐为 6.2 astra / 6.2 sol | 本地现行技能已是这一句；仓库此前停在 10-30 |
| box `/workspace/digest/daily/FORMAT.md` | 副本 `digest/daily/FORMAT.md` | 仓库里原先没有这份版式。box 未回写 |

## 留着，不删

| 路径 | 原因 |
|---|---|
| 各任务 `TASK.md`、`BRIEF.md`、`STATUS*`、runner、`out_*`、`inputs/` | 在做或已发生的任务记录、冻结配置和运行证据。其中的旧型号是当时记录 |
| `RULES_AGENTS*` 和 runner 里的技能副本 | 当时会话的输入快照。删了会丢证据；下次 box 同步也会加回来 |
| `roles/` 全部岗位，含「孵化」与「新项目孵化」、「NEO」与「NEO 铁路」 | 是不同岗位或话题群，本轮不撤并 |
| `ROUTINES.md` | 例程名单。本轮不改例程 |
| `_rules/archive/` 里原有的 SUPERSEDED、K2/NEO 任务专条、试玩 v1.1 草案 | 已经标明只追溯。草案仍被 S2 引用 |
| `KOA_18149U01/playable_ad_video_understanding_blender_seedance_workflow_v1.md` | 任务目录里的副本，和 `main` 上的同名文件字节数不同。C12 的主本在 `main`，本轮不合并那 3 个提交，也不改任务副本 |
| 仓库根目录 `README.md`、`AGENTS.md`、`docs/` | 工作台入口，与 Grok 协作规则不是同一层。本轮不改，避免和 `main` 再分叉 |
| `K2.md`、`NEO.md` 正文 | 项目长期规矩。试用要求的「目标、受众、资源」栏目还没有写好的内容，本轮不编 |

没有按日期或文件名里的 v1 批量删除。

## 2026-11-27 补记

11-18 清理时保留了「副业短剧」「新项目孵化」「NEO 铁路」的岗位说明，并写明当时不撤并。2026-11-25 浩洋已在侧边栏删除这三名助手，后续不再派活。本次同步在 `roles/` 保留原文件并标明已退役，同时补入现行的「副业」「英语老师」「可玩素材」以及话题群「英语学习」「AI 应用」。
