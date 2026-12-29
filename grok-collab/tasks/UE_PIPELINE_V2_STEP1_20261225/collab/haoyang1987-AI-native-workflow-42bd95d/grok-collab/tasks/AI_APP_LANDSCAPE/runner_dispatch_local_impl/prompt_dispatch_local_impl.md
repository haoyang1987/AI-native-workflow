# AI_APP_LANDSCAPE · 阶段 dispatch_local_impl（单阶段）

你在公司 PC BJQJPC-0853。Windows 工作目录 = `C:\Users\Administrator\agent_autoloop_install`。WSL 用户 haoyang。全部产出用简体中文 UTF-8；事实/假设/待验证分开；不编数据。

## 只读（除此以外不读 TASK 历史、不读凭据内容）
- 本目录 `BRIEF.md`（= BRIEF_DISPATCH_LOCAL_IMPL.md，sha256 须为 deaf3d8da8dff111cf2d7f31114ed602f8bbfd3cc5b0505b4d755a9ad28f3185）
- AGENTS §6 快照：`AGENTS_s6_excerpt.md`（若缺则经 wsl 只读 `/mnt/c/...` 等价或 WSL 侧已挂路径；勿读凭据）
- 方案指定节快照：`plan_excerpt_s2_s11_s12.md`（v3.1 §2 四类/askFirst/gateSelfFix、§11 第3/5b、§12②④）
- 现有骨架：WSL `/home/haoyang/aal-dispatch/`、`/home/haoyang/dispatcher/feishu/`
- 流程：codex-dispatch 本阶段执行侧；hop=1

## 目标（只做这些）
1. 真实发送适配器代码：`send_dm.py` / feishu-dm 接到可切换适配器；**默认与本阶段测试一律 mock**（写文件/内存；不触网；不读 `~/.dispatcher.env` 秘密值；不实发飞书；不 POST 发送 webhook）。
2. intake 离线实现 + 单测：§12② 固定派单解析、open_id/p2p/去重、缺字段→落盘+拟 webhook 载荷（不发送）、高风险→确认卡草稿；本地 JSON 样例驱动；**不起 WS、不 systemd/tmux 常驻**。
3. rules 与 v3 §2 四类严格对齐：`autoAdvance` 精确为 `["补件","Fin复核","同BRIEF重渲","自检"]`；`askFirst`/`gateSelfFix.forbid=numeric_threshold`/`maxParallelPerMachine:3` 与方案一致；K2_002P01 仍 `enabled=false`；禁止扩白名单或改数值阈值。

## 硬禁（违反即 FAIL）
- 启 agent-autoloop 服务/常驻；真连飞书长连接；实发飞书；调用发送类 webhook；启用 rules（enabled=true）；K2_002P01 真活；动 K2B；danger-full-access；扩权限；改数值阈值；读/打印 env 秘密值；覆盖旧研究 BRIEF.md；改 AGENTS/方案正文；开新阶段/部署/解冻 CONFIG；开 priority。
- sandbox 保持 workspace-write；可通过 wsl.exe / `\\wsl$\` 读写 haoyang 工作树；不得要求提权。

## 产物
- WSL 代码改动（适配器 mock 默认 + intake 离线 + 单测）
- rules.json（或等价）四类对齐且 enabled=false 的 diff 证据
- `STATUS_dispatch_local_impl.md`（中文 UTF-8）
- 单测日志；证据目录：`evidence\dispatch_local_impl\`（本 Windows 目录）并尽量同步 WSL/`\\wsl$\` 与说明 box 路径 `/workspace/tasks/AI_APP_LANDSCAPE/evidence/dispatch_local_impl/`
- `CODEX_RESULT.txt`：首行 `PASS` 或 `FAIL <原因>`（或 ask 时按规则另存）；附 evidence 路径列表
- 结束时写 `EXIT_dispatch_local_impl.flag` 机器门字段由 runner 校验；你须在 CODEX_RESULT / STATUS 中列出每项 check+path+sha256

## PASS 硬门（须同时满足）
1. mock 发送适配器单测全绿；测试路径无真实 HTTP/WS 出站到飞书或 webhook。
2. intake 离线：合法四字段样例→可投 stage.ready 结构；缺字段→inbox 落盘+Jarvis 拆单载荷草稿（未发送）；非 owner/非 p2p→拒绝；重复 message_id→不重复派；高风险词→确认卡草稿。
3. rules：autoAdvance 精确四类；K2_002P01 enabled=false；数值字面量改前改后一致。
4. STATUS 写明【未验】：企业自建应用；发送 scope；长连接出网。不得宣称整套调度可用。
5. 无常驻进程、无 enabled=true、无真发记录、K2B/其它任务目录未动。

完成即退出。不要 sleep/轮询。满载由 runner 重试，你不降档。
