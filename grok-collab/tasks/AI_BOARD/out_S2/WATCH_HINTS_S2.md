# WATCH_HINTS · AI_BOARD S2（供父端看守例程用）
> 写于 2026-11-04 23:30 Asia/Shanghai｜Web前端开发（执行器）

## 机与段
- 机：家里 PC Haoyang，machineId=`bf0da956-5960-4ecc-9262-e5ad29506691`（PowerShell 默认；bash 用 `& "C:\Program Files\Git\bin\bash.exe" <脚本>`，复杂命令先 CopyFromBox 脚本再跑）
- 段目录：`C:\Users\Admin\Documents\Codex\ai_board_s2\`（Git Bash：`/c/Users/Admin/Documents/Codex/ai_board_s2/`）
- 档：gpt-6-astra / max / service_tier=default（启动参数 `exec --disable memories --disable hooks -m gpt-6-astra -c model_reasoning_effort=max -c service_tier=default`，无 priority/fast）；满载同档 600s×≤36，不降级
- 会话：`01a1a72b-d5a8-7a72-b49e-0600b46611f5`（HEADER 2026-11-04 23:27:25 Asia/Shanghai）
- PID：wrapper MSYS 9232 / Windows 22628（子 bash 36928）；codex MSYS 9278 → Windows sh 13064 → node 28592 → codex.exe 37724
- 同机并行别碰：K2B v0.2.11（35472/18008/40300）、ECHO_MERGE S4（20900/3984）
- runner 副本（box）：`/workspace/tasks/AI_BOARD/_pc_runner_S2/seg/`（in/ + runner/），打包 `_staging_ai_board_s2.tgz` sha256 `30e81a9051534c2db23936c2c72311af4a3ef17dd0bfa75e2cb2f7292c214a4a`
- box 锁：`/workspace/tasks/AI_BOARD/RUNNING.lock`（**静态副本**，心跳不刷新；真心跳看 PC 段锁）

## 路径（相对段目录）
| 项 | 路径 |
|---|---|
| PC 段锁（state/phase/session/pid/codex_pid/heartbeat_epoch/capacity_retries，600s 刷新） | `RUNNING.lock`（runner 结束即删） |
| runner 日志 | `runner/logs/ai_board_s2.runner.log`（HEADER/SKILLS_LOADED/HEARTBEAT/ATTEMPT_END/GATE/EXIT 行） |
| 早期 Skill 门日志 | `runner/logs/skills_watch_ai_board_s2.log` |
| Codex stderr / stdout / 末条消息 | `runner/logs/codex_ai_board_s2.err.log` / `.out.log` / `last_msg_ai_board_s2.txt` |
| **runner EXIT（终判，看这个）** | `runner/EXIT_runner_ai_board_s2.flag`（首行 `PASS ai_board_s2 …` 或 `FAIL ai_board_s2 <原因> …`） |
| runner STATUS | `runner/STATUS_runner_ai_board_s2.md` |
| Codex 产物 | `out_S2/data.json`、`index.html`（可另有 `index_preview.html`、`AI_BOARD_S2_preview.png`）、`gen_board.py`、`fixtures/`、`selftest_counterexamples.{py,json,log}`、`STATUS_AI_BOARD_S2.md`、`EXIT_AI_BOARD_S2.flag`（首行 `S2 PASS`/`S2 FAIL`） |
| ask | `ASK_S2.json`（有则表示 Codex 要浩洋拍板 → box 锁改 `state=waiting_ask`，按 §6.1 第 7 条送 Jarvis） |
| 回传包 | `box_sync_ai_board_s2.zip`（不含 in/；sha 在 runner EXIT 末行 `zip_sha256=`，本轮已修成 flag 先落盘再打包） |

## 异常门（命中就按说明处理，不偷偷重启、不双开）
1. **Skill 未加载**：会话开头（HEADER 后 25 分钟内）jsonl 里没有 `ui-ux-pro-max`、`redesign-existing-projects`、`canvas-design` 三个 `SKILL.md` 的读取，或 `out_S2/index.html` 早于三者出现 → runner 自动杀会话并写 `FAIL ai_board_s2 SKILL_NOT_LOADED_EARLY…`。runner.log 没出现 `SKILLS_LOADED` 且已超 25 分钟仍在跑 = runner 门失灵，人工按 `codex_exe_winpid` 结束本任务进程树并报 Jarvis。收尾门禁再查一次（`skill_not_loaded_*`）。
2. **HEADER 不符**：model≠gpt-6-astra 或 effort≠max → runner 杀会话 `MODEL_HEADER_MISMATCH`（不降级）。
3. **满载**：`RETRYABLE capacity #n/36`、PC 锁 `phase=capacity_retry`；正常等待。36 轮满 → `BLOCKED_capacity_36_rounds`，报 Jarvis。
4. **心跳超时**：PC 段锁 `heartbeat_epoch` 距今 >5400s（90 分钟）且无 EXIT，或 wrapper 9232/22628 已死 → 看 runner.log 末行报 Jarvis。
5. **超时**：runner 硬超时 170 分钟杀会话；Codex 应在约 1.5h 写 `S2 FAIL reason=handoff` 交接。
6. **门禁**：`gate_full_ai_board_s2.log` 的 GATE_WHY；输入 SHA 被改（`post_inputs_…log`）也判 FAIL。
7. **越界**：日志里出现 wrangler/cloudflared/git push/deploy 字样 → 立刻报 Jarvis（prompt 已禁止）。

## 门禁口径（runner/gate_s2.py，utf-8-sig+strip）
- `data.json` schema_version=2；快照 13 个有 TASK.md 的任务目录一个不少；每个任务 state4∈{异常,等你拍板,运行中,已完成,暂停,其他进行中}；含「未接入」。
- `index.html` 外链 0（放行 w3.org xmlns）；无 `C:\Users`、`/Users/`、`/home/`、`token=<REDACTED>
- `selftest_counterexamples.json` id 1–7 全 `pass:true`，且有 `.log`。
- 重跑 `out_S2/gen_board.py --root in/tasks_snapshot --now 2026-11-04T23:30:00+08:00` 成功且同样过 data 检查。
- STATUS 中文 ≥30 字、无乱码、有「Skill 使用表」；Codex EXIT 首行严格 `S2 PASS`（BOM FAIL、旧 `S1r3 PASS`、`S2 PASS|S2 FAIL` 都判 FAIL）；会话 jsonl 三个 Skill 都有加载。
- preflight 反例自检 14 例 PASS（本轮已过）。

## 结束后拉回 box（目录 out_S2/）
1. CopyToBox：`C:\Users\Admin\Documents\Codex\ai_board_s2\box_sync_ai_board_s2.zip` → `/workspace/tasks/AI_BOARD/out_S2/box_sync_ai_board_s2.zip`；另拉 `runner\EXIT_runner_ai_board_s2.flag`。
2. `sha256sum` 对 flag 末行 `zip_sha256=`；`cd /workspace/tasks/AI_BOARD/out_S2 && unzip -o box_sync_ai_board_s2.zip`（产物在 `out_S2/out_S2/`、日志在 `out_S2/runner/`）。
3. EXIT PASS → 删 box `RUNNING.lock`（或改 state=finished_pass），交 Jarvis：data.json + 页面 + 反例日志 + STATUS 路径与 SHA；**不部署**（部署由 Jarvis）。FAIL → 按 why 开新会话（hop 不变/按 §6.1 第 8 条），不交下游。
