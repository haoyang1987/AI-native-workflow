# WATCH · ECHO_MERGE S6a_r3（打字默写模式 · iPad 软键盘布局示意图 r3：按 TypeWords 原版样式调；仍只出示意图）
写于 2026-11-11 17:25 Asia/Shanghai（Web前端开发岗）。看守只读，**不轮询 Codex 会话、不重启、不换档、不降级、不开 priority**。不碰 echo_s6a\（r1）、echo_s6a_r2\（r2）及其它 echo_* / k2* / inc_b* / agent_autoloop_install 目录；box 上 out_S6a/、out_S6a_r2/ 不覆盖。

## 起因
- 浩洋 11-11 17:10（英语学习群，看完 TypeWords README 官方截图后）：「按照这个样式调一下」。此前 15:01：「尽量做的简洁一点，有些字超框了，还有要突出重点内容」。
- Jarvis 11-11 17:13 补充（**已并入 prompt 和 gate，起跑前送达，无需 ADDENDUM**）：
  ① 软键盘占位右下角画 return 键标「提交」（实现说明 enterkeyhint="done"/"go"），横竖都画；输入位右侧放淡色无边框「提交 ↵」文字入口作备选（不画实心按钮）。
  ② 「跳过」透明热区 ≥44×44，在键盘上沿以上且离上沿 ≥12px；gate 机器核尺寸和位置。
  ③ **收口口径改：图 + EXIT 先交 Jarvis 核，由 Jarvis 发群**（Web 不直接发群 @浩洋）。

## 启动事实
- 机：公司 PC BJQJPC-0853（machineId `d812de87-cbd5-4df2-999c-d02ba6616ca1`）；未换机。
- HEADER：`HEADER r1 model=gpt-6.1-sol reasoning_effort=max session=01a1c9eb-8ce3-7571-a158-0a02c368d7c5 tier=default 2026-11-11T17:23:57+08:00` → PASS（-c service_tier=default；priority/fast 未开）。err.log 按 UTF-8 读：prompt 全文送达（含 Jarvis 补充②、结尾段），无 U+FFFD。
- PID：wrapper powershell **29164**；cmd **4448**；codex.exe **10544**
- 开始 17:23:36（ATTEMPT r1 17:23:39）；硬超时 **60 分钟**（约 18:23:39 kill；满载新轮重计）
- 满载：同档 600s 重试（runner 上限 36 轮）；**按 skill：满 6 轮（约 1 小时）仍未起 → 报 Jarvis 换家里 PC bf0da956 同档，旧机 runner 停掉**
- BRIEF `BRIEF_ECHO_MERGE_S6_typing.md` sha256 `d2b71dd678c39244b7ef3ac5e53530784a7d48243c46cca7469cfbc648674e0c`（17:12 核，Jarvis 未改）
- r2 底稿：out_S6a_r2 zip `477d197c…`；r2 四图 / spec `65c7fd21…` / STATUS `f835cf9b…` 拷入 `in\r2\`。
- 参考图（只给 Codex 看，不进产物；zip 排除 in/，gate 查 out 内无参考图/多余图片）：`in\ref\words.png` `69faceb4…`、`in\ref\articles.png` `b4fd5582…`。
- 底座 `box_sync_echo_S5b3.zip` `383203c3…`（PC 内从 echo_s6a_r2\in 拷）。
- staging zip（box `_pc_runner_s6a_r3/_staging_echo_s6a_r3.zip`）`42fbed56…`；PC 上已移到 `runner\logs_staging.zip.bak`（打包排除 .bak）。
- prestart：EXPECTED 17 项 OK、gate selftest 74 例 PASS、render_selftest（真 Chrome：好页无溢出 / 溢出被抓 / Georgia 衬线 / 截图 820×1180）宿主 + Codex 沙箱均 PASS、模型在 models_cache。
- 起跑前用一张原型页在 PC 上实测 `check` → CHECK_WHY=none（证明 gate 可过），原型目录 `_runner_exec\s6a_r3_proto` 已删。
- 脚本 SHA：prompt `41a64064…`、gate `8194fbd4…`、runner `3622c054…`、_start `f07cea43…`、prestart `9d893389…`、check `4a4ac6a2…`、wait_header `bc014553…`
- hop=1；只出 4 源页 + 4 PNG + LAYOUT_S6a_r3.html + layout_spec_S6a_r3.json + STATUS + flag；不做小样、不改工程/词库、不部署、不推、不上传。TypeWords 只借做法（GPL-3.0）。

## gate_s6a_r3 机器门要点（任一不过 → FAIL）
- 风格：#stage 浅灰底（RGB≥235、近中性）；除键盘内部外无 box-shadow、最多一条边有边框且≤3px、无高>6px 的非底色实底块（= 无卡片/无实心按钮/无对错色块）；data-el 背景透明；无 data-primary。
- 单栏：letters 水平居中（≤6%W）、phonetic/meaning ±15%、progress ±10% 且宽≥40%W；纵序 nav → phonetic/audio → letters(+右侧 submit_text 同行) → meaning → retry_counter → progress 最下。
- 字母位：衬线（font-family 首项 Georgia 等），竖≥48/横≥36 且全屏最大；拼写 `ok×4(绿)+err×1(红)+empty×6(只下划线)` = 11 格；默写 `typed×1–6(正文色)+open×1`（不暴露长度）。默写无 phonetic 元素、无音标符号、无首字母/字母数/下划线字符。
- 答案：示例词完整拼写及未打后半段只以 SHA256 存在 gate 里（gate/prompt 不含明文）；扫描源页（去标签+跨标签拼接）、渲染文字、HTML、spec、STATUS、flag。
- 提交：软键盘内 `data-key="return"` 含「提交」，中心 x≥0.75W、y 在键盘下 60%；源页含 `enterkeyhint="done|go"`；`submit_text`「提交 ↵」在 letters 右侧同一行、≥44×44、透明无边框、灰小字。
- 跳过：`skip` ≥44×44、下沿 ≤ 键盘上沿−12（竖 848 / 横 408）、与 progress 间距≤40、文字含「跳过」「Tab」、灰小字。
- 不超框（同 r2）：文字盒⊆容器⊆元素、scroll≤client、≤2 行、无省略号、文字/元素两两不重叠、全部在键盘上沿以上；annot ≤1 个、≤13px、单行、含「假设」。
- 可见文字条数 ≤ r2 同张（拼写 41 / 默写 36）；spec 与 gate 重测 ±1px；PNG 重渲像素差 ≤0.3%。
- HTML：恰好 4 张内嵌且与 shots 一致、不含参考图、4 个单句 figcaption、`<ol id="changes">` 1–3 条、含「与 TypeWords 不同」「交卷前不显示完整单词」。
- STATUS：首行 `结论：PASS|FAIL`、全文无「进行中」、含 软键盘/假设/r2/enterkeyhint/44。flag 首行 `S6a_r3 PASS` + 证据 SHA/mtime；out 内无多余图片。

## 路径（Windows）
| 项 | 路径 |
|---|---|
| 段目录 | `C:\Users\Administrator\echo_s6a_r3\` |
| runner 执行副本 | `C:\Users\Administrator\_runner_exec\echo_S6a_r3\run_s6a_r3.ps1`（+gate_s6a_r3.py） |
| runner 日志 | `runner\logs\echo_S6a_r3.runner.log`；`codex_echo_S6a_r3.err.log`、`gate_full_echo_S6a_r3.log`、`zipcheck_echo_S6a_r3.log` |
| PC 锁 | `echo_s6a_r3\RUNNING_S6a_r3.lock`（每 300s 刷心跳；结束 runner 自删） |
| Codex EXIT | `out_S6a_r3\EXIT_ECHO_MERGE_S6a_r3.flag`（首行 `S6a_r3 PASS`/`FAIL`） |
| runner EXIT | `runner\EXIT_runner_echo_S6a_r3.flag`（首行 `PASS echo_S6a_r3 codex_exit=0 gate_ok <时间>`；末行 zip_sha256=） |
| zip | `echo_s6a_r3\box_sync_echo_S6a_r3.zip`（排除 in/ base/ tmp_* .bak） |
| 产物 | `out_S6a_r3\src\s6a_r3_{spell,dictation}_{portrait,landscape}.html`、`out_S6a_r3\shots\` 同名 PNG、`LAYOUT_S6a_r3.html`、`layout_spec_S6a_r3.json`、`STATUS_ECHO_MERGE_S6a_r3.md` |
| box 锁 | `/workspace/tasks/ECHO_MERGE/RUNNING_S6a_r3.lock` |
| box runner 副本 | `/workspace/tasks/ECHO_MERGE/_pc_runner_s6a_r3/` |
| 拉回目标 | box `/workspace/tasks/ECHO_MERGE/out_S6a_r3/`（不覆盖 out_S6a/、out_S6a_r2/） |

## 判活（只读，PowerShell，machineId d812de87…）
`powershell -NoProfile -ExecutionPolicy Bypass -File C:\Users\Administrator\echo_s6a_r3\runner\check_s6a_r3.ps1`
- lock `heartbeat_epoch`：NOW epoch − heartbeat_epoch < 900 视为活；
- wrapper 29164 / codex 10544 alive=True；
- runner.log 的 HEADER / HEARTBEAT / RETRYABLE capacity / TIMEOUT / EXIT 行；out_S6a_r3 文件 mtime 在增长。
备用：`Get-Process -Id 29164,10544`。读 err.log 要用 FileShare.ReadWrite（被 codex 占用）。

## 异常门
- 预计 EXIT：正常约 **18:08–18:15**（prompt 要求 45 分钟写完 flag + gate 重测/重渲约 1–2 分钟）；最晚 **18:27** 前应见 runner EXIT（18:23:39 硬超时后跑 gate+打包）；观察窗 → **18:35**。
- 满载：`RETRYABLE capacity #n` 后同档 600s → 正常，只报状态；满 6 轮报 Jarvis 换机。
- 异常：wrapper 死且无 runner EXIT；心跳 > 900s 不刷；`HEADER_MISMATCH`；`TIMEOUT`；`render_selftest_fail`；`runner_exit_written_by_codex`；`ASK_S6a_r3.json` 出现（box 锁改 `state=waiting_ask`，报 Jarvis）。
- **只报 EXIT 或 ASK**；不要把中间日志当完成。

## 收口（EXIT PASS 后）——口径按 Jarvis 17:13 ③
1. 拉回 `box_sync_echo_S6a_r3.zip`，box 上 sha256 核 = runner EXIT 末行 `zip_sha256`；解到 `out_S6a_r3/`。
2. 抽 1 项 evidence 核路径+SHA；回读 STATUS 中文 UTF-8（首行结论、无「进行中」）；目视 4 张图（含横屏两张）：无完整答案词、无超框、单栏居中、字母位最显眼、键盘右下有「提交」、跳过在键盘上沿以上。
3. 删 box 锁（改名 bak）；**图 + EXIT 一起先交 Jarvis 核，由 Jarvis 发群给浩洋**；Web 不直接在群里 @浩洋 发图。**浩洋过目前不开 S6b 小样**。
- EXIT FAIL → 不宣称完成，按 FAIL 项报 Jarvis。
