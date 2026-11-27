# BRIEF · ECHO_MERGE S4b「全量资料入库 + 正式数据 + 作答前不露答案」
> 写于 2026-11-05 01:24 Asia/Shanghai｜Web 岗按 Jarvis 01:22 拍板立刻开｜执行机：家里 PC Haoyang（machineId bf0da956-5960-4ecc-9262-e5ad29506691）｜档 gpt-6-astra max / default（**禁 priority**）｜新会话，不 resume｜hop=1

## 冻结 / 底座（S4 PASS）
- 底座目录：`C:\Users\Admin\Documents\Codex\echo_merge\`（复用 S4 工程，不推倒重写）
- S4 单文件 `dist/ECHO_MERGE_S4_v0.1.html` sha256 `6a1d4aa337d2470ee60be30655b5512ccf391bcbe55f002c09b81de401681c85`；词样张 `out/s4_words_sample.json` sha256 `ff6f0709a779b970e4e8f32eec0ac55ee941a5ad7b14131bea9e9a14792fbf2f`；其余见 `out_S4/STATUS` 与 `SHA256SUMS`（box `/workspace/tasks/ECHO_MERGE/out_S4/`）
- 内容 schema 2.0（`content/bank.v2.json` 等）**只增字段不破兼容**；不改 ts-fsrs 既有卡；可新出 `dist/ECHO_MERGE_S4b_v0.1.html`（勿覆盖 S4 单文件除非同 sha 自检）
- S5a 设计稿已 PASS，**本阶段不碰视觉、不读 echo_s5a_design、不开 S5b**

## 资料
- 自购：`C:\Users\Admin\Documents\Codex\materials_purchased\`（只读；zip sha256 `ac55799214ef82efe6455bf4bb09dc26db88573e6df5be1afb2be3a49d9e66f9`）；子目录 wordlist/ comics/ practice/ exam_en1/ exam_en2/ plan/
- **大纲源硬指定**：`C:\Users\Admin\Documents\Codex\eng-echo\echo-type\public\wordbooks\kaoyan-outline.json`（5528 条，含 word/sentence/definition）；STATUS 必须写清路径与计数判断
- 另找原 `netem_full_list.json`（eng-echo 下）比对差异，**找不到或不一致也不阻塞**，记 STATUS
- 正式数据（工程内已有，只读取并入）：考研大纲词、MBA 词库与场景句、数学/逻辑题、中译英句库（`inputs/mba/`、既有 content 等）

## 授权例外（写死）
- 浩洋自购、**仅个人自用**；license=`purchased-personal-use`；只放 Access 锁后的站
- **不得公开发布、不得 push 任何公共仓**、不进外发 zip；仅限 materials_purchased/ 与已授权正式数据

## 本阶段只做（全量，不做视觉重设计）
**A 词库全量**：红宝书各分册+2200+超纲等 practice/wordlist 全表；并入大纲 5528 与 MBA 词；按小写词头去重，`sources[]` 记书名/分册/页；产出全量 JSON + 计数统计（解析率、重复合并数、缺字段、各源条数）
**B 漫画场景页全量**：补充词等漫画页尽量全切（webp 宽≤1080、单张≤300KB）；页=场景；点词弹卡可入 FSRS；做不完记 gap 页码
**C 题库全量**：历年真题英一/英二可复制版全进 bank；**2025 OCR 能做就做，做不完记 gap 条数**（扫描卷不强求 100%）
**D 正式数据并入**：MBA 词/场景句、数学逻辑题、中译英句库；去重并源记条数；schema 扩展只增不破
**E 逻辑修复（必做，非视觉）**：词卡/选择题**作答前不露**中文释义与底部释义浮层；题面/选项区**不得出现正确选项原文**；选完/判分后再显示。截图≥2 张证明「作答前不露答案」
- 资料缺失/解析失败 → 记事实继续其余轨，不停工等浩洋

## 产物 / 门
- `STATUS_ECHO_MERGE_S4b.md`（中文 UTF-8）：各源条数、去重后条数、gap 清单、大纲路径判断、授权引用含 `purchased-personal-use`、已知问题分事实/假设/待验证、末尾「BRIEF 三栏建议」
- `EXIT_ECHO_MERGE_S4b.flag`：首行 `S4b PASS` 或 `S4b FAIL`；逐门证据路径（词库全量、漫画、题库、正式数据并入、逻辑修复截图、单测、外链、原件不进dist、SHA、计数JSON）
- 本地可开 `dist/ECHO_MERGE_S4b_v0.1.html` 和/或 `dist/site/`；外链 0（SVG xmlns 除外）；原件 PDF/xlsx 不进 dist
- 单测 `node --test 'tests/**/*.test.mjs'` 过；`SHA256SUMS.txt`；计数统计 JSON（如 `out/s4b_counts.json`）
- 截图：`shots/s4b_01_card_no_answer_before.png`、`shots/s4b_02_mcq_no_answer_before.png`（可多不可少；作答前状态）
- runner：`EXIT_runner_echo_S4b.flag`

## 禁止
部署 / wrangler / git commit / push / 公开链接 / 发消息；改本 BRIEF；碰 `echo_s5a_design` / AI_BOARD / `k2b_v0_2_12` 等无关目录；开 S5b；priority/fast；视觉重设计；改 `inputs/**` 与资料目录原件

## 锁 / 停止
- 锁文件名（box+PC 一致）：`RUNNING_S4b.lock`（**不要**用旧 `RUNNING.lock`，避免与已 FINISHED 的 S4 混淆）
- 有锁且进程活 → 不开第二份；90 分钟无心跳可清锁重开并记 STATUS
- 满载同档每 600s 重试不降级，最多 36 次；约 1.5h/150 调用分段，三栏建议写 STATUS 末由 Jarvis 回写
- hop=1；超过 3 层不派

## 当前一步 / 下一步 / 软注
- 当前：按 Jarvis 01:22 立刻开 S4b；大纲认 kaoyan-outline.json（5528）
- 下一步：S4b PASS → 报 Jarvis；S5b 仍等浩洋确认 S5a 图谱
- 软注：一对一报 Jarvis；同机 k2b_v0_2_12 勿杀勿改；资料只读
