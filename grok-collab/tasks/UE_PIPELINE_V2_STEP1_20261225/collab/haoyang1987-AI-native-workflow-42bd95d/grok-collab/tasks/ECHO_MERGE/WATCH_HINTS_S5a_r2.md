# WATCH_HINTS · ECHO_MERGE S5a r2（设计稿尺寸适配）
写于 2026-11-05 10:16 Asia/Shanghai（Web前端开发岗）。看守只读看，不轮询 Codex 会话；**不重启、不换档、不换机、不降级**。不碰 echo_merge（S4c 在跑）/ AI_BOARD / K2B。

## 启动事实
- 机：家里 PC Haoyang（machineId `bf0da956-5960-4ecc-9262-e5ad29506691`；PowerShell 默认，跑 bash：`& "C:\Program Files\Git\bin\bash.exe" <脚本文件>`）
- HEADER：`HEADER r1 model=gpt-6-astra reasoning_effort=max session=01a1a97c-6aba-7401-81b7-a5e542a745a6 tier=default 2026-11-05T10:14:40+08:00` → PASS
- PID（Git Bash）：wrapper **2275**（Win 26952）；codex **2332**（Win 2548）；runner 执行副本在 SEG 外 `/c/Users/Admin/Documents/Codex/_runner_exec/echo_S5a_r2/`
- 开始 10:14:23；硬超时 180 分钟；满载同档 600s × 最多 36 轮；25 分钟 Skill 早门（满载 reopen 且 out 已有 png/html 时跳过早写杀——保留 r1 修正）
- BRIEF `BRIEF_ECHO_MERGE_S5a_r2.md` sha256 `1faf8587b42518761621ee2a1700dbeeacc5616cd77c898cf5a4dc8857b02364`（6628 B）
- 注：10:13 首启因 preflight 把 Git sha256sum 的「*」前缀判错 → runner FAIL（Codex 未启动、无会话）；修 runner 后 10:14 重开。旧日志在 `runner/logs/prev_preflight_fail_1013/`。

## 路径（PC Git Bash；Windows 为 `C:\Users\Admin\Documents\Codex\echo_s5a_design\...`）
| 项 | 路径 |
|---|---|
| 段目录 | `/c/Users/Admin/Documents/Codex/echo_s5a_design/` |
| r1 旧产物（只读） | `prev_out_S5a_r1/`（原 out_S5a 改名）；`prev_box_sync_echo_S5a_r1.zip.bak`；`runner/EXIT_runner_echo_S5a_prev_r1.flag` |
| 输入 | `in/`（r1 原样）、`in_r2/`（BRIEF、问题清单 c2e3fe61…、resp_check/） |
| runner 日志 | `runner/logs/echo_S5a_r2.runner.log`；`codex_echo_S5a_r2.err.log`、`skills_watch_echo_S5a_r2.log`、`gate_full_echo_S5a_r2.log` |
| PC 锁 | `echo_s5a_design/RUNNING_S5a_r2.lock`（state/pid/heartbeat_epoch，每 600s 刷；结束 runner 自删） |
| Codex EXIT | `out_S5a_r2/EXIT_ECHO_MERGE_S5a_r2.flag`（首行 `S5a_r2 PASS`/`S5a_r2 FAIL`，evidence 行带 sha256） |
| runner EXIT | `runner/EXIT_runner_echo_S5a_r2.flag`（首行 `PASS echo_S5a_r2 codex_exit=0 gate_ok <时间>` 或 `FAIL echo_S5a_r2 gate:<GATE_WHY> …`；末行 zip_sha256） |
| zip | `box_sync_echo_S5a_r2.zip`（先 flag 后包；不含 in/ in_r2/ prev_*） |
| box 锁 | `/workspace/tasks/ECHO_MERGE/RUNNING_S5a_r2.lock` |
| box runner 副本 | `/workspace/tasks/ECHO_MERGE/_pc_runner_s5a_r2/` |
| 拉回目标 | box `/workspace/tasks/ECHO_MERGE/out_S5a_r2/` |

## 判断
- 活着：`kill -0 2275` 成功且 PC 锁 heartbeat_epoch 距今 < 5400s。
- 满载：runner.log `RETRYABLE capacity #n/36` / `WAIT 600s same-tier` → 正常等；36 满 → `FAIL … BLOCKED_capacity_36_rounds` → 报 Jarvis。
- 异常：wrapper 死且无 runner EXIT（runner 有 trap，正常会写 `FAIL echo_S5a_r2 wrapper_aborted phase=…`）；心跳 > 90 分钟；`SKILL_NOT_LOADED_EARLY`；`MODEL_HEADER_MISMATCH`；`TIMEOUT`；`runner_exit_written_by_codex`；`ASK_S5a_r2.json` 出现（box 锁改 state=waiting_ask，报 Jarvis）。
- 一次性查看：`& "C:\Program Files\Git\bin\bash.exe" -lc 'tail -20 /c/Users/Admin/Documents/Codex/echo_s5a_design/runner/logs/echo_S5a_r2.runner.log; cat /c/Users/Admin/Documents/Codex/echo_s5a_design/RUNNING_S5a_r2.lock'`

## 收尾（runner EXIT 出现后）
1. runner EXIT 首行须 `PASS echo_S5a_r2 codex_exit=0 gate_ok`；Codex EXIT 首行须 `S5a_r2 PASS`；任一 FAIL → 不交下游，报 Jarvis。
2. CopyToBox：`C:\Users\Admin\Documents\Codex\echo_s5a_design\box_sync_echo_S5a_r2.zip` → box `out_S5a_r2/`；`sha256sum` 对 runner EXIT 末行 zip_sha256；解压到 `out_S5a_r2/extracted/`。
3. 抽查：FLOW_MAP_S5a_r2.png 宽 ≥2400；任抽 1 条 evidence 重算 SHA；STATUS 中文可读。
4. box 锁改 `state=finished_pass`（或 fail）；TASK.md 记一行；图谱给浩洋看由 Jarvis/父端发。**S5b 不开**。
