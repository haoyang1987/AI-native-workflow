# WATCH · ECHO_MERGE S6a_r2（打字默写模式 · iPad 软键盘布局示意图返修 r2，仍只出示意图）
写于 2026-11-11 15:13 Asia/Shanghai（Web前端开发岗）。看守只读，**不轮询 Codex 会话、不重启、不换档、不降级、不开 priority**。EXIT 由父岗看守收。不碰 echo_s6a\（r1）及其它 echo_* / k2* / inc_b* 目录；box 上 out_S6a/ 不覆盖。

## 起因
浩洋 11-11 15:01（英语学习群，针对 S6a 四张图）：「这个尽量做的简洁一点，有些字超框了，还有要突出重点内容」。
本轮改法：Pillow 线框 → **单文件静态 HTML 源页 + 本机 Chrome headless 渲染出 PNG**，文字框用渲染引擎实测（Range/getBoundingClientRect/scrollWidth），runner gate 独立重测并重渲比对像素。

## 启动事实
- 机：公司 PC BJQJPC-0853（machineId `d812de87-cbd5-4df2-999c-d02ba6616ca1`，PowerShell 5.1，在线）；未换机。
- HEADER：`HEADER r1 model=gpt-6.1-sol reasoning_effort=max session=01a1c972-ce23-7ac1-8169-4b62c666134f tier=default 2026-11-11T15:12:04+08:00` → PASS（-c service_tier=default；priority/fast 未开）。Codex 收到 prompt 全文已核（err.log 按 UTF-8 含 prompt 原文，无 U+FFFD）。
- PID：wrapper powershell **9332**；cmd **404**；codex.exe **34104**
- 开始 15:11:43（ATTEMPT r1 15:11:46）；硬超时 **60 分钟**（约 16:11:46 kill；满载新轮重计）
- 满载：同档 600s 重试（runner 上限 36 轮）；**按 skill：满 6 轮（约 1 小时）仍未起 → 报 Jarvis 换家里 PC bf0da956 同档，旧机 runner 停掉**
- BRIEF `BRIEF_ECHO_MERGE_S6_typing.md` sha256 `d2b71dd678c39244b7ef3ac5e53530784a7d48243c46cca7469cfbc648674e0c`（15:03 核，Jarvis 未改）
- r1 底稿：out_S6a zip `20cdd0dd…`、flag `a810f27e…`；r1 四图/spec/html/STATUS/draw_s6a.py 拷入 `in\r1\`，EXPECTED 锁 SHA（spec `bbf3249e…`）
- r1 文字条数基线 `in\r1_text_baseline_S6a.json`（`eb1640e7…`；box 上逐次统计 draw_s6a.py 的 ImageDraw.text）：total/键盘以上 = 拼竖 59/26、拼横 58/25、默竖 55/22、默横 54/21。gate 要求 r2 两项都严格更少（硬编码在 gate）。
- 底座 `box_sync_echo_S5b3.zip` `383203c3…`（PC 内从 echo_s6a\in 拷贝后核 SHA；只摘 styles.css/index.html/2 张 iPad 图到 base\s5b3_ref\）
- prestart：EXPECTED 18 项 OK、gate selftest 46 例 PASS、render_selftest（真 Chrome：好页无溢出 / 溢出页 sw>cw 被抓 / 截图 820×1180）宿主+Codex 沙箱均 PASS、模型在 models_cache
- 沙箱内 Chrome 须加 `--no-sandbox --in-process-gpu --disable-gpu-sandbox`（否则 GPU 进程退出），gate 已内置
- 脚本 SHA：prompt `42ef7319…`、gate `8f1e6a8e…`、runner `2a0761be…`、_start `6cebe738…`、prestart `65bfdf86…`、EXPECTED `bd8db93e…`
- hop=1；只出 4 源页 + 4 PNG + LAYOUT_S6a_r2.html + layout_spec_S6a_r2.json + STATUS + flag；不做小样、不改工程/词库、不部署、不推、不上传。TypeWords 只借做法（GPL-3.0）

## gate_s6a_r2 机器门要点（任一不过 → FAIL）
文字盒 ⊆ 容器 ⊆ 所属元素；scrollWidth≤clientWidth、scrollHeight≤clientHeight；≤2 行；无省略号；文字盒两两不重叠；元素两两不重叠；除键盘外元素下沿 ≤860/420；键盘整宽 320/400；默写态无 phonetic/hint/音标符号/下划线/提示字样；释义字号最大且 ≥24；input 高≥56 且面积仅次于释义；唯一 data-primary=submit；拼写态有绿 ok + 红 err 色块；次要信息 ≤15px；annot ≤3 个、≤13px、不压界面；可见文字条数 < r1；无答案词、无 ≥5 连续英文字母词（白名单外）；spec 与 gate 重测 ±1px 一致；PNG 与 gate 重渲像素差 ≤0.3%；HTML 内嵌 4 图、4 个单句 figcaption、`<ol id="changes">` 1–3 条；STATUS 中文含「软键盘」「假设」「r1」；flag 首行 `S6a_r2 PASS` + 证据 SHA/mtime。

## 路径（Windows）
| 项 | 路径 |
|---|---|
| 段目录 | `C:\Users\Administrator\echo_s6a_r2\` |
| runner 执行副本 | `C:\Users\Administrator\_runner_exec\echo_S6a_r2\run_s6a_r2.ps1`（+gate_s6a_r2.py） |
| runner 日志 | `runner\logs\echo_S6a_r2.runner.log`；`codex_echo_S6a_r2.err.log`、`gate_full_echo_S6a_r2.log`、`render_selftest_echo_S6a_r2.log`、`zipcheck_echo_S6a_r2.log` |
| PC 锁 | `echo_s6a_r2\RUNNING_S6a_r2.lock`（state/phase/pid/codex_pid/heartbeat_epoch，每 300s 刷；结束 runner 自删） |
| Codex EXIT | `out_S6a_r2\EXIT_ECHO_MERGE_S6a_r2.flag`（首行 `S6a_r2 PASS`/`FAIL`） |
| runner EXIT | `runner\EXIT_runner_echo_S6a_r2.flag`（首行 `PASS echo_S6a_r2 codex_exit=0 gate_ok <时间>`；末行 zip_sha256=） |
| zip | `echo_s6a_r2\box_sync_echo_S6a_r2.zip`（先 flag 后包，排除 in/ base/ tmp_*） |
| 产物 | `out_S6a_r2\src\s6a_r2_{spell,dictation}_{portrait,landscape}.html`、`out_S6a_r2\shots\` 同名 PNG、`LAYOUT_S6a_r2.html`、`layout_spec_S6a_r2.json`、`STATUS_ECHO_MERGE_S6a_r2.md` |
| box 锁 | `/workspace/tasks/ECHO_MERGE/RUNNING_S6a_r2.lock` |
| box runner 副本 | `/workspace/tasks/ECHO_MERGE/_pc_runner_s6a_r2/`（staging zip `2f2f9f2f…` 为初版；prompt/EXPECTED 之后单独替换过，以上 SHA 为准） |
| 拉回目标 | box `/workspace/tasks/ECHO_MERGE/out_S6a_r2/`（不覆盖 out_S6a/） |

## 判活（只读，PowerShell，machineId d812de87…）
`powershell -NoProfile -ExecutionPolicy Bypass -File C:\Users\Administrator\echo_s6a_r2\runner\check_s6a_r2.ps1`
- lock `heartbeat_epoch`：NOW epoch − heartbeat_epoch < 900 视为活；
- wrapper 9332 / codex 34104 alive=True；
- runner.log 的 HEADER / HEARTBEAT / RETRYABLE capacity / TIMEOUT / EXIT 行；
- out_S6a_r2 文件 mtime 在增长。
备用：`Get-Process -Id 9332,34104`。

## 异常门
- 预计 EXIT：正常约 **15:57–16:05**（prompt 要求 45 分钟写完 flag，再加 gate 重测/重渲约 1 分钟）；最晚 **16:15** 前应见 runner EXIT（16:11:46 硬超时后跑 gate+打包）；观察窗 → **16:22**。
- 满载：`RETRYABLE capacity #n` 后同档 600s → 正常，只报状态；满 6 轮报 Jarvis 换机。
- 异常：wrapper 死且无 runner EXIT；心跳 > 900s 不刷；`HEADER_MISMATCH`；`TIMEOUT`；`render_selftest_fail`；`runner_exit_written_by_codex`；`ASK_S6a_r2.json` 出现（box 锁改 `state=waiting_ask`，报 Jarvis）。
- **只报 EXIT 或 ASK**；不要把中间日志当完成。

## 收口（EXIT PASS 后）
1. 拉回 `box_sync_echo_S6a_r2.zip`，box 上 sha256 核 = runner EXIT 末行 `zip_sha256`；解到 `out_S6a_r2/`。
2. 抽 1 项 evidence 核路径+SHA；回读 STATUS 中文 UTF-8；目视 4 张图：无完整答案词、无超框、释义/输入框最显眼、提交为唯一主按钮。
3. 删 box 锁（改名 bak）；Web 一次报 Jarvis，并把 4 张图 / LAYOUT_S6a_r2.html 给浩洋看；**浩洋过目前不开 S6b 小样**。
- EXIT FAIL → 不宣称完成，按 FAIL 项报 Jarvis。
