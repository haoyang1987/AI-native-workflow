# WATCH_HINTS · ECHO_MERGE S4c（词库主题分类 + 分册/Unit 导航）
写于 2026-11-05 10:16 Asia/Shanghai（Web前端开发岗）。看守只读看，不轮询 Codex 会话；**不重启、不换档、不换机、不降级**。资料为浩洋自购（purchased-personal-use）：拉回的东西只放 `/workspace/tasks/ECHO_MERGE/out_S4c/`，不 push、不部署、不外传。不碰 echo_s5a_design（S5a r2 在跑）/ AI_BOARD / K2B。

## 启动事实
- 机：家里 PC Haoyang（machineId `bf0da956-5960-4ecc-9262-e5ad29506691`；PowerShell 默认，跑 bash：`& "C:\Program Files\Git\bin\bash.exe" <脚本文件>`）
- HEADER：`HEADER r1 model=gpt-6-astra reasoning_effort=max session=01a1a97b-1610-76b0-b9fd-cd2593166518 tier=default 2026-11-05T10:13:13+08:00` → PASS
- PID（Git Bash）：wrapper **1952**（Win 33356）；codex **2003**（Win 39880）；runner 执行副本在 SEG 外 `/c/Users/Admin/Documents/Codex/_runner_exec/echo_S4c/`（main() 包裹 + trap，防 S4b 那种半路死）
- 开始 10:12:56；硬超时 360 分钟；满载同档 600s × 最多 36 轮
- BRIEF `BRIEF_ECHO_MERGE_S4c.md` sha256 `7ff9fdcdcfdef3b63be0f8fe29a23df14ec5771551f25433d182544c1cff9b6c`（5591 B）；底座 S4b zip `f36d9731…`（PC 现场核一致）

## 路径（PC Git Bash；Windows 为 `C:\Users\Admin\Documents\Codex\echo_merge\...`）
| 项 | 路径 |
|---|---|
| 段目录 | `/c/Users/Admin/Documents/Codex/echo_merge/`（复用 S4b） |
| runner 日志 | `runner/logs/echo_S4c.runner.log`；`codex_echo_S4c.err.log`、`gate_full_echo_S4c.log`、`node_test_after_echo_S4c.txt`、`post_frozen_echo_S4c.log` |
| PC 锁 | `echo_merge/RUNNING_S4c.lock`（state/pid/heartbeat_epoch，每 600s 刷；结束 runner 自删） |
| Codex EXIT | `echo_merge/EXIT_ECHO_MERGE_S4c.flag`（首行 `S4c PASS`/`S4c FAIL`，evidence 行带 sha256） |
| runner EXIT | `runner/EXIT_runner_echo_S4c.flag`（首行 `PASS echo_S4c codex_exit=0 gate_ok <时间>` 或 `FAIL echo_S4c gate:<GATE_WHY> …`；末行 zip_sha256） |
| zip | `echo_merge/box_sync_echo_S4c.zip`（先 flag 后包；排除 materials_purchased、pdf/xlsx/zip、inputs/、tmp_*、*.lock） |
| 冻结清单 | `runner/FROZEN_SHA_S4c.txt`（38 件：S4/S4b html、s4b_*.json、dist/s4b/**、S4b zip/STATUS/EXIT、两 BRIEF、prompt/gate/run_seg）；资料 `runner/MATERIALS_SHA256SUMS_S4c.txt`（56） |
| 备用收口 | `runner/fin_only_s4c.sh`（仅 wrapper 在 ATTEMPT_END 后死且 Jarvis 拍「只补 Fin」时用） |
| box 锁 | `/workspace/tasks/ECHO_MERGE/RUNNING_S4c.lock`（S4b 锁 RUNNING_S4b.lock=finished_pass 勿动） |
| box runner 副本 | `/workspace/tasks/ECHO_MERGE/_pc_runner_s4c/` |
| 拉回目标 | box `/workspace/tasks/ECHO_MERGE/out_S4c/` |

## 判断
- 活着：`kill -0 1952` 成功且 PC 锁 heartbeat_epoch 距今 < 5400s。
- 满载：`RETRYABLE capacity #n/36` / `WAIT 600s same-tier` → 正常等；36 满 → `FAIL … BLOCKED_capacity_36_rounds` → 报 Jarvis。
- 异常：wrapper 死且无 runner EXIT（有 trap 会写 `FAIL echo_S4c wrapper_aborted phase=…`）；心跳 > 90 分钟；`MODEL_HEADER_MISMATCH`/`TIMEOUT`/`PREFLIGHT_*`；GATE_WHY 含 `runner_exit_written_by_codex`/`frozen_changed`/`materials_changed`；`ASK_S4c.json` 出现（box 锁改 waiting_ask，报 Jarvis）。
- 一次性查看：`& "C:\Program Files\Git\bin\bash.exe" -lc 'tail -20 /c/Users/Admin/Documents/Codex/echo_merge/runner/logs/echo_S4c.runner.log; cat /c/Users/Admin/Documents/Codex/echo_merge/RUNNING_S4c.lock'`

## 收尾（runner EXIT 出现后）
1. runner EXIT 首行须 `PASS echo_S4c codex_exit=0 gate_ok`；Codex EXIT 首行须 `S4c PASS`；三者（runner EXIT / Codex flag / STATUS）一致才定 PASS。
2. CopyToBox：`C:\Users\Admin\Documents\Codex\echo_merge\box_sync_echo_S4c.zip` → box `out_S4c/`；复核 zip_sha256；另拉 STATUS/EXIT/runner EXIT/gate_full 日志。
3. 抽查：任抽 1 条 evidence 重算 SHA；s4c_counts.json 各类计数；STATUS 中文可读。
4. box 锁改 `state=finished_pass`（或 fail）；TASK.md 记一行；一次一对一报 Jarvis。不部署、不 push、**不开 S5b**。
