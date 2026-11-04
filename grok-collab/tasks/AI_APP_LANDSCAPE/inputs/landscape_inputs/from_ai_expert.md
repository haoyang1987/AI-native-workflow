# AI 应用实践图谱 · AI应用专家补料

- 日期：2026-11-03（Asia/Shanghai）
- 岗位：浩洋团队「AI 应用专家」执行器
- 课题：`AI_APP_LANDSCAPE`
- 落盘：`/workspace/echo/reports/ai_app_landscape_inputs/from_ai_expert.md`
- 主口径：赋能**海外买量 SLG**发行与团队；启示另覆盖学习（英语/MBA/Echo）、副业（小工具/短剧）
- 副业隔离：副业账号 / 素材 / 内网 / 密钥 **与 FunPlus 公司严格隔离**
- 机制借鉴：卡兹克式骨架（事件驱动、Skill、本机 Agent、人批高风险）；**内容不做泛 AI 自媒体选题**
- 证据纪律：粉数、星标、链接均本轮工具核实；找不到写「未核实/待验证」；主张标【事实】【假设】【待验证】
- 与卡兹克报告关系：卡兹克已有详细报告 [`/workspace/echo/reports/khazix_ai_practice_20261103.md`](/workspace/echo/reports/khazix_ai_practice_20261103.md)；本文件引用其结论，重点补 **其他** 高活跃「讲怎么用 / Agent / Skill / 工作流」实践者

---

## 1. 结论先行（半页内）

### 当前框架共识（3–5 条）

1. 【事实】Agent 的可操作定义收敛为「**工具在有界循环里达成目标**」（Simon Willison；Anthropic tools-in-a-loop 同向）。落地时先设计**目标 + 工具 + 停止条件**，而不是先堆 MCP。
2. 【事实】Skill/`SKILL.md` 成为跨产品的 SOP 载体：元数据常驻、正文按需加载、脚本做确定性步骤（Anthropic Skills 文档；卡兹克 / 宝玉同构）。改流程改 Skill，不改调度中枢。
3. 【事实】高杠杆工作流是「**事件/定时触发 → 规则路由 → 本机/常开 runner 执行 → 人只批高风险**」（卡兹克中台；OpenClaw Mac Mini；Every Slack 共享 Agent 的人批/纠错）。
4. 【事实】模型与会话要分工：研究只读 / 计划落盘 / 实现新会话；审查用另一会话或另一模型；中间产物落文件、子 Agent 只传路径（swyx R-P-I；宝玉五步；Claude Code best practices）。
5. 【假设】对海外买量 SLG，最短闭环是把现有流水线（素材 / playable / 竞品情报 / 团队协作）各封成 **一任务一 Skill**，接家里 PC Codex + Jarvis 编排，而不是新建「全能增长 Agent」。

### 近未来趋势（3–5 条）

1. 【事实】团队共享 Agent（Slack/飞书频道可见）比个人私聊 Agent 更利于流程扩散：纠错当场沉淀成 Skill（Every）。
2. 【事实】确定性护栏上移到 harness：deny/ask、Stop hook、sandbox、人批合并——`CLAUDE.md` 只写「模型看不到的知识」（Claude Code best practices）。
3. 【假设】常开本机 Agent（家用/专用机）会继续主流：登录态浏览器、国内站点、密钥边界都更适合本机，云只做轻量中台（卡兹克；OpenClaw 专机指南）。
4. 【假设】游戏 / playable 侧会出现「引擎路由器 + 领域 Skill 包」标准件（gamedev-skills 已验证 Phaser 等），发行团队可抄「router 选技能」而不是手填 prompt。
5. 【待验证】海外 UA 机构是否已把「素材变体 × MMP 回传 × 人批投放」整条做成公开可抄 Agent 流水线——本轮未找到可复现的完整公开 SOP（仅有行业文章级描述）。

---

## 2. 人物/团队速览表（≥8，含卡兹克）

| # | 对象 | 类型 | 主阵地（本轮核实） | X 粉（API 2026-11-03） | 一句话价值 | 可抄动作（摘要） |
|---|---|---|---|---|---|---|
| 1 | 数字生命卡兹克 | 个人+开源 | [X @Khazix0918](https://x.com/Khazix0918)；详报见本地报告 | ≈103,305 | 事件中台+Skill+本机 Mac+飞书人批 | 复用已有报告；装 AIHOT / 写 `rules` |
| 2 | Simon Willison | 个人工程实践 | [simonwillison.net](https://simonwillison.net/)；[X @simonw](https://x.com/simonw) | ≈249,216 | 设计 agentic loop：目标/工具/沙箱/凭证 | 写 `AGENTS.md` 示例命令；YOLO 进沙箱 |
| 3 | swyx（Latent Space / AI Engineer） | 个人+社区 | [latent.space](https://latent.space/)；讲稿转写 [TalksIntel](https://talksintel.ai/ai-ml/conferences/aie-eu-2026/running-ai-engineer-with-ai/)；[X @swyx](https://x.com/swyx) | ≈210,090 | Research→Plan→Implement；agents.md / skills | 三会话拆分；MCP 按任务开关 |
| 4 | Dan Shipper / Every | 团队产品实践 | [every.to Introducing Every Agent](https://every.to/on-every/introducing-the-every-agent)；[X @danshipper](https://x.com/danshipper) | ≈144,776 | Slack 共享同事 Agent；纠错→存 Skill | 公开频道委托；「save as skill」 |
| 5 | 宝玉（@dotey） | 个人+开源 Skill | [baoyu.io 五步框架](https://baoyu.io/blog/2026/01/10/agent-skills-replace-workflow)；[JimLiu/baoyu-skills](https://github.com/JimLiu/baoyu-skills)（≈27,238★） | ≈264,968 | Workflow→可组合 Skills；中间文件落盘 | `npx skills add jimliu/baoyu-skills`（按需） |
| 6 | 歸藏（@op7418） | 个人+开源 Skill | [X @op7418](https://x.com/op7418)；[Humanizer-zh](https://github.com/op7418/Humanizer-zh)（≈21,875★）；公众号转述 [4 Skills](https://mp.weixin.qq.com/s/6O2CEmtSR86O6MmBzg9gWg) | ≈185,681 | 场景化 Skill（去 AI 味/PPT/内容） | clone 到 `~/.claude/skills/`；一场景一 Skill |
| 7 | Anthropic（Skills + Claude Code） | 官方实践规范 | [Agent Skills 概览](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview)；[skills 仓](https://github.com/anthropics/skills)（≈187,012★）；[CC best practices](https://code.claude.com/docs/en/best-practices) | — | 渐进披露 Skill；hooks/deny 硬约束 | `/plugin marketplace add anthropics/skills`；加 Stop hook |
| 8 | OpenClaw 本机常开实践 | 产品文档+运维指南 | [skills-config](https://docs.openclaw.ai/skills-config)；[MacDuty 专机指南](https://macduty.com/guides/openclaw-on-a-dedicated-mac-mini) | — | 专用机+loopback Gateway+人批 shell+审 Skill | 专用用户；`exec ask:always`；装前审计 |
| 9 | Andrej Karpathy | 个人用法讨论 | 笔记转载 [Jay Taylor notes / 原帖 2026-01-26](https://www.jaytaylor.com/notes/node/1769465010000.html)；[X @karpathy](https://x.com/karpathy) | ≈4,422,889 | 声明式成功标准；IDE 盯 hawk；少命令式步骤 | 「先测后过」；旁路 IDE 审概念错 |
| 10 | gamedev-skills（Abhishek Barali） | 开源领域 Skill 包 | [awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills)（≈6,674★） | — | 77 游戏 Skill + router（含 Phaser） | `npx skills add gamedev-skills/awesome-gamedev-agent-skills` |

> 粉数来源：X API `get_users_by_usernames`（本轮）；GitHub ★：`get_repository`（本轮）。OpenClaw / Anthropic 团队无单一 X 粉可比，表中标「—」。

---

## 3. 逐个要点（出处 + 可抄动作）

### 3.1 数字生命卡兹克（引用已有报告）

- **是谁**：公开分享「事件驱动中台 + 每任务 Skill + 家用 Mac Mini Agent + 飞书人批」的实践者。  
- **详报**：[`/workspace/echo/reports/khazix_ai_practice_20261103.md`](/workspace/echo/reports/khazix_ai_practice_20261103.md)  
- **主阵地**：[https://x.com/Khazix0918](https://x.com/Khazix0918) · [https://github.com/KKKKhazix/khazix-skills](https://github.com/KKKKhazix/khazix-skills) · [https://aihot.news/agent](https://aihot.news/agent)  
- **1–3 条可复用做法**：事件统一进中台 + `rules.json`；一任务一 Skill；高风险才飞书票拟。  
- **映射**：与浩洋「Jarvis 编排 + 家里 PC Codex」同构；业务桶日报可先接 AIHOT。  
- **可抄动作**  
  1. 读卡兹克报告 §3 落地优先级，先装 AIHOT Skill/API 做业务桶第一轮筛。  
  2. 在 Echo/业务仓建 `rules`（或等价表）：`event_type → runner(machineId) → skill → tell_human?`。  
  3. 人批清单固化：删数据/花钱/对外发消息/改密钥 → 必须浩洋批准（与现有不可逆规则对齐）。

### 3.2 Simon Willison

- **是谁**：独立研究者；长期写 LLM 工具与 agent 工程笔记。  
- **主阵地**：[https://simonwillison.net/](https://simonwillison.net/) · [https://x.com/simonw](https://x.com/simonw)（≈249k 粉，本轮 API）  
- **做法与出处**  
  1. 【事实】定义：*An LLM agent runs tools in a loop to achieve a goal.* — [2025-09-18](https://simonwillison.net/2025/Sep/18/agents/)  
  2. 【事实】关键技能是 **designing agentic loops**：清晰成功标准 + 合适工具 + 可控 YOLO（沙箱/别人的电脑/紧预算凭证）。优先 shell 命令示例写进 `AGENTS.md`，MCP 非默认。 — [Designing agentic loops](https://simonwillison.net/2025/Sep/30/designing-agentic-loops/)  
  3. 【事实】LLM CLI 工具插件化，把「工具循环」做成可安装能力。 — [LLM 0.26 tools](https://simonwillison.net/2025/May/27/llm-tools/)  
- **映射**：海外买量侧任何「试很多变体」的活（素材尺寸、playable 参数、依赖升级）适合做成带自动检查的 loop；学习侧可把「刷完一套题并自测」做成成功标准。  
- **可抄动作**  
  1. 为 1 条流水线写「成功标准」一页：例如 `playable 构建通过 + 截图对比清单全绿`。  
  2. 在仓库根加 `AGENTS.md`/`CLAUDE.md`：**只放示例 CLI**（如构建、截图、跑测试），让 Agent 用 shell 而非堆 MCP。  
  3. 需要无人值守时：runner 进沙箱/隔离机；花钱 API 单独组织 + 硬预算；人批「合并/上线/投放」。

### 3.3 swyx（Latent Space / AI Engineer）

- **是谁**：Latent Space / AI Engineer 社区核心声音；讲 agentic engineering 工作流。  
- **主阵地**：[https://latent.space/](https://latent.space/) · 讲稿要点转写 [TalksIntel AIE EU 2026](https://talksintel.ai/ai-ml/conferences/aie-eu-2026/running-ai-engineer-with-ai/) · [https://x.com/swyx](https://x.com/swyx)（≈210k）  
- **做法与出处**  
  1. 【事实】Research（只读 ask）→ Plan（范围/测试命令）→ Implement（**新会话只带 plan**）；提交要像审 PR。 — TalksIntel 转写  
  2. 【事实】`agents.md` 常驻精简上下文；`skills.md`/Skills 放可复用 playbook；MCP **按任务开关**，前端任务关掉无关 DB MCP。 — 同上  
  3. 【事实】区分 inner loop（IDE 旁人在）与 outer loop（issue 驱动、人离开键盘后的自治）。 — Latent Space 相关讨论汇总页 [podcast part 2](https://latent.space/reading/podcast-143334144-part-2/)  
- **映射**：发行团队把「竞品拆解 / 素材 brief / playable 改包」拆成三会话，避免一会话从调研直接糊到出包。  
- **可抄动作**  
  1. Skill 草案名：`ua-research-readonly` → 输出 `research.md`；`ua-plan` → `plan.md`（含验收命令）；`ua-implement` 新会话只读 `plan.md`。  
  2. 项目 `AGENTS.md` 写清：测试/构建命令、禁止目录、现有栈（Phaser playable / 家里 PC Codex）。  
  3. MCP 白名单表：任务类型 → 允许的 connectors；默认关闭。

### 3.4 Dan Shipper / Every 团队

- **是谁**：Every CEO；团队把共享 Slack Agent 当「公司同事」。  
- **主阵地**：[Introducing the Every Agent](https://every.to/on-every/introducing-the-every-agent) · [My First Week With an AI Coworker](https://every.to/context-window/my-first-week-with-an-ai-coworker) · [https://x.com/danshipper](https://x.com/danshipper)（≈145k）  
- **做法与出处**  
  1. 【事实】在**公开频道**委托 Agent，同事能看到提示与纠错，技能自然扩散；纠错后可 **save as skill**。 — Introducing  
  2. 【事实】团队共享一个 Agent 优于每人一个私有 Agent：技能维护一次、全员受益。 — [We Gave Every Employee…](https://every.to/source-code/we-gave-every-employee-an-ai-agent-here-s-what-we-re-doing-differently-now)  
  3. 【事实】分流：团队上下文找 Agent；深度创作用私聊模型；**判断/签字找人**。 — First Week  
- **映射**：海外买量小队可用飞书/Slack 业务频道共享「素材 brief / 竞品摘要」Agent；投放开关与预算仍人批。  
- **可抄动作**  
  1. 选 1 个内部频道试点 `@Jarvis`/`岗位 bot`：只做只读摘要与草稿，不自动发广告账户。  
  2. 纠错话术固化：「把刚才的纠正存成 skill：`creative-brief-v1`」。  
  3. 人批卡类型：对外发布、改投放、花钱、改权限——必须真人。

### 3.5 宝玉（@dotey）

- **是谁**：高活跃 AI 工程/写作工作流实践者；开源 `baoyu-skills`。  
- **主阵地**：[五步框架文](https://baoyu.io/blog/2026/01/10/agent-skills-replace-workflow) · [https://baoyu.io/](https://baoyu.io/) · [https://github.com/JimLiu/baoyu-skills](https://github.com/JimLiu/baoyu-skills)（≈27.2k★） · [https://x.com/dotey](https://x.com/dotey)（≈265k）  
- **做法与出处**  
  1. 【事实】拆分→编排→存储→分摊→迭代：单一职责 Skill；自然语言编排；**中间结果全部落文件**；子 Agent **只传路径**；持续改 Skill。 — 五步框架文  
  2. 【事实】确定性步骤用脚本（如格式化），判断步骤用 Agent。 — 同上  
  3. 【事实】按需安装 Skill，勿一次全装（README 明确占上下文）。安装：`npx skills add jimliu/baoyu-skills`。 — README.zh.md  
- **映射**：学习桶可抄「分析→大纲→多稿并行→人选题」；副业短剧/小工具可抄配图与发布 Skill——**必须用副业账号与独立 `.env`**。  
- **可抄动作**  
  1. 业务试抄结构：`source.md → analysis.md → outline-*.md → draft-*.md → final.md`（路径约定写进 Skill）。  
  2. 草案 Skill：`slg-creative-analyzer`（只出分析）、`slg-brief-writer`（读分析出 brief）、`playable-polish-check`（跑构建脚本）。  
  3. 副业：另目录 `~/side/*` + 独立 vault/密钥；禁止挂公司 MCP。

### 3.6 歸藏（@op7418）

- **是谁**：国内 AIGC/工具箱高活跃创作者；开源多个 Claude Skill。  
- **主阵地**：[https://x.com/op7418](https://x.com/op7418)（≈186k） · [Humanizer-zh](https://github.com/op7418/Humanizer-zh)（≈21.9k★） · 公众号文（转载核实）[发现了 4 个好玩 Skills](https://mp.weixin.qq.com/s/6O2CEmtSR86O6MmBzg9gWg)  
- **做法与出处**  
  1. 【事实】按场景封装 Skill（去 AI 味、PPT、视频剪辑等），安装到 `~/.claude/skills/` 后用斜杠命令触发。 — 公众号文 + Humanizer README 安装说明  
  2. 【事实】强调「一个场景装一个」，避免 Skill 堆砌。 — 第三方综述与其开源组合一致（本轮以其开源仓+公众号为准）  
  3. 【待验证】`guizang-ppt-skill` 等单仓星标/正文：本轮 WebFetch 页面摘要不完整，安装命令以作者公众号/仓库 README 为准，用前再打开仓库核对。  
- **映射**：学习输出（MBA 笔记→演示稿）、副业内容去 AI 味可直接装；**公司素材文案勿混用副业 Humanizer 发布链路**。  
- **可抄动作**  
  1. 学习机：`git clone https://github.com/op7418/Humanizer-zh.git ~/.claude/skills/humanizer-zh`（仅个人学习机）。  
  2. 公司侧：自建 `slg-copy-humanizer` 私有 Skill，规则写入品牌禁词/合规，不调用个人小红书发布 Skill。  
  3. 人批：任何「一键发布到社交平台」Skill 默认 `disable-model-invocation` + 人工点发布。

### 3.7 Anthropic Agent Skills + Claude Code 实践

- **是谁**：Skill 格式与 Claude Code harness 的官方定义方（规范即「怎么用」的权威来源）。  
- **主阵地**：[Skills 概览](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) · [anthropics/skills](https://github.com/anthropics/skills)（≈187k★） · [Best practices](https://code.claude.com/docs/en/best-practices) · 工程文 [Equipping agents…](https://anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills)  
- **做法与出处**  
  1. 【事实】三级渐进披露：frontmatter 常驻 → 触发读 `SKILL.md` → 按需读 references/跑 scripts。  
  2. 【事实】`CLAUDE.md` 只写模型从代码读不到的东西；流程进 Skills；**永不例外的规则进 hooks/deny**。  
  3. 【事实】无人值守前五问：done 标准、自检、权限边界、上限、结果谁签字。  
- **映射**：直接对标浩洋 managed-skills / 岗位 Skill；海外买量流水线应「Skill + Stop hook（构建/校验）+ 人批投放」。  
- **可抄动作**  
  1. `/plugin marketplace add anthropics/skills` 后按需装 example/document skills 作模板。  
  2. 为 playable 仓加 Stop hook：构建或 `acc` 自测失败则禁止结束回合。  
  3. deny：公司 `.env`、广告账户密钥路径；ask：`git push`、对外消息工具。

### 3.8 OpenClaw 本机常开 Agent（文档 + 专机运维实践）

- **是谁**：OpenClaw 本地 Gateway/Skills 产品；MacDuty 等公开「专用 Mac Mini 安全落地」指南（运维向实践）。  
- **主阵地**：[Skills config](https://docs.openclaw.ai/skills-config) · [MacDuty 指南](https://macduty.com/guides/openclaw-on-a-dedicated-mac-mini)（更新标注 2026-09-15）  
- **做法与出处**  
  1. 【事实】Skill 装载可配 `extraDirs`、按 agent 可见性 allowlist；Workshop 可从完成工作学习 Skill（有 mode：auto/propose/off）。 — docs  
  2. 【事实】专机：非管理员用户、Gateway `bind: loopback` + token、shell `ask: always`/`deny`、远程只走 SSH/私网、**装 Skill 前当软件审计**。 — MacDuty  
  3. 【事实】指南提及 ClawHub 存在恶意 Skill 风险，需白名单与审计（安全叙事；具体 CVE 细节以厂商公告为准，落地以「专机+审计」动作为准）。 — MacDuty  
- **映射**：对齐「家里 PC 常开 Codex」；公司任务与副业任务应分用户/分机或至少分 workspace + 分技能 allowlist。  
- **可抄动作**  
  1. 家里 PC：业务 workspace vs 副业 workspace 分目录；技能 allowlist 分离。  
  2. 高风险工具默认 ask；对外渠道（邮件/社媒）永不 auto。  
  3. 新 Skill 安装清单：读 `SKILL.md` + scripts → `security audit` → 再启用。

### 3.9 Andrej Karpathy

- **是谁**：公开分享个人 Claude/Agent 编程用法迁移的实践者（非产品 changelog）。  
- **主阵地**：原帖日期 2026-01-26；本轮可读转载 [Jay Taylor notes](https://www.jaytaylor.com/notes/node/1769465010000.html)；[https://x.com/karpathy](https://x.com/karpathy)（≈4.42M）  
- **做法与出处**  
  1. 【事实】数周内从「约 80% 手写」转到「约 80% agent」；旁路大 IDE **像 hawk 一样审**，错误多为错误假设/过度设计，非语法错。  
  2. 【事实】提高杠杆：给**成功标准**而非逐步命令；先写测试再让其通过；浏览器 MCP 闭环等。  
  3. 【事实】`CLAUDE.md` 简单指令无法完全消掉瞎假设；需要人审与计划模式。  
- **映射**：UA/试玩工程「声明式验收」（构建绿、关键场景可点）比长 prompt 更管用。  
- **可抄动作**  
  1. 任务卡模板改成：目标 / 验收命令 / 禁止改动路径 / 假设请先列出。  
  2. 实现时强制：先补或跑失败测试 → Agent 循环到绿 → 人在 IDE diff。  
  3. 不把「agent swarm 无人看管」当默认（其明确认为当前 hype 过热）。

### 3.10 gamedev-skills（Abhishek Barali 维护）

- **是谁**：开源「游戏开发 Agent Skills + router」维护者/组织。  
- **主阵地**：[https://github.com/gamedev-skills/awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills)（≈6,674★，本轮 API）  
- **做法与出处**  
  1. 【事实】77 个 `SKILL.md` + router：按引擎指纹与任务自动加载；支持 Phaser 等 Web 引擎。  
  2. 【事实】安装：`npx skills add gamedev-skills/awesome-gamedev-agent-skills`。  
  3. 【事实】资源生产走「艺术方向锁定 → 族系生成 → 确定性规范化 → 游戏内检查」，非一次性乱生成。  
- **映射**：海外买量 **playable / 试玩** 可直接映射 Phaser skills；与浩洋 Phaser 试玩流水线最贴。  
- **可抄动作**  
  1. 在试玩仓安装 router + web-engines/phaser 相关 skills。  
  2. 自建薄封装 Skill：`playable-slg-hook`（只补发行验收：end card、静音规范、包体上限）——调用上游 phaser skills。  
  3. 人批：对外送审包 / 上传广告平台前必须人工。

---

## 4. 逻辑骨架（采集 → Skill → Agent → 人批；模型分工）

文字流程（对齐卡兹克，并吸收本轮补料）：

1. **采集（事件）**  
   - 定时（早报/晚报）、Webhook（GitHub/飞书）、人工 `@bot`。  
   - 信源：AIHOT / X / 商店公开页 / 家里 PC 登录态浏览器（小红书等）。  

2. **规则路由（中台轻量）**  
   - 统一事件字段：来源、类型、对象、摘要、回链、风险级。  
   - `rules`：选 skill、cwd、runner（Jarvis box vs 家里 PC）、并行度、是否 `tell` 人。  

3. **Skill（SOP）**  
   - `SKILL.md` = 何时触发 + 步骤 + 验收命令 + 禁止项；scripts 做确定性校验。  
   - 中间产物落盘；子 Agent 只传路径（宝玉）。  

4. **Agent 执行**  
   - 研究会话只读 → 计划落盘 → 实现新会话（swyx）。  
   - 本机常开跑登录态/重构建；编排模型不直接 YOLO 产线密钥（Simon / OpenClaw）。  

5. **人批（高风险）**  
   - 对外发布、投放/花钱、删数据、权限/密钥、方向变更。  
   - 团队频道可见纠错并回写 Skill（Every）；个人副业通道物理隔离。  

**模型分工（建议，标【假设】处可调）**

| 角色 | 建议 | 依据 |
|---|---|---|
| 编排/路由/对人口吻 | Jarvis（Grok Bot） | 现有栈 |
| 重执行/浏览器/构建 | 家里 PC Codex/Claude Code | 卡兹克；Simon 本机工具循环 |
| 只读审查 | 另一模型或新会话 reviewer | swyx；CC best practices；Karpathy hawk |
| 资讯初筛 | AIHOT + 硬筛「海外买量 SLG 可行动」 | 卡兹克报告 + digest 试点 |

---

## 5. 启示三块（每条=下一步可做什么）

### 5.1 公司·海外买量 SLG

| 下一步 | 负责人建议 | 现有栈 | 可抄来源 |
|---|---|---|---|
| 写 `rules` 草案：事件→`playable-build` / `creative-digest` / `competitor-store-watch` | Jarvis + AI应用专家 | routines + 家里 PC `bf0da956-…` | 卡兹克 |
| 试玩仓安装 gamedev Phaser skills + 自建 `playable-slg-hook`（包体/静音/end card 验收） | Web前端/试玩向 + Codex | Phaser 试玩流水线 | gamedev-skills |
| 业务频道试点共享 Agent：只读竞品/素材摘要；投放变更必须人批卡 | 发行/UA 对接人 + Jarvis | 飞书/Slack | Every |
| 每条高频活拆 R-P-I 三 Skill，中间文件进仓库 `reports/` | 各岗位 bot | managed-skills | swyx；宝玉 |
| Stop hook：构建/自测不过不允许「完成」；deny 广告密钥路径 | 试玩/工程 | Claude Code/Codex hooks | Anthropic CC |
| 成功标准改声明式：「测试绿 + 截图清单」而非长命令式 prompt | 全员模板 | 任务卡 | Karpathy；Simon |

### 5.2 学习（英语 / MBA / Echo）

| 下一步 | 说明 | 可抄来源 |
|---|---|---|
| 学习桶保持 Top 3–5，与业务桶分节（已有 digest 边界） | 不挤占买量注意力 | digest 试点 |
| Skill `learn-daily-drill`：抽词/案例 → 自测题 → 对答案落盘 | 成功标准=测完 | Simon loop |
| MBA/分享稿：装歸藏 PPT 类 Skill（核对仓库后）或自建 `mba-outline` | 个人学习机 | 歸藏 |
| Echo：监控题库/词库公开变更 → 摘要进学习桶 | 可选对接入口 | 卡兹克采集 |

### 5.3 副业（小工具 / 短剧）——隔离清单

**硬隔离（必须写进副业 Skill 页眉）**

1. **账号**：副业用个人 Apple ID / 个人邮箱 / 个人支付；禁止公司 SSO、公司广告户、公司飞书对外机器人。  
2. **机器与目录**：优先副业目录 `~/side/` 或独立用户；不要与 FunPlus 仓库同 cwd 跑带发布 Skill。  
3. **密钥**：独立 `.env` / vault 条目；禁止读取公司 `.env`、MMP、广告平台 token。  
4. **素材与数据**：公司未公开素材、内网文档、AdClaw 内部数据 **不得** 进副业 Agent；反向亦然。  
5. **发布**：小红书/视频号等发布 Skill 仅绑副业登录态浏览器；默认人点发布。  
6. **MCP/连接器**：副业会话禁用公司 Google/Slack/GitHub 工作区连接器。

| 下一步 | 说明 | 可抄来源 |
|---|---|---|
| 短剧/口播：仅在副业机试 `videocut` 类 Skill（开源地址见歸藏文） | 装前审计脚本 | 歸藏转述 + Ceeon 仓 |
| 小工具：宝玉式「中间文件 + 按需 skill」做 demo→ landing | 不接公司域名 | 宝玉 |
| 去 AI 味：Humanizer-zh 仅个人内容 | 公司品牌另建私有 Skill | 歸藏 |

---

## 6. 待验证 / 不建议

### 待验证

- 海外 UA 机构完整「素材生成→投放→MMP 回传→自动停预算」公开 Agent SOP（本轮仅见行业博客级描述，如 Segwise/Naavik 等，**未纳入主表**）。  
- 歸藏部分 Skill 单仓（如 ppt-skill）本轮 Fetch 信息不完整，安装前需再打开 GitHub README。  
- OpenClaw/ClawHub 恶意 Skill 数量与 CVE 细节：以官方安全公告与 `openclaw security audit` 为准，不在此复述未逐条核对的数字。  
- Karpathy 原帖 x.com 直链：本轮用转载页核实正文；若需法庭级引用应再打开原帖 URL。  
- 小红书「浏览流自动梳理」专帖：卡兹克报告已标未找到；本轮仍无。

### 不建议

- 不做泛 AI 热搜早报充数（业务桶硬筛）。  
- 不默认「弱模型指挥强模型」；不默认全量 MCP。  
- 不把 YOLO/swarm 无审批上生产投放。  
- 不把公司与副业 Skill、登录态、密钥混装。  
- 不自动对外发帖/回复/投放。

---

## 7. 证据清单（本轮打开或 API 核实过的 URL）

1. https://x.com/Khazix0918  
2. `/workspace/echo/reports/khazix_ai_practice_20261103.md`（本地）  
3. https://simonwillison.net/2025/Sep/18/agents/  
4. https://simonwillison.net/2025/Sep/30/designing-agentic-loops/  
5. https://simonwillison.net/2025/May/27/llm-tools/  
6. https://talksintel.ai/ai-ml/conferences/aie-eu-2026/running-ai-engineer-with-ai/  
7. https://latent.space/reading/podcast-143334144-part-2/  
8. https://every.to/on-every/introducing-the-every-agent  
9. https://every.to/context-window/my-first-week-with-an-ai-coworker  
10. https://every.to/source-code/we-gave-every-employee-an-ai-agent-here-s-what-we-re-doing-differently-now  
11. https://baoyu.io/blog/2026/01/10/agent-skills-replace-workflow  
12. https://github.com/JimLiu/baoyu-skills  
13. https://github.com/JimLiu/baoyu-skills/blob/main/README.zh.md  
14. https://x.com/dotey  
15. https://x.com/op7418  
16. https://github.com/op7418/Humanizer-zh  
17. https://mp.weixin.qq.com/s/6O2CEmtSR86O6MmBzg9gWg  
18. https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview  
19. https://github.com/anthropics/skills  
20. https://code.claude.com/docs/en/best-practices  
21. https://anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills  
22. https://docs.openclaw.ai/skills-config  
23. https://macduty.com/guides/openclaw-on-a-dedicated-mac-mini  
24. https://www.jaytaylor.com/notes/node/1769465010000.html  
25. https://x.com/karpathy  
26. https://x.com/simonw  
27. https://x.com/swyx  
28. https://x.com/danshipper  
29. https://github.com/gamedev-skills/awesome-gamedev-agent-skills  
30. https://aihot.news/agent  
31. https://github.com/KKKKhazix/khazix-skills  
32. `/workspace/tasks/AI_APP_LANDSCAPE/TASK.md`  
33. `/workspace/echo/reports/digest_pilot_learn_biz_20261103.md`  

**X 粉数核对（API，Asia/Shanghai 2026-11-03 当晚）**：Khazix0918≈103305；simonw≈249216；swyx≈210090；danshipper≈144776；dotey≈264968；op7418≈185681；karpathy≈4422889。  

**GitHub ★ 核对（API）**：anthropics/skills≈187012；JimLiu/baoyu-skills≈27238；op7418/Humanizer-zh≈21875；gamedev-skills/awesome-gamedev-agent-skills≈6674。

---

## 附录 · 建议优先落地的 Skill / 规则草案名

| 名称 | 触发 | runner | 人批? |
|---|---|---|---|
| `biz-digest-slg` | 定时早报 | box 编排 + 可选 PC 采集 | 否（只读推浩洋） |
| `competitor-store-watch` | 定时/手动 | PC 或公开页抓取 | 否 |
| `creative-brief-from-refs` | 人工 @ | 任意 | 是（对外投放前） |
| `playable-slg-hook` | PR/出包 | 家里 PC Codex | 是（上传广告平台） |
| `learn-daily-drill` | 定时 | box | 否 |
| `side-*`（任意副业） | 仅副业 cwd | 副业机 | 发布类必须是 |

---

*本文件为 AI_APP_LANDSCAPE 岗位补料；供 Jarvis / Codex ultra / Web前端 HTML 定稿使用。*
