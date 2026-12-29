# WATCH · ECHO_MERGE S5b-3（侧栏高度落 css + 单独完成页）
写于 2026-11-05 22:03 Asia/Shanghai（Web前端开发岗）。看守只读看，**不轮询 Codex 会话、不重启、不换档、不降级、不开 priority**。本步已核 HEADER 即停；完整 EXIT 由父岗例程收。不碰 echo_merge / echo_s5b2b / echo_s5a_design / 其它 `_runner_exec`。

## 启动事实
- 机：家里 PC Haoyang（machineId `bf0da956-5960-4ecc-9262-e5ad29506691`）
- HEADER：`HEADER r1 model=gpt-6.1-sol reasoning_effort=max session=01a1ac04-9161-7622-b358-be8dac3ea1e3 tier=default 2026-11-05T22:02:38+08:00` → PASS
- PID：wrapper **1168**（Win 9916）；codex **1225**（lock `codex_winpid=26060`；启动 CHILD 行曾记 winpid 30976）；执行副本 `_runner_exec/echo_S5b3/`
- 开始 22:02:20；硬超时 **60 分钟**（约 23:02 前必出 EXIT；满载新轮重计）
- 满载：同档 600s × 最多 36 轮，不降级、不开 priority/fast
- 25 分钟 Skill 早门（满载 reopen 且 out 已有产物时跳过早写杀）
- BRIEF `BRIEF_ECHO_MERGE_S5b3.md` sha256 `0192739ea3f4d11cbc4acd3b7f4cb3cb9ce9cacdb4d13ba9f78005b3a6c67f16`（7193 B）
- 底座 `box_sync_echo_S5b2b_fix.zip` sha256 `ac6c326cf9415909e5713d3a4bf433f194b08a91ef92ab0ae947a75f30b7172b`（prestart 已核；base 203 文件；测量表 43c129c6…）
- prestart node 基线：pass=22 fail=3（门：基线通过项不退回）；gate 自检 29 例 PASS；沙箱 python OK
- hop=1；范围只补 2b 两处 gap：侧栏高度 68/70/772/852 + 单独完成页

## 路径（PC Git Bash；Windows 为 `C:\Users\Admin\Documents\Codex\echo_s5b3\...`）
| 项 | 路径 |
|---|---|
| 段目录 | `/c/Users/Admin/Documents/Codex/echo_s5b3/` |
| runner 日志 | `runner/logs/echo_S5b3.runner.log`；`codex_echo_S5b3.err.log`、`skills_watch_echo_S5b3.log`、`gate_full_echo_S5b3.log` |
| PC 锁 | `echo_s5b3/RUNNING_S5b3.lock`（state/pid/heartbeat_epoch，每 600s 刷；结束 runner 自删） |
| Codex EXIT | `out_S5b_3/EXIT_ECHO_MERGE_S5b3.flag`（首行 `S5b-3 PASS`/`S5b-3 FAIL`，evidence 行带 sha256；**真实换行，不得字面 \\n**） |
| runner EXIT | `runner/EXIT_runner_echo_S5b3.flag`（首行 `PASS echo_S5b3 codex_exit=0 gate_ok <时间>`） |
| zip | `box_sync_echo_S5b3.zip`（先 flag 后包） |
| box 锁 | `/workspace/tasks/ECHO_MERGE/RUNNING_S5b3.lock` |
| box runner 副本 | `/workspace/tasks/ECHO_MERGE/_pc_runner_s5b3/` |
| 拉回目标 | box `/workspace/tasks/ECHO_MERGE/out_S5b_3/` |

## 判活（只读）
1. `cat echo_s5b3/RUNNING_S5b3.lock`：看 state/phase、`heartbeat_epoch`；`$(date +%s) - heartbeat_epoch` < 900 视为活。
2. `kill -0 1168 && kill -0 1225`（或 `ps -ef | grep -E 'run_seg_home_s5b3|codex.js exec'`）。
3. `tail runner/logs/echo_S5b3.runner.log`：HEARTBEAT、SKILLS_LOADED、RETRYABLE capacity、TIMEOUT、EXIT。
4. 会话 jsonl：`~/.codex/sessions/2026/11/05/*01a1ac04-9161-7622-b358-be8dac3ea1e3*.jsonl` mtime 在增长。

## 异常门（按会话 60+10）
- 硬超时 60 分钟从 **当前会话** HEADER/ATTEMPT 起算（22:02:38）；满载重开则该轮重新计时。
- 建议异常观察窗：**会话 60 分钟 + 10 分钟**（约 23:12 前应看到 runner EXIT；超时后 runner 还要跑 gate/打包）。
- 满载：`RETRYABLE capacity #n/36` 后同档等 600s 重试 → 正常，只报状态，不降级、不改 priority。36 满 → `FAIL … BLOCKED_capacity_36_rounds` → 报 Jarvis 换机。
- 异常：wrapper 死且无 runner EXIT；心跳 > 90 分钟；`SKILL_NOT_LOADED_EARLY`；`MODEL_HEADER_MISMATCH`；`TIMEOUT`；`runner_exit_written_by_codex`；`ASK_S5b3.json` 出现（box 锁改 `state=waiting_ask`，报 Jarvis）。
- **只报 EXIT 或 ASK**；不要把中间日志当完成。

## Fin-only 条件（岗位判断，本步不自动跑）
同时满足才可考虑 Fin-only，否则停报：
- 产物齐：`styles.css` 已按 68/70/772/852 改侧栏/底栏高度；独立完成页可证；`dist/ECHO_MERGE_S5b3_v0.1.html`；`STATUS_ECHO_MERGE_S5b3.md`；`shots/s5b3_phone_complete.png`；如缺 Codex flag 但其余齐，STATUS 写「会话超时未出 flag」。
- 无 `ASK_S5b3.json`。
- 全程没有满载（runner.log 无 `RETRYABLE capacity`）。
- 会话/wrapper 已结束。
产物不齐 → 不 Fin-only，停报 Jarvis。

## 收尾（runner EXIT 出现后，父岗做）
1. runner EXIT 首行须 `PASS echo_S5b3 codex_exit=0 gate_ok`；Codex flag 首行须 `S5b-3 PASS`（真实换行）；STATUS 中文可读。三者对齐才 PASS。
2. 抽查 evidence SHA；拉回 zip 到 `out_S5b_3/`。
3. box 锁改 `state=finished_pass`（或 fail）；一次报 Jarvis。**不部署**。

一次性查看：`& "C:\Program Files\Git\bin\bash.exe" -lc 'tail -20 /c/Users/Admin/Documents/Codex/echo_s5b3/runner/logs/echo_S5b3.runner.log; cat /c/Users/Admin/Documents/Codex/echo_s5b3/RUNNING_S5b3.lock'`
