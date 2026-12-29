# Echo Merge S4b 状态

日期：2026-11-05。阶段：S4b「全量资料入库 + 正式数据 + 作答前不露答案」。本文件记录本轮事实、缺口和验证证据；`BRIEF_ECHO_MERGE_S4b.md` 未修改。

## 输入与范围

- 仅使用 `runner/s4b_in/AGENTS.md` §6、`BRIEF_ECHO_MERGE_S4b.md`、`../materials_purchased/SURVEY.md` 和本轮指定资料；`inputs/**` 与 `../materials_purchased/**` 保持只读。
- 自购资料授权记录为 `purchased-personal-use`。大纲硬指定路径为 `C:\Users\Admin\Documents\Codex\eng-echo\echo-type\public\wordbooks\kaoyan-outline.json`，读取到 5528 条；作为全量去重基准并入。`netem_full_list.json` 在 `C:\Users\Admin\Documents\Codex\eng-echo` 下未找到，不阻塞本轮。
- S4 底座 `dist/ECHO_MERGE_S4_v0.1.html` 未改动；新页面为 `dist/ECHO_MERGE_S4b_v0.1.html`。未部署、未上传、未发送消息、未改 `BRIEF`、未开 S5b。

## A 词库全量

词库输出为 `out/s4b_words.json`，schema `2.0`，去重后 6983 词条；从指定大纲重叠 5327 条，新增 201 条。各配套练习 PDF 的抽取统计如下：

| 来源 | 候选行 | 有效行 | 解析率 | 缺字段行 | 源内唯一词 |
| --- | ---: | ---: | ---: | ---: | ---: |
| 必考词 Unit01-26 | 1847 | 1719 | 93.07% | 128 | 1844 |
| 基础词 Unit01-30 | 2320 | 2132 | 91.90% | 188 | 2263 |
| 简单基础词 Unit31 | 1113 | 981 | 88.14% | 132 | 1105 |
| 2200 核心词 | 1872 | 1753 | 93.64% | 119 | 1867 |
| 超纲词 A-Z | 1029 | 936 | 90.96% | 93 | 1029 |
| 补充词 1-18 | 268 | 179 | 66.79% | 89 | 254 |

缺字段行保留为 gap 统计；没有用猜测内容补齐。大纲条目作为来源字段写入，源文件路径和授权字段随词条保留。

## B 漫画全量

- 漫画 PDF 共 18 页，生成 `dist/s4b/comics/s4b_comic_page_01.webp` 至 `s4b_comic_page_18.webp`，并写入 `out/s4b_comics.json` 与 `dist/s4b/s4b_comics.json`。
- 页面使用本机 Chrome PDF viewer 逐页渲染为 WebP；每页 768×1376，文件均不超过 300KB，原始 PDF 未复制到 `dist/`。
- 文本层缓存位于 `tmp_s4b/comic_text/`，每页词点只在点击“显示释义”后揭示。

## C 题库全量

- 纳入英语一、英语二 2010–2024 与 2026 的可复制试卷，共 32 份、1280 题（每份完形 20 + 阅读 Part A 20）。输出为 `out/s4b_exams.json`，schema `2.0`。
- 答案解析后 1280 题均有可验证答案；2026 英语一、英语二的解析 PDF 均已按题号抽取，未填造答案。
- 选项 OCR 异常按原文能抽取的部分保留并在 `optionStatus=gap` 标记；没有用“选项 A/B”替代原文。解析错误和题号缺口逐份写入 `out/s4b_counts.json` 的 `exams.paperMeta[*].errors`。
- 2025 英语一、英语二资料为扫描件。本机未发现可用 OCR 引擎，未把扫描页伪装成可复制题；缺口记为 `scanGaps`。

## D 正式数据并入

正式数据合并写入 `out/s4b_formal.json`：`inputs/mba/question-bank.sample.json` 3 条、`content/bank.v2.json` 78 条、`content/readings.s3.json` 1 条、3 个场景元数据各 1 条；原始 85 条按 `id` 去重后 82 条，重复 3 条。原条目来源字段保留。

## E 逻辑修复与证据

- 新单文件页面 `dist/ECHO_MERGE_S4b_v0.1.html` 无 `http(s)` 外链；页面只嵌入本地 JSON、切图和客户端逻辑。
- 词卡作答前 `#word-card[data-state=before]` 只显示词形、发音、来源和主动揭示按钮，不渲染中文释义、中文例句或释义浮层；点击后才显示。
- 选择题作答前 `#exam-card[data-state=before]` 只显示题干与选项，不加正确选项标记、判分反馈或解析；点击选项后才显示标记和反馈。
- 截图脚本 `scripts/shots_s4b.mjs` 通过 Playwright Chromium 检查页面状态并生成：
  - `shots/s4b_01_card_no_answer_before.png`
  - `shots/s4b_02_mcq_no_answer_before.png`
  - `shots/s4b_shots.json`（`passed=true`，无 page errors）
- 已逐张查看两张截图：移动端卡片布局完整，作答前没有释义面板、选项标记或答案反馈。

## 测试与门证据

- `node --test 'tests/**/*.test.mjs'`：21 tests，21 pass，0 fail。
- `tests/s4b_content.test.mjs` 覆盖 schema、词库/题库/漫画/正式数据条数、WebP 体积和 magic bytes、无外链、作答前状态与截图报告。
- `out/s4b_counts.json` 保存本轮各源 raw/unique/gap、题库 32 份/1280 题、漫画 18 页、正式数据去重统计，以及 `netemFullList.found=false`。

## BRIEF 三栏建议

- 当前一步：S4b 已完成全量资料入库、正式数据合并、作答前防泄漏逻辑和证据门。
- 下一步：如需覆盖 2025 扫描题，先提供或启用本机 OCR，再针对 `scanGaps` 单独补录并复跑截图和测试；当前不跨入 S5b。
- 软注：继续保留 `purchased-personal-use` 来源标识；不要把 OCR 缺口或未核答案改写成已验证数据。
