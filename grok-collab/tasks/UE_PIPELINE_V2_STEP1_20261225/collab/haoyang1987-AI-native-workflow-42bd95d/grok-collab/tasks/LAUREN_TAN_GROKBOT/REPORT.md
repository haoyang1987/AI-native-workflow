# Lauren Tan 公开分享的 AI / Grok Bot 方法：调研回报

供 Jarvis 改写成给浩洋的简报。本文件不是对用户的直接回复，也未改任何规则、未建例程、未发消息。

- 调研完成时间：2026-11-25，Asia/Shanghai（UTC+8）
- 用户原话（t1322u）：调研 Lauren tan 分享的 AI 与 Grok Bot 经验和方法，看哪些我们可以用，结论要带证据
- 本地检索：本会话与 bot 记忆中未发现浩洋此前提供的原链接或文档；工作区也未见以她命名的材料。以下全部来自公开资料，并已尽量用原帖 / 官方稿 / 官方仓库核对。
- 视频处理原则：未声称看过完整视频。AI Engineer 演讲以官方机器转写和官方演讲页为准；2000/2500 PR 演讲与 Lightcone 访谈以公开文字稿 + 她本人帖文为准。

---

## 1. 人是谁

判断对象是 **Lauren Tan**，网上常用名 **Potato / poteto**。

| 项 | 内容 | 依据 |
|---|---|---|
| 姓名 | Lauren Tan | AI Engineer 官方演讲页署名；X 与 LinkedIn 对外身份一致 |
| X | [@poteto](https://x.com/poteto)，user id `2832427459`，显示名 lauren | 2026-11-25 用 X API `get_users_by_username` 核对 |
| 简介（原话） | “grok @bot at @SpaceXSI. react compiler core team, prev cursor, meta, netflix” | 同上，查询当日 |
| 组织认证 | 账号 affiliation 为 SpaceX Super Intelligence（[@SpaceXSI](https://x.com/SpaceXSI)） | 同上 |
| 职位口径 | SpaceXSI / SpaceX Super Intelligence Principal Engineer，做 Grok Bot；此前 Cursor（她自称约 2026 年 3 月加入，约 8 月随收购进入现组织），再往前是 Meta React Compiler、Netflix | 官方演讲页：https://ai.engineer/code/2026/talks/lauren-tan ；2026-09-21 演讲开场仍说 “I work on Grok Bot at xAI” |
| LinkedIn | [laurenelizabethtan](https://www.linkedin.com/in/laurenelizabethtan) | 搜索索引能打开简介；本次用 curl 只拿到 HTTP 302（登录墙），**未在本次会话完整核对其主页正文** |
| 官方技能包 | pstack，GitHub 在 [cursor/plugins/pstack](https://github.com/cursor/plugins/tree/main/pstack)；Grok Bot 插件页 [x.ai/bot/plugin/9717366](https://x.ai/bot/plugin/9717366) | README 开篇 “i'm poteto”；仓库近提交作者名为 lauren |
| 影响力（仅作辨认，不作能力证明） | 查询当日约 33.4 万粉丝；9 月那条方法演讲帖约 474 万次展示 | X API |

**为何认定是这个人，而不是其他 Lauren Tan：** 用户要的是「她使用 AI 和 Grok Bot 的经验和方法」。公开资料里，同时深度分享这两者、且能对上 Grok Bot 产品本身的，就是 @poteto 这位工程师。她既是 Grok Bot 核心团队成员，也是高强度使用者（把 Grok Bot 当 outer loop / 协调者，把执行交给 Cursor Cloud Agent）。未发现第二位同名者在公开场合系统讲 Grok Bot 工作流。

**需要并存的口径：** 2026 年 9 月她自称就职 xAI；11 月演讲与 X 认证已写 SpaceXSI / SpaceX Super Intelligence。这是组织更名或收购后的表述变化，不是两个人。

**不要采信的二手身份：** 有文章把 GitHub `backnotprop` 写成她的账号。官方 pstack 在 `cursor/plugins`，提交者是 lauren / poteto。`backnotprop/pstack` 不应当作她的主仓库。

---

## 2. 建议采用的做法

这些与浩洋现有体系（Jarvis 总控、岗位 Agent、重活交公司 PC/Mac 上的 Codex、Grok 侧重协调与拍板、EXIT / SHA / runner 机器门）是同方向的。建议采用的是**原则和方法**，不是照搬她的软件工厂或自动合入。

### 2.1 把 Grok Bot 当「外环协调者」，执行放到独立工人上，并刻意留空 Grok 的上下文

**她的做法：** 她明确把 Grok Bot 和 Cursor 分工：Grok Bot 连 Slack、Datadog、Sentry 等，做 outer loop（汇总信息、做决策、响应事件）；真正改代码、跑应用、出证据的是 Cursor Cloud Agent。在 Grok Bot 里她会写 “spawn a cloud agent…”，原因是「让 bot 去干别的事，并保持其上下文窗口干净」。她把 bot 看成「管理并监督 cloud agents 的协调者」。

**证据：**
- 2026-09-21 23:01（上海）她本人帖与 38 分钟演讲：https://x.com/poteto/status/2102050467505430555 ；第三方文字稿 00:32:33–00:34:01，https://www.textpurr.com/transcript/how-i-shipped-2000-prs-last-month-trusting-ai-agentsgrok-botlauren-tan （未完整观看视频）
- 原文大意：「Grok Bot is really great at providing what I call the outer loop.… start having your Grok Bots auto-kick off things like cloud agents」
- pstack 指南 Pt.1（2026-09-01 00:09 上海）：https://x.com/poteto/status/2094457600259842065 ；镜像 https://teapawt.org/poteto/article/2094457600259842065 。原话：在 Grok Bot 里「you tell your bot to spawn a cloud agent instead of doing the work itself… I think of my bots more as coordinators who manage and supervise cloud agents。」
- 2026-11-11 AI Engineer 演讲收尾（官方转写约 01:17:31）：Grok Bot 用 connectors 和 routines 拉起 Cursor cloud agents / projects。官方稿：https://ai.engineer/api/code/reading-download/transcripts/lauren-tan.md

**对我们的含义：** 这几乎就是浩洋已经定过的分工（Grok 协调与拍板，Codex 在公司电脑上执行重活），她提供的是更干净的表述和一条操作细则：**总控不要自己做重活，是为了上下文干净，而不只是为了省额度。** 额度紧是额外理由，不是唯一理由。

**建议落地（需浩洋点头后再改规则，此处只建议）：** 在派活说明里写死「Grok / Jarvis 只写 BRIEF、收 EXIT、做拍板；执行在已打开的 Codex 会话或公司机 runner」。禁止再把调研深挖、改包、渲染、长方案写在 Grok 本侧。这与现有纪律一致，是加固，不是新开一条线。

### 2.2 纠错时优先做成「确定性检查」，而不是再往 AGENTS.md 加一行

**她的做法：** 信任结构是倒金字塔：先做代码库 / 架构 / lint / 类型 / 编译器 / 测试这些确定性约束；再叠运行时或形式化验证；最后才用规则、skills、AGENTS.md 这类需要判断的散文。她反复说：每次纠正 agent，先想怎么做成确定性检查，而不是再写一条规则。「最好的规则在代码里。」pstack 的 `/correct` 把同一顺序写成技能：架构 → 类型 → 能指出修法的 lint → 测试 → **最后才写文档或 agent 规则**，因为「agent 跳过文档时什么都不会失败」。

**证据：**
- 2026-07-19 01:10（上海）原帖：https://x.com/poteto/status/2078527882499150286 「refactoring your codebase and choosing a tech stack with strong type systems/compiler diagnostics has far greater impact than AGENTS.md and tweaking your skills.… The best rules are in your code。」
- 2026-11-11 演讲官方转写 01:03:27–01:04:48：inverse pyramid；「whenever you're correcting your agent, think about how you can make that a deterministic check instead of adding another line to your rules or your agents.mmd」
- 官方演讲页同口径：https://ai.engineer/code/2026/talks/lauren-tan
- 9 月演讲稿 00:36:45：先让错误在架构上「categorically impossible」，再静态分析，再 rules / BugBot / skills
- https://raw.githubusercontent.com/cursor/plugins/main/pstack/skills/correct/SKILL.md

**对我们的含义：** 团队已经有 EXIT、SHA、runner、独立校验这些机器门，方向对。风险在于：同类失败重复出现时，容易只在 AGENTS.md / 任务卡里追加散文禁令，门却不升级。灰模轨迹、试玩验收、CSP 填表这类「一眼能判」的错，最该进检查器，而不是再写一段话让下一个 agent 去记。

**建议落地：** 先做一次「重复失误盘点」（不改规则）：列出近几周同一类 FAIL / 返工，标出哪些已有机器门、哪些只写在文档里。对已出现两次的失误，提议把检查加进现有 runner / EXIT 规格，文案放到最后。可用她 `/correct` 的层级作评审清单，不必安装整包 pstack。

### 2.3 运行时验证必须「真的跑起来，并留下证据」，验证工具要做成稳定 CLI，而不是每次让 agent 现写脚本

**她的做法：** 最重要的技能是 verification skill。agent 要自己跑应用、打 trace、截图、录视频，用经验证据证明改动成立。验证技能有两部分：可复用的 CLI，以及（见下条）Feature Map。她专门强调用固定 CLI，避免 agent 每次现写不同脚本。她把验证技能当成关键基础设施，并用 `/maintain-verification-skill` 保养。

**证据：**
- 9 月演讲稿 00:03:52、00:08:37–00:09:18：ControlGlass 通过 Chrome DevTools Protocol 让 agent 跑应用并取 trace；「the control or verification skill really has two components… The first part is obviously a CLI」
- pstack 指南 Pt.1：新功能示例要求 「show me a video and screenshots as proof」；`/swarm` 用来扩大验证样本量
- 2026-08-29 03:04（上海）：https://x.com/poteto/status/2093414407196012990 「/create-verification-skill … is the most important part of creating an agent loop you can trust」
- 11 月演讲官方转写 01:12:01–01:12:10：skills 里用自定义 CLI，「cuts down on token usage and is also testable」

**对我们的含义：** 与现有「完成与否只认 EXIT 机器门（证据路径 + SHA、runner 校验、父端抽查）」高度同构。可加强的是：证据要包含**对象被真实驱动后的产物**（试玩实拖、灰模指定帧、报表对得上源表），并且驱动方式应是稳定脚本/runner，而不是 Codex 每次现编一套。

**建议落地：** 在已有 runner 上补「证据清单」：每个交付类型固定要哪些文件、截图、日志；缺一项就不算过门。不要另起一套 Cursor Cloud 验证工厂。

### 2.4 给产品做 Feature Map（物化记忆），让复现和验收不再靠猜

**她的做法：** Feature Map 被她称作类似 sitemap 的「materialized memory」：每个面向用户的功能写成短文档，写清它是什么、怎么到达、用验证工具怎么驱动、怎样的终态算通过、有哪些坑。起因是 Slack 里用户丢来模糊截图，agent 能跑应用却不知道要看哪里。

**证据：**
- 9 月演讲稿 00:10:15–00:10:54
- pstack `/create-verification-skill`：要求 `.cursor/skills/verify-<app>/features/` 下按功能拆文件，四个标题为 Sub-features、How to get to it (user POV)、Driving it with \<harness\>、Gotchas。源码：https://raw.githubusercontent.com/cursor/plugins/main/pstack/skills/create-verification-skill/SKILL.md （本次 HTTP 200）

**对我们的含义：** 对试玩关卡、商店页、灰模验收镜头、月报取数口径特别有用。这些现在部分存在于 BRIEF / 技能 / 任务卡里，但往往不是「按用户可见功能、可驱动、可判定」的一张图，所以模糊反馈进来时执行岗会猜。

**建议落地：** 选一个正在跑的产品（例如当前网页试玩或一条稳定的灰模验收）做一张 3–5 条的 Feature Map 试点，与现有验收门对齐。先试点，再考虑是否写入技能。不要一上来给所有项目铺开。

### 2.5 先把「内环」做干净，再自动化外环；内环是 slop，自动化只会放大 slop

**她的做法：** 11 月演讲明确警告：如果 inner coding loop 产出的是 slop，自动化这个 loop 只会产出更多 slop，还要砸更多 token。外环（例程自动拉起大量 agent、自动开修复 PR）是「基础打好之后」才做的事。

**证据：** 官方转写 01:16:58–01:17:28，https://ai.engineer/api/code/reading-download/transcripts/lauren-tan.md ；官方演讲页同一段。

**对我们的含义：** 这直接支持浩洋「总控要持续推进，但过门标准不放松」。不该把「继续推进」理解成自动开下一轮或自动当过门；应先修好验收，再加快调度。

**建议落地：** 维持现有「官方结论是 ASK / FAIL 就不改口、不自动开下一轮」。新自动化（例如例程听到消息就派 Codex）只加在已经有稳定机器门的任务类型上。

### 2.6 做「园丁」：坏样本会按模板被复制，拔掉的草要变成不能再长的规则

**她的做法：** 代码库是 agent 最大的输入。权宜之计、过时模式会看起来像「已有做法」，被下一个 agent 复制。她要求有人盯着流入的改动，把反复出现的坏味道清掉，并且「every weed you pull becomes a rule, so it can't grow back」。

**证据：**
- 2026-08-21 05:08（上海）：https://x.com/poteto/status/2090546476464451907 全文见 `quotes_extracted.md`
- 11 月演讲 01:05:45–01:06:11（官方转写）
- 官方演讲页用花园比喻整理过同一论点

**对我们的含义：** 团队的「代码库」不只是 Git 仓库，还包括母版、试玩模板、BRIEF 模板、技能和历史交付。一次将就的灰模或过时包装模板，会被后续批次当成正例。

**建议落地：** 指定园丁职责（可以是 Jarvis 记清单、由对应岗位或 Codex 清理），定期把「不要再复制的样本」从默认模板里拿掉，并把检查写进 runner。不要只在群里说一声。

### 2.7 派活前先让执行方用自己的话复述目标，再开工

**她的做法：** 用语音讲 10 分钟工作流，像给新员工做入职；**发送前先让 bot 用自己的话复述，确认听对了**；并让 bot 把流程存成自己的 skill，以便原样重复。

**证据：** 2026-11-18 03:30（上海）长帖：https://x.com/poteto/status/2122774297840398639 （X API 取到全文）

**对我们的含义：** 低成本、高收益，尤其适合跨岗位或新课题。浩洋有时会觉得总控停在边界或理解偏了；「先复述再执行」能减少空转。不必照搬 10 分钟语音。

**建议落地：** 在较大 BRIEF / 执行说明里加一步：执行岗先用自己的话重述目标、验收门、不可做事项，总控核对后再开工。这是流程约定，不是新例程。

---

## 3. 可选采用，但必须改造成我们的体系

### 3.1 用例程监听反馈并自动复现，但不要自动修复、不要默认打在 Grok 额度上

**她的做法：** 验证技能成熟后，放进 Grok Bot routines 或 Cursor Automations：Slack / 内部反馈一来，就自动派 cloud agent 复现；Feature Map 足够好时，甚至考虑 auto-fix。

**证据：** pstack 指南 Pt.1 镜像；9 月演讲 00:33:44–00:34:41。

**为何要改：** 团队已有飞书事件触发、每日汇总等例程，方向可学。但浩洋明确 Grok 额度紧，重活应下到 Codex；创意 / 投放 / 灰模也不是「复现成功即可自动修」。自动修还会与「不自动改口、不自动开下一轮」冲突。

**若采用：** 只对已有稳定复现脚本的任务做「自动复现 + 把证据和 ASK 卡交回浩洋」，修复必须人工或总控确认。执行端走公司电脑上的 Codex，不在 Grok 本侧硬跑。

### 3.2 pstack 本身（/poteto-mode、/swarm、/correct、/reflect、/reframe）——学方法，不整包接入生产

**她的做法：** pstack 是她日常用的技能包，目标是「写得更少但质量更高」，并在验证可信后做平行扩展。`/poteto-mode` 按 playbook 调度其他技能；`/swarm` 把验证或切分工作并行出去；`/reflect` 在长任务结束后把配方写回技能。

**证据：** https://github.com/cursor/plugins/blob/main/pstack/README.md （raw HTTP 200）；https://x.ai/bot/plugin/9717366 （HTTP 200）；2026-11-24 08:50 她推荐新技能 `/reframe`：https://x.com/poteto/status/2125029185379008573

**为何要改：** pstack 默认模型、Cursor 特有能力（BugBot、Automations、cloud agents）和「软件工程团队」假设，与我们以 Codex + 机器门 + 创意/投放岗位为主的体系不完全重合。整包安装可能把新的模型路由和自动行为带进已锁定的流水线。

**若采用：** 先把 `/correct`、Feature Map、稳定验证 CLI、长任务后 `/reflect` 四条原则，改写成我们自己的技能/清单草案，交浩洋审。不要直接 `/add-plugin pstack` 到生产任务。

### 3.3 「厨师和洗碗工的比例」：不要只加生成岗，要按比例加验收与清理

**她的做法：** 不用 “software factory”，而用米其林厨房：仍然对最终出品负责；line cooks 与 dishwashers 的配置决定质量。

**证据：** 9 月演讲稿 00:00:56–00:01:21。

**为何要改：** 比喻有用，但我们不是餐厅，也不是按 PR 数考核。对应关系应是：生成（渲染、改包、出方案）对验收（runner、实拖、数据对账、创意静音）。

**若采用：** 评估并行上限时同时看验收资源，而不是只加 Codex 会话。

### 3.4 权限按信任阶梯放大（先只读，再行动，再交给它一个结果）

**她的做法 / 她所在团队的公开说法：** Lightcone 里强调像对待新员工一样给 bot 电脑和凭证，并随信任扩大权限。Roman 讲了从任务 → 目标 → 整份工作的信任阶梯，以及内部营销 bot 被给予广告账户和预算的案例。Lauren 本人强调 codebase 是 memory，以及群聊里 bot「没有 EQ、不知道听谁的」。

**证据：** https://www.youtube.com/watch?v=y1-9yeYLJUo ；文字稿 https://sozai.app/transcript/rise-of-ai-coworkers/ ；整理页 https://learnaivisually.com/interview-explained/tan-ugarte-ai-teammates 。营销预算案例在可核对稿中主要是 **Roman Ugarte** 的叙述，不能记成 Lauren 的个人操作。

**若采用：** 继续按岗位最小权限（飞书读写留在 Mac、重活在公司机、拍板只在 Grok 选择卡）。不要给执行 bot 投放预算或付款权限。群聊里保持「需要拍板或实拖才发」，并写清听谁的指令，正好对应她说的「no EQ」问题。

### 3.5 新版本后做「整包 fuzz / 实机巡检」，只出报告和 ASK，不合入

**她的做法：** 每次切新稳定版，Grok Bot 自动拉起 Cursor project，像真实用户一样跑完整应用找 bug，然后开修复 PR 并 auto-merge。

**证据：** 11 月演讲官方转写 01:17:31–01:18:16。

**若采用：** 对试玩包或客户端，可在出包后用现有 runner 做固定巡检，把失败做成带证据的 ASK。不要 auto-merge，也不要在没有稳定门的情况下自动修。

---

## 4. 不建议采用

### 4.1 以自动合入、弱化人工深审为前提的「月数千 PR」模式

她在不同月份的自述是：个人约 2,000 / 2,500 / 3,000 个 PR，团队上月 11,000 个 PR，相对回滚率约 0.5%，并且「most product code that we land no longer really requires deep human review」。这是她在高约束 Electron/React 代码库、强 lint、运行时验证甚至形式化验证之后的结果，且均为**自我报告，未见独立审计**。数字本身也随月份变化（见证据清单）。

浩洋团队的核心产出是素材、灰模、试玩、投放和产品判断，失败成本是品牌、花费和「看起来对但其实错」。把「不再需要深度人工审查」搬过来，会和现有实拖 / 选择卡 / 创意静音机制冲突。

### 4.2 把 Cursor Cloud Agents 当成新的主执行层，替换公司电脑上的 Codex

这是她的执行层，不是我们必须用的工具。浩洋已有常开的公司 PC / Mac Codex 会话、机器门和额度策略。再叠一层 Cloud Agent，会增加成本和审批面，且不一定能操作 Blender、本地素材盘或飞书。

### 4.3 在现有栈上上形式化验证（TLA+ / Lean 等）

11 月演讲提到用 TLA+ 做跨设备通知流模型检查、用 Lean 证部分算法（官方转写约 01:12:16–01:12:30，机器稿有 “TA plus” 这类识别噪音）。对 Grok Bot 这类有并发和跨设备不变量的客户端可能有意义，对当前素材/试玩/灰模流水线过重，不是优先项。

### 4.4 为了「消灭一类错误」而照搬她对 React `useEffect` 的产品代码禁令，或照搬 Dune / Electron 目录约束

这是她们桌面客户端的具体架构选择（官方转写 01:06:50 起）。原则（让一类错误在结构上不可能发生）可学，API 禁令本身不适用。

### 4.5 给 bot 独立的电话、信用卡或广告预算，让它端到端花钱

Lightcone 产品叙事里有「bot 可拥有电话和信用卡」；营销团队给 bot 广告预算是 Roman 举的内部例子，不是已验证的、可直接复制的我们的 UA 流程。在未设硬预算门和浩洋书面批准前，不应采用。

### 4.6 把 PR 数量或「夜里自动合入的条数」当成成功指标

她自己也说，在 agent 出现之前，PR 数量基本是虚荣指标；后来是在**质量不下降**的前提下才谈吞吐。9 月指南原文和 11 月演讲都把质量放在吞吐前面。我们若把「推进」理解成回合数或自动开工次数，就是用错了她的结论。

---

## 5. 仍存问题与不能确认的点

1. **个人 PR 数字不一致：** 2026-09-21 帖文写 2,500；同期演讲第三方稿开场写 2,000；2026-11-11 演讲官方稿写 3,000。团队 11,000 与约 0.5% 回滚只有她的演讲自述，没有公开仓库统计可复核。
2. **LinkedIn 长帖未在本次会话完整打开**（HTTP 302）。搜索摘要里有 pstack、routines、/goal /loop /swarm、cloud agents 通宵跑等内容，这些已在演讲和 X / GitHub 上得到印证，但不宜直接引用未复核的 LinkedIn 原文。
3. **Lightcone 节目精确上线时间：** spoken.md 写 2026-11-16，learnaivisually 写 2026-11-14。未从 YouTube 页核对其发布时间戳。部分「Speaker A」稿没有稳定区分 Lauren / Roman，故营销预算、以 bot 为工作单元等只归到 Roman 或「他们团队」，不记成 Lauren 个人方法。
4. **二手文章中的「15 个助手编制」（1 个 Chief of Staff、3 个 Manager、11 个 Execution）** 未见她本人原帖或官方稿确认，本次不采用。
5. **官方 AI Engineer 机器转写错误较多**（Grabbot、ploy crust、agents.mmd）。关键论点已对照官方演讲页和她的 X 帖；引用时已标注。`https://shared.btbytes.com/2026/all-code-is-slop-except-mine.html` 声称是清理稿，但本次 curl 为 HTTP 403，未使用。
6. **pstack 指南 Pt.2 及以后** 她预告过，本次未找到与 Pt.1 同等可核对的后续全文。
7. 未使用浏览器或桌面子代理；若某页只在登录后可见（LinkedIn 全文、部分 X 文章版式），以 API / curl / 镜像能拿到的文字为准。

---

## 6. 对浩洋团队的一句话结论

最值得学的不是「一个月合入几千个 PR」，而是她反复证明的那条链：

**总控只做外环 → 执行在独立工人上完成 → 用稳定脚本真跑并留下证据 → 同类错误升级成机器门而不是新的一段规则 → 内环干净了再加速。**

这与现有 Jarvis / Codex / EXIT 体系是同一方向。优先落地的应是：加固「Grok 不干重活」、把重复失误做成检查、给核心产品补 Feature Map、派活前先复述。自动合入、Cloud Agent 换执行层、给 bot 花钱权限，不建议采用。
