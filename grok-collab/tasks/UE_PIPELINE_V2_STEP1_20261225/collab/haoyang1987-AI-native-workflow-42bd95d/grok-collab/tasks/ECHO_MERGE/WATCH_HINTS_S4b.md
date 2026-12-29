# WATCH_HINTS · ECHO_MERGE S4b（Web 岗 2026-11-05 01:27 Asia/Shanghai）
> 看守用。只读看，不轮询 Codex 会话；不重启、不换档、不换机。资料为浩洋自购，**拉回的东西只放 `/workspace/tasks/ECHO_MERGE/out_S4b/`，不放任何公开位置，不 push、不部署**。不碰 echo_s5a_design / AI_BOARD / k2b_*。

## 本轮启动事实
- 机：家里 PC Haoyang（machineId `bf0da956-5960-4ecc-9262-e5ad29506691`；PowerShell 默认，跑 bash 用 `C:\Program Files\Git\bin\bash.exe <脚本文件>`，别用 `bash -c` 带双引号）
- 档位：gpt-6-astra / reasoning max / tier default（config.toml 无 service_tier；runner 拒 priority/fast）
- HEADER：`HEADER r1 model=gpt-6-astra reasoning_effort=max session=01a1a799-24ca-7002-99f7-9534785b4260 tier=default 2026-11-05T01:26:48+08:00` → PASS
- PID（Git Bash）：wrapper `12240`；codex `12283`；心跳子 shell 同 wrapper 树
- 开始：2026-11-05 01:26:30（Asia/Shanghai）；超时 480 分钟 runner 自杀 codex
- BRIEF sha256 `8ed20ba158ae738fd2b23ffa0a31d6003a7a013df978bd50e4cbb8b19f140784`（4980 B）

## 路径（PC，Git Bash；Windows 为 `C:\Users\Admin\Documents\Codex\echo_merge\...`）
| 项 | 路径 |
|---|---|
| 段目录 | `/c/Users/Admin/Documents/Codex/echo_merge/`（复用 S4 底座扩全量） |
| runner 目录 | `.../echo_merge/runner/`（`run_seg_home_s4b.sh` `run_s4b_home.sh` `gate_s4b.py` `prompt_S4b.md` `EXPECTED_SHA_S4b.txt` `MATERIALS_SHA256SUMS_S4b.txt` `s4b_in/`） |
| runner 日志 | `.../echo_merge/runner/logs/echo_S4b.runner.log` |
| Codex 日志 | `.../runner/logs/codex_echo_S4b.err.log`、`codex_echo_S4b.out.log`、`last_msg_echo_S4b.txt` |
| wrapper PID | `.../runner/logs/s4b_home.wrapper.pid`；codex PID：`.../runner/logs/codex_echo_S4b.pid` |
| 心跳 | PC 锁 `.../echo_merge/RUNNING_S4b.lock` 的 `heartbeat=` / `heartbeat_epoch=`，每 600s 刷 |
| Codex EXIT | `.../echo_merge/EXIT_ECHO_MERGE_S4b.flag`（首行 `S4b PASS\|S4b FAIL`） |
| runner EXIT | `.../echo_merge/runner/EXIT_runner_echo_S4b.flag`（首行 `PASS echo_S4b ...` / `FAIL echo_S4b ...`） |
| zip | `.../echo_merge/box_sync_echo_S4b.zip` |
| box 镜像锁 | `/workspace/tasks/ECHO_MERGE/RUNNING_S4b.lock`（S4 收口锁仍在 `RUNNING.lock`=FINISHED_PASS，勿清） |
| box runner 副本 | `/workspace/tasks/ECHO_MERGE/_pc_runner_s4b/` |

## 判断
- **活着**：`kill -0 12240` 成功，且 PC 锁 `heartbeat_epoch` 距今 < 5400s。
- **满载**：`ATTEMPT_END ... kind=capacity` / `RETRYABLE capacity #n/36` / `WAIT 600s same-tier`；正常等待，同档每 600s，最多 36，**勿换档/降级/重启**。36 满 → `FAIL echo_S4b BLOCKED_capacity_36_rounds`，报 Jarvis。
- **异常三门**：wrapper 死且无 runner EXIT；心跳 > 90 分钟；满载 36。到 **2026-11-05 22:00 Asia/Shanghai** 仍无 EXIT → 报 Jarvis 并删例程。
- **其它 FAIL**：`HEADER_MISMATCH` / `MODEL_UNAVAILABLE` / `TIMEOUT` / `PREFLIGHT_*` → 照报。
- 门禁 utf-8-sig：`python runner/gate_s4b.py exitflag EXIT_ECHO_MERGE_S4b.flag`

## 收尾（双 EXIT 都在后）
1. 读 runner EXIT 首行须 `PASS echo_S4b codex_exit=0 gate_ok ...`；Codex EXIT 首行须 `S4b PASS`。任一 FAIL → 不交下游，报 Jarvis。
2. **三者一致**（runner EXIT / Codex flag / STATUS）才定 PASS。
3. 拉回 box `/workspace/tasks/ECHO_MERGE/out_S4b/`：`box_sync_echo_S4b.zip`（复核 zip_sha256）及 STATUS/EXIT/SHA256SUMS/关键产物。
4. box 锁改 `state=finished_pass`（或 fail）；PC 锁 runner 结束会删。
5. 一次一对一报 Jarvis；删例程 `echo-s4b-home`。不部署、不 push、不开 S5b。

## 不要碰
- `echo_s5a_design` / `RUNNING_S5a.lock`
- `ai_board_*` / AI_BOARD
- `k2b_v0_2_12`（及其他 k2b_*）目录、进程、锁
- S4 已交付 zip 与 `dist/ECHO_MERGE_S4_v0.1.html`（勿覆盖）
