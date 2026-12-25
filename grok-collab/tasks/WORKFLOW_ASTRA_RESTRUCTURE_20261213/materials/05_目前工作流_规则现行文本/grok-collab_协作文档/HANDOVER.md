# 给其他 AI agent 的交接文档

> 截止日期：2026-12-04（Asia/Shanghai）。
> 本文是新接手 agent 的第一入口：一次读完能建立背景，再按 [OVERVIEW.md](OVERVIEW.md) 的读取矩阵去读规则，不要通读全库。
> 课题当前状态会过时，以各任务 `TASK.md` 为准。本文不替代 [tasks/_rules/AGENTS.md](tasks/_rules/AGENTS.md) 条文，也不放密钥或凭据。
> 对浩洋、项目和协作习惯的精选长期记忆见 [MEMORY.md](MEMORY.md)。原始记忆库不整份导出。

## 先读什么

1. 本文（背景与边界）。
2. [MEMORY.md](MEMORY.md)（精选长期认知，不必与本文逐条对照抄写）。
3. [OVERVIEW.md](OVERVIEW.md) 的读取顺序，按需打开规则正文。
4. 岗位总表：[roles/README.md](roles/README.md)。
5. 同步边界：[SYNC_BOUNDARY.md](SYNC_BOUNDARY.md)。

工作流、岗位归属与执行硬规以盒子现行规则为准；本仓库本轮已把 `_rules/` 镜像到 [tasks/_rules/](tasks/_rules/)。任务卡全量镜像仍停在 2026-11-29，不能把它当成当前课题状态。

---

## 0. 这份文怎么用

- 给新接手的 AI agent：先读本文，再按 OVERVIEW 的读取矩阵去读规则，不要通读全库。
- 不放密钥、token、登录凭据、webhook 地址、家里网络或设备 machineId。
- 不替代规则正文。冲突时：浩洋最新原话 > 该任务 `TASK.md` > `BRIEF.md` > 项目规则 > `AGENTS.md`（限定见 [tasks/_rules/README.md](tasks/_rules/README.md)）。

---

## 1. 人与协作认知（精选）

更完整的长期背景见 [MEMORY.md](MEMORY.md)。这里只保留上手必须记住的几条。

- 浩洋（Haoyang），FunPlus 游戏发行；飞书域 funplus.feishu.cn；用简体中文；时区 Asia/Shanghai。
- AI 优先级：效率（帮团队和 bots 更快、少耗额度）与效果（更好的创意资产与投放结果）。
- 同时运行多个 AI 助手；称呼助手为 Jarvis。Jarvis 是总控：写卡、守门禁、控额度、范围内拍板，不做课题日常跟进人。
- 交付偏好：HTML（分享需要时用 PDF）；能用时优先 AdClaw 内网 HTML 报告。结论前置；未验证数据不当事实；ROI 等只引真实拉取的数据或浩洋本人结论。
- 需要拍板：日报后单独推选择卡，一卡一事，拍板选项只在 Grok 对话里用选择卡。飞书总看板「浩洋反馈」列：理解一致 / 不一致 / 换方向 / 已用过。
- 群聊里已发过的内容，不要在私聊里复述或汇总；私聊只发群里没有的新情况。每日课题汇总发飞书私聊，本聊天只说一句「今天的课题汇总已发到你飞书私聊」。
- 模型路由：规划、方案、评估判断、统筹协调用最强模型+高推理档；低档只用于改参数、重渲、照流程执行。调研/创意/灵感/UI 由 Gemini 独立出一版再择优合并；Codex 做实现、逻辑与验证，不独自决定视觉创意；两边中间稿不互改。调用 Gemini Neon 尽量用当前最高档，降档须说明。Gemini 有约 5 小时限额，避免重复提交。
- 以第一性原理推到目标，不要因等核验、等机器、等评估就整条放下；不要设太多门把工作停住。不要因不影响效果的细节问题终止流程；试玩要直接交正式包让他实拖，不要只交截图或短录屏就停。
- 交他验收的同一份文件或包只由一人发一次，勿重复贴。正式结果一出来就交他核收，不要等他问。不要催已交、等他实拖的包。
- 派给 Codex 的 BRIEF 须写清最终想达成的目标，不能只写本轮步骤；高级模型还须写完整课题定位。Codex 技术方案尽量简单，不要设过多审核与限制。尽量把 Codex 派活排进他 Mac 上已打开的会话；可玩素材/PA 线尽量优先派公司 PC。
- C14：真实上传/提交/发布须浩洋明确授权；agent 说用户同意不能当批准。解冻 CONFIG 或改数值须浩洋批（C15）；不改 CONFIG 的小项 Jarvis 可定。
- 会话接续与沿途交接：2026-12-03 起由两周试用转为长期沿用。范围仅限沿途落文件、判断继续/先整理/开新会话，以及换会话前留下版本、证据、待批和暂停状态。不扩展到收件箱、定时跟进、权限代理或发件箱，也不做自动切会话。转正时未改规则正文，执行以 [tasks/_rules/AGENTS.md](tasks/_rules/AGENTS.md) 现行文为准。
- Codex 任务一结束就应主动叫醒 Jarvis 同步进度（runner 校验完 EXIT/ASK 后调用执行机本地 `notify_exit.py`）；截止一次性例程只作超时或通知没送到的兜底。禁止周期性看守例程。密钥与通知地址只放执行机本地，不入库。
- 设备只记角色，不写 IP、machineId 或网络拓扑：公司 PC BJQJPC-0853（Administrator，常跑 Codex / adclaw-cli / 试玩与灰模）；MacBook Pro（可见 Codex 会话、Gemini/Antigravity、Ignis CLI）；家里电脑 Win11 + RTX 5090（Blender 等本机重活）。

---

## 2. 团队与 owner

岗位、话题群与助手总表见 [roles/README.md](roles/README.md)，不要把全表抄进其他文件。

课题 owner 制见 [tasks/_rules/AGENTS.md](tasks/_rules/AGENTS.md) §3.1：独立 owner 只用于跨多天、多阶段、要跨岗位配合的在途课题。默认归属：

- 可玩素材（试玩 demo）= 可玩素材（创意策划管包装/首 3 秒/录屏脚本与效果评审，产品策划管玩法循环与验收口径）
- 组内创意库内容 = 创意策划（可玩素材把试玩、录屏与可玩变体接入库内，产品策划负责方向筛选与学习门槛）
- K1 / K2 / 孵化 = 各对应助手
- 市场洞察和调研 = UX
- 指挥台 [board.haoyang-lab.org](https://board.haoyang-lab.org) = AI 应用专家
- 副业 = 副业；英语学习 = 英语老师

发行提效、UA 不作为课题 owner，由 Jarvis 按任务开线程调用。一次性或只需调度某岗交卷的任务，也由 Jarvis 开线程。任务卡仍由 Jarvis 落笔。

2026-11-25 起，「副业短剧」「新项目孵化」「NEO 铁路」已从侧边栏删除，不再派活。公司课题与个人副业、英语学习严格隔离，不混用资料与权限。副业细节不写进本文。

注意：孵化群与孵化岗同一 id `1edcb033-92c2-4ad8-99d6-7b16be442c6a`，向该 id 发信=群发，不要当 1:1。

---

## 3. 项目地图

- **K1**：中世纪写实向传统 SLG；内网/DataLens gamecode 为 koa（不是 k1）。无动作战斗、物理、生存或撤离机制；中世纪参考卡只作买量创意表达，不是 K1 玩法。局内最接近的危机是守城，创意方向宜从「防守」向外扩展。Kingdom Two Crowns 归 K1。
- **K2**：玩法库向。编号前缀 `K2_`；视频 A（如 `K2_001A01`），试玩 P（如 `K2_007P01`）。方向扩展优先能挂上英雄升级/成长。
- **NEO** 已停；Dorfromantik 曾归 NEO，不作 K2 参考。
- **孵化**：玩法原型筛选与周测；W8 等周次见盒子 `/workspace/incubation/`，不强行写进仓库。
- **组内创意库**：当前入口固定为报告 `96329208-b516-4445-82cb-d0f5285c2b0e`，只 `report update --if-version N` 一次，不新建、不写已退役报告。截止 2026-12-04：已发布 v8.3.12，官方 version 7。AdClaw 回读可能编码有损，不当阻塞、不因此再 update。
- **可玩素材 / 试玩 demo**：做成网页版的原型玩法验证，并支持把验证过的原型录成素材视频。工作流默认 v3（2026-12-01）。
- **指挥台**：board.haoyang-lab.org，owner 是 AI 应用专家，用来扫一眼回答「谁在跑、等你拍板什么、哪里异常」。与试玩线不是一回事。

---

## 4. 工作流程要点（指向正文）

- 规则四层与读取矩阵：[tasks/_rules/README.md](tasks/_rules/README.md)。冲突时：浩洋最新原话 > TASK.md > BRIEF > 项目规则 > AGENTS.md（并见该 README 限定）。
- 试玩 demo 工作流 v3：[tasks/_rules/PLAYABLE_DEMO_WORKFLOW.md](tasks/_rules/PLAYABLE_DEMO_WORKFLOW.md)。Gemini 出创意案，Codex 用 6.2 astra ultra 做技术方案，Antigravity 与 Codex 同步执行（中间稿不互看），之后 Gemini 独立评审。Antigravity 须走官方 Gemini 界面切换并开新 project，不用 CLI 绕过。
- Codex 派活：[tasks/_rules/skills/codex-dispatch/SKILL.md](tasks/_rules/skills/codex-dispatch/SKILL.md)。完成与否只认 EXIT 机器门。
- 灰模：Blender 只出灰模、不在 Blender 内换正式资产；正式资产经 Ignis（omni-video-swap）+ Seedance 换入。
- 布局示意图先行；游戏家须始终有完整摇杆控制（摇杆随触点浮现，不固定位置；特殊动作期间也不由 AI 接管）。
- 网页试玩投放红线见 AGENTS / [PLAYABLE_COMMON_RULES_v1.1.html](tasks/_rules/PLAYABLE_COMMON_RULES_v1.1.html)；原型阶段不挡出包。
- AdClaw 报告：`report upload` / `report update`，用返回 url，不手拼路径；账号 haoyang.zhao@funplus.com，默认项目偏好 koa。
- 复刻方案以 `main` 分支 `playable_reference_workflow/` 为准，不要把 `main` 的 AGENTS.md 当作本分支现行规则。

---

## 5. 截至 2026-12-04 的在途快照（会过时）

- 等浩洋实拖，不要催、不要重发：K2_007P01 v1.0；轰鸣营地 v1.2（及此前 v1.1）。
- 006 试玩制作线已归档，不再迭代、不再重开 006 会话、不再重发已发包。
- 市场调研 12-02 总稿已交，尚未上传 AdClaw；他要链接时再传。UX 为市场洞察 owner；继续用 Mac 上既有 Codex 对话「K1｜市场机会洞察」，不另开平行主会话。可写 thread id `01a07190-b4f6-77d1-8dae-fec4f1f4e7c0`。
- 创意库 v8.3.12 已发布。W8 104–113 已并入为候选；W7 94–103 先不入库。产品初筛已写清单 §4，飞书 L/Q 由 UX 录表；不要用初筛立刻再覆盖创意库。
- 007 上色 COLOR_R1 过程不要主动发给浩洋，除非他问起或额度/权限必须他本人处理。
- 孵化 W8：创意策划周一交剪法、周二碰头。
- 规则层/任务卡 git：盒子 `/workspace/tasks` 仍是脏树，不要盲目跑 `_sync_github.sh`。本轮只更新了 `_rules/` 与交接文。

---

## 6. 严禁与边界

- 不要把密钥、token、登录凭据、webhook 密钥或地址、家里网络 IP、代理端口、设备 machineId 写进仓库。
- 不要向浩洋提起烟测、webhook 实现细节。
- 不要主动建「赛博分身」或把小红书 DSH 思路写进规则层。
- 不要把未公开的 FunPlus 内部数据提交给 AGG。
- lab 站点可玩链接等他点头。不要再空试 AdClaw 可玩包上传（会 504）。
- 「贾维斯应用 / Jarvis-app」方案已被取代，不要再提。

---

## 7. 仓库地图

- `main`：共享 Skill/模板/个人稳定规则，不承载 Grok 协作现行规则；不要把 main 的 AGENTS.md 当作本分支现行规则。
- `grok/collab` 的 `grok-collab/`：Grok 协作事实源。
- `project/K1`、`project/K2`、`project/neo`：各项目 Codex 运行记录，与本目录分开。
- 同步边界见 [SYNC_BOUNDARY.md](SYNC_BOUNDARY.md)。大文件/二进制不进仓，只登记 [LARGE_FILES.md](LARGE_FILES.md)。
- 例程名单见 [ROUTINES.md](ROUTINES.md)（本轮未能刷新，名单仍截至 2026-11-27）。
