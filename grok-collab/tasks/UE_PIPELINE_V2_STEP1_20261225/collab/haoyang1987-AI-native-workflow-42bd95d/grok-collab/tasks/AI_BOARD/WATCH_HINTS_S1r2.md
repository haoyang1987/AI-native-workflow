# WATCH_HINTS · AI_BOARD S1r2（供父端看守例程用）
> 写于 2026-11-04 14:49 Asia/Shanghai｜Web前端开发（执行器）

## 机与段
- 机：家里 PC Haoyang，machineId=`bf0da956-5960-4ecc-9262-e5ad29506691`（PowerShell 默认 shell；bash 命令用 `& "C:\Program Files\Git\bin\bash.exe" -lc '...'`，或把脚本 CopyFromBox 过去再跑，避免引号坑）
- 段目录：`C:\Users\Admin\Documents\Codex\ai_board_s1r2\`（Git Bash：`/c/Users/Admin/Documents/Codex/ai_board_s1r2/`）——**勿覆盖**上轮 `ai_board_s1`
- 档：gpt-6-astra / ultra / default（禁 priority；满载同档 600s×≤36，不降级）
- 会话：`01a1a551-58f0-7480-ac34-92e8cbbee76a`（HEADER 2026-11-04 14:49:09 Asia/Shanghai）
- wrapper_pid=734（MSYS）；codex_pid=769（MSYS，`runner/logs/codex_ai_board_s1r2.pid`）
- runner 副本（box）：`/workspace/tasks/AI_BOARD/_pc_runner_s1r2/`
- box 锁：`/workspace/tasks/AI_BOARD/RUNNING.lock`（task=AI_BOARD_S1r2）

## 路径（均相对段目录）
| 项 | 路径 |
|---|---|
| PC 段锁（心跳每 600s，含 status/session/pid/heartbeat_epoch） | `RUNNING.lock`（runner 结束即删） |
| runner 日志 | `runner/logs/ai_board_s1r2.runner.log`（HEADER/HEARTBEAT/ATTEMPT_END/GATE/EXIT 行） |
| Codex stderr / stdout | `runner/logs/codex_ai_board_s1r2.err.log` / `.out.log` |
| runner EXIT（终判，看这个） | `runner/EXIT_runner_ai_board_s1r2.flag`（首行 `PASS ai_board_s1r2 …` 或 `FAIL ai_board_s1r2 <原因> …`） |
| runner STATUS | `runner/STATUS_runner_ai_board_s1r2.md` |
| 门禁明细 | `runner/logs/gate_full_ai_board_s1r2.log`、`runner/logs/gate_selftest_ai_board_s1r2.log`、`runner/logs/post_inputs_ai_board_s1r2.log` |
| Codex 产物 | `out_S1r2/AI_BOARD_S1r2_styleA.png`、`AI_BOARD_S1r2_styleB.png`、`styleA.html`、`styleB.html`、`STATUS_AI_BOARD_S1r2.md`、`EXIT_AI_BOARD_S1r2.flag` |
| 回传包 | `box_sync_ai_board_s1r2.zip`（out_S1r2 + runner 日志/EXIT/STATUS，不含 in/；sha 写在 runner EXIT 末行） |

## 判活 / 判卡
- 活着：`ps -ef | grep -E ' (734|769) '` 有进程，且 PC `RUNNING.lock` 的 heartbeat_epoch 距今 <5400s（90 分钟）。（满载重试时 codex_pid 会换，以 wrapper 734 + 锁心跳为准。）
- 满载：runner.log 出现 `RETRYABLE capacity #n/36`，锁 status=CAPACITY_RETRY；属正常等待，不降级不重启。
- 结束：出现 `runner/EXIT_runner_ai_board_s1r2.flag`（runner 写完它之前已删 PC 锁、打好 zip）。
- 卡死判断：无 EXIT 且心跳 >90 分钟或 wrapper 已死 → 看 runner.log 末行再报 Jarvis，不偷偷重启（同任务不双开）。

## 结束后怎么拉回 box
1. CopyToBox：PC `C:\Users\Admin\Documents\Codex\ai_board_s1r2\box_sync_ai_board_s1r2.zip` → box `/workspace/uploads/box_sync_ai_board_s1r2.zip`
2. box：`sha256sum` 对 runner EXIT 末行 `zip_sha256=`；`cd /workspace/tasks/AI_BOARD && mkdir -p _pull_s1r2 && unzip -o /workspace/uploads/box_sync_ai_board_s1r2.zip 'out_S1r2/*' 'runner/*' -d _pull_s1r2 && mkdir -p out_S1r2 && cp -r _pull_s1r2/out_S1r2/. out_S1r2/`（产物落 `/workspace/tasks/AI_BOARD/out_S1r2/`；**勿覆盖** `out_S1/`；runner 日志留 `_pull_s1r2/runner/`）
3. 门禁复核（box 上可再跑一次）：`python3 /workspace/tasks/AI_BOARD/_pc_runner_s1r2/gate_s1r2.py full /workspace/tasks/AI_BOARD/_pull_s1r2`（需先把 sample_data.json 放 `_pull_s1r2/in/`；或只看 PC 的 gate_full 日志）
4. 收尾：EXIT PASS → 删 box `/workspace/tasks/AI_BOARD/RUNNING.lock`（或改 status=DONE），交 Jarvis 发卡浩洋选 A/B；FAIL → 按 why 开新会话，不交下游、不开 S2。

## 门禁口径（runner/gate_s1r2.py）
- 两张 PNG 存在、宽=1280、A≠B；两份 HTML 外链 0（放行 data: 与 w3.org xmlns 命名空间 URI）；STATUS utf-8-sig 严格解码、CJK≥30、无 U+FFFD/`???`；Codex EXIT 用 utf-8-sig 读并 strip BOM/空白后首行须匹配 `^S1r2 PASS`（旧口径 `S1 PASS` 不得冒充）；in/ 的 SHA 不变。
- 启动前跑反例自检（12 例，含「带 BOM 的 FAIL flag 必判 FAIL」与「旧 S1 PASS 不得冒充」），不过不启动 Codex。本轮 preflight：`GATE_SELFTEST PASS (12 cases)`。
- 兜底：Codex 沙箱若拦 Chrome、PNG 缺而 HTML 在，runner 用 Chrome `--no-sandbox` + 段内临时目录补截（日志 RUNNER_RENDER），但 Codex EXIT 非 `S1r2 PASS` 仍判 FAIL。

## 本轮冻结 SHA（抽查）
- BRIEF_AI_BOARD_S1r2.md `f9d91a897a1917a478dea84ab16fbe3f9bc816dfa3b69e8c6fd59068bbae056a`
- DATA_SCHEMA.md `420a95adbd330f1192a9ab009c19ab9c89fbc12c7d2a0102888065bd64683c14`
- sample_data.json `3cd2646a76ff55339378856094edcbecd4a6968db3bcd0d420926f482623f648`
- ref_codex_skills_guide.jpg `63e21c560e8a58fe65e1b105fc716d2f73e68e9e6a7a9b6c0013184028df9c02`
- redesign 输入 styleA.png `bb74d8a3…` / styleB.png `992f6015…`
