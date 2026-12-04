# 规则架构与读取规则（总览）
> 只有 Jarvis 写（AGENTS §0）。2026-10-30 建。起因：浩洋要求「这些规则，按照架构梳理好，明确读取规则，全部同步到 GitHub 上」「还有一些重复执行的内容，可以考虑做成 skill」；早前（日期待补）要求每个长任务一份 MD、每个项目一份通用规则，开新会话先读规则，避免长任务上下文过长。
> 本文件只讲「放哪、谁读、谁写、听谁的」；规则条文本身以各层文件为准，本文件不另立规则。

## 1. 四层结构
| 层 | 文件 | 放什么 | 不放什么 | 预算 |
|---|---|---|---|---|
| ① 通用 | `_rules/AGENTS.md` | 跨项目长期规矩：升级规则 §0、评审定稿 §2.1、授权 §3、派活分工 §4、沟通 §5；**§6 给 Codex 的部分**（额度与上下文、满载、执行硬规 C1–C19） | 具体编号、只出自一张卡的条目、版本号/SHA | ≤约 12KB |
| ② 项目 | `_rules/K2.md`、`_rules/NEO.md` … | 该项目长期规矩（编号、灰模口径、底板、试玩操控等） | 单任务过程、某版的 SHA 与反馈（→ 任务卡或 `archive/<项目>_task_specific.md`） | ≤8KB |
| ③ 任务 | `<编号>/TASK.md` | 唯一准的版本与完整历史：原话、决策、版本、SHA、验收记录 | — | 不限 |
| ③ 任务 | `<编号>/BRIEF.md` | 从 TASK 提炼的开工上下文，固定栏目见 AGENTS §6.1「分层规则文件」；≤150 行 | 流水账、已失效原话 | ≤8KB |
| ④ 流程 | `_rules/skills/<slug>/SKILL.md` | 反复执行的多步流程（步骤：输入/动作/通过/失败），引用规则条号 | 新规则、写死的版本号或 SHA | ≤120 行 |
- 附：`_rules/PLAYABLE_COMMON_RULES_v1.1.html`（网页试玩通用规范，AGENTS §6.3 C5 引用）；`_rules/PLAYABLE_DEMO_WORKFLOW.md`（试玩 demo 制作分工，AGENTS §2.3 / C22 引用）；`_rules/archive/`（被取代条与任务专属条，只追溯不执行）；`_rules/CHANGELOG.md`（规则层改动记录）。`_rules/refs/` 没有作为文本目录进本仓库：里面的图片按同步规则只登记在 `grok-collab/LARGE_FILES.md`（例如 NEO 红框图）。不要把它当成规则入口。
- 2026-11-18 试用补充 `TRIAL_20261118.md` 仍属通用层，不是第五层。推广前不要把其中条文再抄进项目文件或技能。内容按通用 / 项目 / 任务三层放；技能只写可复用方法。任务层仍分 TASK（历史与批准）和 BRIEF（本轮说明）。
- 规则从哪层进哪层：新决定先进 TASK → 浩洋说「以后都这样」或两个任务用到才升层；规则层出现具体编号则降回（AGENTS §0）。

## 2. 读取矩阵（谁、什么时候、读哪几份）
| 谁 \ 场景 | 开工 | 接续（新会话/换人） | 交付 | 评审 |
|---|---|---|---|---|
| **Jarvis** | AGENTS 全文 + 项目规则 + TASK 全文 → 写 BRIEF | BRIEF + TASK 末节 + 新原话 | 岗位报告/STATUS 关键项抽查（SHA、抽帧、对照参考，§6.1 第 6 条）→ 改 TASK、修 BRIEF（skill `task-card-sync`） | §2.1 + §5.2 + TASK「验收口径」（skill `haoyang-decision-card`） |
| **各 Grok 岗位** | AGENTS §0–§5（派 Codex 时加 §6）+ 项目规则 + 本任务 BRIEF；以 BRIEF/TASK「当前版本 + SHA + CONFIG」为基线，对不上先报 Jarvis | BRIEF；需要时按 BRIEF 第 8 节查 TASK 指定节 | 收 Codex 结果，一次报 Jarvis（§6.1 第 5 条），不在 Grok 上逐个核文件 | §2.1：看完整片 / 整局实拖并写看过范围 + BRIEF「硬门与验收」 |
| **Codex 新会话** | **只读** AGENTS §6 + 项目规则 + BRIEF + 所用流程 skill；下一项新任务再读 `TRIAL_20261118.md` 相关节 | 同左；靠 BRIEF「当前一步/下一步/软注」接 | 写 STATUS（中文 UTF-8）+ 重要变化沿途更新 BRIEF 相关栏目、会话结束收口「当前一步/下一步/软注」+ 删 `RUNNING.lock` | 只做 BRIEF 写明的自检/视觉判断门；不做定稿评审 |
| **Codex 子代理** | （Jarvis 10-30 定）只读父会话交下的那一步说明 + BRIEF「冻结与禁改」「硬门与验收」两节 | 不接续，由父会话收口 | 结果交回父会话，不写 BRIEF、不写 TASK | 不做评审 |
- **Codex 硬规定**：不读 TASK.md 历史，除非 BRIEF 指到具体某一节（AGENTS §6.1「分层规则文件」）。大文件只读需要的部分。
- 2026-11-18 起，下一项新任务再读 `TRIAL_20261118.md` 里和自己有关的节。不读全库历史，不读 runner / `inputs/` 里的规则快照。

## 3. 冲突时听谁的
按从高到低：**浩洋最新原话 > TASK.md > BRIEF > 项目规则 > AGENTS.md**，附四条限定（均来自现有条文）：
1. 浩洋原话要先由 Jarvis 记进 TASK 才算数（AGENTS §0「新决定先写进任务卡」、§5.3「浩洋原话以任务卡为准」）；Codex 只通过 BRIEF 看到。
2. TASK 与 BRIEF 冲突以 TASK 为准，Jarvis 当天修 BRIEF（§6.1）；卡与旧 STATUS/TECH_REQ 冲突以卡为准（`/workspace/tasks/README.md`）。
3. 任务卡/项目规则对通用规则「可加严，不可无说明放宽」（`PLAYABLE_COMMON_RULES_v1.1.html` §6）；放宽须在卡上写例外（如 Three 在途包不套 §6，AGENTS C5）。授权类（§3 / C14 / C15：解冻改值、真实上传）不能靠任务卡绕过，只能浩洋批。
4. 规则层之间的冲突交浩洋定（§0）。

## 4. 写权限
| 文件 | 谁写 | 依据 |
|---|---|---|
| AGENTS.md、项目规则、archive、CHANGELOG、skills | 只有 Jarvis（AI 应用专家每周去重、出建议） | AGENTS §0 |
| TASK.md | Jarvis 维护 | AGENTS §6.1「TASK.md … 由 Jarvis 维护」 |
| BRIEF.md | Jarvis 从 TASK 提炼；重要变化沿途更新相关栏目，会话结束收口「当前一步/下一步/软注」 | AGENTS §6.1 |
| STATUS_*.md、产物 | Codex / 执行岗位 | — |
- （Jarvis 10-30 定）TASK.md 按 §6.1 由 Jarvis 维护；旧 `/workspace/tasks/README.md`（10-20）已改为指向本文件。

## 5. 大小预算与现状（2026-10-30）
| 文件 | 预算 | 现状 |
|---|---|---|
| AGENTS.md | ≤约 16KB（Jarvis 10-30 放宽：条文不删；Codex 只读 §6） | 见 `CHANGELOG.md` 末节（超出原因：重排前已 13.5KB，条文不删不改） |
| K2.md / NEO.md | ≤8KB | 均在预算内 |
| 各 BRIEF.md | ≤8KB | 由写 BRIEF 的同事维护 |

## 6. 流程 skills（v1，Jarvis 10-30 审过）
| slug | 一句话用途 | 谁用 | 什么时候 |
|---|---|---|---|
| `phaser-playable-release` | 试玩出包：锁 CONFIG → acc → bot EXIT 硬门 → 外链/大小 → 截图 STATUS → 创意静音 → 发卡实拖 | Codex（1–6）、Web（派活/交创意）、创意、Jarvis | 每出一个试玩新包 |
| `blender-greybox-delivery` | 灰模交付核对：SHA、时长帧数、穿插=0、俯视动线、镜头对照、止于 G5 | Codex、素材制作、Jarvis | 每次灰模交 Jarvis 前 |
| `layout-first` | 布局示意图先行：写需求 → Codex 出图 → 自审 → 浩洋看过才开工 | 产品、素材制作、创意、Codex、Jarvis | 视频/试玩开工改包或渲染前 |
| `codex-dispatch` | Codex 派活：选档、RUNNING.lock、BRIEF、runner、会话分段、收结果 | 所有给 Codex 派活的 Grok 岗位；Codex 自查 | 每次把执行活交 Codex |
| `task-card-sync` | 记原话进 TASK → 修 BRIEF → 升降层/CHANGELOG → git 提交 → 同步 GitHub | Jarvis | 浩洋新原话/拍板、一轮交付有结论 |
| `video-gate-review` | 视频阶段门：方案门 → 2s 门 → 全片 → 创意 #23 → 浩洋本机连看 | 素材制作、创意、Jarvis | 视频每过一道门 |
| `haoyang-decision-card` | 请浩洋拍板/实拖：要不要发、发哪、谁发、怎么写 | Jarvis（及默认发包岗位） | 需要浩洋批准或实拖 |

## 7. 旧引用对照（2026-10-30 重排）
- 「AGENTS §1 命名」→ §6.3 C1–C3；「AGENTS §2 布局示意图 / 一眼可读 / CONFIG 流程 …」→ §6.3 C4–C13（§2.2 有索引）；「AGENTS §3」→ §3 指针，全文 C14/C15；「AGENTS §4 满载/Blender/出图/资产库」→ §6.2、C16–C18；「AGENTS §6 第 N 条」不变。
- K2.md 灰盒 v7 线过程 → `archive/K2_task_specific.md`；NEO.md loopunload 全部过程 → `archive/NEO_task_specific.md`。

## 8. 同步到 GitHub
- `bash /workspace/tasks/_sync_github.sh`：把整个 `/workspace/tasks`（含 `_rules/` 及其子目录）镜像到私有仓库 `haoyang1987/AI-native-workflow` 的 `grok/collab` 分支 `grok-collab/tasks/`；只收文本，二进制/大于 1MB 只登记在 `grok-collab/LARGE_FILES.md`。脚本不接受子目录参数（传 `_rules` 也同步全部）。脚本会先删掉仓库里的 `grok-collab/tasks/` 再整份复制。box 比 GitHub 旧时不要跑，否则本轮规则会被盖回，已从 `tasks/` 移走的旧文件会回来。边界见仓库 `grok-collab/SYNC_BOUNDARY.md`。本轮没有改 box。

## 9. Jarvis 定稿说明（2026-10-30）
1. Codex 新会话读取清单 = AGENTS §6 + 项目规则 + BRIEF + 所用流程 skill（skill 是流程不是规则，不算第四份规则）。
2. Codex 子代理：只读父会话交下的那一步说明 + BRIEF「冻结与禁改」「硬门与验收」；结果交回父会话，不写 BRIEF/TASK。
3. 档位不在本文件单列，以 AGENTS §6.1 第 3 条为准（2026-11-18 浩洋定：Codex 用 6.2 astra / 6.2 sol）。本条旧句已入 `archive/SUPERSEDED.md` S3，不再执行。
4. 满载以 AGENTS §6.2 为准（不降级；同档每 10 分钟重试；满 6 轮换机同档）。Blender 不改手工、不由 Grok 自跑（C16）。本条不再另写一套。
5. 显示层小版（不动站位、动线、来怪方向）不必重出布局示意图；动了任一项必须先出（§2）。
6. 升层：「灰模交付逐帧穿插=0 + 俯视动线图」升为所有灰模通用硬门（10-30 11:06 后 Jarvis 已向浩洋承诺「以后灰模交付都加」）；「交浩洋视频附 H.264」两任务在用，按 §0 升为通用。NEO A/B 轨分层暂留候选。
7. RUNNING.lock 在但进程已死：锁 90 分钟无心跳（2026-10-30 18:01 浩洋定） → 记一行到 STATUS 后清锁重开，不必等 Jarvis。
8. 无编号的旧线（NEO loopunload、火车单点、K2 灰盒 v7）已结束或并入后继任务，不补建卡；archive 按名称保留。

9. 2026-10-30 22:33 浩洋定：不整仓接入 Superpowers/agentskills；只抽做法试点。两阶段审查仅高风险/多文件；新鲜证据 checklist 先留试点 skill；Grok skill 命名不动；不复制两仓原文；skills-ref 先不建。详见 /workspace/reports/github_skills_adoption_20261030.html。（2026-11-04 23:19 更新：两阶段审查与新鲜证据 checklist 已合并为 EXIT 机器门：证据路径+SHA、runner 校验、父端抽查；截图退出 acc 硬门）
