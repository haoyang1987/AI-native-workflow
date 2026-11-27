# WATCH · ECHO_MERGE S6a（打字默写模式 · iPad 软键盘布局示意图，仅第一阶段）
写于 2026-11-11 00:31 Asia/Shanghai（Web前端开发岗）。看守只读看，**不轮询 Codex 会话、不重启、不换档、不降级、不开 priority**。本步已核 HEADER 即停；EXIT 由父岗看守收。不碰其它 echo_* / k2* / inc_b* 目录。

## 启动事实
- 机：公司 PC BJQJPC-0853（machineId `d812de87-cbd5-4df2-999c-d02ba6616ca1`，PowerShell 5.1；Jarvis 指定，在线）
- HEADER：`HEADER r1 model=gpt-6.1-sol reasoning_effort=max session=01a1c64b-3ec0-70a2-ab3d-fed306f0bdc7 tier=default 2026-11-11T00:30:00+08:00` → PASS（-c service_tier=default；priority/fast 未开）
- PID：wrapper powershell **28048**；cmd **18616**；codex.exe **26416**
- 开始 00:29:41（ATTEMPT r1 00:29:42）；硬超时 **60 分钟**（约 01:29:42 kill；满载新轮重计）
- 满载：同档 600s 重试（runner 上限 36 轮）；**按 skill：满 6 轮（约 1 小时）仍未起 → 报 Jarvis 换机同档（家里 PC bf0da956），旧机 runner 停掉**
- BRIEF `BRIEF_ECHO_MERGE_S6_typing.md` sha256 `d2b71dd678c39244b7ef3ac5e53530784a7d48243c46cca7469cfbc648674e0c`
- 底座 `box_sync_echo_S5b3.zip` sha256 `383203c328090ce3eb5f29a423d9b18ec1fdd2bd3cc36e16bec2de7c9a86bbb6`（PC 上 prestart 已核；只摘 6 个风格参考文件到 base\s5b3_ref\）
- prestart：EXPECTED 9 项 OK、gate 自检 22 例 PASS、沙箱 python+Pillow OK、模型在 models_cache
- prompt sha256 `a26d66f4…`（Codex 收到全文已核，无乱码）；gate `37be62de…`；runner `ffdb7bf4…`
- hop=1；只出 4 张 PNG + LAYOUT_S6a.html + layout_spec_S6a.json + STATUS + flag；不做小样、不改工程/词库、不部署、不推、不上传
- 设计 Skill 门：公司 PC 未装 ui-ux-pro-max 等三个设计 Skill，本段不设 Skill 早门（与 S5b-3 不同）

## 路径（Windows）
| 项 | 路径 |
|---|---|
| 段目录 | `C:\Users\Administrator\echo_s6a\` |
| runner 执行副本 | `C:\Users\Administrator\_runner_exec\echo_S6a\run_s6a.ps1`（+gate_s6a.py） |
| runner 日志 | `runner\logs\echo_S6a.runner.log`；`codex_echo_S6a.err.log`、`gate_full_echo_S6a.log`、`zipcheck_echo_S6a.log` |
| PC 锁 | `echo_s6a\RUNNING_S6a.lock`（state/phase/pid/codex_pid/heartbeat_epoch，每 300s 刷；结束 runner 自删） |
| Codex EXIT | `out_S6a\EXIT_ECHO_MERGE_S6a.flag`（首行 `S6a PASS`/`S6a FAIL`，evidence=路径 sha256=；真实换行） |
| runner EXIT | `runner\EXIT_runner_echo_S6a.flag`（首行 `PASS echo_S6a codex_exit=0 gate_ok <时间>`） |
| zip | `echo_s6a\box_sync_echo_S6a.zip`（先 flag 后包，排除 in/ base/） |
| 产物 | `out_S6a\shots\s6a_{spell,dictation}_{portrait,landscape}.png`、`out_S6a\LAYOUT_S6a.html`、`out_S6a\layout_spec_S6a.json`、`out_S6a\STATUS_ECHO_MERGE_S6a.md` |
| box 锁 | `/workspace/tasks/ECHO_MERGE/RUNNING_S6a.lock` |
| box runner 副本 | `/workspace/tasks/ECHO_MERGE/_pc_runner_s6a/` |
| 拉回目标 | box `/workspace/tasks/ECHO_MERGE/out_S6a/` |

## 判活（只读，PowerShell，machineId d812de87…）
`powershell -NoProfile -ExecutionPolicy Bypass -File C:\Users\Administrator\echo_s6a\runner\check_s6a.ps1`
- 看 lock `heartbeat_epoch`：NOW epoch − heartbeat_epoch < 900 视为活；
- wrapper 28048 / codex 26416 alive=True；
- runner.log 的 HEADER / HEARTBEAT / RETRYABLE capacity / TIMEOUT / EXIT 行；
- out_S6a 文件 mtime 在增长。
备用：`Get-Process -Id 28048,26416`。

## 异常门
- 预计 EXIT：正常约 **01:10–01:15**（prompt 要求 40 分钟写完 flag）；最晚 **01:32** 前应见 runner EXIT（60 分钟硬超时后跑 gate+打包）；观察窗 60+10 → **01:40**。
- 满载：`RETRYABLE capacity #n` 后同档 600s → 正常，只报状态；满 6 轮报 Jarvis 换机。
- 异常：wrapper 死且无 runner EXIT；心跳 > 900s 不刷；`MODEL_HEADER_MISMATCH`；`TIMEOUT`；`runner_exit_written_by_codex`；`ASK_S6a.json` 出现（box 锁改 `state=waiting_ask`，报 Jarvis）。
- **只报 EXIT 或 ASK**；不要把中间日志当完成。

## 收口（EXIT PASS 后）
1. 拉回 `box_sync_echo_S6a.zip`（>~10MB 时分块拷），box 上 sha256 核 = runner EXIT 末行 `zip_sha256`；解到 `out_S6a/`。
2. 抽 1 项 evidence 核路径+SHA；回读 STATUS 中文 UTF-8；目视 4 张图无完整答案词。
3. 删 box 锁（改名 bak）；Web 一次报 Jarvis，并把 4 张图 / LAYOUT_S6a.html 给浩洋看；**过目前不开 S6b 小样**。
- EXIT FAIL → 不宣称完成，按 FAIL 项报 Jarvis。
