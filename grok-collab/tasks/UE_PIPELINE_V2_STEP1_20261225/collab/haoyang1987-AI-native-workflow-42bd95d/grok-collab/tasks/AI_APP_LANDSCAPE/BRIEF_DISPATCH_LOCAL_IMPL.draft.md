# BRIEF · AI_APP_LANDSCAPE · dispatch_local_impl（草案｜父端落笔后启用）
> 阶段名 `dispatch_local_impl`｜hop=1｜执行机：公司 PC BJQJPC-0853（machineId `d812de87-cbd5-4df2-999c-d02ba6616ca1`）WSL 用户 haoyang｜Codex **gpt-6-astra / max / default**（禁 priority）｜sandbox **workspace-write**｜新会话｜写于 2026-11-06 Asia/Shanghai
> kind: `list_fix`｜next: `其他`（本阶段结束后不得自动推进；部署/真连/启规则/真活须另批）
> 旧研究 BRIEF.md（报告图谱）**保留不覆盖**；本文件为调度下沉本地实现专用候选。
> 规则主本：`/workspace/tasks/_rules/AGENTS.md` §6 sha256 `34184d0fbe7ca325b6a58574d96b28c2cb67ac6119e173bb39ea9366516865f2`
> 方案：`pc_dispatcher_plan.md` **v3.1** sha256 `1e0166458c35b558343ca1834ad02bbb2f7101b4d1c456bd295e478906e0bfa5`（只读 §2 四类/askFirst/gateSelfFix、§11 第3/5b 步、§12②④；不整份吞）
> 基线：`autoloop_install_status.md` sha256 `6d0ef479d9eded6af19ce0ed4550b17e4d0d6bc334b2f9bd078831951771fc2f`；r5 冒烟 `evidence/r5_smoke/r5_smoke_report.json` sha256 `cb1c4867bc41b8967a972daea624a2dbf4f0cd36e18325b94b242dd79f950552`
> skill：`codex-dispatch`（只读流程，本轮不启 runner）

## 目标一句话
在公司 PC WSL 已有 aal-dispatch / Feishu 骨架上，落地「真实发送适配器代码（仅 mock 测）+ intake 离线实现与单测 + rules 与 v3 §2 四类严格对齐」；`enabled=false`，本阶段结束不宣称调度可用。

## 当前版本与锁 SHA
- 底座：agent-autoloop v1.4.1（--no-service）；Node v24.22.2；runner 沙箱 workspace-write sha `045ece8687821c10c50e0019ee1de5e12ac3cf9b925deeacf232e78bb81cfbd8`
- 工作目录（WSL）：`/home/haoyang/aal-dispatch/`、`/home/haoyang/dispatcher/feishu/`（骨架已在；以现场为准）
- PC runner 目录：`C:\Users\Administrator\agent_autoloop_install\`
- 现锁：无活锁；不得新开第二份同阶段；本 BRIEF 启用前 `RUNNING.lock` 由父端/runner 写 `state=running` + PID + 心跳 + hop=1
- K2_002P01 rules：`enabled=false`（保持）
- 无 CONFIG 数值包；禁改任何数值阈值 / gate 常量

## 浩洋最新原话（仍生效）
- 2026-11-06 11:16：「grok额度要用完了，走调度下沉那一套吧」→ 授权本阶段**本地实现**（适配器代码+intake 离线+规则对齐），非授权启监听/实发/真活。
- 约束沿用 11-05：并行≤3；自动推进只四类；gate 阈值不动；K2B 暂停不动。

## 本阶段范围（只做这些）
1. **真实发送适配器代码**：把骨架 `send_dm.py` / feishu-dm 通道接到可切换适配器；默认与本阶段测试一律 **mock**（写文件/内存，不触网、不读 `~/.dispatcher.env` 秘密值、不实发飞书、不 POST 发送 webhook）。
2. **intake 离线实现 + 单测**：实现 §12② 固定派单解析、open_id/p2p/去重、缺字段→落盘+拟 webhook 载荷（不发送）、高风险→确认卡草稿；用本地 JSON 样例驱动，**不起 WS 长连接、不 systemd/tmux 常驻**。
3. **rules 与 v3 §2 四类严格对齐**：`autoAdvance` 仅且必须为 `["补件","Fin复核","同BRIEF重渲","自检"]`；`askFirst`/`gateSelfFix.forbid=numeric_threshold`/`maxParallelPerMachine:3` 与方案一致；K2_002P01 仍 `enabled=false`；禁止扩白名单或改阈值。

## 冻结项与禁改项
- **禁**：启 agent-autoloop 服务/常驻；真连飞书长连接；实发飞书；调用发送类 webhook；启用 rules；K2_002P01 真活试点；动 K2B；danger-full-access；扩权限/scope；改数值阈值；读/打印 env 秘密值；覆盖旧研究 `BRIEF.md`；改 AGENTS/方案正文；`hop>3`；开新阶段/部署/解冻 CONFIG。
- **只读上下文**：AGENTS §6、本 BRIEF、`pc_dispatcher_plan.md` 指定节、`autoloop_install_status.md` 末段、r5 报告路径、现有 aal-dispatch/feishu 骨架代码。**禁止读 TASK 历史流水、禁止读凭据文件内容**。
- 外部原文若需样例：只放 `raw/` 路径+SHA，不贴正文（§6.1 第 9 条）。

## 产物（写在 WSL 工作树 + 回传 box 证据目录）
- 代码：发送适配器（mock 默认）+ intake 离线模块 + 单测
- `rules.json`（或等价）diff：四类对齐且 enabled=false 的证据
- `STATUS_dispatch_local_impl.md`（中文 UTF-8：做了什么/未做什么/【验】项）
- 单测日志与覆盖清单
- 证据目录建议：`/workspace/tasks/AI_APP_LANDSCAPE/evidence/dispatch_local_impl/`（及 PC/WSL 副本）
- `EXIT_dispatch_local_impl.flag`

## 硬门与验收（EXIT 机器门）
EXIT 首行：`dispatch_local_impl PASS|FAIL`；`session=`；`stage=dispatch_local_impl`；`evidence` 列表每项 `{"check","path","sha256"}`，mtime 晚于本会话开始；runner 重算 SHA，父端抽 1 项。
PASS 须同时满足：
1. mock 发送适配器单测全绿；测试路径无真实 HTTP/WS 出站到飞书或 webhook。
2. intake 离线：合法四字段样例→可投 `stage.ready` 结构；缺字段→inbox 落盘+Jarvis 拆单载荷草稿（未发送）；非 owner/非 p2p→拒绝；重复 message_id→不重复派；高风险词→确认卡草稿。
3. rules：`autoAdvance` 精确四类；K2_002P01 `enabled=false`；无数值阈值被改（改前改后数字字面量一致）。
4. STATUS 中文；明确写出下列【验·未验】不得宣称整套可用：
   - 飞书应用是否**企业自建应用**【未验】
   - 发送 scope（含 `im:message:send_as_bot` 等）【未验】
   - 公司 PC 出网连飞书**长连接**【未验】
5. 无常驻进程、无 enabled=true、无真发记录、K2B/其它任务目录未动。

## 停止条件
- 本阶段产物+EXIT 写完即停；单会话约 1.5h/≈150 调用收尾，靠 BRIEF 交接，不续长会话。
- 缺栏/与 TASK 冲突 → 停，报 Jarvis 修 BRIEF（以 TASK 为准）。
- 需要启监听/实发/真活/改阈值 → 写 ask 块后退出（`waiting_ask`），不得自行做。
- EXIT FAIL 或证据校验不过 → 不得向 Jarvis 宣称完成；不交下游门。
- 满载：同档每 10 分钟重试，不降级；满 6 轮报 Jarvis 换机同档（本机仅公司 PC 时只知会）。

## 当前一步 / 下一步 / 软注
- 当前：父端审本草案 → 落正式 BRIEF（建议另存 `BRIEF_DISPATCH_LOCAL_IMPL.md`，勿覆盖研究 BRIEF.md）并修订 TASK 卡头 → 再派公司 PC Codex。
- 下一步（本阶段外，另批）：长连接收单真连、发送适配器切真通道、规则启用、K2_002P01 真活试点。
- 软注：r5 一次性脚本成功 ≠ 正式调度上线；发送/长连接仍是壳；本轮档位 astra max（实现对齐+单测，非方案重设计）。
