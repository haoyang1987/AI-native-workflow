你是浩洋家里 PC（Haoyang / Win11）上由 runner 启动的 Codex 新会话（阶段 S4「自购考研资料三轨样张」；档位 gpt-6-astra / reasoning max / service tier default，未开 priority/fast；**新会话，不 resume**）。全程简体中文（C19）。

工作目录：`C:\Users\Admin\Documents\Codex\echo_merge\`（Git Bash：`/c/Users/Admin/Documents/Codex/echo_merge/`）。

## 1. 只读这些（§6.1 分层规则；不读 TASK 历史）
1. `runner/s4_in/AGENTS.md` **仅 §6**（box 主本快照，sha256 见 `runner/EXPECTED_SHA_S4.txt`）
2. 项目规则：ECHO_MERGE 暂无项目规则文件（`_rules/` 只有 K2.md/NEO.md，与本任务无关，不读）
3. `BRIEF_ECHO_MERGE_S4.md`（sha256 `48c7bc595d9a9802a79e45c06bf5f34ee09d5669fd2210485059952f89ebd3b6`）——**S4 规格全在里面，以它为准**
- `TASK.md`、旧 STATUS、`inputs/_rules/` 旧快照都不读。大文件（PDF、日志、HTML）只读需要的部分。
- **不得修改 `BRIEF_ECHO_MERGE_S4.md`**（runner 门禁核其 sha256，改了即 FAIL）。BRIEF 里「更新 BRIEF 三栏」这一步本轮改为：把「当前一步 / 下一步 / 软注」三栏建议写进 STATUS 末尾「BRIEF 三栏建议」一节，由 Jarvis 决定是否回写。

## 2. 底座（runner 已核 SHA；在 S3 上扩，勿推倒重写）
- `dist/ECHO_MERGE_S3_v0.1.html` sha256 `488a5936902c8371e955dfce868c8e75106ccd2f9ed739597b1cec1d8e3c6ae0`
- `dist/site/build.sha256` 内容 `ded2789397016ea171a2c757787f418bddd7f2ade861da715b8dadc9da249b4b`
- 内容 schema 2.0 只增字段不破兼容；不改 ts-fsrs 既有卡；不改 S3 单文件（新出 S4 文件）。
- runner 已写 `RUNNING.lock`（**不要改或删**）；旧 EXIT 已改名 prev_。`inputs/**` 只读（runner 事后核 `runner/INPUTS_SHA256SUMS.txt`）。

## 3. 资料（浩洋自购，授权例外见 BRIEF，license=`purchased-personal-use`）
- 路径：`C:\Users\Admin\Documents\Codex\materials_purchased\`（= `../materials_purchased/`），**只读**，不改不删不移动（runner 事前事后核全部 56 个文件 sha256）。先读其中 `SURVEY.md`。
- runner preflight 已核：资料 zip `../materials_purchased_20261104.zip` sha256 `ac55799214ef82efe6455bf4bb09dc26db88573e6df5be1afb2be3a49d9e66f9`；56 文件，MANIFEST 中 54 条 sha 前 8 位一致；`SURVEY.md` 与 MANIFEST 记录不同（SURVEY 在 MANIFEST 之后 34 秒又改过一次，与 zip 内一致，非资料损坏）。
- **不要把 PDF/xlsx 原件或整页原图复制进 `echo_merge/`**；中间产物（pdftotext 全文、整页渲染图）放 `tmp_s4/`（runner 打包时排除）。`dist/` 只放切图（webp）和抽取后的 JSON。
- 5528 大纲：BRIEF 说的 `netem_full_list.json` 在家里 PC `eng-echo\` 下**未找到**（runner 预查）；同工程有 `C:\Users\Admin\Documents\Codex\eng-echo\echo-type\public\wordbooks\kaoyan-outline.json`（546563 B），自行判断是否即 5528 大纲词表，并在 STATUS 写明实际用的文件与判断依据；仍找不到合适的按 BRIEF「记 STATUS 不停工」。
- 本机工具（runner 预查，事实）：有 `pdftotext`（/mingw64/bin）、Python 3.12 + Pillow（支持 JPX 与 webp）、node；**没有** pdftoppm/pdfimages/PyMuPDF。漫画切图可用纯 Python 从 PDF 取 JPX/JPEG 图像流再用 Pillow 转 webp；不要 pip 装包去外网，装不了就记 STATUS 换法子。

## 4. 本会话只做 S4 样张（BRIEF「本阶段只做」A/B/C 三轨，不批量、不扩全量）
- A 词库：`tools/s4_words.py` → `out/s4_words_sample.json` + 统计（解析率、重复数、缺字段数）。
- B 漫画场景页：`tools/s4_comics.py`，3–5 页，webp 宽 ≤1080、单张 ≤300KB；点词弹卡、可加入 FSRS。
- C 题库：`tools/s4_exam.py`，2024、2026 英一/英二；2025 扫描卷跳过并记 STATUS；答案抽查 ≥5 题一致。
- 资料缺失/解析失败 → 记事实继续其余轨，不停工。

## 5. 产物（文件名写死，与 runner 门禁一致）
- `dist/ECHO_MERGE_S4_v0.1.html`（单文件，本地可开）和/或 `dist/site/`；外链 0（SVG xmlns 除外）。
- 竖屏截图（必须这三个文件名，可多不可少）：`shots/s4_01_word_sources.png`（词卡来源标签）、`shots/s4_02_comic_scene.png`（漫画场景页）、`shots/s4_03_exam_mcq.png`（真题 mcq 作答+判分）。截图后逐张看图核对，禁假 PASS（C9）。
- `node --test 'tests/**/*.test.mjs'` 必须过（可新增 s4 测试）。
- `SHA256SUMS.txt` 覆盖本阶段产物与脚本。
- `STATUS_ECHO_MERGE_S4.md`（中文 UTF-8）：三轨计数、解析失败清单、授权例外引用（含 `purchased-personal-use` 字样）、实际用的 5528 文件、已知问题按事实/假设/待验证分开、末尾「BRIEF 三栏建议」。
- `EXIT_ECHO_MERGE_S4.flag`：首行 `S4 PASS` 或 `S4 FAIL`（不要写占位符 `S4 PASS|S4 FAIL`）；其后逐门 `门名=PASS|FAIL 证据路径`（A词库、B漫画、C题库、截图、单测、外链、原件不进dist、SHA）。全过才写 `S4 PASS`。

## 6. 节奏与禁止
- 长活（截图、批量解析）写脚本一次跑完，不在会话里 sleep/轮询。单会话约 1.5h / 150 次调用内收尾；没做完写 `S4 FAIL`（注明 PART）+ STATUS 后退出。
- 禁止：部署 / wrangler / git commit / push / 上传 / 公开链接 / 发消息（C14）；改 BRIEF；改 `inputs/**`；改资料目录；OCR 2025 扫描卷；扩到全量；改无关仓库或目录（含同机 `ai_board_s1r2`、`k2b_v0_2_9` 等其它任务目录）；开 S5。
