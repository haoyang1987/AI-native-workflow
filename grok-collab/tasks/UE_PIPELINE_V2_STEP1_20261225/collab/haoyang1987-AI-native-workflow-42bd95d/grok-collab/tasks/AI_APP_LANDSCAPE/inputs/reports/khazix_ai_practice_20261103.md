# 数字生命卡兹克（Khazix）AI 应用公开经验调研

- 调研日期：2026-11-03（Asia/Shanghai）
- 对象：数字生命卡兹克 / @Khazix0918 / GitHub `KKKKhazix`
- 约束：仅公开可访问来源；不编造链接；不登录付费墙；不发布/互动
- 落盘：`/workspace/echo/reports/khazix_ai_practice_20261103.md`

## 0. 账号与主阵地（已核实）

| 平台 | 标识 | 链接 | 备注 |
|---|---|---|---|
| X | @Khazix0918 | https://x.com/Khazix0918 | 约 10.3 万粉（2026-11-03 API）；简介写「公众号：数字生命卡兹克」 |
| 微博 | UID 5700099573 | https://weibo.com/p/1005055700099573/home | 搜索可见主页与若干长帖摘要；单帖页面本次 WebFetch 返回 500 |
| 公众号 | 数字生命卡兹克 | 原文常经转载站可见 | 核心长文阵地 |
| AIHOT | aihot.news | https://aihot.news 、Agent 接入 https://aihot.news/agent | 自建 AI 资讯站；Skill/MCP/RSS/API |
| GitHub | KKKKhazix | https://github.com/KKKKhazix | `khazix-skills`≈21877★；`AIHOT`≈9366★（2026-11-03 API） |
| 小红书 | 存在账号（第三方称约 7–8 万粉） | **未找到可直接打开的单条公开笔记原文 URL** | 下文凡涉小红书做法，主要来自播客口述与公众号长文转载，非小红书笔记原文 |

---

## 1. 要点列表（10 条，可复用）

1. **把任务起点从「人发令」改成「事件触发」**  
   - 要点：定时任务 + Webhook 事件统一进自动化中台；人只批关键决策。  
   - 出处：公众号长文转载 https://www.tokendh.com/news/91352f1798 ；AIHOT 条目 https://aihot.news/items/dzwfvd9xp6v4qaj6olxezpier ；X 文章帖 https://x.com/Khazix0918/status/2117054043868860521  
   - 启发（浩洋 / Grok Bot + 家里 PC + Echo）：用 routines/定时 + 飞书/群消息事件叫醒家里 PC 上的 Codex，而不是等 Jarvis 每条手开对话。

2. **中台用统一事件格式 + `rules.json` 调度，而不是每件事写一套脚本**  
   - 要点：事件字段含来源/类型/对象/摘要/回链；规则决定叫醒哪个 Agent、cwd、skill、并行度、何时 `tell` 人。  
   - 出处：同上 Token导航全文；微博话题贴摘要见 https://weibo.com/p/1005055700099573/home（2026-11-02「折腾了整整1年…」）  
   - 启发：Echo/业务可维护一份「事件→岗位 bot/skill」规则表，换模型只改一行。

3. **每个自动化任务配专属 Skill（SOP），改流程改 Skill、不改调度逻辑**  
   - 要点：Skill = 规则 + 参考 + 脚本；例：周日大扫除 skill、hub-feedback skill、加信源监控 skill。  
   - 出处：Token导航全文；开源合集 https://github.com/KKKKhazix/khazix-skills  
   - 启发：Grok/Codex 侧已有 skill 体系，业务流水线（CPP、日报、素材）应「一任务一 skill」，与中台解耦。

4. **家用常开机器跑 Agent，不默认上云（登录态、权限、国内站点）**  
   - 要点：两台 Mac Mini（日常 M5 + 自动化/CI 的 M4）；内网接单程序挂中台轮询；登录好的 Chrome 留在本机。  
   - 出处：Token导航全文；X https://x.com/Khazix0918/status/2112584126155088004 ；加信源帖 https://x.com/Khazix0918/status/2085319710573461604  
   - 启发：浩洋「家里 PC + Codex」路线与其高度同构；重活、浏览器、登录态任务优先落 PC，Grok 做编排/决策。

5. **模型按能力分工，不「用弱模型指挥强模型」**  
   - 要点：复杂开发/主观决策 → Claude；运维/审查 → GPT Sol；浏览器/电脑操控 → GPT Terra；主动管理用最强模型。  
   - 出处：Token导航全文；X 浏览器分工 https://x.com/Khazix0918/status/2115093669657371061  
   - 启发：继续「Grok 编排 + Codex/Claude 执行」；审查可用另一模型只读审，避免同一会话既写又审。

6. **高风险事项才推给人：删数据、停服、花钱、对外发消息、改方向、密钥/权限**  
   - 要点：飞书卡片「票拟」式确认；仓库维护「定了的事 / 定了不做的事」；用户反馈亲自过目再交 Agent。  
   - 出处：Token导航全文  
   - 启发：与现有「不可逆动作需浩洋批准」一致；可把批准清单固化成 skill/规则文件，减少刷屏确认。

7. **信息抓取流水线：多信源 → 模型打分分级 → 早报/内参 → 人只扫前几十条**  
   - 要点：约 20+ 信源；S/A/B/C；早 8 点早报 10 条；晚 8 点内参 + 低粉爆文；深夜扫 X；私域群聊记录 AI 抽痛点。  
   - 出处：晚点聊 109 口述转述页 https://latetalk.podhood.com/9e1565c2-742c-4217-a8db-55b6093d55e2 ；学习笔记整理 https://bingqiangzhou.github.io/posts/digital-life-khazix-analysis/  
   - 启发：Echo 日报可先接 AIHOT Skill/API 做「第一轮筛」，人/主 bot 只看 TopN；不要追求全自动发布。

8. **小红书用法（公开口述）：作选题输入，抓「低粉爆文」+ 反馈扫描，不是自动写稿**  
   - 要点：晚间内参带上小红书/抖音/公众号低粉爆文（赞阅比约 1%–2% 阈值）；Codex 定时从微信群、X、小红书、抖音搜 AIHOT 讨论做反馈报告。  
   - 出处：晚点聊 109 / 学习笔记；Token导航全文（反馈扫描段）。**小红书笔记原文链接：未找到公开原文。**  
   - 启发：用家里 PC 登录态浏览器定时扫关键词/账号 → 结构化落盘 → Echo 摘要；写稿与发布仍人工/主 bot 批准。

9. **工具链推荐：Skill 优先；MCP 非必须；浏览器交给本机 Codex Chrome**  
   - 要点：AIHOT 提供 Skill + MCP + RSS + API；他回复「背后做了脚本直接调 Claude，没有搞 MCP，我觉得没必要」；Claude 不装浏览器插件，指挥 Codex 在已登录 Chrome 操作（规则写进 CLAUDE.md）。  
   - 出处：https://aihot.news/agent ；X https://x.com/Khazix0918/status/2115393771794002347 ；https://x.com/Khazix0918/status/2115349867329708277  
   - 启发：Grok 已有 MCP/Skill 时：信息类用 aihot skill/API；登录态采集走 PC Codex；能 CLI/脚本就不硬上 MCP。

10. **开源可直接装的实践包：`khazix-skills` + `AIHOT` 框架**  
    - 要点：leader（目标七问/反作弊）、neat-freak（收尾对齐文档与记忆）、aihot、hv-analysis、storage-analyzer、khazix-writer；AIHOT 开源「信源→预筛→双评分→聚簇→日报」引擎。  
    - 出处：https://github.com/KKKKhazix/khazix-skills ；https://github.com/KKKKhazix/AIHOT ；neat 讲解公众号链在 README：https://mp.weixin.qq.com/s/tg1wd-iN2gWHWhXdY0faeg  
    - 启发：优先试用 `aihot` + `neat-freak` + `leader` 思路；Echo 项目收尾强制「对齐文档/记忆/规则审计」。

---

## 2. 专题深挖

### 2.1 Agent 团队怎么搭（架构四层）

公开长文给出的结构（个人向，作者自承难撑大团队协同）：

1. **自动化中台**：统一收事件、去重、查 `rules.json`、叫醒本机 Agent、回收结果、需要时飞书告人。  
2. **Agent 执行层**：本机 Claude/Codex；每任务绑定 skill；局域网接单（外网推不进内网 Mac）。  
3. **CI 中台**：Agent 只写到开 PR；审查（另一模型只读、最多约 3 轮）→ 检查 → 合并 → 发布 → 线上核实。  
4. **人批奏折**：飞书卡片；决策沉淀进仓库文件。

微博补充（公司侧）：基于飞书数据 + 自建 MCP 搓企业中台，解决 Vibe Coding 部署、权限、应用与 skill 流转（帖：https://weibo.com/5700099573/RlDkAkfYc ；页面本次抓取失败，链接来自搜索结果页）。

### 2.2 小红书浏览内容自动梳理

| 说法 | 可信来源 | 是否「自动梳理浏览流」 |
|---|---|---|
| 晚间抓小红书等平台「低粉爆文」进选题池 | 晚点聊 109 口述（转述） | 是采集+阈值筛选，非完整信息流日记 |
| Codex 每日搜小红书等对 AIHOT 的讨论并出报告 | 公众号 Agent 系统长文 | 是定向反馈扫描 |
| 具体「小红书浏览记录一键整理」教程帖 | **未找到公开原文**（小红书单帖 URL 未找到；X/微博未见同标题专帖） | — |

落地建议（推断，非其原话）：复用其「本机登录 Chrome + Codex/浏览器模型 + 专属 skill」模式，做「关键词/账号列表 → 抓摘要 → 落盘 Markdown → 主 bot 日报」。

### 2.3 工具链推荐（按其公开用法归纳）

| 层级 | 他用的 | 可替代到浩洋栈 |
|---|---|---|
| 编排/决策 | 强模型 + 飞书助理「小卡」 | Jarvis/Grok Bot + 已有批准流 |
| 长程执行 | Claude Code / Codex on Mac Mini | 家里 PC Codex；Grok 少做重执行 |
| 流程沉淀 | Agent Skills（开源 + 私有） | managed-skills / 仓库 SKILL.md |
| 资讯 | AIHOT Skill/API/MCP/RSS | 直接装 https://aihot.news/aihot-skill/README.md |
| 浏览器 | Codex 操控本机 Chrome；CLAUDE.md 规则 | PC 浏览器会话 + codex-browser 类约定 |
| 连接器 | 飞书；企业中台自建 MCP；能脚本就不 MCP | 飞书/Slack 已有则保持；MCP 按需 |

---

## 3. 对浩洋（Grok Bot + 家里 PC + Echo）的落地优先级

1. **立刻可做**：装 AIHOT Skill 或定时拉 `/api/v1`，给 Echo/业务做 AI 早报输入。  
2. **一周内**：为 1–2 条高频流水线写专属 skill；收尾强制 neat 式文档/记忆对齐。  
3. **架构对齐**：事件表（定时/飞书/GitHub）→ 规则路由到 PC Codex；Grok 只处理 `tell=needed`。  
4. **小红书**：PC 登录态定时采集 + 结构化报告；不追求小红书官方 API；发布仍人工批准。  
5. **慎抄**：其双 Mac Mini + 自建 CI 可视化「小镇」成本高；先复用「一机常开跑 Agent + 规则文件」即可。

---

## 4. 来源索引（仅列出本报告实际用到的）

- X 主页：https://x.com/Khazix0918  
- X Agent 系统文章帖：https://x.com/Khazix0918/status/2117054043868860521  
- X Claude→Codex 浏览器规则：https://x.com/Khazix0918/status/2115349867329708277  
- X AIHOT 加信源插件→家里 Mac Codex：https://x.com/Khazix0918/status/2085319710573461604  
- X M4 Mini 自建 CI：https://x.com/Khazix0918/status/2112584126155088004  
- X「没搞 MCP」回复：https://x.com/Khazix0918/status/2115393771794002347  
- 公众号长文转载：https://www.tokendh.com/news/91352f1798  
- AIHOT 条目：https://aihot.news/items/dzwfvd9xp6v4qaj6olxezpier  
- AIHOT Agent 接入：https://aihot.news/agent  
- GitHub skills：https://github.com/KKKKhazix/khazix-skills  
- GitHub AIHOT：https://github.com/KKKKhazix/AIHOT  
- 微博主页：https://weibo.com/p/1005055700099573/home  
- 微博企业中台帖（搜索给出，正文页本次 500）：https://weibo.com/5700099573/RlDkAkfYc  
- 晚点聊 109 页：https://latetalk.podhood.com/9e1565c2-742c-4217-a8db-55b6093d55e2  
- 第三方拆解笔记（口述整理，非一手）：https://bingqiangzhou.github.io/posts/digital-life-khazix-analysis/  

**未找到公开原文：** 小红书上「浏览内容自动梳理」专帖链接；公众号微信原文直链（仅见转载与 README 内 `mp.weixin.qq.com` 讲解链）。

---

## 5. 给 Jarvis 转浩洋的 6 句结论

1. 卡兹克核心做法是「事件驱动中台 + 每任务专属 Skill + 人只批高风险」，公开长文与 X 文章帖一致，不是纯聊天式 Agent。
2. 重执行放家里常开机器（他用双 Mac Mini；登录态 Chrome / CI / Codex 本机跑），云端只做轻量中台，和浩洋「Grok 编排 + 家里 PC Codex」高度同构。
3. 资讯侧可直接复用 AIHOT：装 Skill 或调 https://aihot.news/agent 的 API/MCP/RSS，不必自建第一轮抓取。
4. 小红书在他公开口述里是「低粉爆文选题源 + 产品反馈扫描」，未找到「浏览流自动梳理」小红书原文链接；落地宜走 PC 登录态定时采集，不要指望官方开放接口。
5. 工具优先级：Skill/SOP > 本机脚本/CLI > MCP；浏览器交给 Codex 操控已登录 Chrome，规则写进 CLAUDE.md，他明确说过「没必要搞 MCP」。
6. 开源可抄最小集：`khazix-skills` 的 leader / neat-freak / aihot，加上「定了的事、定了不做的事」决策沉淀，比先搭可视化流水线更划算。
