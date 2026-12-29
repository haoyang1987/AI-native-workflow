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

## 2026-11-19 会话接续与沿途交接（21:12 Asia/Shanghai｜浩洋批准，Jarvis 落笔）
- 在 `AGENTS.md` §6.1 增补沿途记录、继续/整理/新开判断、安全收尾、待批与暂停状态交接及下一项新任务人工试跑；不新增记忆系统，不启用自动切会话。
- 第 2 条补接续指针；分层 BRIEF 条款从“仅会话结束更新”改为重要变化沿途更新、结束收口，保留既有主本写权限、精简交接与不抄全史要求。
- 新增 `START.md` 作为已在 Mac 使用的公司三层规则启动入口主本，接续判断只引用 §6.1，不重复维护细则；Mac 原绝对路径不变。
- 不改现有时长/调用数值、锁、hop、EXIT/ASK、验收与审批门，不重开在做或暂停任务。同步仅限这三份文件；其它项目规则、历史快照与工作区改动保留。

## 2026-11-23 已授权事项接续（浩洋 t1260u，Jarvis 落笔）
- 已写入 AGENTS.md（现为 §3「已授权事项接续」）：明确授权仍有效、上下文与前置条件齐备时，在原批准范围内继续推进，不把知悉性反馈当作新的审批缺口；机器可核的问题不推回浩洋。同一版本、同一范围已核收的有效证据可复用，变更仅复核受影响项；不以此跳过原有硬门。冻结项、安全权限及对外发送的授权边界不变。
- 对应提交 `33e31e0`。当时未记入本 CHANGELOG，2026-11-30 规则去重补记。

## 2026-11-26 课题 Owner（14:15 Asia/Shanghai｜浩洋 t1457u–t1460u，Jarvis 落笔）
- 新增 AGENTS.md §3.1：在途课题各设一名 owner（默认不是 Jarvis），由 owner 主动推进已授权事项并在需要时推 Jarvis 审核；Jarvis 不再做课题日常跟进人。任务卡仍由 Jarvis 落笔（owner 交回当天写），规则层写入权不变。禁止周期性看守例程的既有口径不变。
- 默认可玩素材 / 组内创意库 / K1 / K2 / 孵化 / 发行提效 / 投放与经营诊断 / AI 应用 / 副业 / 英语学习的 owner 见该条。原网页试玩原型线上的试玩 demo 并入可玩素材，不再单设 owner。
- t1464u/t1465u 收窄：不是每个任务都设独立 owner；由 Jarvis 判断「独立 owner / 独立线程」，充分管理调动团队，并把每项产出交到浩洋能看见的地方。发行提效、UA、AI 应用专家改回按需调用的功能岗，不作为课题 owner。


## 2026-11-26 16:54 Asia/Shanghai
- §3.1 补：指挥台（工作台可视化）由 AI 应用专家专职持续推进；与试玩广告无关。发行提效、UA 仍不作为课题 owner。浩洋原话见 t1494u/t1495u。

## 2026-11-27 试玩 demo 制作分工（浩洋在可玩素材聊天确认三分法，Jarvis 评估后落笔）
- 新增 `_rules/PLAYABLE_DEMO_WORKFLOW.md`：Gemini 写创意方案（只写做成什么样），另开 Codex 会话写并冻结技术方案，再另开 Codex 会话只按冻结说明实现；其后可用 Gemini 做效果评审但不改冻结技术决定。制作线负责冻结、实现派工、交接与证据核对。CONFIG/数值仍按 §3 / C15。
- 此流程由一轮 Gemini 控 Codex 试验归纳，作为默认工作流启用，尚未按此全流程实跑，不得写成已验证生产线。不追溯已定稿制作线（含 006 v0.5 改砖）。已授权小改不必走完整分会话。
- AGENTS.md 新增 §2.3（指针与要点）、§4.2 一条交叉引用、§6.3 C22（实现会话只拿冻结说明）。README 附栏补该文件入口。
- 规则层 git 仍有大量既有未提交改动，本条未单独提交、未跑 `_sync_github.sh`。

## 2026-11-27 晚 试玩 demo 工作流 v2（浩洋 t1529u）
- 修订 `_rules/PLAYABLE_DEMO_WORKFLOW.md` 为 v2（SHA256 `9f6cf6c7e6b16b5303a73328446d9e8f27fb1a1994c5c452e1622eb23f55ec42`）：写明 Gemini（审美/效果方案与评审）与 Codex（技术契约、实现、验证）的分工依据；融入研发「原片白盒 · 群岛工坊」编辑器可参考点（机制：tick 轨迹同一模拟重播、演示/手玩同一核心可接管、皮肤与玩法数据分开、9:16 干净导出；不搬该 HTML、不用其运动替代 Rapier、本阶段不建通用编辑器）。
- 浩洋已授权用 v2 在 006 上试跑一轮：底座为已定稿 v0.5 墙高与砖块，不改冻结数值，不出包，不能写成能玩。试跑完成并收口前，仍不得写成已验证生产线。
- AGENTS.md §2.3 同步改为 v2 指针。C22 仍有效，细则见工作流正文。
- 规则层 git 仍有大量既有未提交改动，本条未单独提交、未跑 `_sync_github.sh`。

## 2026-11-27 晚 试玩 demo Codex 档位（浩洋 t1530u / t1531u）
- 技术方案须用 6.2 astra xmax 或 ultra；实现可以（且本轮默认）用 6.2 sol max。已写入 `PLAYABLE_DEMO_WORKFLOW.md` v2 与 006 试跑开工说明。全局 §6.1 第 3 条未改。
- t1531u：006 试跑由可玩素材持续推进直到交出可审核版本，Jarvis 不再做本轮日常跟进。
- 规则层 git 仍有既有未提交改动，本条未单独提交。

## 2026-11-30 规则去重（周一，Jarvis 按 AI 应用专家建议落笔）
- AGENTS.md §2.3 末条与 `_rules/PLAYABLE_DEMO_WORKFLOW.md`：006 本轮试跑的授权范围、冻结尺寸与出包限制降回对应任务卡；工作流主本只保留通用分工、分会话步骤和档位原则（技术方案用 6.2 astra xmax 或 ultra；实现可用 6.2 sol max，具体默认写在任务 BRIEF）。
- `_rules/README.md` BRIEF 写权限与 Codex 新会话交付行，改为与 §6.1 一致：重要变化沿途更新相关栏目，会话结束收口「当前一步/下一步/软注」。
- `START.md` 第 1 条明确：仅下一项新任务加读 TRIAL 中与本步有关的节；在做任务只读 §6，不加不适用的试用约定。
- 补记 11-23 t1260u「已授权事项接续」（commit 33e31e0）此前未写入本文件。
- 2026-11-27 晚 v2 条目所记 SHA256 `9f6cf6c7e6b16b5303a73328446d9e8f27fb1a1994c5c452e1622eb23f55ec42` 与修订前文件不符；修订前 `_rules/PLAYABLE_DEMO_WORKFLOW.md` SHA256 为 `dfac7e31571e4c60d7f9c4b6994d8efd81b948c35afd4fe6efcb62184e5f8a7a`。本轮修订后 SHA256 为 `1821c8827db486ea63559dbfd3bda21fbcb07f7c8d2fbdf42a6ccd6b3137ed45`。
- 规则层 git 仍有既有未提交改动，本条未单独提交、未跑 `_sync_github.sh`。本轮未改 K2.md / NEO.md，未发群、未发浩洋。

## 2026-12-01 给 Codex 同步最终目标（14:45 Asia/Shanghai｜浩洋 t1633u，Jarvis 落笔）
- 浩洋原话：给 Codex 的话，可以把我们最终想要达成的目标也同步给他。
- AGENTS.md §6.1 BRIEF 固定栏目补「最终要达成的目标（做成什么样，不能只写本轮步骤）」；并写明 BRIEF 须把最终目标一并写上，不能只写本轮怎么做、出什么包或冻结约束。
- `START.md` 任务层读取项同步补上最终目标。
- `PLAYABLE_DEMO_WORKFLOW.md` §3.3：派给 Codex 的 BRIEF 须同步最终目标。
- 本条不改冻结数值、验收门或档位。规则层 git 若仍有既有未提交改动，本条先落笔；提交范围另核。

## 2026-12-01 高级模型 BRIEF 须同步课题定位（约 14:50 Asia/Shanghai｜浩洋 t1634u，Jarvis 落笔）
- 浩洋原话：尤其是用高级模型的时候，把我们要做什么东西补充进去，比如试玩demo是希望能够做网页版的原型玩法验证，并能支持录制验证原型的素材视频，之类的完整项目/课题定位和目标。
- AGENTS.md §6.1 BRIEF 固定栏目补「课题定位与完整目标」；并写明尤其用高级模型（如 6.2 astra ultra）时必须写上这条线要做什么、用来干什么，不能只写这一版手感。课题定位是对齐方向，不把未解冻事项写成当前硬门。
- `START.md` 任务层读取项同步补上课题定位与完整目标。
- `PLAYABLE_DEMO_WORKFLOW.md` §3.3：试玩 demo 的课题定位按浩洋原话写入 BRIEF；录屏规格未解冻的，不因此写成当前实现硬门。
- 本条不改冻结数值、验收门或档位。规则层 git 若仍有既有未提交改动，本条先落笔；提交范围另核。

## 2026-12-01 15:48 Asia/Shanghai · 试玩工作流升为 v3（浩洋 t1641u）

浩洋原话：006 与想要的效果差太多，该任务归档，改用新流程做 007：Gemini 出创意案，Codex 做技术方案，Antigravity 与 Codex 同步做执行，之后 Gemini 做独立评审；Codex 档位仍选 6.2 astra ultra；对录屏等需求的要求一样；同步参考研发提供的 skill 和编辑器。

- `PLAYABLE_DEMO_WORKFLOW.md` 升为 v3：默认步骤改为上述四分法；Codex 技术方案与实现均用 6.2 astra ultra；实现改为 Antigravity（Mac，官方入口、新 project）与 Codex（公司 PC，新会话）同步，中间稿不互看；Gemini 对两边做独立评审。同步参考研发 skill 与编辑器，可以其开发架构为底座，但不整份搬模块、不把移动城堡当本条样板。006 v2 试跑归档，不把 006 冻结值带到 007。
- `AGENTS.md` §2.3、§4.2 试玩分会话句、C22 已改为指向 v3。
- 录屏等需求仍写入创意案与技术方案；未解冻的录屏规格不写成当前交包硬门（沿用 t1634u）。
- 007 上色（K2_007A01 COLOR_R1）与 007 试玩线分开，不因本条停止。

## 2026-12-02 17:48 Asia/Shanghai · 市场洞察和调研由 UX 任 owner（浩洋 t1652u）

浩洋原话：把现在的 UX agent 作为市场洞察和调研的 owner，利用之前做的 Codex 话题继续跟他挖掘市场机会；这部分也可以把 Gemini 的意见和反馈加进来做整合分析。

- AGENTS.md §3.1 当前独立 owner 增补「市场洞察和调研：UX」；继续使用既有 Codex 对话「K1｜市场机会洞察」（thread `01a07190-b4f6-77d1-8dae-fec4f1f4e7c0`），不另开平行主会话；分析可整合 Gemini 意见。
- 明确 UX 只作为该课题 owner，不作为 K1/K2/可玩等业务课题 owner。
- 规则层 git 仍有既有未提交改动，本条先落笔，未跑 `_sync_github.sh`。

## 2026-12-03 10:35 Asia/Shanghai · 会话接续规则试用转正（浩洋 t1659s7742）

浩洋原话：转正，范围保持现在这样。

- 「会话接续与沿途交接」从 2026-11-19 至 2026-12-03 的两周试用转为长期沿用。
- 范围仍只限于：沿途落文件；判断继续 / 先整理再继续 / 开新会话；换会话前留下版本、证据、待批和暂停状态。不扩展到收件箱、定时跟进、权限代理或发件箱，也不做自动切会话。
- 按当日复盘约定，本次不改 `AGENTS.md` 规则正文。后续执行上更明确使用「先整理再继续」，并控制任务卡流水账长度。
- 同日约定的「项目制协作试跑」复盘不在本次范围内，未展开也未下结论。
- 规则层 git 仍有既有未提交改动，本条先落笔，未跑 `_sync_github.sh`。

## 2026-12-03 14:55 Asia/Shanghai · Codex 完成后主动叫醒 Jarvis（浩洋 t1660u）

浩洋原话：以后每次交给 Codex 的任务，结束之后主动唤醒 Jarvis 来同步进度，而不是定期轮询。

- 主路径已接通并验收：runner 写出并校验 EXIT/ASK 后，调用执行机本地 notify 脚本立刻叫醒 Jarvis；截止一次性例程仍只作兜底，禁止周期性看守例程。
- 已更新 `AGENTS.md` §6.1 第 5 条通知通道，以及 `skills/codex-dispatch/SKILL.md` 步骤 5、7。密钥与 URL 不入库。
- 规则层 git 仍有既有未提交改动，本条先落笔，未跑 `_sync_github.sh`。

## 2026-12-07 Asia/Shanghai · 周一规则去重（任务级编号与会话 id 降回任务卡）

依据 AGENTS §0：项目层/本层里出现具体编号、或出处只有一张卡的条目，降回任务卡。对照 11-30｜12-06；11-30 已落笔项不重复。

- AGENTS.md §2.3：删除「006 的 v2 试跑已归档」句，改为「已归档试玩的状态与限制写在对应任务卡，不写入本层。」
- AGENTS.md §3.1 指挥台条：去掉具体试玩编号，改为「与试玩广告、可玩方案不是一回事」。
- AGENTS.md §3.1 市场洞察条：去掉具体 Codex 会话标题与 thread id，改为沿用既有主会话，会话标识写在对应任务卡。
- `PLAYABLE_DEMO_WORKFLOW.md`：出处段保留 v3 四分法与档位，去掉任务编号；通用化为「不要把已归档试玩的冻结数值、坐标或实现会话带到新任务」「不 resume 已归档任务的会话」。
- 006 归档与发包限制仍见 `WEB_GAME_AI_RESKIN/TASK.md`；007 不沿用已归档会话见 `workflow_v3_007_playable/TASK.md`；市场洞察主会话见 `SLG_CREATIVE_TREND/TASK.md`。
- 规则层 git 仍有既有未提交改动，本条先落笔，未跑 `_sync_github.sh`。

## 2026-12-13 Asia/Shanghai · 工作流全文复核版落地到盒子工作副本

依据浩洋“全部按照推荐的方式修改吧，让 Codex 来主导这次修改”。按 workflow_astra_restructure_20261213 全文复核版处理，未部署到运行盒子。

- 01–03、08–12、14–15　START / AGENTS / README 收窄默认阅读。新修正即时生效，Jarvis 维护主本与摘要，runner 维护锁、验回执、完成通知。运行参数只维护在 skills/codex-dispatch/runtime.json。会话整理提醒与接管条件分开。锁接管改为「进程确认已死且超过 stale_after_minutes（90）无心跳」，依据是全文复核版第 11 条及浩洋 12-13「全部按照推荐的方式修改吧」。旧号查 README。
- 04–07、14、17　原 §6.3 专业部分按 C 编号迁至 PRODUCTION 与对应技能。Phaser 产品与原型分流。demo v4 默认同一 Codex 会话完成技术冻结、实现和复核，指定对照才双路。归因实验控制变量，关联修复可同版。保留项目要求，未确认的单线经验不直接升层。
- 12　原试用约定移入 archive/TRIAL_20261118.md。仅 12 月 3 日确认的接续和沿途交接转正。其余不因归档获得授权。
- 13、16　TASK 汇总字段保留只读兼容，不触发派活。按版本与授权交接，禁止自动跨项目分发。未运行同步、通知、外部作业或机器切换。

## 2026-12-22 Asia/Shanghai · 按 main 接手说明整理 box 运维规则

依据：浩洋 2026-12-22 13:44「从今天起你负责 AI 素材工作流的日常统筹……业务规则以 main 为准，你的 box 规则只留派活、飞书、群聊、额度这些运维内容」；main `docs/orchestration/grok-handoff.md`「box 规则怎么改」。

四条规则调整，浩洋 2026-12-22 13:47 在拍板卡上对四条都选了建议方案（与 main `docs/adr/0005-four-rule-adjustments.md` 一致）。生效范围：从下一个新任务起，已在做的试玩保留原栈和原流程。
1. 录屏试玩：看完整成片即可定稿，上线的试玩广告仍要实拖。（§2.1）
2. 布局示意图：只在新玩法、新场景时先出。（C11、layout-first）
3. 双路实现：再跑 3 到 5 轮，每轮记胜出方，之后只留一路。（§2.3、C22）
4. 默认栈：新 demo 用 `packages/playable-core`，已在做的保留原栈。（C5、C6、PLAYABLE_DEMO_WORKFLOW）

- 各文件开头加「业务规则以 GitHub main 为准」。
- `AGENTS.md`：保留 §0、§1、§3/C14、§3.1、§4、§5/C19、§6、C8/C9、C15；§0 业务规则升层目标改为 main，经 PR 由浩洋合并；§2.1 按第 1 条改写；§4 补 C17 保留、C16 标暂停、终端分工（网页线 Mac、UE 线和抓数公司 PC、家里 PC 不派活）；新增 §6.1，BRIEF 加创意单号、label、线路三栏。
- `PRODUCTION.md`：改为旧 C 编号索引。C1–C3 指向 main `docs/data/material-matching.md#内部编号`；C4、C7、C10、C13 指向 WEB 线制作规矩；C5、C6 指向 WEB 线技术栈；C11 指向两份线路说明；C18 指向 UE 线模板化；C21 指向工作流三层检查；C22 指向 WEB 线；C16、C20 标暂停；C8、C9、C12、C14、C15、C17、C19 保留在 box。
- `PLAYABLE_DEMO_WORKFLOW.md`：默认栈改为 `packages/playable-core`；双路改为限时对照 3–5 轮；布局示意图按第 2 条；录屏试玩定稿按第 1 条。
- `skills/layout-first`：适用范围收窄为新玩法、新场景。
- `skills/phaser-playable-release`、`skills/video-gate-review`、`skills/task-card-sync`：业务条文改为指向 main；Phaser 出包技能注明只用于保留 Phaser 原栈的在做试玩。
- `skills/blender-greybox-delivery`：标暂停，原文保留。
- `K2.md`：保留编号、试玩摇杆；灰模口径标暂停；其余内容原文存 `archive/K2_other_sections_before_20261222.md`。
- `NEO.md`：neo 已结束，移到 `archive/NEO.md`，原文不改。
- `START.md`、`README.md`：改为先读 main，旧编号表指向制作通则索引。
- 本次只改 box，未 git commit，未同步 grok/collab，未改 main。整理前的 `_rules/` 全文备份在 box `/workspace/orchestration_handoff_20261222/rules_before/`。`PLAYABLE_COMMON_RULES_v1.1.html`（Phaser 在途产品包规范，含“定稿必须实拖”）未改。

## 2026-12-22 Asia/Shanghai · 补记素材模板规范的参数范围预批

依据：main `6b770b3` 合并素材模板规范；main `docs/orchestration/grok-handoff.md` 将 C10、C15 标为浩洋已确认；main `docs/lines/templates.md`「参数范围预批」写明 2026-12-22 浩洋批准。

- `AGENTS.md` C15 加一句：模板预批范围内的数值改动不算“改数值”，Jarvis 可直接放行；越界仍报浩洋。只有“可用”模板适用。2026-12-22 之前已冻结 CONFIG 的在做试玩不适用。
- `PRODUCTION.md` C10 改为指向网页线制作规矩，并指向模板规范的参数范围预批。
- 未改 main，未同步 grok/collab。

## 2026-12-22 14:26 Asia/Shanghai · 浩洋定 K3 素材先不挂靠项目

浩洋原话：「K3素材先不挂靠在项目下」。

- K3 素材继续按 label name 记录和汇总，不挂到 K1、K2 或其他项目下。
- `project/K3` 的 `PROJECT.md` 里“投放时挂在哪个项目下：未知，待浩洋确认”尚未改。项目分支的写入没有在这里执行。
- 叫号命名规则：浩洋 14:20 说算通用的。NAS 文件名可见格式为 `KOA_<编号><类型><变体>_<画幅>_<语言>_<三位代码>_<日期>_<制作方>_<描述>`。有没有可自由填写的字段仍未确认。

## 2026-12-25 00:05 Asia/Shanghai · 统一完成通知出口（浩洋 2026-12-24 23:25；00:03 改口：本对话通知）

浩洋原话要点：所有执行方做完走同一通知出口；Codex 会话用 config.toml 的 notify，只在看到本轮 EXIT 时才发；收到通知后马上更新任务卡并在 Jarvis 与浩洋的本对话里通知他；截止兜底只留一次，删掉定时查看例程；公司 PC 与 Mac 各派 2 分钟测试（测试结果待跑）。

### 机器侧
- 公司 PC / Mac 的 `~/.config/codex-dispatch/` 新增 `notify_dispatch.py`（会话 notify 包装）、`notify_done.py`（Orca/Gemini/手工人出口）、`forward_cmd.json`（保留原 computer-use）；更新 `notify_exit.py`（`_notify_dispatch.sent` 去重）。
- 两台 `~/.codex/config.toml` 的 `notify` 改为调用包装程序；原 computer-use 路径写入 `forward_cmd.json`。备份：公司 PC `config.toml.bak_20261225_000551`，Mac `config.toml.bak_20261225_000446`。
- runner 仍直接调 `notify_exit.py`，与会话侧靠同一去重键避免双发。
- Orca：经 Codex 的窗格已由会话 notify 覆盖；独立收尾用 `notify_done.py`，BRIEF 写明。Gemini（`agy`）无结束钩子，派活 BRIEF 要求结束时调用 `notify_done.py`。家里 PC 不改。

### 规则侧（box 运维，未推 GitHub）
- `skills/codex-dispatch/SKILL.md` §5、`AGENTS.md` §6：统一出口、去重、只在本轮 EXIT 时发、截止兜底一次、不定时查看；收尾改为更新任务卡并在本对话通知浩洋（按 00:03 改口，不写飞书私聊）。

### 测试
- 2026-12-25 00:22 起，公司 PC 和 Mac 各直接启动一个不经 runner 的 Codex 会话做约 2 分钟测试，用来验证会话 notify。
- 公司 PC：00:22:10 启动，00:22:26 写出 review/EXIT.txt（result=PASS），notify_dispatch.log 在 00:22:31 记录 notify_exit rc=0、http 200。
- Mac：00:22:12 启动，review/EXIT.txt 为 result=PASS，notify_dispatch.log 在 00:22:34 记录 notify_exit rc=0、http 200。
- 两台都在结束文件写出后约 5 到 8 秒把通知送到了通知入口。但 Jarvis 这边没有被这两次通知叫醒，浩洋在本对话里 1 分钟内没有收到完成消息。按「1 分钟内本对话收到完成通知才算通过」，这次测试未通过。断点在通知送达入口之后、转到本对话之前。

未跑 `_sync_github.sh`（会推送，先不跑）。例程改动由 Jarvis 主会话处理，本轮未碰例程、未发飞书。

### R2 改造与重测（2026-12-25 12:09–12:17 Asia/Shanghai）
- 浩洋 12:09 确认三点修改：「Codex 完成后通知」（id `codex`）投递改为 `app_chat` 直接发本对话（任务名放最前面、每个任务单独一条，不再绕 WakeParent）；核对改短为轻量化检查（只核 EXIT 存在、本轮写出、结果一致后即发消息，任务卡与兜底暂停延后）；例程侧加 `/workspace/tasks/_notify_dedupe/` 原子去重锁防止 runner 与会话双发。
- R2 测试（两台各 `codex exec` 约 2 分钟，不经 runner）：
  - Mac（`NOTIFY_TEST_MAC_R2_20261225`）：12:13:39 启动 → 12:15:39.8 写出 `review/EXIT.txt`（PASS）→ 12:15:50 通知 http 200 → 12:15:59.3 例程建立去重锁（+19.5 秒）。
  - 公司 PC（`NOTIFY_TEST_OFFICE_R2_20261225`）：12:13:50.8 启动 → 12:15:56.5 写出 `review/EXIT.txt`（PASS）→ 12:16:01 通知 http 200 → 12:16:14.5 例程建立去重锁（+18 秒）。
- 每台仅 1 条通知和 1 个去重锁，无重复；两条完成消息均于 12:17 自动送达本对话（EXIT 后约 1 分 05 秒–1 分 20 秒）。12:20 浩洋确认「这个通知的时效性可以，就这样吧」，验收通过。核查当前启用例程，已无固定间隔定时查进度的例程。

## 2026-12-25 18:44 Asia/Shanghai · main 按「工作流 + 课题」重排（PR #12）后改 box 路径

依据：浩洋 2026-12-25 t2234u「把 box _rules/、在途任务卡和 BRIEF 里指向 main 的旧路径改成新路径，包括 C12 的复刻路径和今天发你的素材规律库指令」。PR #12 只搬家，规则内容没变。

- `_rules/` 现行文件（AGENTS、K2、START、README、PRODUCTION、PLAYABLE_DEMO_WORKFLOW、skills 下 blender-greybox-delivery / layout-first / phaser-playable-release / video-gate-review）里的旧路径改为新路径：`docs/workflow.md` → `workflow/README.md`；`docs/orchestration/` → `workflow/`；`docs/lines/`、`docs/data/` → `workflow/lines/`、`workflow/data/`；`docs/adr/` → `decisions/`；C12 复刻路径 `playable_reference_workflow/` → `reference/playable-reference/`；`packages/playable-core`、`packages/video-studio` → `tools/packages/...`。
- 在途任务卡和 BRIEF：`CREATIVE_PATTERNS_20261225`（TASK、STAGE0_BRIEF；计划副本加路径说明，原文不改）、`ENTRY_TO_VALUE_20261222`（TASK、BRIEF_P0、BRIEF_P1 补现路径说明）、`K2_006A01/BRIEF.md`（C12 复刻路径）、`UE_EFFECT_LIBRARY_20261215/流程.md`（素材规律库路径）。浩洋原话引用保留原文。
- `_rules/archive/`、本文件历史条目、各任务目录里的派活规则快照和计划原文副本不改，只作追溯。

## 2026-12-28 10:25 Asia/Shanghai · 每周规则去重检查收口（AI 应用专家周检交接）
- `_rules/PRODUCTION.md` C12：补注视频原文档对应的 Blender 灰模 + Seedance 线路当前**暂停**、仅作追溯，与 C16、C20 口径对齐。
- `/workspace/tasks/INDEX.md`：`K2_SCN01`、`K2_006A01`、`K2_007A01` 状态栏统一标明「暂停（随 2026-12-22 Blender 灰模线暂停）」，并括号保留原停驻点便于追溯。
- 在 `/workspace/tasks` 本地 git 对 `_rules/` 与 `INDEX.md` 做专门提交（未推 GitHub），方便后续周检直接 `git diff` 对照。
