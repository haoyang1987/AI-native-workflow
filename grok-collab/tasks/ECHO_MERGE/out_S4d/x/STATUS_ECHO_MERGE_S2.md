# ECHO_MERGE_S2 状态

时间（Asia/Shanghai）：2026-11-04
阶段：S2「可体验扩库」自检出证
执行机：Haoyang / Win11（runner 工作目录 `C:\Users\Admin\Documents\Codex\echo_merge`）
会话：`01a1a345-0533-7c31-9207-e56b99b67eed`（runner 的 `RUNNING.lock`，本轮未改动）
HEADER：`model=gpt-6-astra reasoning_effort=max tier=default`，priority/fast 未开，新会话未 resume

## 交付结论

本阶段四条并列全部完成，候选交付为 `S2 PASS`。单文件和静态站点均为本地离线资源，未部署、未上传、未推远程、未建账号。

| 门 | 结果 | 本轮证据 |
|---|---|---|
| 词库 | PASS | `content/bank.v2.json`；`content/scenes/interview_v3.json`、`study_v3.json`、`meeting_v3.json`；`shots/s2_01_vocab_scene.png`；`shots/s2_shots.json` |
| 数学 ≥20 | PASS | `content/bank.v2.json`（20 道 math）；`tests/s2_content.test.mjs`；`shots/s2_02_math.png` |
| 逻辑 ≥20 | PASS | `content/bank.v2.json`（20 道 logic，均五选一）；`tests/s2_content.test.mjs`；`shots/s2_03_logic.png` |
| 发音无外链 | PASS | `src/app/app.mjs`（`speechSynthesis`）；`src/app/views/render.mjs`（词泡/句子点读）；`shots/links.json`（violations=0）；`shots/s2_shots.json` |
| 中译英 ≥20 | PASS | `content/bank.v2.json`（20 个 `sentence` kind）；`src/app/app.mjs`（输入、判定、FSRS 写入）；`shots/s2_04_cn2en.png`；`shots/s2_delta.json` |
| 截图 | PASS | `shots/s2_01_vocab_scene.png`、`s2_02_math.png`、`s2_03_logic.png`、`s2_04_cn2en.png`、`s2_05_progress_review.png`；`shots/s2_shots.json` |
| 单测 | PASS | `runner/logs/s2.node-test.log`（11 tests，11 pass，0 fail） |
| SHA | PASS | `SHA256SUMS.txt`；`dist/site/build.sha256`；输入基线复核记录 `runner/logs/post_inputs_echo_S2.log` |

## 词量、题量与句数

`content/bank.v2.json` 为 schema `2.0`、`bankId=echo-merge-s2`、`version=0.2.0`，共 78 项：

| 类型 | 数量 | 说明 |
|---|---:|---|
| 英语选择题 | 1 | 既有 MBA sample 迁移项 |
| 数学选择题 | 20 | 1 道既有迁移项 + 19 道 S2 原创模拟题 |
| 逻辑选择题 | 20 | 1 道既有迁移项 + 19 道 S2 原创五选一模拟题 |
| 考研册词卡 | 11 | interview_v3 5 个 + study_v3 6 个 |
| MBA 册词卡 | 6 | meeting_v3 6 个 |
| 中译英句卡 | 20 | `kind="sentence"`，独立入口 `#cn2en` |

场景页共 3 个：`求职面试`（既有）、`图书馆自习`（S2 原创 SVG）、`团队会议`（S2 原创 SVG）。词泡始终显示英文、音标、中文（可带词性），点击走浏览器 `speechSynthesis`；MBA 场景也已用 Playwright 检查 6 个气泡和点读动作。

## 每包来源与许可

| 内容包 | source | license / 处理 |
|---|---|---|
| MBA sample 迁移的 3 项 | `inputs/mba/question-bank.sample.json`，经 `scripts/migrate_bank.mjs` 迁移 | 原文件逐题标 `type=original`、`license=CC0-1.0`；v2 补齐 `schemaVersion`、`kind`、`answerIndex` 等字段 |
| interview_v3 5 个词卡 | `inputs/echo/build_v3.py` | 本项目既有原创场景词卡，`source.license=原创`，仅作个人非商用 |
| S2 数学 19 项 | `scripts/generate_s2_content.mjs` | 原创，`source.type=original`，`license=CC0-1.0（原创，个人非商用）` |
| S2 逻辑 19 项 | `scripts/generate_s2_content.mjs` | 原创，`source.type=original`，`license=CC0-1.0（原创，个人非商用）` |
| S2 study/meeting 12 个词卡 | `scripts/generate_s2_content.mjs`、`content/scenes/*.svg` | 原创，`source.type=original`，`license=CC0-1.0（原创，个人非商用）` |
| S2 中译英 20 句 | `scripts/generate_s2_content.mjs` | 原创，`source.type=original`，`license=CC0-1.0（原创，个人非商用）`；未扒商业课包 |

未使用商业真题、盗版试卷、OCR 整卷或运行时 CDN。`inputs/**` 未改动。

## 构建、离线与截图

- 单文件：`dist/ECHO_MERGE_S2_v0.1.html`，当前 SHA 见 `SHA256SUMS.txt`。
- 静态站点：`dist/site/`，`dist/site/build.sha256` 当前内容为 `89069ca73056af2d25c4aef8e3590ad92d3b784f094e7612f399c59b9492dda1`。
- 构建：`npm run build`；外链扫描：`npm run scan-links`，`shots/links.json` 为 0 violations。
- 离线刷新：`npm run offline-check` 通过，Node 内置静态服务回退、Service Worker 缓存名为 `echo-merge-s2-89069ca73056af2d25c4aef8e3590ad92d3b784f094e7612f399c59b9492dda1`；`shots/offline.json`。
- 截图：Playwright Chromium，本机 Chrome，`390×844`、`deviceScaleFactor=3`、`isMobile=true`；五张图已逐张肉眼核对。

## 事实 / 假设 / 待验证

### 事实

- `node v24.16.0`；`node --test 'tests/**/*.test.mjs'` 为 11 tests、11 pass、0 fail，日志 `runner/logs/s2.node-test.log`。
- `content/bank.v2.json` 通过 `node scripts/validate_bank.mjs`，三份场景交叉引用通过；S2 内容测试覆盖词册、题量、逻辑五选一、句卡字段和 `speechSynthesis` 代码路径。
- `shots/s2_delta.json` 记录中译英答对后的 `sentence:sentence-s2-001` FSRS 卡和日志；`shots/s2_shots.json` 记录五张图、MBA 场景及字段证据。
- `runner/INPUTS_SHA256SUMS.txt` 20 项输入基线用 Node 复核全通过；`inputs/**`、`RUNNING.lock` 未改动。
- 未部署、未上传、未提交、未推远程、未建账号。

### 假设

- 本机浏览器存在英文语音包时，`speechSynthesis` 会实际发声；本轮验证了点击动作、API 调用路径和页面点读入口，未把扬声器音量当作自动化门。
- `interview_v3` 的既有原创标记和个人非商用口径沿用 S1；S2 新增数学、逻辑、词卡、句包均由本轮脚本生成并逐项写入 source/license。

### 待验证

- 父端对本轮 STATUS、EXIT、SHA 和截图的两阶段审查，以及是否开启后续 S3；不影响本轮 S2 产物自证。
- 若在没有英文系统语音包的环境运行，点读按钮仍可调用 API，但声音由浏览器可用 voice 决定。

## 审查栏（规格对照 / 质量）

- 规格对照：PASS。四条并列、门名、产物路径、档位、priority、离线、截图和单测均有本轮证据；未读 TASK 历史全文。
- 质量：PASS。构建、外链扫描、截图、离线刷新和单测均在本轮完成；五张截图已逐张肉眼核对；没有把旧 `prev_` EXIT 当本轮证据。
