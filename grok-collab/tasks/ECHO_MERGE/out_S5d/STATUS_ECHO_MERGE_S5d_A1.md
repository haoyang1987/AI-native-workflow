结论：PASS

ECHO_MERGE S5d 块 A1 Fin-only。在公司 PC BJQJPC-0853 对已有产物补写 EXIT 与 STATUS，并调用原 gate full(seg, start=0)。
不重开 Codex，不改产物（代码、截图、工作复制件、词库与 topics 均未动），不放宽任何阈值，本块不上线，不开 A2，不开块 B。

原会话：01a1cb20-f910-7321-9542-e787766effb4（runner 45 分钟超时，缺 EXIT_S5d_A1.json 与 STATUS；原因 gate:missing_exit_json，2026-11-11T23:46:46+08:00）。
机时（Get-Date -Format o）：2026-11-12T00:08:04.0574166+08:00
源包 box_sync_echo_S5d_A1.zip sha256=186efab85d714e49d7365257c6853fb61140115293d1d80fc63a5a127c5e3d76（与预期一致，未覆盖）。
原 gate runner/gate_s5d_a1.py sha256=acd1e96b48a10b2ecd98fd5f85bf65b63b7db97b52c2826ced44a963896f783f（与预期 acd1e96b… 一致=True）。
Fin 脚本 sha256=71b29e3694f0506eeaec8c50adcd6702d2e10348a146ae9805f4ed5c6d5f098a。GATE_START_EPOCH=0（避免对已有产物误判 evidence_stale）。

产物核验：截图、HTML 快照、runtime check 与源包 SHA 一致，未被改。compare ok=True matched=6 mismatched=0。

npm test：沿用本会话已有 npm test 记录（摘自 runner/logs/codex_echo_S5d_A1.err.log）。tests=25，pass=22，fail=3。3 项均为「底座旧 fixture gap」，与 S5c 底座同名，不视为新失败，也未当新缺口改代码。基线 pass≥22、fail≤3，达标=True。
失败项：
- tests\bank.test.mjs（底座旧 fixture gap）
- S4 B 漫画样张满足尺寸、体积和授权约束（底座旧 fixture gap）
- 漫画切图为本地 WebP 且每页不超过 300KB（底座旧 fixture gap）

漫画隐藏（交卷前）：静态检查 + 原 gate measure_html（390×844，未增加像素差阈值）。整体 ok=True。
- spell：静态可见=False；measure ready=False visibleComics=None
- dictation：静态可见=False；measure ready=False visibleComics=None
runtime check noComicImages=True；shots.json comicsHiddenBeforeSubmit=True。

页头「ECHO MERGE · S3」属 A2，本块不改，不判 FAIL。出现于：out_S5d/src/s5d_dictation.html, out_S5d/src/s5d_spell.html

截图与快照：
- out_S5d/shots/s5d_spell.png sha256=81973c84b6b6bc6fa9091a9899d519a3b1ca71039fe7b2d53933276354e32728 390x844
- out_S5d/shots/s5d_dictation.png sha256=adb03684c3df3344a2553844d4900fa6beccbff690fe69479beb639fcacf7acb 390x844
- out_S5d/src/s5d_spell.html
- out_S5d/src/s5d_dictation.html
截图不得与 S6a_r3b 原图 SHA 相同：由原 gate 对照 ref_s6a_r3b 检查。

原 gate 官方结果：GATE_FULL=PASS WHY=none log=fin_pc/evidence/gate_full_s5d_a1_fin_r1.log sha256=928d8eb8fc5f8e3fb121d6f28d4937af7a892cd954d88f4d2585f4d74b15136e
Fin 预检/收口原因：无

锁：本 Fin 短锁 state=running、stage=A1_fin、hop=1；结束后改名 .bak。
