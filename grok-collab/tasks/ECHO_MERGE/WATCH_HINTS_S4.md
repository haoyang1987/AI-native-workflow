# WATCH_HINTS · ECHO_MERGE S4（Web 岗 2026-11-04 17:10 Asia/Shanghai）
> 看守用。只读看，不轮询 Codex 会话；不重启、不换档、不换机。资料为浩洋自购，**拉回的东西只放 `/workspace/tasks/ECHO_MERGE/out_S4/`，不放任何公开位置，不 push、不部署**。

## 本轮启动事实
- 机：家里 PC Haoyang（machineId `bf0da956-5960-4ecc-9262-e5ad29506691`；PowerShell 默认，跑 bash 用 `C:\Program Files\Git\bin\bash.exe <脚本文件>`，别用 `bash -c` 带双引号）
- 档位：gpt-6-astra / reasoning max / tier default（config.toml 无 service_tier；runner 拒 priority/fast）
- HEADER：`HEADER r1 model=gpt-6-astra reasoning_effort=max session=01a1a5d1-5d92-72f1-8752-4c61d95903d9 tier=default 2026-11-04T17:08:59+08:00` → PASS
- PID（Git Bash / Windows）：wrapper `2407` / `20900`；codex `2444` / `3984`；心跳子 shell `2418` / `36136`
- 开始：2026-11-04 17:08:42（Asia/Shanghai）；超时 480 分钟 runner 自杀 codex

## 路径（PC，Git Bash 写法；Windows 为 `C:\Users\Admin\Documents\Codex\echo_merge\...`）
| 项 | 路径 |
|---|---|
| 段目录 | `/c/Users/Admin/Documents/Codex/echo_merge/` |
| runner 目录 | `.../echo_merge/runner/`（S4 专用：`run_seg_home_s4.sh` `run_s4_home.sh` `gate_s4.py` `prompt_S4.md` `EXPECTED_SHA_S4.txt` `MATERIALS_SHA256SUMS_S4.txt` `s4_in/`） |
| runner 日志 | `.../echo_merge/runner/logs/echo_S4.runner.log` |
| Codex 日志 | `.../runner/logs/codex_echo_S4.err.log`（主活动日志）、`codex_echo_S4.out.log`、`last_msg_echo_S4.txt` |
| wrapper PID 文件 | `.../runner/logs/s4_home.wrapper.pid`；codex PID：`.../runner/logs/codex_echo_S4.pid` |
| 心跳 | PC 锁 `.../echo_merge/RUNNING.lock` 的 `heartbeat=` / `heartbeat_epoch=`，每 600s 刷；runner.log 里 `HEARTBEAT <时间>` |
| Codex EXIT | `.../echo_merge/EXIT_ECHO_MERGE_S4.flag`（首行 `S4 PASS|S4 FAIL`） |
| runner EXIT | `.../echo_merge/runner/EXIT_runner_echo_S4.flag`（首行 `PASS echo_S4 ...` / `FAIL echo_S4 ...`） |
| 门禁日志 | `.../runner/logs/gate_full_echo_S4.log`、`node_test_after_echo_S4.txt`、`post_inputs_echo_S4.log`、`post_materials_echo_S4.log` |
| runner STATUS | `.../runner/STATUS_runner_echo_S4.md` |
| zip | `.../echo_merge/box_sync_echo_S4.zip`（runner 结束时打；已排除 inputs/、tmp_*、*.pdf/*.xlsx/*.jpx/*.zip、materials_purchased） |
| box 镜像锁 | `/workspace/tasks/ECHO_MERGE/RUNNING.lock`（S3 锁备份 `RUNNING.lock.bak_s3_finished_pass_pre_s4_20261104_170836`） |
| box runner 副本 | `/workspace/tasks/ECHO_MERGE/_pc_runner_s4/` |

## 判断
- **活着**：`kill -0 2407` 成功（或 Windows `Get-Process -Id 20900,3984`），且 PC 锁 `heartbeat_epoch` 距今 < 5400s。
- **满载**：runner.log 出现 `ATTEMPT_END rN ... kind=capacity` / `RETRYABLE capacity #n/36` / `WAIT 600s same-tier`；PC 锁 `status=CAPACITY_RETRY`；runner STATUS 有「满载 #n/36」。这是正常等待，同档每 600s 重试，最多 36 次（约 6 小时），**不要人工换档/降级/重启**。36 次满 → runner 写 `FAIL echo_S4 BLOCKED_capacity_36_rounds`，报 Jarvis。
- **其它异常**：`HEADER_MISMATCH`（模型/档位不符被杀）、`MODEL_UNAVAILABLE`、`BLOCKED_short_exit_retries`、`TIMEOUT 480min`、`PREFLIGHT_* FAIL` → 都会写 runner EXIT FAIL，照报。
- **残留**：wrapper 不在且没有 runner EXIT、或心跳 > 90 分钟 → 按 AGENTS §6.1 第 4 条记 STATUS 后可清锁重开（同档 astra max）。
- 门禁一律 utf-8-sig + strip BOM（gate_s4.py；自检 16 例含 BOM 反例，启动前与 runner 内各跑一次均 PASS）。人工判 flag 也要这样读：`python runner/gate_s4.py exitflag EXIT_ECHO_MERGE_S4.flag`。

## 收尾（双 EXIT 都在后）
1. 读 `runner/EXIT_runner_echo_S4.flag` 首行须 `PASS echo_S4 codex_exit=0 gate_ok ...`；读 `EXIT_ECHO_MERGE_S4.flag`（utf-8-sig）首行须 `S4 PASS`。任一 FAIL → 不交下游，按 FAIL 项报 Jarvis。
2. EXIT PASS 后拉回 box `/workspace/tasks/ECHO_MERGE/out_S4/`：
   - `box_sync_echo_S4.zip`（runner EXIT 里 `zip_sha256=`，拉回后 sha256sum 复核一致）
   - 若 zip > 100MiB 拉不动：改拉 `STATUS_ECHO_MERGE_S4.md`、`EXIT_ECHO_MERGE_S4.flag`、`runner/EXIT_runner_echo_S4.flag`、`runner/STATUS_runner_echo_S4.md`、`SHA256SUMS.txt`、`out/s4_words_sample.json`、`dist/ECHO_MERGE_S4_v0.1.html`、`shots/s4_0*.png`、`runner/logs/gate_full_echo_S4.log` + 产物清单（`find dist out shots tools -type f | xargs sha256sum`）
   - 记 SHA：dist 单文件 sha256、`dist/site/build.sha256` 内容、zip sha256、session id
3. 回读 STATUS 中文 UTF-8 无乱码；核 `BRIEF_ECHO_MERGE_S4.md` sha256 仍为 `48c7bc59…`（gate 已核）。
4. box 锁改 `status=FINISHED_PASS`（或 FAIL）+ 上述 SHA/路径；PC 锁 runner 结束会自行删除。
5. 一次报 Jarvis（一对一，不刷群）。不部署、不 push、不开下一阶段。

## 不要碰
同机在跑的 `ai_board_s1r2`（wrapper 734/745，codex 1802）和 `k2b_v0_2_9`：目录、进程、锁都不碰。
