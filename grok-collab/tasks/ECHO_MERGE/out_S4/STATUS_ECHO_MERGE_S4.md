# ECHO_MERGE S4 状态

## 结论

S4 三轨样张已完成，当前退出门均有证据：A 词库、B 漫画、C 题库、竖屏截图、单测、外链扫描、原件不进 `dist/` 和 SHA。未部署、未上传、未 push、未修改 BRIEF、`inputs/**`、资料目录或 `RUNNING.lock`。

## A 词库样张

- 样本：必考词 `Unit01-1`、基础词 `Unit01-1`、2200 核心词第 `01` 课、超纲词 `A-1`；均来自 `practice/` 配套练习 PDF 第一部分。
- 原始解析 64 条，按小写词头去重后 64 条，重复合并数 0；四组解析率均为 `1`，输出字段缺失数 0。
- 每条保留 `word`、`ipa`、`pos_cn`、`example_en`、`example_cn`、`sources[]`，并保留 schema 2.0 卡片字段、`license=purchased-personal-use`。
- 5528 交集 45 条；目录 xlsx 只作 Unit→漫画页映射，未把它当作单词来源。
- 证据：`out/s4_words_sample.json`、`out/s4_words_stats.json`、`tools/s4_words.py`。

## B 漫画场景页

- 取自自购漫画 PDF 第 6、7、8 页，共 3 页；每页分别索引 17、17、18 个词，页=场景。
- 三张 webp 均宽 1080px，体积分别约 221KB、216KB、185KB，均不超过 300KB；JSON 含 NFKC 规范化的可读词层、点词热点和 `加入 FSRS` 交互。
- `pdftotext` 原始文字层因 PDF 字体编码存在乱码，保留在 `textLayerRaw`；样张交互使用按页词表生成的规范化 `textLayer`，不把乱码当作词条来源。
- 证据：`dist/s4/comics/s4_comics.json`、`dist/s4/comics/s4_comic_page_06.webp`、`07.webp`、`08.webp`、`tools/s4_comics.py`。

## C 题库样张

- 2024、2026 × 英语一、英语二共 4 套；每套完形 20 题、阅读 Part A 20 题，共 160 题（完形 80、阅读 80）。
- 2024 英一全角文本在抽取时做 NFKC 归一；2025 英一、英二为扫描卷，本阶段按要求跳过，未 OCR，记录于 `out/s4_exam_stats.json`。
- 每套答案条数与来源分开记录；抽查题号 1、2、3、21、22，共至少 5 题，答案键来自对应答案/解析 PDF。
- 证据：`out/s4_exam_sample.json`、`out/s4_exam_stats.json`、`tools/s4_exam.py`。

## 解析失败清单

- A 词库：无 PDF 抽取失败，四组候选行均成功解析；字段缺失数 0。
- B 漫画：无切图失败，第 6、7、8 页均成功写出 webp；原始文字层乱码属于字体编码事实，已保留并改用规范化页词层，不作为词条解析失败。
- C 题库：无 2024/2026 可复制版抽取失败；2025 两份扫描卷是按阶段规则跳过，不计作解析失败。

## 5528 大纲实际用档

BRIEF 指定的 `netem_full_list.json` 在 `C:\Users\Admin\Documents\Codex\eng-echo\` 下未找到。实际使用 `C:\Users\Admin\Documents\Codex\eng-echo\echo-type\public\wordbooks\kaoyan-outline.json`：文件可定位、JSON 记录数恰为 5528，记录结构含 `word`、`sentence`、`definition`，与考研大纲词表用途一致；路径、计数和交集统计均写入 `out/s4_words_stats.json`。这是本阶段的事实判断，后续如需换源由 Jarvis 决定。

## 资料授权例外

本阶段只使用浩洋自购、仅个人自用的资料，内容 schema 的 `license` 明确写为 `purchased-personal-use`。依据 BRIEF 固定授权：「我买了考研英语的真题和红宝书单词漫画等资料」「都做吧」；仅限 `materials_purchased/`，不公开发布、不 push 公共仓、不进入外发 zip。

## 验证结果

- 单文件：`dist/ECHO_MERGE_S4_v0.1.html` 可本地打开，外链扫描 0；漫画切图和抽取 JSON 在 `dist/`，未复制 PDF、xlsx、zip 原件。
- 截图：已逐张打开核对 `shots/s4_01_word_sources.png`（词卡来源标签）、`shots/s4_02_comic_scene.png`（漫画场景与点词弹卡）、`shots/s4_03_exam_mcq.png`（真题作答与“判分：正确”）。
- 单测：`node --test 'tests/**/*.test.mjs'`，17/17 通过。
- 截图运行时：`shots/s4_shots.json` 报告 `passed=true`，`pageErrors=[]`。
- 外链与原件门：`shots/s4_links.json`、`shots/s4_dist_material_check.json` 均为 `passed=true`。
- 生成脚本：`scripts/generate_s4_data.mjs` 负责一次性抽取与压缩，`scripts/build_s4.mjs` 生成单文件；`tools/s4_*.py` 按任务要求保留并同步字段约束。当前 shell 未暴露 `python`/`py` 命令，因此本轮实际执行的是等价 Node 生成脚本，未安装外部依赖。

## 已知问题

### 事实

- 2025 英一、英二卷为扫描图，未 OCR；不在本阶段样张题库内。
- 漫画 PDF 的 `pdftotext` 原始层存在字体编码乱码；规范化词层来自同页可见词索引，原 PDF 未复制到 `dist/`。
- 5528 大纲实际文件不是资料目录原件，来源路径和判断依据已单独记录。

### 假设

- `kaoyan-outline.json` 的 5528 条记录就是 BRIEF 所称 5528 大纲；依据是记录数和字段结构吻合，仍留给 Jarvis 抽查。
- 漫画热点是样张级交互坐标，用于验证点词弹卡与 FSRS 写入，不代表后续全量词图的最终定位精度。

### 待验证

- Jarvis 抽查三张截图和样张题卡后，再决定是否扩展词库、漫画页或题库范围。
- 若后续要纳入 2025 扫描卷，需要单独授权 OCR、人工校对和来源复核流程。

## 产物索引

- 页面：`dist/ECHO_MERGE_S4_v0.1.html`
- 词库：`out/s4_words_sample.json`、`out/s4_words_stats.json`
- 漫画：`dist/s4/comics/s4_comics.json`、`dist/s4/comics/s4_comic_page_06.webp`、`07.webp`、`08.webp`
- 题库：`out/s4_exam_sample.json`、`out/s4_exam_stats.json`
- 截图：`shots/s4_01_word_sources.png`、`shots/s4_02_comic_scene.png`、`shots/s4_03_exam_mcq.png`
- 检查：`shots/s4_shots.json`、`shots/s4_links.json`、`shots/s4_dist_material_check.json`、`tmp_s4/node_test_final.log`
- 脚本与单测：`scripts/generate_s4_data.mjs`、`scripts/build_s4.mjs`、`scripts/shots_s4.mjs`、`tools/s4_*.py`、`tests/s4_content.test.mjs`
- 哈希：`SHA256SUMS.txt`

## BRIEF 三栏建议

- 当前一步：S4 三轨样张已生成，三张截图已逐张核对，单测、外链、原件不进 `dist/` 和 SHA 均已自检。
- 下一步：由 Jarvis 抽查三轨样张与 `kaoyan-outline.json` 判断，再决定是否授权扩展；本阶段不启动 S5。
- 软注：继续保持资料目录只读，不回写 BRIEF，不部署、不公开、不上传、不 push。
