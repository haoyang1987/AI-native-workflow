# STATUS · dispatch_local_impl_wsl_sync
- 时间：2026-11-06 12:52:10 Asia/Shanghai
- 执行：Administrator 调 `wsl.exe -u haoyang`，只跑 `wsl_sync.sh`（不启服务/不真发/不改 env）

## 事实
1. Codex 阶段 `EXIT_dispatch_local_impl.flag` 仍为 FAIL（WSL E_ACCESSDENIED）；**未**把 Windows 镜像冒充为当时已写入 WSL。
2. 本轮同步命令退出码 0，stdout=`sync_only_complete`。
3. payload 内 8 个文件已写入 WSL，与 `wsl_payload` 源 SHA **全部 MATCH**（见 EXIT 表）。
4. `rules.json` 现：`autoAdvance` 四类对齐；`K2_002P01.enabled=false`；`maxParallelPerMachine=3`；`gateSelfFix.forbid=numeric_threshold`。
5. payload **未包含** classify_fail/exit_check/lock_guard/retry_hop/requirements.txt → WSL 仍保留 r4 骨架原文件（SHA 见 EXIT），本轮未改。
6. 未读 `~/.dispatcher.env` 值；未改 runner 沙箱；未启常驻/真连/实发/真活；未动 K2B。

## 未做什么 / 剩余门禁
- 长连接真连、发送切真通道、规则启用、K2_002P01 真活：另批
- 企业自建应用 / 发送 scope / 长连接出网：【未验】
- 整套调度：**不可用**（仅代码已落入 WSL 目标路径 + 先前 Windows 离线单测证据仍在）

## 可用结论
- **可用**：WSL 目标树已含本阶段镜像中的发送适配器/intake/rules 代码，SHA 与 evidence `wsl_payload` 一致。
- **未可用**：正式调度、真连、实发、规则启用、真活试点。
