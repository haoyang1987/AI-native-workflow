# WATCH_HINTS · AI_BOARD S1（供父端看守例程用）
> 写于 2026-11-04 11:51 Asia/Shanghai｜Web前端开发（执行器）

## 机与段
- 机：家里 PC Haoyang，machineId=`bf0da956-5960-4ecc-9262-e5ad29506691`（PowerShell 默认 shell；bash 命令用 `& "C:\Program Files\Git\bin\bash.exe" -lc "..."`，或把脚本 CopyFromBox 过去再 `bash -l 脚本`，避免引号坑）
- 段目录：`C:\Users\Admin\Documents\Codex\ai_board_s1\`（Git Bash：`/c/Users/Admin/Documents/Codex/ai_board_s1/`）
- 档：gpt-6-astra / max / default（禁 priority；满载同档 600s×≤36，不降级）
- 会话：`01a1a4ad-a5a3-7993-91c9-fc5e69f64bbf`（HEADER 2026-11-04 11:50:20 Asia/Shanghai）
- wrapper_pid=224（MSYS）；codex_pid=258（MSYS，`runner/logs/codex_ai_board_s1.pid`）
- runner 副本（box）：`/workspace/tasks/AI_BOARD/_pc_runner_s1/`

## 路径（均相对段目录）
| 项 | 路径 |
|---|---|
| PC 段锁（心跳每 600s，含 status/session/pid/heartbeat_epoch） | `RUNNING.lock`（runner 结束即删） |
| runner 日志 | `runner/logs/ai_board_s1.runner.log`（HEADER/HEARTBEAT/ATTEMPT_END/GATE/EXIT 行） |
| Codex stderr / stdout | `runner/logs/codex_ai_board_s1.err.log` / `.out.log` |
| runner EXIT（终判，看这个） | `runner/EXIT_runner_ai_board_s1.flag`（首行 `PASS ai_board_s1 …` 或 `FAIL ai_board_s1 <原因> …`） |
| runner STATUS | `runner/STATUS_runner_ai_board_s1.md` |
| 门禁明细 | `runner/logs/gate_full_ai_board_s1.log`、`runner/logs/gate_selftest_ai_board_s1.log`、`runner/logs/post_inputs_ai_board_s1.log` |
| Codex 产物 | `out_S1/AI_BOARD_S1_styleA.png`、`styleB.png`、`styleA.html`、`styleB.html`、`STATUS_AI_BOARD_S1.md`、`EXIT_AI_BOARD_S1.flag` |
| 回传包 | `box_sync_ai_board_s1.zip`（out_S1 + runner 日志/EXIT/STATUS，不含 in/；sha 写在 runner EXIT 末行） |

## 判活 / 判卡
- 活着：`ps -ef | grep -E ' (224|258) '` 有进程，且 PC `RUNNING.lock` 的 heartbeat_epoch 距今 <5400s（90 分钟）。
- 满载：runner.log 出现 `RETRYABLE capacity #n/36`，锁 status=CAPACITY_RETRY；属正常等待，不降级不重启。
- 结束：出现 `runner/EXIT_runner_ai_board_s1.flag`（runner 写完它之前已删 PC 锁、打好 zip）。
- 卡死判断：无 EXIT 且心跳 >90 分钟或进程已死 → 看 runner.log 末行再报 Jarvis，不偷偷重启（同任务不双开）。

## 结束后怎么拉回 box
1. CopyToBox：PC `C:\Users\Admin\Documents\Codex\ai_board_s1\box_sync_ai_board_s1.zip` → box `/workspace/uploads/box_sync_ai_board_s1.zip`
2. box：`sha256sum` 对 runner EXIT 末行 `zip_sha256=`；`cd /workspace/tasks/AI_BOARD && unzip -o /workspace/uploads/box_sync_ai_board_s1.zip 'out_S1/*' 'runner/*' -d _pull_s1 && cp -r _pull_s1/out_S1/. out_S1/`（产物落 `/workspace/tasks/AI_BOARD/out_S1/`；runner 日志留 `_pull_s1/runner/`）
3. 门禁复核（box 上可再跑一次）：`python3 /workspace/tasks/AI_BOARD/_pc_runner_s1/gate_s1.py full /workspace/tasks/AI_BOARD/_pull_s1`（需先把 sample_data.json 放 `_pull_s1/in/`；或只看 PC 的 gate_full 日志）
4. 收尾：EXIT PASS → 删 box `/workspace/tasks/AI_BOARD/RUNNING.lock`（或改 status=DONE），交 Jarvis 发卡浩洋选 A/B；FAIL → 按 why 开新会话，不交下游。

## 门禁口径（runner/gate_s1.py）
- 两张 PNG 存在、宽=1280、A≠B；两份 HTML 外链 0（放行 data: 与 w3.org xmlns 命名空间 URI）；STATUS utf-8-sig 严格解码、CJK≥30、无 U+FFFD/`???`；Codex EXIT 用 utf-8-sig 读并 strip BOM/空白后首行须匹配 `^S1 PASS`；in/ 的 SHA 不变。
- 启动前跑反例自检（11 例，含「带 BOM 的 FAIL flag 必判 FAIL」），不过不启动 Codex。
- 兜底：Codex 沙箱若拦 Chrome、PNG 缺而 HTML 在，runner 用 Chrome 补截（日志 RUNNER_RENDER），但 Codex EXIT 非 PASS 仍判 FAIL。
