# PROGRESS · K2_SCN01 mcp_pilot_r1（断点续接用，时间均为北京时间）

## 已完成
- 11-02 13:45 查机：Inc-B v0.2.4 硬门 runner（powershell PID 133152，`inc_b_v0_2_4_gate\run_incb024_gate.ps1`）占机；115444/116992 为 Codex 常驻，不碰。
- 11-02 13:47 选型：mcp-for-blender 2.2.6（理由见 BRIEF §2）；两家上游都不支持 background → 写后台宿主 shim `_mcp\mcp_bg_host.py`（绑 127.0.0.1:9876，主线程泵队列，STOP 文件退出）。
- 11-02 13:52 已在 PC 布好 `C:\Users\Administrator\k2_scn01\mcp_pilot_r1\`：BRIEF/TASK/_rules、`_mcp\`(host/cmd/pre/post/start/stop)、`_runner\run_codex_mcp.ps1`（koa runner 副本 + MCP -c 注入 + MCP 工具 approve）、`_runner\chain_mcp.bat`（M→C，均 gpt-6-astra max default）、`logs\prompt_M.txt / prompt_C.txt`。DryRun OK，ps1 语法 0 错。
- 尚未启动：无 pilot RUNNING.lock，无 venv，未复制 blend（这些由 pre.ps1 在上锁后做）。

## 等机记录
- 13:45 / 14:07 / 14:21 / 14:34 / 14:52 / 15:05 / 15:18：Inc-B 仍占机（capacity 重试，15:18 到 #24/36）。
- 15:30：pilot 无 lock/无进程；Inc-B r25 正在跑（15:28 起）→ 继续等。
- 15:43：Inc-B #26/36 capacity，仍占机 → 继续等。
- 15:56：Inc-B #27/36 capacity，仍占机 → 继续等。
- 16:09：Inc-B #28/36 capacity，仍占机 → 继续等。
- 16:21：改为 PC 端后台等机（浩洋 16:21 定，Grok 不再轮询）：`_runner\wait_then_chain.ps1` 已启动，**waiter PID 174412**，单实例已核；`_runner\waiter.lock`；日志 `logs\waiter.log`（首检 BUSY: pid 133152 alive）。每 10 分钟查：133152 退出 + 无活 RUNNING.lock(≤90min 心跳) + 无 blender → `start "" /min _runner\chain_mcp.bat` 后退出；24h 超时不启动。

## 下一步
- waiter 自动启 chain（M→C）。接手时先看 `logs\waiter.log` 与 `RUNNING.lock`：心跳活着只等，不重启。
- chain 结束标志：`logs\chain_mcp.log` 出现 CHAIN_DONE；各阶段 `logs\codex_M_exec.log` / `codex_C_exec.log` 末行 RUNNER_DONE rc=；`logs\PHASE_M_DONE.flag`、`logs\PHASE_C_DONE.flag`；`SELFCHECK_MCP.txt/json`（OVERALL=）。
- 之后 Grok 收证据 → 写 UTF-8 `STATUS.md`（PC W 根目录 + box 同路径）→ 只报父端。
