# BRIEF · dispatch_card（飞书交互卡片派单）

本文件由 Jarvis 按浩洋 2026-11-10 18:56 Asia/Shanghai 原话落笔：「这个派单能做成飞书卡片的形式发我不，任务编号和brief这些我每次都填太麻烦了」。旧研究 BRIEF.md、BRIEF_DISPATCH_LOCAL_IMPL.md、BRIEF_DISPATCH_GO_LIVE.md、BRIEF_DISPATCH_CLOSE_LOOP.md 不覆盖。一个会话只做本阶段，写 EXIT 一次报 Jarvis，不要分段来回问，不要自动再开下一阶段。

## 依据与现状
- 闭环已接线（11-10 15:01 核）：长连接当时 pid=479，已连 `wss://msg-frontier.feishu.cn`；自拉起 crontab `@reboot`+`*/5` 与 schtasks；四脚本离线单测 14/14；本地注入自检单走通收单→校验→公司 PC Codex→exit_check→飞书私聊回报。
- 现有文本收单：浩洋在私聊「浩洋的贾维斯」（chat `oc_760b3871f16e21e7dd67592a5ebfa99c`）发 `#派单` + 任务编号 / BRIEF / 改动 / 优先级 / next；只认 open_id `ou_8145d79426096fdcc0e374b4f5c33ac5`，群聊拒；`next` 仅四类；高风险先确认卡。代码与监听在公司 PC WSL：`/home/haoyang/aal-dispatch`、`/home/haoyang/dispatcher/feishu`，拉起 `bash ~/aal-dispatch/start_ws_intake.sh`（内部 nohup venv python `ws_intake_runner.py`）。方案 v3.1 §12 已写长连接应同时注册 `im.message.receive_v1` 与 `card.action.trigger`（新版卡片，不加旧版 `card.action.trigger_v1`）。
- `rules.json`（go_live 后）：autoAdvance 精确为补件 / Fin复核 / 同BRIEF重渲 / 自检；K2_002P01.enabled=true；maxParallelPerMachine=3；gateSelfFix 禁改 numeric_threshold。现场规则以 WSL 现行稿为准，本阶段不得改这些值，也不得新启用其他任务。
- 文本 `#派单` 格式保留兼容，不得拆掉。浩洋本人真单、高风险卡真推、webhook 真通、重启自拉起仍【未验】；webhook 401 本阶段不排查（禁止读出凭据）。

## 目标
浩洋在上述私聊只发「派单」，或发「#派单」且不带字段时，机器人回一张交互卡片，让他选任务、确认 BRIEF、点 next，不必每次手填路径。点完后回调转成与现有文本单等价的结构，走同一条校验和派单链路。

## 卡片控件
1. **任务编号**下拉：从 `rules.json` 里 `enabled=true` 的任务取（可对照 `/workspace/tasks` 或公司 PC / WSL 已同步的任务清单补全显示名与目录）。首批至少包含 `K2_002P01`。不得为了填下拉而把其他任务改为 enabled。
2. **BRIEF**自动带出该任务目录下最新的 `BRIEF*.md`（按 mtime）；卡上显示「文件名 + sha256 前 8 位」；允许下拉改选同目录其他 `BRIEF*.md`。任务下拉变更时须刷新 BRIEF 选项（可走卡片更新回调），不要提交派单。路径仍须含任务编号。现有校验不放宽：文件须存在且含 `kind:` 与 `next:`；缺项时卡上可提示，提交则与文本单相同理由拒绝，不得猜着派。注意：box 上现存 `K2_002P01/BRIEF*.md` 未必已带这两字段，这是既有约束，本阶段不改校验、不改这些业务 BRIEF。
3. **next**做成四个按钮：补件 / Fin复核 / 同BRIEF重渲 / 自检（现有 autoAdvance 四类，不扩类）。点击其中一个即提交（带上当前任务、BRIEF、改动）。
4. **改动**为可选输入框；不填也允许提交。优先级默认「普通」，不必另做档位控件；「优先级」只用于展示排序，不改 Codex 档位，禁止开 priority。

## 回调与收单
- 只认浩洋本人 open_id，且仅 p2p；非本人 / 群聊拒收并记日志。
- 将卡片取值转成与文本单等价的结构（任务编号、BRIEF 绝对路径、改动可空、优先级=普通、next 四选一、来源=card），进入现有校验：四类白名单、BRIEF 存在且含 `kind:`/`next:`、路径含任务编号、禁跨任务、含糊词、高风险词。通过则投同一条派单链路（intake → lock_guard → 公司 PC Codex → exit_check → 飞书回报）。需拍板或需判断的 FAIL 才 webhook 叫 Jarvis，脚本不猜。
- 高风险（部署、解冻 CONFIG、开新阶段、改数值，以及 askFirst 其余项：真实上传/提交/发布、删除、花钱、对外发消息）仍先推确认卡，点确认且 open_id 通过后才派；24 小时未确认作废。不要拆掉确认卡。
- 点完须把原卡更新为「已收单」状态。防重复提交：按卡片 token 或幂等键（建议 message_id + 卡片 token / ask_id）；同一卡只接受第一次有效提交，之后 toast「已处理」或展示已收单，不得二次派单。
- 收到即落盘、3 秒内回 toast，派单逻辑异步。去重沿用 event_id + message_id。
- 文本完整 `#派单`（带字段）仍走原解析，行为不变。

## 执行约束
- 机：公司 PC BJQJPC-0853（machineId `d812de87-cbd5-4df2-999c-d02ba6616ca1`）；WSL 用户 haoyang；写入 WSL 一律 Administrator + `wsl.exe -u haoyang`。
- 档位：gpt-6-astra / max / default / workspace-write；hop=1（≤3）；不开 priority。请按 codex-dispatch 在公司 PC 派 Codex 实施，完成后一次报 Jarvis。
- CodexSandboxOnline 不放通 WSL；runner 不改回 danger-full-access。
- 不改数值阈值；不扩大 autoAdvance；不动 K2B；不新启用其他任务；不改 AGENTS.md 数值门。
- 凭据不进聊天和证据正文；不读不回传 `~/.dispatcher.env` 的值；缺键只报键名。
- 若改代码后需重启监听：用现有 `start_ws_intake.sh`，保持用户级自拉起，不扩权限。
- **飞书开放平台后台（事件订阅、回调、权限 scope、发布新版本）不得自行改。** 若发现缺少 `card.action.trigger` 订阅、更新卡片所需 scope、或其他发送/回调权限，在 STATUS/EXIT 列成 ask 报回 Jarvis，等浩洋处理。现场核一下监听是否已注册该回调即可。

## 验收
1. 离线单测至少覆盖：卡片构建（含 K2_002P01、BRIEF 文件名+sha 前 8、四按钮、改动选填、优先级默认普通）；回调解析为等价结构；非本人 open_id 拒收；重复点击幂等（第二次不派单）。
2. 真连自测：机器人向浩洋私聊推一张测试卡，标题或正文标明「测试，勿点」，或使用 CLOSE_LOOP / next=自检 的测试任务与带 `kind:`/`next:` 的测试 BRIEF。Jarvis 点验之前不派真活（禁止用测试卡派 K2_002P01 或其他业务真活）。留下 message_id。
3. EXIT 文件 `EXIT_dispatch_card.flag`（工作区与 PC runner 各一份，并回传 `/workspace/tasks/AI_APP_LANDSCAPE/`）：首行 `PASS|FAIL dispatch_card … <ISO时间>`（时区 Asia/Shanghai）；列出改动文件绝对路径 + sha256；监听如何拉起/核存活（当场）；测试卡 message_id；离线单测结果；权限 ask（无则写无）；【验·未验】。STATUS 中文写清浩洋怎么用这张卡。证据目录建议：`C:/Users/Administrator/agent_autoloop_install/evidence/dispatch_card` 并回传到 `/workspace/tasks/AI_APP_LANDSCAPE/evidence/dispatch_card/`。secrets 永不进证据正文。

## 引用
- 方案 v3.1 `pc_dispatcher_plan.md` sha256 `1e0166458c35b558343ca1834ad02bbb2f7101b4d1c456bd295e478906e0bfa5`（只读 §12 入口/格式/安全/权限清单）。
- 前序：BRIEF_DISPATCH_CLOSE_LOOP.md sha256 `ab153e00bb2aa602d4aa1a69541a5736dafe4c60d3e8c7a842f47298dd353554`；EXIT_dispatch_close_loop.flag sha256 `fb4a06eccff3b0bb69a9ae11efb4e4d2fa28f6511c30a42412f96bccbc1acc1c`。
