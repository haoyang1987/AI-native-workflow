# WATCH · ECHO_MERGE S5c（漫画补回·只本地，不部署）
写于 2026-11-11 19:13 Asia/Shanghai（Web前端开发岗）。看守只读，**不轮询 Codex 会话、不重启、不换档、不降级、不开 priority**。不碰 `echo_s6a*`（含正在跑的 S6a_r3b：wrapper 38364 / cmd 30112 / codex 32212）及其它 echo_* / k2* / inc_b* 目录；box 上 `out_S6a*`、`out_S5b_3`、`out_S4d` 不覆盖。

## 起因
- Jarvis 11-11 18:50：S5b-3 线上包没带漫画图，漫画学单词页为空（S4d 已有 390 页和映射 6468/6983）。浩洋定：只做本地版出截图，不部署，也不动 workers.dev 和 Access。
- 档位 astra max（本机 slug `gpt-6-astra` + reasoning max，tier=default），公司 PC、新会话，不开 priority。不影响并行的 S6a_r3b。
- 收口口径：**截图 + EXIT 一次报 Jarvis 一对一核，不部署、不推、不上传、不发群**。

## 启动事实
- 机：公司 PC BJQJPC-0853（machineId `d812de87-cbd5-4df2-999c-d02ba6616ca1`）；家里 PC 当时离线，未换机。与 S6a_r3b 并行，未改其目录/进程。
- HEADER：`HEADER r1 model=gpt-6-astra reasoning_effort=max session=01a1ca4e-ebd2-7730-b1cb-e3d9d0a996e2 tier=default 2026-11-11T19:12:30+08:00` → PASS（`-m gpt-6-astra -c model_reasoning_effort=max -c service_tier=default`；priority/fast 未开；新会话，未 resume）。
- err.log 按 UTF-8 严格解码：全文无 U+FFFD；prompt 全文送达（含 EXIT_S5c.json、70 分钟收尾、PARTIAL、naturalWidth、不部署、长边缩放、515/6468/6983、390、deviceScaleFactor=1、data-state="before"、禁止碰 echo_s6a*）。
- PID：wrapper powershell **30500**；cmd **11640**；codex.exe **14852**
- 开始 19:12:02；ATTEMPT r1 19:12:11；硬超时 **90 分钟**（约 20:42:11 kill；满载新轮重计）；prompt 要求 Codex **70 分钟**（约 20:22:11）必须写完 EXIT / PARTIAL 收尾。
- 满载：同档 600s 重试（runner 上限 36 轮）；**按 skill：满 6 轮（约 1 小时）仍未起 → 报 Jarvis 换家里 PC bf0da956 同档，旧机 runner 停掉**
- BRIEF `BRIEF_S5c_COMICS_LOCAL.md` sha256 `8b65e254c265e1eb919a976d6ddd1b59a672bf36119fbe2387550150f4a7c4c1`（与 Jarvis 前缀一致，已重算全长）
- 底座 `in\box_sync_echo_S5b3.zip` sha256 `383203c328090ce3eb5f29a423d9b18ec1fdd2bd3cc36e16bec2de7c9a86bbb6`（从 box `out_S5b_3` 拷入，**未**从 echo_s6a* 取）
- 预切 webp zip `in\comics_webp.zip` sha256 `9d0042446b8b4d585c6344fb8b452ae9ecdfd0a85fe72d043e6ba73e0db3c4b5`；清单 390 张 SHA 全过；只读副本在 `C:\Users\Administrator\materials_purchased\comics_webp\`。**其中 17 张竖图长边约 1741–1935，超过本轮「长边≤1600」**（S4d 原约束是宽≤1080）。prompt 已要求 Codex 把工作副本缩到长边≤1600、质量≈80，不得改 `in\` 与 materials 源文件。
- 任务级 `RUNNING.lock` 仍是 S4 `finished_pass`（2026-11-05），不是活锁，未改动。本任务锁是 `RUNNING_S5c.lock`。
- hop=1；只本地接入漫画并出 ≥4 张截图（含 390 宽 PNG）；不部署、不推、不上传，不开 S6b，不动 S6a r3b。
- 脚本 SHA：prompt `11a64d66…`、gate `f2386e9e…`、runner `da765b66…`、prestart `4278d920…`、_start `1f8a4337…`、check `a5e7298b…`、wait_header `a4c28c84…`
- 执行副本 `_runner_exec\echo_S5c\`（与 SEG runner SHA 一致后再起）
- Codex CLI `codex-cli 0.166.0-alpha.6`

## prestart（全过后再起）
- EXPECTED 16 项 OK；BRIEF / 底座 zip / webp zip SHA 均过。
- webp 解出 390 张，清单 SHA 0 条失败；拷到 materials 394 个文件（含清单/标题等）。
- gate selftest PASS（13 例）；render_selftest 宿主 PASS（好页 naturalWidth=1 / 坏图 nw=0 被抓 / 释义泄漏被抓）；Codex sandbox 下 selftest + Chrome render 均 PASS。
- 模型在 models_cache：`gpt-6-astra`。

## 偏差（不影响已起跑）
- 公司 PC 对单文件 >约 40MB 的 CopyFromBox 会报 temporarily unreachable；已把底座 zip 与 webp zip 切成 8MB 分片拷入再拼接，拼接后 SHA 与源一致。
- gate 初稿 selftest 有两处过严（EXIT 自指 SHA、zipcheck 未扫 `.sh`），修正后 host/sandbox 均 PASS，再启动。未降低档位、未开 priority。

## gate_s5c 机器门要点（任一不过 → FAIL；PARTIAL 也记 FAIL 但照常打包）
- 单词卡与漫画场景页快照中漫画图 `naturalWidth>0`。
- `out_S5c/shots/` ≥4 张 PNG，且至少一张像素宽为 390（deviceScaleFactor=1）。
- 快照无横向溢出；交卷前不露答案（`data-state=before`、`.answer-panel` 为 none、无「释义：」）。
- 产物/STATUS/脚本无 `wrangler deploy` / `git push` 等真实发布动作。
- `out_S5c/EXIT_S5c.json` 的 evidence 路径存在，runner 重算 SHA；mtime 晚于本会话开始。映射计数应为 6468/6983/515。
- 交付 zip 不含 `.pdf`/`.webp`/`materials_purchased`（漫画不进公开仓、不进交付包）。

## 路径（Windows）
| 项 | 路径 |
|---|---|
| 段目录 | `C:\Users\Administrator\echo_s5c\` |
| runner 执行副本 | `C:\Users\Administrator\_runner_exec\echo_S5c\run_s5c.ps1`（+gate_s5c.py） |
| runner 日志 | `runner\logs\echo_S5c.runner.log`；`codex_echo_S5c.err.log`、`gate_full_echo_S5c.log`、`zipcheck_echo_S5c.log` |
| PC 锁 | `echo_s5c\RUNNING_S5c.lock`（每 300s 刷心跳；结束 runner 自删） |
| Codex EXIT | `out_S5c\EXIT_S5c.json`（`status` 为 PASS/PARTIAL/FAIL；evidence 带路径+SHA） |
| runner EXIT | `runner\EXIT_runner_echo_S5c.flag`（首行 `PASS echo_S5c codex_exit=0 gate_ok <时间>`；末行 zip_sha256=） |
| zip | `echo_s5c\box_sync_echo_S5c.zip`（排除 in/ base/ tmp_* / work/node_modules / .webp .pdf .lock .bak） |
| 产物 | `out_S5c\shots\`（≥4 PNG + s5c_shots.json）、`out_S5c\src\` 快照 HTML、`STATUS_ECHO_MERGE_S5c.md`、`EXIT_S5c.json` |
| box 锁 | `/workspace/tasks/ECHO_MERGE/RUNNING_S5c.lock` |
| box runner 副本 | `/workspace/tasks/ECHO_MERGE/_pc_runner_s5c/` |
| 拉回目标 | box `/workspace/tasks/ECHO_MERGE/out_S5c/`（不覆盖旧 out_*） |

## 判活（只读，PowerShell，machineId d812de87…）
`powershell -NoProfile -ExecutionPolicy Bypass -File C:\Users\Administrator\echo_s5c\runner\check_s5c.ps1`
- lock `heartbeat_epoch`：NOW epoch − heartbeat_epoch < 900 视为活；
- wrapper 30500 / cmd 11640 / codex 14852 alive=True；
- runner.log 的 HEADER / HEARTBEAT / RETRYABLE capacity / TIMEOUT / EXIT 行；out_S5c 文件 mtime 在增长。
备用：`Get-Process -Id 30500,14852`。读 err.log 要用 FileShare.ReadWrite 并以 UTF-8 解码（被 codex 占用；勿用 PS 5.1 默认 Get-Content，会把中文读乱）。

## 异常门
- 预计 EXIT：正常约 **19:50–20:22**（prompt 要求 70 分钟必须写完 EXIT + gate 重测约 1–2 分钟）；最晚 **20:50** 前应见 runner EXIT（20:42:11 硬超时后还要跑 gate+打包）；观察窗 → **21:00**。
- 满载：`RETRYABLE capacity #n` 后同档 600s → 正常，只报状态；满 6 轮报 Jarvis 换机。
- 异常：wrapper 死且无 runner EXIT；心跳 > 900s 不刷；`HEADER_MISMATCH`；`TIMEOUT`；`render_selftest_fail`；`runner_exit_written_by_codex`；`ASK_S5c.json` 出现（box 锁改 `state=waiting_ask`，报 Jarvis）；EXIT `status=PARTIAL`（runner 记 FAIL 但会打包，按 FAIL 项报 Jarvis）。
- **只报 EXIT 或 ASK**；不要把中间日志当完成。

## 收口（EXIT 后）——口径按 Jarvis 18:50
1. 拉回 `box_sync_echo_S5c.zip`，box 上 sha256 核 = runner EXIT 末行 `zip_sha256`；解到 `out_S5c/`（不要覆盖其它 out_*）。
2. 抽 1 项 evidence 核路径+SHA；回读 STATUS 中文 UTF-8（首行结论、无「进行中」）；目视 ≥4 张图（含 390 宽）：单词卡/场景页有漫画、无溢出、交卷前不露答案。
3. 删 box 锁（改名 bak）；**截图 + EXIT 一起先交 Jarvis 一对一核**。不部署、不推、不上传、不开 S6b、不动 S6a r3b。
- EXIT FAIL（含 PARTIAL）→ 不宣称完成，按 FAIL 项报 Jarvis。
