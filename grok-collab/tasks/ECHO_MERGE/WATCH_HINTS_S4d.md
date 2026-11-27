# WATCH_HINTS · ECHO_MERGE S4d（四册漫画并入 / S4d-1）
写于 2026-11-05 13:33 Asia/Shanghai（Web前端开发岗）。看守只读看，不轮询 Codex 会话；**不重启、不换档、不换机、不降级**。资料为浩洋自购（purchased-personal-use）：拉回只放 `/workspace/tasks/ECHO_MERGE/out_S4d/`，不 push、不部署、不外传。**不准碰** `echo_s5a_design`（S5a r2）/ `ai_board_s3`（S3）的任何锁、进程和文件。

## 启动事实
- 机：家里 PC Haoyang（machineId `bf0da956-5960-4ecc-9262-e5ad29506691`；PowerShell 默认，跑 bash：`& "C:\Program Files\Git\bin\bash.exe" -lc '...'`）
- HEADER：`HEADER r1 model=gpt-6-astra reasoning_effort=max session=01a1aa31-b081-7c41-8404-1f2f2a4cc873 tier=default` HEADER r1 model=gpt-6-astra reasoning_effort=max session=01a1aa31-b081-7c41-8404-1f2f2a4cc873 tier=default 2026-11-05T13:32:40+08:00
- PID（Git Bash）：wrapper **8022**（Win ~27876）；codex **8075**（Win 9452）；执行副本 `/c/Users/Admin/Documents/Codex/_runner_exec/echo_S4d/`（main()+trap）
- 开始 13:32:22；硬超时 **170** 分钟；满载同档 600s × 最多 36 轮；service_tier=default（禁 priority）
- BRIEF `BRIEF_ECHO_MERGE_S4d.md` sha256 `cf032fc7000aaefdabf9d9a84c860519dfd5ab3ba5ed48e8f40cee1aae123fb2`（3828 B）；底座 S4c zip `6f498515…`（PC 现场核一致）
- 漫画：`materials_purchased/comics` 五册 SHA OK；`comics_webp` MANIFEST `13f66e15…`、390 张 SHA OK

## 路径（PC Git Bash；Windows 为 `C:\Users\Admin\Documents\Codex\echo_merge\...`）
| 项 | 路径 |
|---|---|
| 段目录 | `/c/Users/Admin/Documents/Codex/echo_merge/` |
| runner 日志 | `runner/logs/echo_S4d.runner.log`；`codex_echo_S4d.err.log` / `.out.log`；`gate_full_echo_S4d.log`；`node_test_after_echo_S4d.txt` |
| PC 锁 | `echo_merge/RUNNING_S4d.lock`（state/pid/heartbeat_epoch，每 600s 刷；结束 runner 自删） |
| Codex EXIT | `echo_merge/EXIT_ECHO_MERGE_S4d.flag`（首行 `S4d PASS`/`S4d FAIL`，evidence 行带 sha256） |
| runner EXIT | `runner/EXIT_runner_echo_S4d.flag`（首行 `PASS echo_S4d codex_exit=0 gate_ok <时间>` 或 `FAIL echo_S4d gate:<GATE_WHY> …`；含 zip_sha256） |
| zip | `echo_merge/box_sync_echo_S4d.zip`（先 flag 后包；排除 materials/pdf/webp/zip/inputs/tmp_/locks） |
| 冻结/资料 | `runner/FROZEN_SHA_S4d.txt`；`runner/MATERIALS_SHA256SUMS_S4d.txt`；comics `runner/COMICS_SHA256SUMS.txt` |
| box 锁 | `/workspace/tasks/ECHO_MERGE/RUNNING_S4d.lock` |
| box runner 副本 | `/workspace/tasks/ECHO_MERGE/_pc_runner_s4d/` |
| 拉回目标 | box `/workspace/tasks/ECHO_MERGE/out_S4d/` |

## 判断
- 活着：`kill -0 8022` 成功且 PC 锁 heartbeat_epoch 距今 < 5400s。
- 满载：`RETRYABLE capacity #n/36` / `WAIT 600s same-tier` → 正常等；36 满 → `FAIL … BLOCKED_capacity_36_rounds` → 报 Jarvis。
- 异常：wrapper 死且无 runner EXIT（trap 写 `FAIL echo_S4d wrapper_aborted phase=…`）；心跳 > 90 分钟；`MODEL_HEADER_MISMATCH`/`TIMEOUT`/`PREFLIGHT_*`；GATE_WHY 含 `runner_exit_written_by_codex`/`frozen_changed`/`materials_changed`/`comics_changed`；`ASK_S4d.json` 出现（box 锁改 waiting_ask，报 Jarvis）。
- 一次性查看：`& "C:\Program Files\Git\bin\bash.exe" -lc 'tail -20 /c/Users/Admin/Documents/Codex/echo_merge/runner/logs/echo_S4d.runner.log; cat /c/Users/Admin/Documents/Codex/echo_merge/RUNNING_S4d.lock'`

## 收尾（runner EXIT 出现后）
1. runner EXIT 首行须 `PASS echo_S4d codex_exit=0 gate_ok`；Codex EXIT 首行须 `S4d PASS`；三者（runner EXIT / Codex flag / STATUS）一致才定 PASS。
2. CopyToBox：`box_sync_echo_S4d.zip` → box `out_S4d/`；复核 zip_sha256；另拉 STATUS/EXIT/runner EXIT/gate_full/node_test。
3. 抽查：任抽 1 条 evidence 重算 SHA；s4d_counts 390；STATUS 中文可读；zip 无 pdf/webp。
4. box 锁改 `state=finished_pass`（或 fail）；TASK.md 记一行；一次一对一报 Jarvis。不部署、不 push、**不开 S5b**。
