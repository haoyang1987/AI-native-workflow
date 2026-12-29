# AI 应用实践 · 英语 / MBA / Echo 学习视角补料

- 起草：2026-11-03（Asia/Shanghai）· 岗位：Web前端开发（Echo/英语学习站执行）
- 用途：供 Jarvis 汇总「AI 应用全景」报告（浩洋明早交）
- 边界：**个人学习站**（Echo 合并站：词库 / 数学逻辑题 / 漫画词卡 / 中译英打句 / 精读）；不部署公网变现；选材个人非商用；禁盗版真题与无授权扒课
- 依据：公开博文/开源 README、本站已定 S1→S3 与数学逻辑 RESEARCH；不编造粉数；链接均为公开页
- 约束：本文件只给「可落地做法」；不另开调研 Codex 抢 S1 额度

---

## 0. 一句话

对 Echo 最有用的公开实践，不是「再包一层 ChatGPT 聊天」，而是：**输入要有语境 → 缺口自动进间隔复习（FSRS）→ 输出用短句/选择题练主动检索**；Agent 只负责抽词、写例句、记卡壳，调度与记性留给 `ts-fsrs`。

---

## 1. 可执行做法清单（优先可落地到 Echo）

### A. 词库 / 语境输入

| # | 做法 | 怎么落到 Echo | 公开信号 / 出处 | 不做 |
|---|---|---|---|---|
| A1 | **词表 → AI 写一篇含词短文 → 再进词卡** | S2 词库：批处理「今日 20–30 生词」生成一篇短文+文末释义；读完入库 schema v2（多词多场景） | 月晖《Anki+AI》https://yuehuiserendipity.com/2025/09/29/ankiai%ef%bc%8c%e5%85%a8%e6%96%b0%e5%8d%87%e7%ba%a7%e7%9a%84%e8%83%8c%e5%8d%95%e8%af%8d%e6%96%b9%e5%bc%8f/ | 不把整篇当唯一复习；短文只服务入卡 |
| A2 | **漫画/气泡三件套：英文+音标+中文，点读本地 TTS** | 已定口径（参考 `refs/xhs_comic_vocab_ref_unit31.png`）；`speechSynthesis`，禁外链 CDN | 小红书漫画词卡形态（样张私有参考）；TTS 走浏览器 API | 不嵌商业 TTS CDN |
| A3 | **对话/练习后自动抽词进 SRS** | S2 钩子：打句/精读错词 → 登记词条 → `ts-fsrs`；粗体/标记词再 LLM 释义（可离线批） | English Agent（ava-agent）：对话结束抽 `**粗体**` 词 → FSRS https://github.com/ava-agent/english-agent ；掘金复盘 https://juejin.cn/post/7626925113792266255 | 不在聊天流里实时烧大模型改调度字段 |
| A4 | **chunk vs 整句分开存** | 词卡存 chunk；中译英模块存 formulation（整句）；整句不进五选一词测 | Talkfirst 词库 Agent 区分 chunk / formulation https://talkfirst.io/guides/ai-agent-vocab/ | 别把长句硬塞进单词测验 |

### B. 复习 / FSRS（Echo 已选型 `ts-fsrs`）

| # | 做法 | 怎么落到 Echo | 公开信号 / 出处 | 不做 |
|---|---|---|---|---|
| B1 | **Again / Hard / Good / Easy 四档** | 词卡与错题统一四档；服务端或本地单点算 `reviewCard`，前端只露 due/稳定性摘要 | English Agent + 少数派《新词》FSRS 说明 https://go-post.sspai.com/post/104366 | 勿在前端乱改 FSRS Card 全字段 |
| B2 | **「昨日缺口」优先于通用词表** | 口语/打句卡壳 → 次日开口前先复习 ≤5 张缺口卡 | 觉醒 AI《GPT-Live + Anki》https://www.jxxy.net/ai/articles/dengdry-GPT-Live-Anki%E8%AE%A9%E4%BD%A0%E6%9B%B4%E5%8A%A0%e7%b3%bb%e7%bb%9f%e7%9a%84%e8%bf%9b%e8%a1%8c%e5%8f%a3%e8%af%ad%e7%bb%83%e4%b9%a0/ | 日增量别堆到 20+（易弃） |
| B3 | **逾期平滑，不雪崩惩罚** | 断签后按 FSRS 重算，不简单把逾期全堆「今日必完」 | 同上少数派文 | 不做「断签清零」式焦虑打卡 |
| B4 | **每日会话交错：2 复习 + 3 新学 + 1 练** | `/today` 或合并站首页用 Session Builder 思路交错队列 | English Agent `session-builder` 交错编排 | 别只推新词不复习 |

### C. 题库 / 输出练法（英语句 + 数学逻辑）

| # | 做法 | 怎么落到 Echo | 公开信号 / 出处 | 不做 |
|---|---|---|---|---|
| C1 | **中译英「看中文打英文」+ 成分/词块递进** | S2 独立模块（不替换漫画词卡）；可借鉴 Earthworm/句乐部连词成句与 i+1 | 开源 https://github.com/cuixueshe/earthworm ；产品说明 https://julebu.co/docs/ 、https://julebu.co/about/ | **禁扒商业课包**；只用自建/授权/公版句；AGPL 产品勿整仓商用拷贝 |
| C2 | **五选一 + 短解析(+错因)；充分性固定 A–E** | 数学/逻辑 S2：OpenMat + ultimate-aptitude + ASDiv；不足再抽 lsat-reasoning 合法子集 | 已批 RESEARCH + Jarvis 短名单 `/workspace/echo/reports/math_logic_learning_sources_20261103.md` | 禁 OCR 整卷官方/管综；禁盗版真题站；S2 先无图 |
| C3 | **限时小卷 + 错题回炉 FSRS** | 10–15 题一轮；错题 kind=math/logic 进同一复习队列 | 学法已写入 RESEARCH；与词卡同队列分 kind | 不做「只刷对错无解析」 |
| C4 | **精读 = 公版短文 + 侧栏注 + 文后题** | S3 最小样张；source/license 进 STATUS | 浩洋选材口径（公版/CC/作者允许） | 不塞真题库；不商用爬文 |

### D. Agent 陪练（编排，不抢产品主循环）

| # | 做法 | 怎么落到 Echo / 家里 PC | 公开信号 / 出处 | 不做 |
|---|---|---|---|---|
| D1 | **多小 Agent 分工，不单体大 Prompt** | Chat / 抽词 / Session / FSRS 四职责清晰；Grok 编排 + Codex 改站 | English Agent 四 Agent 表（README） | 别让对话 Agent 直接改 FSRS 状态机 |
| D2 | **练习中默记缺口，结束后才出清单** | 陪练 prompt：练习中不打断；用户说「show my gap list」再出 ≤5 卡 | GPT-Live + Anki 文（同上） | 不在每句后刷纠正打断流利 |
| D3 | **MCP/工具只读写词库与 due，内容生成可外置** | 若接 ChatGPT/本地 Agent：`vocab_add` / `srs_due` / `srs_review` 类工具边界 | Talkfirst；mcp-vocabulary-trainer https://github.com/martinmaxschneider/mcp-vocabulary-trainer | 不把整站逻辑塞进 MCP |
| D4 | **人设情景陪练可选，非 S1–S3 主线** | 旅行/面试场景可作 S3 后加餐；主线仍是固定页词卡+题+精读 | English Agent 情景角色；LuraTalk/OpenQuiz 等产品形态仅作参考 | 不把语音实时通话列为明早必交 |

---

## 2. 与 Echo 当前排期的映射

| 阶段 | 应吸入的做法 | 验收提示 |
|---|---|---|
| S1a/S1b | 固定页骨架、schema、FSRS 挂钩 | EXIT 私聊 Jarvis |
| S2 | A2 漫画气泡 TTS；A3/A4 抽词分型；B1–B4；C1 打句；C2–C3 数学逻辑 ≥20+≥20 | STATUS 写 source+license |
| S3 | C4 精读样张；可选 SVG 题图；D 类陪练后置 | ≥1 篇公版/CC + 侧栏 + 文后题 |

执行机：家里 PC Codex 连开；满载同档 WAIT600；不另开调研会话。

---

## 3. 建议写进全景报告的「学习侧」结论句（可直接摘）

1. **语境入卡 + FSRS 出卡**比「纯 AI 聊天打卡」更能形成可度量进步；公开复盘反复指向 Anki/`ts-fsrs` 闭环。  
2. **缺口驱动复习**（昨日卡壳 ≤5 张）优于盲目刷通用词表；适合个人站控制日负担。  
3. **输出练法**上，「看中文打英文 / 连词成句」补足被动词汇；开源可参考 Earthworm，内容必须自建或已授权。  
4. **数学逻辑**走合法开源题库 + 五选一短解析，与英语词卡共用 FSRS 队列、分 kind，比自建「真题模拟器」更干净。  
5. **Agent 陪练**适合抽词与记缺口；间隔调度与题库权威性不要交给大模型临场发挥。

---

## 4. 本文件未覆盖 / 已知边界

- MBA 管综：官方样题与高校 PDF **只外链对照**，禁止 OCR 整卷入库（见数学逻辑短名单）
- 语音实时评分 / 外链 TTS CDN：个人站暂不列为 S1–S3
- 句乐部商业课包与 AGPL 整仓：只学交互，不复制课包与未授权文本
- 粉数、营收、未打开的付费墙正文：未查或不采信

