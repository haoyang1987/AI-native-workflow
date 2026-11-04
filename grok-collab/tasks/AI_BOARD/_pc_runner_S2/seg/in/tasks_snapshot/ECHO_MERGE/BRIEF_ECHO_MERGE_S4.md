# BRIEF · ECHO_MERGE S4「自购考研资料三轨样张」
> 写于 2026-11-04 Asia/Shanghai｜Web 起草，待 Jarvis 拍后派｜执行机：家里 PC Haoyang（machineId bf0da956-5960-4ecc-9262-e5ad29506691）｜档 gpt-6-astra max / default（**禁 priority**）｜新会话，不 resume

## 冻结 / 底座（S3 线上版）
- 线上：Worker `echo-learn` 版本 7d061bca…，learn.haoyang-lab.org（仅浩洋邮箱 Cloudflare Access）
- S3 单文件 sha256 `488a5936902c8371e955dfce868c8e75106ccd2f9ed739597b1cec1d8e3c6ae0`；site build `ded2789397016ea171a2c757787f418bddd7f2ade861da715b8dadc9da249b4b`；zip `26e9f4ff…77452f`
- 内容 schema 2.0（`content/bank.v2.json` 等）只增字段不破兼容；不改 ts-fsrs 既有卡。

## 资料（浩洋自购）落地
- 家里 PC：`C:\Users\Admin\Documents\Codex\materials_purchased\`（与 `echo_merge\` 同级）
- 来源包：box `/workspace/side-tools/eng-echo/materials_purchased_20261104.zip`（sha256 见 TASK.md S4 节；解压后核 `MANIFEST.md` 的 sha256 前 8 位）
- 子目录：wordlist/ comics/ practice/ exam_en1/ exam_en2/ plan/ _zip_extracted/；先读 `SURVEY.md`
- 5528 大纲：原 eng-echo 工程 `netem_full_list.json`（家里 PC `C:\Users\Admin\Documents\Codex\eng-echo\` 下查找；找不到记 STATUS 不停工）

## 授权例外（写死）
- 浩洋原话：「我买了考研英语的真题和红宝书单词漫画等资料」「都做吧」。
- 资料为浩洋自购、**仅个人自用**，只放 Access 锁后的站；**不得公开发布、不得 push 任何公共仓**、不进任何 zip 外发。
- 这是对 S3「只用公版/CC、禁商业真题」规则的**明确例外**，仅限本目录资料；其余来源仍按旧规则。schema `source` 填书名/分册/页码，`license`=`purchased-personal-use`。

## 本阶段只做（样张，不批量）
**A 词库**（脚本 `tools/s4_words.py`）
- 词源=practice/ 配套练习「第一部分：核心单词」表（单词｜音标｜词性释义｜例句+译）；`pdftotext -layout` 解析，跨行合并。目录 xlsx 只给 Unit→漫画页映射，**不含单词**；艾宾浩斯 xlsx 是空模板。
- 样本：必考词 Unit01-1、基础词 Unit01-1、2200 第 01 课、超纲词 A-1 各一单元 + 5528 大纲合并去重。
- 每词：`word, ipa, pos_cn, example_en, example_cn, sources[]`（`{book, unit, comic_page}`），去重按小写词头合并来源；产出 `out/s4_words_sample.json` + 统计（解析率、重复数、缺字段数）。
**B 漫画场景页**（`tools/s4_comics.py`）
- 补充词 1-18 漫画：每页 1 张竖长图、约 17–18 词/页（非一词一图），有全角文字层（NFKC）。
- 取 3–5 页切图压缩（webp，宽 ≤1080，单张 ≤300KB），页=场景；词表以 practice「补充词」同号单元为准，文字层只辅助；点词弹卡、可加入 FSRS。
**C 题库**（`tools/s4_exam.py`）
- 2024–2026 英一/英二可复制版：2024 英一为全角需 NFKC；2025 两份为扫描图 → **本阶段跳过**并记 STATUS。
- 完形 20 题 + 阅读 Part A 20 题 mcq 进 bank（kind 自定、schema 兼容），答案来自速查/答案 PDF；每年至少 1 篇阅读 + 完形样本，答案与原卷抽查 ≥5 题一致。

## 产物 / 门
- 本地 `dist/ECHO_MERGE_S4_v0.1.html` 或 `dist/site/` 可开；竖屏截图：词卡来源标签、漫画场景页、真题 mcq 作答+判分各 ≥1。
- 单测过；外链 0；资料原件不进 dist（只放切图/抽取 JSON）；SHA256SUMS。
- STATUS：`STATUS_ECHO_MERGE_S4.md`（中文 UTF-8），含三轨计数、解析失败清单、例外授权引用。
- EXIT：`EXIT_ECHO_MERGE_S4.flag` 首行 `S4 PASS|S4 FAIL`，逐门 `门=PASS 证据路径`；runner `EXIT_runner_echo_S4.flag`。

## 禁止
部署 / wrangler / push / 公开链接；扩到全量（等浩洋看样）；OCR 2025 扫描卷；改无关仓库；打断公司 PC FunPlus 任务；priority。

## 锁 / 停止
- 开跑前查 `RUNNING.lock`（box + PC `echo_merge\RUNNING.lock`），有锁进程活不开第二份；90 分钟无心跳清锁重开并记 STATUS。
- 满载同档每 600s 重试不降级；约 1.5h/150 调用分段，更新本 BRIEF 三栏。
- 资料缺失/解析失败 → 记事实继续其余轨，不停工等浩洋。

## 当前一步 / 下一步 / 软注
- 当前：BRIEF 已备，未派（等 Jarvis 拍）。
- 下一步：S4 PASS → 报 Jarvis → 浩洋看样张 → 再定批量与部署。
- 软注：一对一报 Jarvis，不刷群。
