# plan excerpts v3.1 §2 §11 §12 (read-only)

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
