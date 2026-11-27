# 调度下沉到 PC 方案 **v3.1**（并入 agent-autoloop｜只出方案）
- v1：2026-11-05 14:05 Asia/Shanghai；v2：14:12；v3：14:27；**v3.1：2026-11-05 14:56 Asia/Shanghai**（Jarvis 14:5x 定，经岗位写入；v3 备份 `/tmp/pc_dispatcher_plan_v3.md`）
- **v3.1 改动摘要**：①PC→box 的 TASK.md 同步已定走 GitHub `grok/collab`：中台只往 `inbox/` 提交回收文件，Jarvis 合进 TASK.md，中台不直写 TASK.md；②Jarvis「飞书拍板回传」webhook 为普通 JSON，可接 `task`/`raw_path`/`summary`，装机时发一条测试；③企业自建应用 / 发送 scope / 长连接出网 / 浩洋 open_id 改为「装机现场核对」，从 §10 待验证移出。§9、§10、§12 随之更新。
- **v3 改动摘要**：新增 §12「飞书派单」——中台从「只推不收」改为「可收单、可回收」，和公司 PC 试点 K2_002P01 一起装。①收单首选飞书长连接（lark-oapi，无需公网），回调方式作备选（Cloudflare Tunnel）；②固定派单格式，缺字段/要判断的一律走 webhook 叫醒 Jarvis 拆单，脚本不猜；③按钮/回复写回 TASK.md「飞书回收」段，按 message_id 防重；④只认浩洋 open_id、私聊、去重，高风险单二次确认卡；⑤权限与事件清单。§1、§2、§6、§9、§10、§11 随之更新。
- v2 改动摘要：①试点改到公司 PC（BJQJPC-0853），时长 3 天，推荐任务改为 K2_002P01，备选 K2_SCN01（ECHO_MERGE 跑过家里 PC 和 Mac，排除）；②单机并行上限定为 3；③自动推进限定四类；④gate 键名/格式脚本可按 SPEC 自修，补判别规则和日报格式；⑤ask 直推浩洋飞书并抄送 Jarvis；新增第 11 节「WSL 就绪后的装机步骤」；第 6 节规则建议表随之更新；「需浩洋决定」5 项全部移到第 9 节「已定」。

> 范围：只写方案。没装任何东西，没改规则、skill、任务卡，也没发消息。标注：【事】=有证据，【设】=假设，【验】=待验证。

## 结论（先看）
1. 先在公司 PC（BJQJPC-0853）常驻 agent-autoloop 中台（试点 3 天，家里 PC 后续再接），加一层本地「dispatch 插件」（rules.json + 3 个脚本：`classify_fail` / `lock_guard` / `retry_hop`）。派活、看守、核 EXIT 三方对齐、满载重试、换机、FAIL 分类都由脚本完成；Grok 只在 3 种情况被叫醒。
2. 今天 3 个案例按新规则分类：S4c 和 S3 归「gate 脚本 bug」，要叫醒 Grok（改 gate 等于放宽门，须 Jarvis 拍）；S5a r2 的 13:06 FAIL 归「产物缺项」，脚本自动开补件会话，不叫醒；10:13 preflight FAIL 归「gate 脚本 bug（preflight）」，要叫醒。
3. Grok 额度粗估每天可省 40%–65%【验】，主要省在例程轮询、核 EXIT 和转述这三类。目前没有按条统计的消息数据，这个区间只能靠试点一周实测来确认。
4. 落地顺序：公司 PC 重启后离线，先等它上线、Jarvis 核过 WSL → 单机试点 K2_002P01 3 天（备选 K2_SCN01）→ 加家里 PC 做第二台 worker 并启用换机 → 再改 AGENTS §6 和 codex-dispatch。
5. 回退很简单：停掉中台进程，删掉例程开关，就回到现行「Grok 例程看守」。锁和 EXIT 格式不变，可以直接回退。

## 1. 架构
```mermaid
flowchart LR
  subgraph 公司PC[公司 PC BJQJPC-0853（WSL 常驻，试点）]
    K[agent-autoloop 内核\nSQLite 事件/事项] --> D[dispatch 插件\nrules.json]
    D --> L[lock_guard\nRUNNING*.lock 心跳]
    D --> R[runner\n现有 _start_*.ps1/sh]
    R --> X[EXIT 三方对齐+SHA]
    X --> C[classify_fail]
    C -->|满载/超时/产物缺项| D
  end
  T[定时 cron / 文件事件 / 卡片回答] --> K
  C -->|须拍板 / 分不出类 / 跨任务| G[叫醒 Grok（ask 块）]
  C -->|ask 块/日报/确认卡| F[send_dm.py 推浩洋私聊]
  FS[飞书长连接 WS\nlark-oapi（v3）] -->|派单/按钮/回复| I[intake\n验 open_id+p2p+去重]
  I -->|格式全| K
  I -->|缺字段/需判断| W[webhook 叫醒 Jarvis 拆单]
  I -->|回收结果| O[outbox/inbox → GitHub grok/collab\nJarvis 合进 TASK.md【已定】]
  F -.抄送.-> J[Jarvis（方式待验证，见 §2.3）]
  D -.换机同档（P3）.-> P2[家里 PC]
  G --> H[浩洋拍板 → 写 BRIEF → 新事件]
```
- 【事】autoloop 的规则模型是 `when / to / cwd / skill / group / parallel / tell / emits`，加上 askFirst（见 `/tmp/aal/docs/protocol.md` §规则 40–67 行）。Agent 没跑成时内核会退避重派：5 分钟起步，每次翻倍，最长 1 小时（同文件 §失败时会怎样）。这套退避和我们 §6.2 的「每 10 分钟、满 6 轮换机」不一样，所以满载要由插件接管，不用内核自带的退避。
- 【事】公司 PC 11-04 23:49 时 `wsl --status` 退出码 50，没有发行版（`autoloop_install_check.md`）；据 Jarvis 转达，这台机已重启，现在离线。
- 【验】上线后 WSL 是否就绪、能否常驻（睡眠、自启）。

## 2. 统一事件格式 + rules.json
事件（套用 autoloop 事件字段，`detail` 放我们自己的键）：
```json
{"source":"tasks","id":"ECHO_MERGE:S5b:exit:<sha8>","type":"exit.fail|exit.pass|lock.stale|load.full|ask.answered|stage.ready",
 "object":"ECHO_MERGE","title":"一句话","url":"/workspace/tasks/ECHO_MERGE/TASK.md",
 "detail":{"stage":"S5b","hop":1,"brief_sha":"…","exit_path":"…","machine":"home|office","tier":"astra-max"}}
```
rules.json 片段（示意，名字待试点定）：
```jsonc
{"timezone":"Asia/Shanghai",
 "askFirst":["部署","解冻CONFIG/改数值","开新阶段","真实上传/提交/发布","删除","花钱","对外发消息"],
 "autoAdvance":["补件","Fin复核","同BRIEF重渲","自检"],      // ③ 只这四类可自动推进
 "maxParallelPerMachine":3,                                // ②
 "gateSelfFix":{"allow":"key_or_format_only","forbid":"numeric_threshold","log":"daily_report"}, // ④
 "channels":{"feishu":{"script":"/workspace/feishu/send_dm.py","chat":"oc_760b3871f16e21e7dd67592a5ebfa99c","cc":"jarvis"}}, // ⑤
 "intake":{"mode":"ws","ownerOpenId":"${FEISHU_OWNER_OPEN_ID}","chatType":"p2p","dedup":["event_id","message_id"],
   "required":["任务编号","BRIEF","改动","优先级"],"onIncomplete":"wake_jarvis","confirmFirst":["部署","解冻CONFIG","开新阶段"]}, // v3 §12
 "agents":{
  "astra-ultra":{"use":"codex","model":"gpt-6-astra","effort":"ultra","tier":"default"},
  "astra-max":  {"use":"codex","model":"gpt-6-astra","effort":"max","tier":"default"},
  "sol-max":    {"use":"codex","model":"gpt-6.1-sol","effort":"max","tier":"default"},
  "terra-max":  {"use":"codex","model":"gpt-6.1-terra","effort":"max","tier":"default"}},
 "rules":[
  {"name":"阶段派活","when":{"source":"tasks","types":["stage.ready"]},"to":"{detail.tier}","parallel":3,"group":"by-object"},
  {"name":"产物缺项补件","when":{"types":["exit.fail.missing"]},"to":"sol-max","prompt":"只补 EXIT 列出的缺项，不改其他"},
  {"name":"Fin复核","when":{"types":["exit.fail.gate_fixed"]},"to":"sol-max","skill":"fin-only"}]}
```
- 选档（脚本查表，不靠 Grok 判断）：BRIEF 头部新增 `kind:` 字段 → `plan|visual_gate|unknown_rework|redesign` 用 astra-ultra；`check_sha|screenshot|selftest|list_fix|rerender|param` 用 sol-max/terra-max；其余用 astra-max。`tier` 写死 `default`，脚本遇到 `priority` 拒绝启动。
- 并行：`parallel` 按 object（任务编号）分事项，同一 object 一次只跑一轮（等于「同任务禁双开」），不同任务并行。**单机上限 3（浩洋 11-05 14:09 定）**。
- 下一阶段：BRIEF 新增 `next:`，取值只能是 `补件|Fin复核|同BRIEF重渲|自检|其他`。PASS 后，前四类由脚本自动发 `stage.ready`；`其他`（部署、解冻 CONFIG/改数值、开新阶段等）一律写 ask 块，锁改 `waiting_ask`，等浩洋（11-05 14:09 定）。

### 2.1 gate 自修判别规则（④，11-05 14:09 定）
「只是键名或格式」必须**同时满足**以下 5 条，有一条不满足就不能自修，归「gate 脚本 bug」并叫醒 Grok：
1. 失败项指向的产物键名/结构，在 SPEC 里**没有规定**，或 SPEC 列了等价写法（例：`topics|categories`）。
2. 只改了取值路径：键名别名、嵌套层级（顶层 ↔ 子对象）、字段名大小写或下划线、JSON/Markdown 标题的写法、编码或换行。
3. gate 里的数值常量（阈值、计数下限、比例、时长、尺寸）改前改后**逐字节一致**。脚本对 gate 改前改后各抽一遍数字字面量来比对，不一致直接拒绝。
4. 门的条数不变：不删检查项，不把 FAIL 改成 WARN 或 skip。
5. 自修后对**原产物**重跑全 gate 通过，并对 gate 自带的反例重跑，反例仍须 FAIL。
- 按这 5 条套今天的案例：S4c（`topics`→`topics|categories`）可以自修；S3 的 card_link 嵌套和 cases 的 id/pass 字段可以自修【验：S3 的 schema 差异是否只涉及键名，需回读 gate diff】；S5a r2 ① preflight 的 SHA 不在预期清单里，涉及 SHA，**不算格式问题，不能自修**。

### 2.2 日报格式（每天 09:00 推送，同时落 `/workspace/tasks/_dispatcher/daily/<YYYYMMDD>.md`，目录名待定）
```
【调度日报 2026-11-0X】公司PC 并行峰值 n/3｜PASS a｜FAIL b（满载 c/超时 d/缺项 e/gate f/未分类 g）｜叫醒 Grok h 次
gate 自修：
- <任务> <阶段> <gate 文件> 改前 sha256=<64位> → 改后 sha256=<64位>｜改动：<键名/层级一句话>｜数值常量比对：一致｜原产物重跑：PASS｜反例：仍 FAIL｜diff：<路径>
自动推进：<任务> <阶段> → <补件|Fin复核|同BRIEF重渲|自检>
待浩洋：<ask id 列表>
```

### 2.3 ask 推送（⑤，11-05 14:09 定）
- 中台写 `ASK_<阶段>.json` → 调 `python3 /workspace/feishu/send_dm.py`，推到浩洋私聊 `oc_760b3871f16e21e7dd67592a5ebfa99c`，只推不回收。浩洋的回答仍由 Jarvis 写进 BRIEF「浩洋最新原话」，再投 `ask.answered` 事件。
- v3：「只推不收」改为可收单/回收，见 §12；本节推送逻辑不变。
- 已定：send_dm.py 拷进 WSL，凭据放 WSL env（chmod 600），见 §11 第 5 步。抄送 Jarvis 走方式 C（「飞书拍板回传」webhook）。
- 抄送 Jarvis 的方式：
  - 方式 A（零新通道，建议）：把 ask 和日报原文落到 `/workspace/tasks/<任务>/ASK_<阶段>.json`，并在 `_dispatcher/outbox/` 下写一条索引。Jarvis 现有例程或下次被叫醒时读取。【验】现在没有 Jarvis 读 outbox 的例程；落盘前也还要先解决「公司 PC → box」的文件同步。
  - 方式 B：如果 Jarvis 有飞书身份，send_dm 再推一份给 Jarvis。【验】目前没有找到 Jarvis 的飞书 chat id，也不清楚 bot 能否推给 bot。
  - 方式 C：调 Grok 唤醒接口直接叫醒 Jarvis。会消耗额度，只在「跨任务协调」时用。【验】目前没有现成接口。

## 3. 由脚本判定的事项（门禁口径沿用 `gate_slimming_plan.md`，这里不重复）
| 项 | 脚本判定 |
|---|---|
| EXIT 三方对齐 | runner flag、Codex flag、STATUS 三处的 result 都要一致，evidence 文件都存在，SHA 重算一致，mtime 晚于会话开始；有一项不符就是 FAIL，Codex 写 PASS 也不算 |
| RUNNING*.lock | 读 `RUNNING*.lock`（含 `RUNNING_<阶段>.lock`，见 `AI_BOARD/TASK.md` 71 行），检查 PID 是否存活和心跳。`state=running` 且 90 分钟无心跳算残留：在 STATUS 记一笔后接管。`waiting_ask` 不算残留，超过 24 小时推飞书催一次 |
| 满载 | runner 日志命中满载特征 → 每 10 分钟同档重试；满 6 轮（约 1 小时）没起来 → 改写锁的 `machine`，停旧 runner，换另一台机同档继续（浩洋 11-04 23:19 已批，AGENTS §6.2）。试点期只有公司 PC 一台，满 1 小时没起只推飞书知会，不换机、不叫醒 Grok；P3 接入家里 PC 后再启用换机 |
| hop | 大于 3 不启动，推飞书（§6.1 第 8 条） |
| 自动推进 | 只在 PASS 且 `next` 属于补件、Fin 复核、同 BRIEF 重渲、自检这四类时自动推进；其余一律等浩洋 |
| gate 自修 | 按 §2.1 的 5 条判别；SHA 列进日报（§2.2） |

## 4. FAIL 分类规则 + 今天的案例校验
分类顺序：
1. **满载**：runner 日志有满载特征，且 Codex 没起或很快退出。
2. **超时**：锁 90 分钟无心跳，或会话超过 1.5 小时没写 EXIT。
3. **gate 脚本 bug**：preflight 失败但 BRIEF/TASK 的 SHA 人工可复核一致；或者 Codex flag 是 PASS、自测全过，runner gate 却 FAIL，而且失败项是 BRIEF 产物规格里没写的格式/键名/层级。
4. **产物缺项**：失败项是 BRIEF 里写明的必需项（文件、章节、字段），而产物里没有。
5. 都不是 → **分不出类**，叫醒 Grok。

前提【设】：BRIEF 要附一份机器可读的 `SPEC_<阶段>.json`（必需文件、章节、键名），否则第 3、4 类没法自动区分。

| 案例 | 事实（证据） | 新规则归类 | 叫醒 Grok？ |
|---|---|---|---|
| S4c（v2：按 §2.1 改为脚本自修，不叫醒） | runner `FAIL echo_S4c gate:none` 12:34:57，Codex flag `S4c PASS`，node 24/24；gate 写死 `topics`，产物用的是 `categories`，BRIEF 没规定顶层键（`ECHO_MERGE/TASK.md` 281–286 行；`ECHO_MERGE/out_S4c/EXIT_runner_echo_S4c_prev_20261105_124051.flag`） | gate 脚本 bug | v1 判「叫」。**v2：不叫**，`topics|categories` 属键名别名，脚本按 SPEC 自修，再跑 Fin，改前改后 SHA 列进日报 |
| S5a r2 ① | 10:13 `FAIL brief_sha_not_in_expected`，Codex 没起，修好后 10:14 重开（`ECHO_MERGE/TASK.md` 263 行；`out_S5a_r2/extracted/runner/EXIT_runner_echo_S5a_r2_prev_preflight_fail_1013.flag`） | gate 脚本 bug（preflight） | **叫**。现在 TASK 里看不出 SHA 是否人工复核过，修 preflight 要判断【验】 |
| S5a r2 ② | 13:06:46 `FAIL gate:DESIGN_NOTES_S5a_r2.md_lacks_间距`，Codex 写 PASS（`ECHO_MERGE/TASK.md` 294–302 行；`out_S5a_r2/EXIT_runner_echo_S5a_r2.flag`） | 产物缺项 | **不叫**。脚本自动开 sol-max 补件会话（只从现有 token 抄数值、不改 css）再跑 Fin；前提是「间距」节写在 SPEC 里【验】 |
| S3（AI_BOARD） | runner FAIL 13:39:57，Codex 写 PASS；cases 的 id/pass 字段 schema 对不上，card_link 嵌在 decision 里，BRIEF 没规定 → 判为 gate 问题，13:53 Jarvis 拍修 gate + Fin-only，14:00 Fin PASS（`AI_BOARD/TASK.md` 94–98 行；`AI_BOARD/out_S3/EXIT_runner_ai_board_s3.flag`） | gate 脚本 bug | v2：如果 gate diff 确认只涉及键名或层级，**不叫**、自修；否则叫【验】 |
| 参照：满载 | autoloop_install r21–r35 多为满载重试（`autoloop_install_check.md`） | 满载 | 不叫，脚本按 10 分钟重试、满 1 小时换机 |

观察【事】：今天 4 次 FAIL 里有 3 次是 gate 或 preflight 自己的 bug。v2 允许键名/格式自修后，预计今天只剩 S5a r2 ①（preflight SHA）这 1 次需要叫醒 Grok【验】。前提仍是 BRIEF 附 SPEC。

## 5. Grok 额度可省估算【验】
- 证据：今天 13 张任务卡共写了 46 个 `## 2026-11-05` 小节（ECHO_MERGE 17、AI_BOARD 12、K2_003P01 6，其余各 1–4）；WATCH_HINTS 文件有 8 个；各 STATUS/status/TASK 中「满载」相关行累计 85 条（含历史）。这些都是 rg 计数，**没有 Grok 按条的消息日志**。
- 粗分（按今天 ECHO_MERGE/AI_BOARD 的小节类型推测）：

| 类型 | 估计占比【验】 | 下沉后 |
|---|---|---|
| 例程看守/收结果轮询 | 25–40% | 全部改由脚本完成 |
| 核 EXIT/SHA | 10–20% | 由脚本完成，Grok 不再抽查（改为按需） |
| 转述（报 Jarvis、报浩洋） | 10–15% | 大半改飞书脚本推送 |
| 派活写 BRIEF | 15–25% | 保留；同 BRIEF 重跑、补件、Fin 由脚本派 |
| 拍板/跨任务判断 | 10–20% | 保留 |

- 合计可省约 40%–65%（v2 允许 gate 自修后，上限可能略高，仍需实测）。验证方法：试点前后各统计 3 天，用 CheckSubscriptionUsage 看按 bot/例程的用量（usage-review skill）。

## 5b. 试点任务选择（①，11-05 14:09 定：公司 PC，3 天，只选只在公司 PC 跑的任务）
筛选依据：任务卡、RUNNING*.lock 的 `machine`/`machineId`、runner 路径（公司 PC = `C:\Users\Administrator\…`、BJQJPC-0853、d812de87…；家里 PC = haoyang-home-pc、bf0da956…、`/c/Users/Admin/…`）。
| 任务 | 证据 | 只在公司 PC？ |
|---|---|---|
| ECHO_MERGE | `ECHO_MERGE/RUNNING_S4c.lock` 等锁都是 bf0da956（家里 PC）；`RUNNING.lock.bak_serial_20261103` 记的是 haoyang-mac | **否，排除** |
| AI_BOARD | `RUNNING_AI_BOARD_S3.lock` 为 bf0da956 | 否 |
| K2_003P01 / INC_B_VID01 | 任务卡里同时出现「家里 PC」和 BJQJPC-0853；`INC_B_VID01/RUNNING.lock.r2_final.bak` 为 bf0da956 | 否 |
| **K2_002P01** | `TASK.md` 16 行「执行机：公司 PC BJQJPC-0853」，344/350 行 runner 目录 `C:\Users\Administrator\k2_002_v3_7_gate\`；在本目录 rg 不到 haoyang-home-pc/bf0da956 | 是 |
| **K2_SCN01** | `TASK.md` 107–129 行「公司 PC Codex」「公司 PC Blender 后台直跑」；同样 rg 不到家里 PC 标识 | 是 |
| KOA_18149U01 | 卡头「Codex on BJQJPC-0853」；但 11-01 后没有下一步 | 是，但没活可跑 |

- **推荐 K2_002P01**。理由：①只在公司 PC 跑过，runner 和 gate 目录现成（`C:\Users\Administrator\k2_002_v3_7_gate\`）；②Phaser 包的 gate 是脚本门（npm/acc10/bot2/G1–G4，TASK 363 行），EXIT 可机判，后续小改按 6.1 sol max 档，能直接覆盖补件、Fin 复核、自检这三类自动推进；③历史有 gate 误判和满载记录（TASK 344–363 行，「runner 空数组误判」），可拿来干跑校验分类器。
  - 风险【事】：目前锁 `state=AWAITING_HAOYANG_PLAYTEST`（v3.7 等浩洋实拖，11-04 10:29「先不看，稍后」）。3 天里如果浩洋一直没实拖，就没有新活，试点只能做历史 EXIT 回放加一次 Fin 复核干跑【验】。
- **备选 K2_SCN01**（Blender，只在公司 PC）。缺点：要做视觉判断门（按档位规则走 astra ultra），渲染时间长，自动推进能覆盖的只有「同 BRIEF 重渲」和自检；现在状态是「暂不扩面，等浩洋看」。

## 6. 规则/skill 修改建议（只列，不改；Jarvis 落笔；v2 按五点更新）
| 位置 | 现文 | 建议改为 |
|---|---|---|
| AGENTS §6.1 第 1 条 | 由 runner 跑完再唤醒 Codex | 补「由 PC 中台（agent-autoloop + dispatch 插件，先在公司 PC 试点）发起和收口；Grok 例程不再看守」 |
| §6.1 第 3 条（档位） | 文字规则 | 加「BRIEF `kind:` 字段 → 档位由脚本查表，priority 拒启」 |
| §6.1 第 4 条（锁、并行） | 岗位在 STATUS 记一笔后接管；不同任务可并行 | 改为「中台 lock_guard 判残留，自动在 STATUS 记一笔后接管；锁名统一 `RUNNING*.lock`，新增 `machine` 键；**单机并行上限 3**（11-05 14:09 浩洋定）」 |
| §6.1 第 5、6 条 | Grok 岗位收结果，Jarvis 抽查 SHA | 改为「中台核三方对齐+SHA；Grok/Jarvis 只在被叫醒时看，抽查改为每周随机 1 次」 |
| §6.1 第 7 条（ask 送达） | 过渡：先一对一报 Jarvis，由 Jarvis 转浩洋 | 改为「中台用 send_dm.py 直推浩洋飞书私聊 oc_760b…a99c，只推不收，同时抄送 Jarvis（方式见方案 §2.3）；回答仍由 Jarvis 写 BRIEF」（11-05 14:09 定） |
| §6.1 新增第 10 条 | — | 「叫醒 Grok 只有 3 种：须浩洋拍板 / 分不出类的 FAIL / 跨任务协调。自动推进只限补件、Fin 复核、同 BRIEF 重渲、自检四类，其余等浩洋」 |
| §6.1 新增第 11 条 | — | 「gate 只是键名或格式对不上时，脚本可按 SPEC 自修，判别 5 条见 codex-dispatch；改前改后 SHA 列进日报；数值阈值一律不准改」（11-05 14:09 定） |
| §6.2（满载） | 满 6 轮一对一报 Jarvis 换机 | 「由中台自动换机同档，换完推飞书知会；只有一台机时只知会」 |
| codex-dispatch 步骤 1/2/4 | 岗位手动选档、上锁、启 runner | 改为「岗位只写 BRIEF（含 kind/next/SPEC）并投 `stage.ready`；选档、上锁、启动由中台完成」 |
| 步骤 4「失败」、步骤 5 | 满载报 Jarvis；长时间无 EXIT 报 Jarvis | 改为「中台判满载/超时，自动处理」 |
| AGENTS §6.1 新增第 12 条（v3） | — | 「浩洋可在飞书私聊按固定格式派单（§12）；格式不全或需判断的，中台叫醒 Jarvis 拆，脚本不猜；部署/解冻 CONFIG/开新阶段须飞书确认卡二次确认」（11-05 14:27 定） |
| codex-dispatch 新增「飞书来单」 | — | 「来单由中台落盘原文，岗位只读落盘路径，不直接读飞书」 |
| 步骤 7 | 父端抽查、删锁、报一次 | 改为「中台校验并删锁；FAIL 按 4 类分流；gate 只是键名/格式的按 5 条判别自修；其余 gate bug 和分不出类的才叫醒」 |

## 7. 分阶段落地（v2）
- **P0**：公司 PC 上线 → Jarvis 核 WSL（见 §11 第 1 步）。
- **P1（3 天）**：公司 PC 单机试点 K2_002P01（备选 K2_SCN01）。按 §11 第 6 步，先干跑再实跑。
- **P2**：扩到公司 PC 上的其他任务（并行 ≤3）。
- **P3**：家里 PC 装 WSL 后作为第二台 worker，启用换机。
- **P4**：按第 6 节改规则层并 git 提交（Jarvis 写）。

## 8. 风险与回退
| 风险 | 对策/回退 |
|---|---|
| 公司 PC 重启、离线、睡眠（今天已发生） | 中台每小时心跳推飞书；断了就临时恢复 Grok 例程看守 |
| WSL 里的 Codex 和 Windows 侧现有 runner 登录态、路径不通 | 第 1 步先核；不通就让中台通过 `powershell.exe` 调 Windows 侧现有 runner【验】 |
| 「至少一次」语义导致重复派活 | 启动前 lock_guard 硬拦，同一任务只跑一份 |
| 误判成缺项，自动补件掩盖 gate bug | 同阶段自动补件最多 1 次，第二次 FAIL 归「分不出类」 |
| gate 自修实际放宽了门 | §2.1 第 3、4、5 条硬校验；日报列出 SHA 和 diff 路径，Jarvis 每天抽 1 条 |
| 自动推进越权 | 只认四类白名单，其余进 askFirst |
| 外部内容注入 | 沿用 §6.1 第 9 条，raw/ 只给路径 |
| 回退 | `agent-autoloop uninstall`（INSTALL.md 82 行）或停掉服务，恢复 Grok 例程；锁、EXIT、BRIEF 格式都向后兼容 |

## 9. 已定（浩洋 2026-11-05 14:09，经 Jarvis 转达）
1. 试点在公司 PC BJQJPC-0853 做 3 天，任务必须只在公司 PC 跑过 → 推荐 K2_002P01，备选 K2_SCN01（§5b）。
2. 单机并行上限 3。
3. 自动推进只限补件、Fin 复核、同 BRIEF 重渲、自检四类；其余等浩洋。
4. gate 只是键名或格式对不上时脚本按 SPEC 自修，记录改前改后 SHA 并列进日报，数值阈值不准改（§2.1、§2.2）。
5. ask 直推浩洋飞书私聊并抄送 Jarvis（§2.3）。

6. 浩洋 14:14 定：试点用 K2_002P01；须真活，不接受历史回放+空跑，3 天按真实派活计，没活顺延不算结果；装机第 5 步可发一条飞书测试消息到其私聊。
7. Jarvis 定：抄送走 Jarvis 例程「飞书拍板回传」webhook（POST 一次叫醒；URL/key 装机时由 Jarvis 写进 PC 环境变量，不进方案）；send_dm.py 拷进 WSL，FEISHU_APP_ID/FEISHU_APP_SECRET 写 WSL 用户 env 文件（chmod 600），不进仓库。载荷形态见第 10 条（普通 JSON）。

8. 浩洋 14:27 定：飞书派单（§12）与公司 PC 试点 K2_002P01 一起装；收单首选长连接。

9. Jarvis 14:5x 定：PC→box 的 TASK.md 同步走 GitHub `grok/collab`：中台只往 `inbox/` 提交回收文件，由 Jarvis 合进 TASK.md；**中台不直写 TASK.md**（见 §12③）。

10. Jarvis 14:5x 定：「飞书拍板回传」webhook 是普通 JSON，可接 `task` / `raw_path` / `summary`（拆单与 ask 抄送通用）；装机时发一条测试（见 §11 第 5 / 5b 步）。

### 仍需浩洋决定
- 无。

## 10. 待验证
- 公司 PC 上线后的 WSL 发行版，以及 Node 24、git、Codex CLI 在 WSL 里的登录态。
- webhook 从公司 PC 能否连通（装机第 5 步验；载荷形态已定，见 §9 第 10 条）。
- autoloop 插件能否用固定 10 分钟间隔重试替换内核的退避（看 `/tmp/aal/docs/plugins.md`、`kernel/`）。
- 满载特征串；S3 的 gate diff 是否只涉及键名；S5a r2 ① 的根因。
- 第 5 节的额度占比（要用 usage 数据实测）。
- v3 飞书派单·**装机现场核对**（原【验】项已从方案层待验证改为现场核对，见 §12）：浩洋 open_id 取值；公司 PC 出网能否连飞书长连接；现用飞书应用是否企业自建应用（长连接仅支持自建）；`im:message:send_as_bot` 等发送 scope 名。
- ~~公司 PC ↔ box 的 TASK.md 同步通道~~ → **已定**（§9 第 9 条：GitHub `grok/collab`，中台只提交 `inbox/`）。
- ~~webhook 是否接受「拆单」载荷~~ → **已定**（§9 第 10 条：普通 JSON，`task`/`raw_path`/`summary`）。

## 11. WSL 就绪后的装机步骤（公司 PC BJQJPC-0853；每步有验收标准；全部操作要浩洋批 P0 后才执行）
> 【事】agent-autoloop「支持 macOS、Linux，暂不支持 Windows；需要 Node.js 24+、Git、curl、已登录的命令行 Agent」（`/tmp/aal/INSTALL.md` 7 行），所以必须装在 WSL 里。

**1. 前置核查**（Jarvis 核，只读）
```bash
wsl.exe --status; wsl.exe -l -v            # PowerShell 里执行
# 以下在 WSL 里执行
node --version; git --version; curl --version | head -1
command -v codex && codex --version
ls /mnt/c/Users/Administrator/k2_002_v3_7_gate/   # 能看到试点 runner 目录
```
验收：`wsl --status` 退出码为 0，`-l -v` 至少有 1 个 VERSION=2 的发行版；node ≥ v24；git、curl 能用；codex 能调起且已登录（不读凭据文件，只看 `codex` 自报的状态）【验：WSL 侧要不要单独登录 Codex】；`/mnt/c` 能读到 runner 目录。不满足的话，Node 由浩洋批准后装，Codex 登录由浩洋本人完成。

**2. 装 agent-autoloop（试装不开服务）**
```bash
git clone https://github.com/KKKKhazix/agent-autoloop ~/agent-autoloop   # 或拷贝 box /tmp/aal 的同一版本，记下 commit
port=$(node -e 'const s=require("node:net").createServer().listen(0,"127.0.0.1",()=>{console.log(s.address().port);s.close()})')
AGENT_AUTOLOOP_REPO=~/agent-autoloop sh ~/agent-autoloop/install.sh --agent codex --no-service --port "$port"
agent-autoloop --version && agent-autoloop doctor
```
验收：`doctor` 没有报错；记下 commit SHA 和版本号。`try` 会消耗模型额度，试装阶段不跑，或经浩洋同意后用 sol max 跑一次（INSTALL.md「验证」节）。

**3. 本地调度插件**（新建 `~/aal-dispatch/`，代码由 Codex 写，6.1 sol max）
- `lock_guard`：读 `RUNNING*.lock`，检查 PID、心跳、`state`、`machine`，同一任务只跑一份，单机运行中的任务 ≥3 时拒起。
- `exit_check`：EXIT 三方对齐、SHA 重算、mtime 晚于会话开始。
- `classify_fail`：按 §4 分出满载/超时/缺项/gate/未分类；gate 再按 §2.1 判能否自修。
- `retry_hop`：每 10 分钟重试，满 6 轮知会；`hop>3` 拒起。
- `feishu-dm` 通道插件：按 `docs/plugins.md`「通道插件」接口包一层 send_dm.py，`links: true`，只推不收。
验收：`npm test` 通过；用今天 4 次 FAIL 的 EXIT 副本做单测，S4c 判 gate 可自修、S5a r2 ② 判缺项、S5a r2 ① 判 gate 不可自修、S3 判 gate【验】，4/4 与 §4 一致。

**4. rules.json 初版**：按 §2 片段，必须包含 `maxParallelPerMachine:3`、`autoAdvance` 四类、`askFirst`、`gateSelfFix`（`forbid:numeric_threshold`）和飞书通道。只放 K2_002P01 一条规则对象。
验收：中台加载没有报错（规则写错时 autoloop 会保留旧规则并推卡，protocol §规则）；`agent-autoloop status` 里能看到这条规则。

**5. 飞书推送配置**（已定）：
- 把 send_dm.py 拷到 WSL `~/dispatcher/feishu/send_dm.py`；浩洋或 Jarvis 把 `FEISHU_APP_ID`、`FEISHU_APP_SECRET` 写进 `~/.dispatcher.env` 并 `chmod 600`，不进仓库、不进方案文件。
- 抄送 Jarvis：Jarvis 把「飞书拍板回传」webhook 的 URL 和 key 写进同一 env（`JARVIS_WEBHOOK_URL`/`JARVIS_WEBHOOK_KEY`）；每个 ask 推完浩洋后 POST 一次，载荷只放 `task`、`ask_path`、`summary`，不带外部原文。
- 验收：向浩洋私聊 `oc_760b3871f16e21e7dd67592a5ebfa99c` 发一条测试消息（浩洋 14:14 已同意），拿到 message_id；webhook POST 返回 2xx 且 Jarvis 被叫醒。
验收：先用假通道（hello-channel 写文件）确认卡片内容格式；**真推送 1 条测试消息前要浩洋同意**（这一步属于对外发消息）。

**5b. 飞书收单（v3，与试点同装）**
- 开发者后台按 §12⑤ 开权限、订阅事件，回调配置选「使用长连接」（保存时本地 WS 程序须在线）；发布新版本。
- `~/dispatcher/feishu/intake.py`（lark-oapi，Codex 写，6.1 sol max）用 systemd --user 或 tmux 常驻；只起 1 个 client（长连接为集群模式，多 client 只有随机一个收到）。
- 验收：浩洋私聊发一条 §12② 示例单 → 落盘 `_dispatcher/inbox/<message_id>.json` → 生成 `stage.ready`（K2_002P01）；同一消息重放不重复派；群聊里发同样内容被拒并只记日志；发一张缺「优先级」的单 → Jarvis webhook 2xx；发「部署」单 → 先收到确认卡，点确认后才派。

**6. 试点接入：先干跑再实跑**
- 6a 回放：把 K2_002P01 历史 EXIT/锁的副本喂给 classify 和 exit_check，不启动 Codex。验收：判定结果和任务卡记录一致（例：TASK 363 行「runner 空数组误判」应判为 gate 类）。
- 6b 干跑：rules 里把 agent 换成 `echo` 命令（`use: command`），走一遍 stage.ready → 上锁 → EXIT → 解锁 → 日报。验收：锁生命周期完整，日报按 §2.2 格式生成，没有残留锁。
- 6c 实跑：等 K2_002P01 有下一个属于四类的阶段（例如浩洋实拖后的补件），或经批准做一次 Fin 复核。验收：EXIT 三方对齐 PASS；推进只发生在四类之内。

**7. 试点 3 天每天看什么**（看日报即可，不必另查）
- 叫醒 Grok 次数和原因；FAIL 分类准确率（Jarvis 抽 1 条）；gate 自修条数，以及数值常量比对是否全部「一致」；残留锁数（应为 0）；并行峰值 ≤3；满载重试轮数；中台心跳是否断过；对照 CheckSubscriptionUsage 看 Grok 用量的变化。
- 验收（试点通过）：3 天里没有越权推进、没有残留锁、没有 gate 数值被改，分类抽查全部正确。叫醒次数比基线（试点前 3 天的同类事件）少多少，以实测为准。

**8. 出问题怎么回退**
- 停中台（`agent-autoloop uninstall` 或停掉前台的 `up` 会话），删掉 `~/aal-dispatch` 的启用开关，恢复 Grok 看守例程；中台写过的锁，如果是 `state=running` 且 PID 已死，按 §6.1 第 4 条在 STATUS 记一笔后清掉。
- 验收：现行流程（岗位手动 runner + Grok 例程）在同一任务上能重新起跑。

## 12. 飞书派单（v3 新增，浩洋 2026-11-05 14:27 定，经 Jarvis 转达；与 §11 同装）
### ① 收单入口（WSL 中台）
| 方式 | 要点 | 取舍 |
|---|---|---|
| **长连接（首选）** | lark-oapi `ws.Client` 同时注册 `im.message.receive_v1` 和 `card.action.trigger`；只需出网，不要公网 IP/域名 | 【事】官方：长连接内置加密鉴权，无需验签解密；**仅企业自建应用**（是否本应用属自建 → **装机现场核对**）；须 3 秒内处理完；集群模式不广播；**新版卡片回传 `card.action.trigger` 支持长连接，旧版 `card.action.trigger_v1` 不支持**；公司 PC 出网能否连飞书长连接 → **装机现场核对**（[使用长连接接收回调](https://open.feishu.cn/document/event-subscription-guide/callback-subscription/step-1-choose-a-subscription-mode/configure-callback-request-address?lang=zh-CN)、[Python SDK 处理回调](https://open.feishu.cn/document/server-side-sdk/python--sdk/handle-callbacks?lang=zh-CN)）。缺点：PC 离线即收不到，回调无补推 |
| 回调（备选） | WSL 起本地 HTTP（仅监听 127.0.0.1）→ `cloudflared` Tunnel 挂 `feishu-hook.haoyang-lab.org`（子域名待定）→ 飞书事件/回调地址指向它 | 需配 Encrypt Key + 签名校验（[接收回调·安全校验](https://open.feishu.cn/document/event-subscription-guide/callback-subscription/receive-and-handle-callbacks?lang=zh-CN)）；Cloudflare Access 会挡住飞书服务器的无凭据 POST，【设】只能对该路径放行、靠签名兜底【验】；多一个隧道进程和域名配置 |
- 处理原则：收到即落盘、先回 toast（3 秒内），派单逻辑异步执行。

### ② 派单格式（脚本只认这四个必填字段，固定行首）
```
#派单
任务编号: K2_002P01
BRIEF: /workspace/tasks/K2_002P01/BRIEF_S8.md
改动: 按浩洋实拖意见补件，只改 hit 区，不动 CONFIG 数值
优先级: 普通
next: 补件
```
- 解析：首行 `#派单`；四个必填字段全有、BRIEF 文件存在且含 `kind:`/`next:`、`next` 属四类白名单 → 投 `stage.ready`。
- 任一缺失/含糊/需判断（如「看着办」「先弄一下」、BRIEF 不存在、跨任务）→ 不派；原文落盘 `_dispatcher/inbox/<message_id>.json`，POST Jarvis「飞书拍板回传」webhook（**【已定｜Jarvis 14:5x】** 普通 JSON，可接 `task`/`raw_path`/`summary`；装机时发一条测试），载荷只放 `{"task":"<编号或UNKNOWN>","raw_path":"<落盘路径>","summary":"<≤50 字>"}`，回浩洋「已转 Jarvis 拆单」。**脚本不准猜着派。**
- 「优先级」只用于排序展示，**不改档位**（§2：tier 写死 default，脚本遇 `priority` 键拒启不变）。

### ③ 回收通道
- 卡片按钮 `value` 带 `{"task","ask_id","choice"}`；文字回复须引用原卡（`parent_id`）或首行写 `#回复 <ask_id>`，否则当普通消息转 Jarvis。
- 写回位置：`/workspace/tasks/<编号>/TASK.md` 末尾 `## 飞书回收` 段，每条一行追加：`- <时间 Asia/Shanghai> ask=<ask_id> choice=<…> message_id=<om_…> event_id=<…> 原文=<inbox 路径>`；不改其它段，「浩洋最新原话」仍由 Jarvis 写 BRIEF。
- 防重：`_dispatcher/seen.sqlite` 存 `event_id` 和 `message_id`（官方说重复推送应按 message_id 去重、不要只靠 event_id，[接收消息](https://open.feishu.cn/document/server-docs/im-v1/message/events/receive?lang=zh-CN)）；写 TASK.md 前再 grep 该 message_id，已有则跳过。卡片同一 `ask_id` 只接受第一次点击，之后回 toast「已处理」。
- **同步【已定｜Jarvis 14:5x】**：任务卡在 box，中台在公司 PC。走 GitHub `grok/collab`：中台只把回收文件提交到仓库 `inbox/`（如 `_dispatcher/inbox/<message_id>.md` 对应提交），**由 Jarvis 合进** `/workspace/tasks/<编号>/TASK.md` 的 `## 飞书回收` 段；**中台不直写 TASK.md**。未合入前 TASK.md 以 box 为准。

### ④ 安全
- 只认浩洋 open_id：存 `FEISHU_OWNER_OPEN_ID`。取值 → **装机现场核对**：装机时浩洋私聊发一条消息，从事件 `event.sender.sender_id.open_id` 读出，由浩洋确认后写入（open_id 按应用区分，不能借用其它应用的值）。非该 open_id 一律丢弃并记日志。
- 只收私聊：`event.message.chat_type == "p2p"` 且 `sender_type == "user"`，群聊一律拒绝；权限上也不申请群消息 scope。
- 长连接模式官方说明已内置鉴权加密；如改回调方式，必须配 Encrypt Key 并校验签名，失败即 4xx。
- 去重：见 ③（event_id + message_id）。
- 二次确认：`改动`/`next` 命中「部署 / 解冻 CONFIG / 开新阶段」（及 askFirst 其余项）→ 先推确认卡（显示任务、BRIEF SHA、改动原文、[确认]/[取消]），浩洋点 [确认] 且 open_id 校验通过后才派；24 小时未确认作废。
- 凭据：`FEISHU_APP_ID`/`FEISHU_APP_SECRET`/`FEISHU_OWNER_OPEN_ID`/`JARVIS_WEBHOOK_*` 都放 `~/.dispatcher.env`，`chmod 600`，不进仓库、不进方案、不进日志。
- 外部原文只落盘给路径，不拼进 prompt（沿用 §6.1 第 9 条）。

### ⑤ 开放平台清单
| 项 | 名称 | 依据 |
|---|---|---|
| 能力 | 开启机器人 | [接收消息·前提条件](https://open.feishu.cn/document/server-docs/im-v1/message/events/receive?lang=zh-CN) |
| 权限 | `im:message.p2p_msg:readonly`（读取用户发给机器人的单聊消息） | 同上【事】 |
| 权限 | 发消息/发卡片：`im:message:send_as_bot`【装机现场核对：本次未在官方页核到原文】 | send_dm.py 现已能发，现有应用可能已开 |
| 权限 | 延时更新卡片所需 scope【装机现场核对】 | [处理卡片回调](https://open.feishu.cn/document/uAjLw4CM/ukzMukzMukzM/feishu-cards/handle-card-callbacks?lang=zh-CN) |
| 不申请 | 群消息类（`im:message.group_msg` 等）、`contact:user.employee_id:readonly`（只用 open_id，不需 user_id） | 最小权限 |
| 事件 | `im.message.receive_v1`（接收消息 v2.0） | [接收消息](https://open.feishu.cn/document/server-docs/im-v1/message/events/receive?lang=zh-CN) |
| 回调 | `card.action.trigger`（新版卡片回传交互；官方列「权限要求：暂无」）；不加旧版 `card.action.trigger_v1` | [卡片回传交互](https://open.feishu.cn/document/feishu-cards/card-callback-communication?lang=zh-CN) |
| 订阅方式 | 事件配置、回调配置都选「使用长连接」，改完发布新版本 | 长连接文档 |
