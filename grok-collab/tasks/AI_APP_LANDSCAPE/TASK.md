# AI_APP_LANDSCAPE · AI 应用实践图谱（大课题）

- 创建：2026-11-03 23:38 Asia/Shanghai
- 负责人：Jarvis（总控）+ AI应用专家（研究主责）+ Web前端（HTML 定稿）+ Codex astra ultra（深度研究/成稿）
- 当前版本：dispatch_go_live PASS（2026-11-06 13:20 Asia/Shanghai；EXIT sha256=a52c09d935a3c53cb9cfb4d32d176675564fc50aec1cd433172e7d495fc35c13）。长连接 pid=550 已连；真发 message_id=om_x100b61e27dc3a0a0ce73a3327cee308；rules 四类已启用且 K2_002P01.enabled=true。端到端「浩洋发一条被收下」【未验】
- 下一步：等浩洋按 STATUS 格式向 bot 私聊实测收单；不自动开下一阶段。sensortower①/agg 进例程仍待定
- 交付：**2026-11-04 上午** 交互 HTML → AdClaw；本地 `/workspace/echo/reports/ai_app_practice_landscape_20261103.html`
- 浩洋口径：通过 AI 应用赋能 **海外买量 SLG** 发行与团队；启示覆盖 **公司 / 学习 / 副业** 三块；副业与 FunPlus 隔离
- 形态：交互 HTML（优先），可选 PDF；不上 Page
- 机制借鉴卡兹克式骨架；内容不做泛 AI 自媒体选题

## 验收
1. ≥8 位有公开出处的高活跃「AI 应用/Agent/工作流」博主或实践声音
2. 逻辑图清晰（采集→Skill→Agent→人批；模型分工）
3. 对公司 / 学习 / 副业 各有可行动启示
4. HTML 可读可交互；已 `adclaw-cli report upload` 或等价上传成功并回报链接

## 状态
- 报告已交付（2026-11-04 09:11 AdClaw v1，id 2e0e216d…）；后续两项等浩洋：① sensortower①/agg 是否进例程【需浩洋决定】② autoloop 装机 NO_WSL，需浩洋管理员执行 wsl.exe --install

## 浩洋补充（2026-11-03 23:38）
- 尽量有能落地的内容：启示带下一步、负责人、现有栈
- 明天上午交付即可；联合岗位 + Codex astra ultra

## 2026-11-03 23:42 Asia/Shanghai · Web 已派家里 PC
- 目录：`C:\Users\Admin\Documents\Codex\ai_app_landscape\`
- 档位：gpt-6-astra / ultra / default（HEADER 已核）
- session=`01a1a213-350d-7a02-a126-0c49cb1d4ef8`；runner 2771；codex 2796
- EXIT：`EXIT_AI_APP_LANDSCAPE.flag` + `runner/EXIT_runner_landscape_ultra.flag`
- Echo S1 不停（独立锁 echo_merge）

## 2026-11-05 01:48 Asia/Shanghai · Jarvis
- adclaw-cli 核验第二轮 EXIT PASS（公司 PC；证据见 `adclaw_cli_check.md`）。
- Jarvis 拍：P4 首选 adclaw-cli。`sensortower`① / `agg` 是否立刻进例程仍【需浩洋决定】；明早汇总再推，今夜不开。

## 2026-11-05 09:09 Asia/Shanghai · Jarvis
- autoloop 装机晨检 **NO_WSL**（BJQJPC-0853，session `01a1a731…` r36）：已转浩洋管理员 `wsl.exe --install`；就绪后再开同目录 runner。详见 `autoloop_install_check.md` / `autoloop_install_status.md`。

## 2026-11-05 12:16 Asia/Shanghai · Jarvis 刷新卡头（按末段归并，历史不动）

## 2026-11-05 14:01 Asia/Shanghai · 浩洋定：出「调度下沉到 PC」方案，并入 autoloop
- 原因：Grok 做调度和判断，额度消耗不合理。已派 AI 应用专家只出方案；出来后推飞书私聊，等浩洋看。

## 2026-11-05 14:09 Asia/Shanghai · 浩洋定调度下沉 5 项
- 试点改在公司 PC（等 WSL 就绪）；单机并行上限 3；自动推进限补件、Fin 复核、同 BRIEF 重渲、自检；gate 格式问题脚本按 SPEC 自修（记 SHA、阈值不动）；ask 直推飞书并抄送 Jarvis。

## 2026-11-05 14:14 Asia/Shanghai · 浩洋定试点
- 试点 K2_002P01（公司 PC）；要真活，不收历史回放；可发飞书测试消息。等 WSL 就绪再装。

## 2026-11-05 14:27 Asia/Shanghai · 浩洋定：飞书派单加进方案 v3，和公司 PC 试点一起装
- 已派 AI 应用专家出 v3：收单入口、派单格式、回收通道、只认浩洋 open_id、高风险单二次确认、权限清单。

## 2026-11-06 11:08 Asia/Shanghai · r5 联调冒烟
- 浩洋原话（回答 t891s3728）：「确认，写入并测飞书推送+webhook」。
- OPEN_ID 已写且匹配；其余四键不变，权限 600。飞书测试 code=0，message_id=`om_x100b61e0062bf4b4b0e4b5ca999cbdf`。
- webhook dry_run HTTP 200，runUuid=`7b84dc3c-c8a6-403d-a83a-7caa239a0640`；回传例程已识别测试并忽略，未写业务任务卡、未派活。
- 证据：`evidence/r5_smoke/r5_smoke_report.json` SHA256 `cb1c4867bc41b8967a972daea624a2dbf4f0cd36e18325b94b242dd79f950552`（父端已核）。
- runner 仍 workspace-write；K2_002P01 enabled=false。长连接收单未装，常规发送脚本仍为 dry-run；本次一次性脚本成功不等于正式调度上线。下一步另批，不自动开新阶段。

## 2026-11-06 11:16 Asia/Shanghai · 浩洋改走调度下沉
- 浩洋原话：「grok额度要用完了，走调度下沉那一套吧」。
- 仅恢复调度下沉工作流，AI应用专家负责沿方案v3用公司PC Codex落地；固定规则校验和接力交脚本，Grok只处理需拍板、失败需判断或跨任务协调。
- K2B仍暂停，不恢复其他已停工作。公司PC并行≤3，自动范围和门禁不扩大；K2_002P01仍仅真活试点，无新活不空跑，部署/CONFIG/新阶段保留人工批准门。

## 2026-11-06 · Jarvis 消解：dispatch_local_impl 单阶段已落笔
- 依据浩洋 11:16「走调度下沉那一套吧」+ AI 应用专家 r5 收口：本阶段明确为「真实发送适配器代码（只 mock 测）、intake 离线实现与单测、固定规则与 v3 §2 四类（补件/Fin复核/同BRIEF重渲/自检）严格对齐」。
- enabled=false；不启常驻/真连；不实发飞书或发送 webhook；不进真活试点；不动 K2B；不扩权限；不改数值阈值。
- 属既定落地的本地实现，不把「启监听/实发」一并批准。部署/CONFIG/新阶段/真活仍卡住另批。
- 正式 BRIEF：`BRIEF_DISPATCH_LOCAL_IMPL.md` sha256 `deaf3d8da8dff111cf2d7f31114ed602f8bbfd3cc5b0505b4d755a9ad28f3185`；旧研究 `BRIEF.md` 不覆盖。
- r5 证据仍有效：`evidence/r5_smoke/r5_smoke_report.json` sha256 `cb1c4867bc41b8967a972daea624a2dbf4f0cd36e18325b94b242dd79f950552`。发送/长连接目前是壳；应用类型/scope/长连接出网【未验】。
- 档位：公司 PC · astra max / default · workspace-write · hop=1。

## 2026-11-06 12:50 Asia/Shanghai · Jarvis：FAIL 后改同步路径，不扩权限
- AI 应用专家报 dispatch_local_impl 终态 FAIL：会话 `01a1af08-2424-7a72-8ce2-49eade59ecce`；EXIT 称 Windows 镜像实现+离线样例/单测 9/9/无常驻/无真实发送已完成；硬门卡在 CodexSandboxOnline 调 `wsl.exe -u haoyang` → `E_ACCESSDENIED`。
- 父端抽查记录：`wsl_access_probe.txt` SHA256=`f2de3b80617fb264b95d63725c88ff13182ed67d5ab497bf8074409b04852c0c`（与其 EXIT 清单一致；实体 WSL 树未写入，不得把镜像冒充为已落地）。
- Jarvis 拍：不给 CodexSandboxOnline 放通 WSL（本阶段 BRIEF 明确不扩权限）；不改回 danger-full-access；不重开整段实现。改执行路径为 r5 已验证的 Administrator 机器脚本：只跑 `wsl_sync.sh` 复制代码进 WSL 目标树，然后核 SHA、补 EXIT/STATUS。
- 禁区不变：不启常驻/真连/实发/真活；不动 K2B；不改阈值；hop≤3。

## 2026-11-06 12:53 Asia/Shanghai · Jarvis 核收：WSL 同步 PASS
- 父端抽查：`EXIT_dispatch_local_impl_wsl_sync.txt` sha256=`85a928101a55a4cbbd735a409e958289dd50b9221c7ee010ac904cf47e998a9c`；`STATUS_dispatch_local_impl_wsl_sync.md` sha256=`92a17a98991dccccb68cc5a93b714abd748e824478626a05ea7eb79ea177a96d`（均与所报一致）。EXIT 首行：`PASS dispatch_local_impl_wsl_sync evidence=8_synced_sha_match 2026-11-06T12:52:10+0800`。
- 命令：`wsl.exe -u haoyang -- bash /mnt/c/Users/Administrator/agent_autoloop_install/evidence/dispatch_local_impl/wsl_sync.sh` 退出码 0，stdout=`sync_only_complete`；脚本 sha256=`d76e23598e9ac166e8add3da450d3c12d8d121ecae1627082a25a34f062def9a`。
- 已落 WSL 且 match_src=true（摘自 EXIT）：`aal-dispatch/__init__.py` `63edff2b…f1d873`、`feishu_dm.py` `3876ebee…45e4f05e`、`rules.json` `c8a74003…eadfbe3b`、`README.md` `b710e839…e9cd06ba`；`dispatcher/feishu/__init__.py` `eb3afe99…a8cbff7b`、`intake.py` `22470c03…1b6a675a9`、`send_dm.py` `a8fefc3f…77beeab`、`README.md` `c852ca25…0dedb3f31`。
- `rules.json`：autoAdvance=补件/Fin复核/同BRIEF重渲/自检；K2_002P01.enabled=false；maxParallel=3；禁自改数值阈值。
- payload 未含、仍为 r4 骨架：classify_fail.py / exit_check.py / lock_guard.py / retry_hop.py / requirements.txt。
- 未扩权限、未改 danger、未重开 Codex、未启常驻/真连/实发/真活。不自动开下一阶段。

## 2026-11-06 12:54 Asia/Shanghai · 浩洋批：全部部署直到能用
- 原话：「全部部署直到我能用吧，看看grok这1%的额度能不能搞定」。
- Jarvis 解读并落笔 BRIEF_DISPATCH_GO_LIVE.md：长连接真连、发送切真通道、规则启用、K2_002P01.enabled=true（只收真活，无单不空跑、不回放）。高风险单（部署/解冻 CONFIG/开新阶段/改数值）仍先推飞书卡片。
- 不扩 CodexSandboxOnline 的 WSL 权限；不改 danger；不动 K2B；不改阈值。
- 已派 AI 应用专家一次做完，EXIT 后 Jarvis 抽查再报浩洋怎么用。

## 2026-11-06 13:21 Asia/Shanghai · Jarvis 核收 dispatch_go_live PASS
- 父端抽查：EXIT sha256=`a52c09d935a3c53cb9cfb4d32d176675564fc50aec1cd433172e7d495fc35c13`；STATUS sha256=`c4dd992023ae0eb15e152ecb15f9c6ecc0b2882b98b4f40841236de3fe60ed31`（均与所报一致）。首行：`PASS dispatch_go_live live_send=om_x100b61e27dc3a0a0ce73a3327cee308 ws_pid=550 connected=true 2026-11-06T13:20:25+0800`。
- 【验】真发 code=0；长连接已连 wss://msg-frontier.feishu.cn；企业自建应用/发送 scope/出网（后两项由接通与真发反推）。
- 【未验】浩洋本人发一条被收下。不自动开下一阶段。
- 用法见 STATUS_dispatch_go_live.md；已告知浩洋。

## 2026-11-10 14:23 Asia/Shanghai · 浩洋「好，那继续吧」→ dispatch_close_loop
- 接 11-10 盘点：补四个骨架执行脚本、现场核监听、闭环测试单走全链路。BRIEF_DISPATCH_CLOSE_LOOP.md。已派 AI 应用专家。禁区不变。

## 2026-11-10 15:01 Asia/Shanghai · dispatch_close_loop PASS（Jarvis 核 SHA）
- 监听 pid 479 已连，自拉起已装；四脚本落地单测 14/14；收单→校验→Codex→exit_check→飞书回报 自检单全链路 PASS（om_x100b601fa15d5888b053da4872ba9a4）。
- 问题：Jarvis webhook 返回 401（鉴权不对），待浩洋在例程面板核 key 后写入 WSL ~/.dispatcher.env（凭据不进聊天）。
- 未验：浩洋本人真单、重启自拉起、webhook 真通、高风险卡真推、满载重试、hop>1。

## 2026-11-10 18:56 Asia/Shanghai · 浩洋要飞书卡片派单
- 原话：「这个派单能做成飞书卡片的形式发我不，任务编号和brief这些我每次都填太麻烦了」。Jarvis 已回复会做：发「派单」回交互卡，任务下拉、BRIEF 自动带出、next 四按钮、改动选填；文本单兼容；高风险仍先确认卡。
- BRIEF：`BRIEF_DISPATCH_CARD.md` sha256 `a9375b18720f7beecb288ea503a1ea8381d7027aa9704bb7824bdee709dc751e`（7508 B）。
- 待父端用 SendToAgent 一对一发给 AI 应用专家（id `5aaec363-3198-4a3d-b0df-830466816de0`），请其按 codex-dispatch 在公司 PC 派 Codex（gpt-6-astra / max / default / workspace-write / hop=1，不开 priority）实施，完成后一次报 Jarvis。本执行端无 SendToAgent，未自称已派。
- 禁区不变。飞书开放平台后台若缺 `card.action.trigger` 或更新卡片权限，只列 ask，不自行改。

## 2026-11-10 19:50 dispatch_card EXIT PASS 核收（Jarvis，补记于 11-11 08:13）
- EXIT_dispatch_card.flag sha256=63ceb7fd23617ecb2e29febb778dd4d185879281b24c146f4cf46cbc35230b9c；STATUS sha256=7b5a0ec00e0585f16fc3f6a7594c9de745de561807f6f72a475f497383bef560；box 复算一致。
- 单测 14/14 + 卡片 8/8；监听 pid 3220 已连；测试卡 om_x100b600404cd00b0b05facc5bad656d。
- 浩洋 11-10 20:52 截图：回调已选长连接并订阅 card.action.trigger。未验：版本发布、更新卡片 scope、浩洋本人点卡全链路。

## 2026-11-18 21:23 Asia/Shanghai · 新方式接续（t1113u）

浩洋原话：「市场调研、孵化、AI应用和英语站继续按照新方式来推吧」。已核最近证据：图谱、dispatch_go_live / close_loop / dispatch_card、AI_BOARD S3 均为既有 PASS 或已上线，锁已结束，不重做、不另搭系统。仍未验浩洋本人真单与点卡，webhook 上次 401 尚未验通。衔接记录见 `HANDOFF_TRIAL_20261118_t1113.md`。本轮未派新会话、未发测试消息。
