# WATCH · ECHO_MERGE S6a_r3b（打字默写模式 · iPad 软键盘布局示意图 r3b：只补 r3 缺口，不重做设计；仍只出示意图）
写于 2026-11-11 18:40 Asia/Shanghai（Web前端开发岗）。看守只读，**不轮询 Codex 会话、不重启、不换档、不降级、不开 priority**。不碰 echo_s6a\（r1）、echo_s6a_r2\（r2）、echo_s6a_r3\（r3 残包基线）及其它 echo_* / k2* / inc_b* / agent_autoloop_install 目录；box 上 out_S6a/、out_S6a_r2/、out_S6a_r3/ 不覆盖、不拉回 r3 残包。

## 起因
- r3（session 01a1c9eb…）18:23:48 因 60 分钟 TIMEOUT 被杀，runner EXIT FAIL。缺 dictation_landscape PNG、LAYOUT_S6a_r3.html、layout_spec、Codex flag；四张源 HTML 停在 18:11:24。
- Jarvis 11-11 18:33：开 r3b，新会话，公司 PC、sol max，不开 priority。只补缺口，不重做设计。顺序必须是先写 spec，再改 HTML，最后出图。runner 硬超时 90 分钟；Codex 到 70 分钟必须收尾，做不完写 PARTIAL，不要等超时被杀。
- Jarvis 11-11 17:13 补充（**口径与 r3 相同，已并入 prompt 和 gate**）：
  ① 软键盘占位右下角画 return 键标「提交」（实现说明 enterkeyhint="done"/"go"），横竖都画；输入位右侧放淡色无边框「提交 ↵」文字入口作备选（不画实心按钮）。
  ② 「跳过」透明热区 ≥44×44，在键盘上沿以上且离上沿 ≥12px；gate 机器核尺寸和位置。
  ③ **收口口径：图 + EXIT 先交 Jarvis 核，由 Jarvis 发群**（Web 不直接发群 @浩洋）。

## 启动事实
- 机：公司 PC BJQJPC-0853（machineId `d812de87-cbd5-4df2-999c-d02ba6616ca1`）；未换机。
- HEADER：`HEADER r1 model=gpt-6.1-sol reasoning_effort=max session=01a1ca31-2d49-7e51-8cd7-b51f95618bd0 tier=default 2026-11-11T18:40:00+08:00` → PASS（-c service_tier=default；priority/fast 未开；新会话，未 resume r3）。err.log 按 UTF-8 严格解码：prompt 全文送达（含 checkspec、70 分钟收尾、PARTIAL、Jarvis 18:33 / 17:13），无 U+FFFD。
- PID：wrapper powershell **38364**；cmd **30112**；codex.exe **32212**
- 开始 18:39:39（ATTEMPT r1 18:39:42）；硬超时 **90 分钟**（约 20:09:42 kill；满载新轮重计）；prompt 要求 Codex **70 分钟**（约 19:49:42）必须写完 flag / PARTIAL 收尾。
- 满载：同档 600s 重试（runner 上限 36 轮）；**按 skill：满 6 轮（约 1 小时）仍未起 → 报 Jarvis 换家里 PC bf0da956 同档，旧机 runner 停掉**
- BRIEF `BRIEF_ECHO_MERGE_S6_typing.md` sha256 `d2b71dd678c39244b7ef3ac5e53530784a7d48243c46cca7469cfbc648674e0c`（18:34 核，Jarvis 未改）
- 任务级 `RUNNING.lock` 仍是 S4 `finished_pass`（2026-11-05），不是活锁，未改动。r3 锁已是 `RUNNING_S6a_r3.lock.bak`。
- r3 残包基线（**不拉回、不改动**）：PC `echo_s6a_r3\box_sync_echo_S6a_r3.zip` sha256 `343ca0f2a4842a50bfce884cded8977b0701123ab7e21fd8f90ef9f02f179ba3`，mtime 18:23:53。四张源 HTML 从 r3 out 拷入 `in\r3\`，与残包内 SHA 一致（spell_portrait `af7059dc…`、spell_landscape `9ea33fc0…`、dictation_portrait `03a8a290…`、dictation_landscape `120a4256…`）；r3 out mtime 仍为 18:11:24。
- r2 底稿与参考图沿用 r3 输入：r2 spec `65c7fd21…`；`in\ref\words.png` `69faceb4…`、`in\ref\articles.png` `b4fd5582…`（只给 Codex 看，不进产物；zip 排除 in/）。
- 底座 `box_sync_echo_S5b3.zip` `383203c3…`（PC 内从 echo_s6a_r3\in 拷贝，未改源）。
- staging zip（box `_pc_runner_s6a_r3b/_staging_echo_s6a_r3b.zip`）`47f654d8…`；PC 上已移到 `runner\logs_staging.zip.bak`（打包排除 .bak）。
- prestart：EXPECTED 23 项 OK、gate selftest 76 例 PASS（r3 的 74 例 + checkspec 好坏 2 例）、render_selftest（真 Chrome：好页无溢出 / 溢出被抓 / Georgia 衬线 / 截图 820×1180）宿主 + Codex 沙箱均 PASS、模型在 models_cache。
- 脚本 SHA：prompt `910b3cd3…`、gate `3a43a653…`、runner `2a2925c8…`、_start `57f9c27b…`、prestart `aea8f680…`、check `50ebffca…`、wait_header `1081320d…`
- hop=1；只出 4 源页 + 4 PNG + LAYOUT_S6a_r3b.html + layout_spec_S6a_r3b.json + STATUS + flag；不做小样、不改工程/词库、不部署、不推、不上传，不开 S6b。TypeWords 只借做法（GPL-3.0）。
- gate 文件名一律 r3b（期望 `layout_spec_S6a_r3b.json`）；页面/文案口径与 r3 完全相同。新增 `checkspec`：先对 spec 单独过一遍（不渲染、不看 HTML/PNG），要求逐字含 提交、跳过、Tab、上一词、下一词、回炉、「假设」、音标位，以及 keyboard_assumed=true、keyboard_state=raised、keyboard_px 竖 320 / 横 400、enterkeyhint。runner 把 flag 首行 `S6a_r3b PARTIAL` 视为 FAIL，但照常打包。

## gate_s6a_r3b 机器门要点（任一不过 → FAIL；口径同 r3）
- 风格：#stage 浅灰底（RGB≥235、近中性）；除键盘内部外无 box-shadow、最多一条边有边框且≤3px、无高>6px 的非底色实底块（= 无卡片/无实心按钮/无对错色块）；data-el 背景透明；无 data-primary。
- 单栏：letters 水平居中（≤6%W）、phonetic/meaning ±15%、progress ±10% 且宽≥40%W；纵序 nav → phonetic/audio → letters(+右侧 submit_text 同行) → meaning → retry_counter → progress 最下。
- 字母位：衬线（font-family 首项 Georgia 等），竖≥48/横≥36 且全屏最大；拼写 `ok×4(绿)+err×1(红)+empty×6(只下划线)` = 11 格；默写 `typed×1–6(正文色)+open×1`（不暴露长度）。默写无 phonetic 元素、无音标符号、无首字母/字母数/下划线字符。
- 答案：示例词完整拼写及未打后半段只以 SHA256 存在 gate 里（gate/prompt 不含明文）；扫描源页（去标签+跨标签拼接）、渲染文字、HTML、spec、STATUS、flag。
- 提交：软键盘内 `data-key="return"` 含「提交」，中心 x≥0.75W、y 在键盘下 60%；源页含 `enterkeyhint="done|go"`；`submit_text`「提交 ↵」在 letters 右侧同一行、≥44×44、透明无边框、灰小字。
- 跳过：`skip` ≥44×44、下沿 ≤ 键盘上沿−12（竖 848 / 横 408）、与 progress 间距≤40、文字含「跳过」「Tab」、灰小字。
- 不超框（同 r2）：文字盒⊆容器⊆元素、scroll≤client、≤2 行、无省略号、文字/元素两两不重叠、全部在键盘上沿以上；annot ≤1 个、≤13px、单行、含「假设」。
- 可见文字条数 ≤ r2 同张（拼写 41 / 默写 36）；spec 与 gate 重测 ±1px；PNG 重渲像素差 ≤0.3%。
- HTML：恰好 4 张内嵌且与 shots 一致、不含参考图、4 个单句 figcaption、`<ol id="changes">` 1–3 条、含「与 TypeWords 不同」「交卷前不显示完整单词」。
- STATUS：首行 `结论：PASS|FAIL`、全文无「进行中」、含 软键盘/假设/r2/enterkeyhint/44。flag 首行 `S6a_r3b PASS` + 证据 SHA/mtime（PARTIAL 不是 PASS）；out 内无多余图片。

## 路径（Windows）
| 项 | 路径 |
|---|---|
| 段目录 | `C:\Users\Administrator\echo_s6a_r3b\` |
| runner 执行副本 | `C:\Users\Administrator\_runner_exec\echo_S6a_r3b\run_s6a_r3b.ps1`（+gate_s6a_r3b.py） |
| runner 日志 | `runner\logs\echo_S6a_r3b.runner.log`；`codex_echo_S6a_r3b.err.log`、`gate_full_echo_S6a_r3b.log`、`zipcheck_echo_S6a_r3b.log` |
| PC 锁 | `echo_s6a_r3b\RUNNING_S6a_r3b.lock`（每 300s 刷心跳；结束 runner 自删） |
| Codex EXIT | `out_S6a_r3b\EXIT_ECHO_MERGE_S6a_r3b.flag`（首行 `S6a_r3b PASS`/`FAIL`/`PARTIAL`） |
| runner EXIT | `runner\EXIT_runner_echo_S6a_r3b.flag`（首行 `PASS echo_S6a_r3b codex_exit=0 gate_ok <时间>`；末行 zip_sha256=） |
| zip | `echo_s6a_r3b\box_sync_echo_S6a_r3b.zip`（排除 in/ base/ tmp_* .bak） |
| 产物 | `out_S6a_r3b\src\s6a_r3b_{spell,dictation}_{portrait,landscape}.html`、`out_S6a_r3b\shots\` 同名 PNG、`LAYOUT_S6a_r3b.html`、`layout_spec_S6a_r3b.json`、`STATUS_ECHO_MERGE_S6a_r3b.md` |
| box 锁 | `/workspace/tasks/ECHO_MERGE/RUNNING_S6a_r3b.lock` |
| box runner 副本 | `/workspace/tasks/ECHO_MERGE/_pc_runner_s6a_r3b/` |
| 拉回目标 | box `/workspace/tasks/ECHO_MERGE/out_S6a_r3b/`（不覆盖 out_S6a/、out_S6a_r2/、out_S6a_r3/） |

## 判活（只读，PowerShell，machineId d812de87…）
`powershell -NoProfile -ExecutionPolicy Bypass -File C:\Users\Administrator\echo_s6a_r3b\runner\check_s6a_r3b.ps1`
- lock `heartbeat_epoch`：NOW epoch − heartbeat_epoch < 900 视为活；
- wrapper 38364 / codex 32212 alive=True；
- runner.log 的 HEADER / HEARTBEAT / RETRYABLE capacity / TIMEOUT / EXIT 行；out_S6a_r3b 文件 mtime 在增长。
备用：`Get-Process -Id 38364,32212`。读 err.log 要用 FileShare.ReadWrite 并以 UTF-8 解码（被 codex 占用；勿用 PS 5.1 默认 Get-Content，会把中文读乱）。

## 异常门
- 预计 EXIT：正常约 **19:25–19:49**（prompt 要求 70 分钟必须写完 flag + gate 重测/重渲约 1–2 分钟）；最晚 **20:15** 前应见 runner EXIT（20:09:42 硬超时后跑 gate+打包）；观察窗 → **20:25**。
- 满载：`RETRYABLE capacity #n` 后同档 600s → 正常，只报状态；满 6 轮报 Jarvis 换机。
- 异常：wrapper 死且无 runner EXIT；心跳 > 900s 不刷；`HEADER_MISMATCH`；`TIMEOUT`；`render_selftest_fail`；`runner_exit_written_by_codex`；`ASK_S6a_r3b.json` 出现（box 锁改 `state=waiting_ask`，报 Jarvis）；flag 首行 `S6a_r3b PARTIAL`（runner 记 FAIL 但会打包，按 FAIL 项报 Jarvis）。
- **只报 EXIT 或 ASK**；不要把中间日志当完成。

## 收口（EXIT PASS 后）——口径按 Jarvis 17:13 ③ / 18:33
1. 拉回 `box_sync_echo_S6a_r3b.zip`，box 上 sha256 核 = runner EXIT 末行 `zip_sha256`；解到 `out_S6a_r3b/`（不要覆盖 out_S6a/、out_S6a_r2/、out_S6a_r3/，不要改 echo_s6a_r3\）。
2. 抽 1 项 evidence 核路径+SHA；回读 STATUS 中文 UTF-8（首行结论、无「进行中」）；目视 4 张图（含横屏两张，尤其 dictation_landscape）：无完整答案词、无超框、单栏居中、字母位最显眼、键盘右下有「提交」、跳过在键盘上沿以上。
3. 删 box 锁（改名 bak）；**图 + EXIT 一起先交 Jarvis 一对一核，由 Jarvis 发群给浩洋**；Web 不直接在群里 @浩洋 发图。**浩洋过目前不开 S6b 小样**。不部署、不推、不上传。
- EXIT FAIL（含 PARTIAL）→ 不宣称完成，按 FAIL 项报 Jarvis。
