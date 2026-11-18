# 规则层改动记录（CHANGELOG）
> 只有 Jarvis 写；每次动规则层在末尾追加一节：哪条从哪里移到哪里。

## 2026-10-30 规则架构重排（执行：Grok Bot 子代理，按浩洋「按照架构梳理好，明确读取规则，全部同步到 GitHub」；待 Jarvis 审）
原则：不删、不改任何一条规则的意思；保留浩洋原话与日期；只做合并重复、归类、标注/归档被取代的旧条。原件备份在 box `/workspace/scratch/rules_before_20261030/`（不进仓库），git 历史亦可查。

### 新增
- `README.md`：四层结构、读取矩阵、冲突优先级、写权限、大小预算、skills 清单、旧引用对照。
- `archive/SUPERSEDED.md`、`archive/K2_task_specific.md`、`archive/NEO_task_specific.md`、本文件。
- `skills/` 下 7 份流程草稿：phaser-playable-release、blender-greybox-delivery、layout-first、codex-dispatch、task-card-sync、video-gate-review、haoyang-decision-card。

### AGENTS.md
| 条目 | 从 | 到 | 文字处理 |
|---|---|---|---|
| 头注「只有 Jarvis 写；AI 应用专家每周去重；冲突交浩洋定」 | 头注第 2 行 | 并入 §0 第 3 条（原已同文） | 头注改为指向 §0 与 README |
| 素材编号与命名 3 条 | §1 | §6.3 C1–C3 | 原文；§1 留指针 |
| 一版只改一类变量 | §2 | §6.3 C4 | 原文 |
| 网页试玩默认套 v1.1 | §2 | §6.3 C5 | 原文 |
| 对标头部观感 / Phaser 精灵管线 | §2 | §6.3 C6 | 原文 |
| 关键帧先过创意再全渲 | §2 | §6.3 C7 | 原文 |
| 不编数据 | §2 | §6.3 C8 | 原文 |
| 无假 PASS | §2 | §6.3 C9 | 原文 |
| CONFIG 改值流程 | §2 | §6.3 C10 | 原文 |
| 布局示意图先行（10-22 16:23） | §2 | §6.3 C11 | 原文 |
| 复刻方案以 GitHub 为准（10-27） | §2 | §6.3 C12 | 原文 |
| 细节微调放成片前最后一环（10-28 22:25） | §2 | §6.3 C13 | 原文 |
| 所有评审看完整片 / 创意汇总 / 定稿必须浩洋实拖 | §2 | §2.1（原节内归类） | 原文 |
| 真实上传/提交/发布需授权 | §3 | §6.3 C14 | 原文；§3 留指针 |
| Jarvis 拍板边界（D1） | §3 | §6.3 C15 | 原文；§3 留指针 |
| 规划用最强模型 / 低档只做… | §4 | §4.1 | 原文 |
| 满载不降级、每 10 分钟重试（10-22 00:02） | §4 | §6.2 | 原文；尾部加「Blender 任务满载不改手工，见 C16」交叉引用 |
| 重活交 Codex（10-18）/ 方案类也交 Codex（10-21）/ 在做的继续推（10-28 01:28） | §4 | §4.2 | 01:28 条「档位见本 §「Codex 模型档位」」改为「档位见 §6.1 第 3 条」（原指向已归档）；删去该条尾部重复的「满载每 10 分钟重试。」（与 §6.2 同文） |
| **Codex 模型档位（10-28 22:22）** | §4 | `archive/SUPERSEDED.md` S1 | 被 §6.1 第 3 条（10-30 15:29）取代；仍有效的满载句由 §6.2 承载 |
| Blender 任务一律交 Codex（10-27 23:50） | §4 | §6.3 C16 | 「按本 §」改为「按 §6.2」（节号随移动） |
| 出图也交 Codex（10-28 11:18） | §4 | §6.3 C17 | 原文 |
| 公司 PC 资产库（10-28 11:46） | §4 | §6.3 C18 | 原文 |
| 待验证：Cursor 云端 agent 例外 | §4 | §4.2 | 原文 |
| 沟通 9 条 | §5 | §5.1 群聊纪律 / §5.2 请浩洋拍板 / §5.3 记录（原节内归类） | 原文 |
| 全部用中文（10-20 19:42） | §5 | §6.3 C19 | 原文；§5.3 留指针 |
| Codex 额度与上下文（10-30 15:28）第 1–6 条 + 分层规则文件 | §6 | §6.1（条号不变） | 「（§2 §4 §6）」改为「（即本 §6；原文写「§2 §4 §6」，2026-10-30 重排后相关条目已并入本节）」 |
| §4 节首注「2026-10-30 起 Codex 档位以 §6 第 3 条为准…」 | §4 | §4 节首注 | 「§6 第 3 条」写作「§6.1 第 3 条」（同一条），并注明 22:22 条已归档 |

### K2.md
| 条目 | 从 | 到 | 文字处理 |
|---|---|---|---|
| 10-20 23:06 浩洋否 v7l | 视频 | 前半句留 K2.md「视频/灰模口径」；后半句「下一版从全灰阶重做，先 2s 门再全片」→ `archive/K2_task_specific.md` | 拆句，原文不改 |
| 10-21 01:25 浩洋否 v7m（灰模 ≠ 贴图去色） | 视频 | 规矩句留 K2.md；「v7m 全片不定稿。下一版 v7n…」→ archive | 拆句，原文不改 |
| 10-20 23:07 开 v7m；10-21 01:31/01:33/02:18/02:22 v7n 门与全片；10-21 10:29 停 v7 线 | 视频 | `archive/K2_task_specific.md`「灰盒 v7 线」 | 原文，按时间排序 |
| 参考片禁彩色占位；屋壳/底板；说明（M5） | 视频 | 视频下分「灰模口径 / 底板与屋壳 / 说明」 | 原文；「说明：」改为小标题 |
| 网页试玩通用规范已升到 AGENTS §2 | 试玩 | 原位 | 补注「重排后全文在 §6.3 C5/C6」 |
| 头注 | — | — | 补「读取规则见 README.md」；任务清单路径写全为 `/workspace/tasks/README.md` |

### NEO.md
| 条目 | 从 | 到 | 文字处理 |
|---|---|---|---|
| 「NEO loopunload（v18l 后）浩洋反馈」整节及其后 2026-10-23 16:00 … 2026-10-27 12:31 各节（v18l→v19a→Seedance v01–v05→v06→v07A r3 定稿） | NEO.md 第 13–99 行 | `archive/NEO_task_specific.md`「NEO loopunload」 | 原文逐字；原「## 」小标题降为「### 」 |
| 2026-10-21 11:40 火车单点借鉴（Tiny Rails / Unrailed!） | 同上 | `archive/NEO_task_specific.md`「NEO 火车单点借鉴」 | 原文 |
| 10-21 Jarvis 分层建议、10-21 10:50 创意定稿（A/B 轨）、10-27 H.264 附件 | — | NEO.md「待 Jarvis 定：是否升为长期规矩」 | 逐字摘句（原条仍在 archive），未升层、不执行 |

### 其他文件
- `PLAYABLE_COMMON_RULES_v1.1_draft.html`：`_rules/` → `archive/`（被 v1.1 定稿取代，见 SUPERSEDED S2），内容未改。
- `PLAYABLE_COMMON_RULES_v1.1.html`、`refs/`：未动。

### 大小（字节）
| 文件 | 改前 | 改后 |
|---|---|---|
| AGENTS.md | 13544 | 14747 |
| K2.md | 3942 | 2884 |
| NEO.md | 16365 | 1506 |
- AGENTS.md 超「≤约 12KB」：重排前已 13544B；条文不删不改，只能靠归档被取代条与去重压缩，新增的 Codex 节指针与条号又加了字节。要进预算需 Jarvis 定（例：把 §5 沟通拆成 Grok 侧单独文件，或放宽预算）。

- 2026-10-30 18:01 浩洋定：astra「xmax」即 astra max；priority 一律不开；RUNNING.lock 加 PID+心跳，90 分钟无心跳算残留、岗位记一笔可自行接管；runner 默认新会话、档位不写死、启动前核 BRIEF/TASK；明天先在一个任务 runner 上关 memories/hooks 做对比。

- 2026-10-30 22:33 浩洋定 skill 采纳（对照 superpowers/agentskills 简报）：①两阶段审查只对高风险或多文件任务；②「无新鲜证据不宣称完成」先留试点 skill；③ Grok 侧 skill 命名先不动；④只学做法不复制两仓原文代码；⑤ skills-ref/压力场景先不建。不整仓接入 Superpowers；Jarvis 先在 1–2 个高风险 skill 试点（计划模板、两阶段审查、新鲜证据 checklist）。

- 2026-10-30 22:35 Jarvis 落笔试点 skill：blender-greybox-delivery、phaser-playable-release（计划模板、两阶段审查、新鲜证据门）；草案见 reports/skill_pilot_*_20261030.md；Grok 侧命名不动、不 UpdateSkill。
- 2026-10-30 22:40 Jarvis 落笔试点 skill：codex-dispatch（浩洋指定与 greybox 并列；草案 reports/skill_pilot_codex-dispatch_20261030.md）。

## 2026-11-02 去重（来源：AI 应用专家周一去重建议；Jarvis 拍板）
- AGENTS.md：删「## 7. 10-30 升层」节，按主题并入：灰模穿插=0＋俯视动线 → §6.3 执行分工 C20（细则见 skill blender-greybox-delivery）；视频附 H.264 → C21；读写权限见 README → §0。其他条文未改。
- AGENTS.md §6.1：新增一条——BRIEF 不再整份复制规则文件，只写主本路径＋SHA256；runner 确需快照须注明快照 SHA，任务结束删快照。
- NEO.md「待 Jarvis 定」区：10-27 11:08 H.264 原句删除，换成「H.264 已升 AGENTS（10-30，见 C21）」；原句追加到 archive/NEO_task_specific.md。
- 删除 K2_SCN01/v3e_r9_corridor_r1/_rules/ 副本（任务已完成），改记 _rules_snapshot.txt（副本 SHA＋主本路径与当前 SHA）。
## 2026-11-11 23:11
- §5.1 增补：浩洋群内发言不默认全员回复；Jarvis 点名、整合并落方案（省额度）。

## 2026-11-11 23:28
- §5.4 新增：浩洋定飞书推送用卡片组件做成美观卡片；不发 md；需他处理和判断的方案/计划用 PDF 或 HTML；卡片做不到完整版式时走 AdClaw HTML 报告再推卡片。

## 2026-11-12 12:01
- 浩洋定「先改2吧」（额度建议第 2 条：看守改成完成后通知）。Jarvis 落笔 AGENTS.md §6.1 第 5 条细则（条号不变）：禁止为查 EXIT/ASK/进度建周期性例程；runner 写完 EXIT/ASK 后通知派活岗位一次；派活时只建一个截止时刻的一次性例程作兜底；runner 退出前必须先写 EXIT。通知通道先走截止兜底（webhook 上次 401 未验通，不写成硬依赖；修通验收后再接主路径，不给各岗单独配 webhook）。BRIEF 固定栏目补「截止时间」。
- 同步改 `skills/codex-dispatch` 步骤 3/5/7，及 Grok 侧 skill 副本 `/home/box/agent-data/workflows/codex-dispatch/SKILL.md`。
- 改法来源：`/workspace/tasks/AI_APP_LANDSCAPE/PROPOSAL_EXIT_NOTIFY_20261112.md` sha256=a9501a2418646c52198d576dcdb7a8156f04322cbb6606beb58a0b0ef47c8f83。

## 2026-11-15
- §5.4 追加「每日课题汇总」条：飞书卡片（标题含日期、今日一眼看 3 条、需他处理的数量、打开完整文档），完整版用 HTML/PDF，不发 md；拍板只在 Grok 选择卡。版式见 `/workspace/digest/daily/FORMAT.md`。

## 2026-11-16 去重（来源：AI 应用专家周一去重建议；Jarvis 落笔）
- AGENTS.md §5.4：消除内部冲突，并与浩洋 2026-11-04 23:14 定论对齐。第 1 条去掉「需拍板时带按钮」，补上大方案推飞书私聊、飞书卡片不做选择按钮；第 4 条末句由「飞书按钮或 Grok 选择卡任一边点」改为「拍板选项只在 Grok 选择卡」；第 6 条改为「拍板口径同上，只在 Grok 选择卡」。
- 同步 skill `haoyang-decision-card` 步骤 4：拍板选项只走 Grok 选择卡，飞书卡片不放选择按钮。
- `_rules/README.md` §9：连续两条「8.」中后一条改为「9.」。
- 补记 11-15 §5.4「每日课题汇总」条（此前未入 CHANGELOG）。

## 2026-11-18 试用落笔与入口清理（本仓库整理；Jarvis 审规则内容）
浩洋原话（北京时间，本轮授权写入 GitHub 并清理已被迭代的历史文件，不授权重写 Git 历史，也不授权改在做任务或外部动作）：「按照这个方式试用一段时间看看」。随后确认业务和项目背景分层写在 MD 里。模型一句的时间戳以本地现行 AGENTS 为准：2026-11-18 11:01。

- AGENTS §6.1 第 3 条：Codex 改为 6.2 astra / 6.2 sol。10-30 旧句移入 `archive/SUPERSEDED.md` S3。ultra / max 的分法、priority 只用 default，不改。
- 新增 `TRIAL_20261118.md`：试用范围、协作、三层资料、状态记录约定、审核边界、通知负担、消耗。不另写一套档位，不改 §6.1 / §6.2 已有数字。
- §6.1 BRIEF 栏目补一句：下一项新任务的「硬门与验收」分列合格标准、必须检查、可选改进、谁能决定。不改已有 BRIEF。
- §5.4：日报版式指向 box 路径，并记下本仓库副本 `grok-collab/digest/daily/FORMAT.md`。说法不在 AGENTS 再抄一遍。
- README §9.3、§9.4 改为指向 §6.1 第 3 条和 §6.2，删掉并列的旧档位和另一套满载说法。§1 去掉不存在的 `refs/` 入口。§8 写明整目录覆盖。
- `skills/codex-dispatch` 选档表与 §6.1 第 3 条对齐，并写明冲突时以 AGENTS 为准、脚本能做的不叫模型。
- `skills/layout-first` 不再自列型号，改指向 §6.1 第 3 条。
- `skills/task-card-sync` 步骤 5：box 旧于 GitHub 时不要同步。
- `tasks/_handoff_chatgpt_20261023.md` 移到 `archive/handoff_chatgpt_20261023.md`，标明不执行。
- 本轮没有改任务卡状态，没有新的业务批准记录，没有改例程、场景参数或冻结数值。
