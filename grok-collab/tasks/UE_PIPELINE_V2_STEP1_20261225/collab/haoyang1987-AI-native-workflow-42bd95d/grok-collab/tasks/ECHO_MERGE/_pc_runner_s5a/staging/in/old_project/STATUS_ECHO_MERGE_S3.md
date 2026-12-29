# ECHO_MERGE_S3 状态

时间（Asia/Shanghai）：2026-11-04 06:33
阶段：S3「精读阅读理解最小样张」
执行机：Haoyang / Win11；runner 新会话 `01a1a378-97f0-7650-ad0c-f22ce1e558d1`；`model=gpt-6-astra reasoning_effort=max tier=default`，未开 priority/fast，未 resume。

## 交付结论

S3 本地自证完成，候选交付包为：

- 单文件：`dist/ECHO_MERGE_S3_v0.1.html`（可直接用本地浏览器打开）
- 静态站：`dist/site/`，构建 SHA：`ded2789397016ea171a2c757787f418bddd7f2ade861da715b8dadc9da249b4b`
- 截图：`shots/s3_01_passage.png`、`shots/s3_02_sidebar.png`、`shots/s3_03_questions.png`、`shots/s3_04_progress.png`
- 截图证据：`shots/s3_shots.json`、`shots/s3_delta.json`
- 哈希清单：`SHA256SUMS.txt`

## 篇数、题量与内容字段

| 项目 | 数量 / 结果 | 证据 |
|---|---:|---|
| 精读篇数 | 1 篇 | `content/readings.s3.json` |
| 精读篇名 | *A Small Habit, a Wider View*；3 段英文短文 | `content/readings.s3.json`、`shots/s3_01_passage.png` |
| 重点词 | 4 个：`deliberate`、`sustainable`、`manageable`、`abandon` | `content/readings.s3.json`、`shots/s3_02_sidebar.png` |
| 语法考点 | 2 个：`Instead of + doing`、`not ...; yet ...` | `content/readings.s3.json`、`shots/s3_02_sidebar.png` |
| 可套用句式 | 3 个：`leave room for real life`、`keep ... sustainable`、`return with attention` | `content/readings.s3.json`、`shots/s3_02_sidebar.png` |
| 文后理解题 | 2 道选择题；本轮自动化答对第 1 题 | `content/readings.s3.json`、`shots/s3_03_questions.png` |
| 精读 FSRS 卡片 | 9 张：4 个词 + 3 个句式 + 2 道理解题；schema `2.0` 内容字段已填实 | `shots/s3_delta.json`、本地 `echo.merge.v1` 存储证据 |

## 每篇 source 与 license

| 篇目 | source | license / 处理 |
|---|---|---|
| *A Small Habit, a Wider View* | `Echo Merge S3 原创英文短文改写`；定位 `content/readings.s3.json`；`source.type=original` | `CC0-1.0；个人非商用`；原创改写，无外部正文链接 |

## 验收门

| 门名 | 结果 | 证据 |
|---|---|---|
| 精读篇数 | PASS | `content/readings.s3.json` 1 篇、3 段；`shots/s3_shots.json` |
| 侧栏词 / 语法 / 句式 | PASS | 4 / 2 / 3；`shots/s3_02_sidebar.png` |
| 理解题 | PASS | 2 题、8 个选项、反馈可见；`shots/s3_03_questions.png` |
| ts-fsrs | PASS | 9 张 `reading:*` 卡片，答题 1 条日志；`shots/s3_delta.json` |
| 发音无外链 | PASS | 点读按钮调用 `speechSynthesis` 1 次；`src/app/app.mjs`、`shots/s3_shots.json`；`shots/links.json` `violations=0` |
| 截图 | PASS | 4 张竖屏图；Playwright Chromium，390×844、deviceScaleFactor=3；`s3_02_sidebar.png` 为侧栏元素长图 |
| 单测 | PASS | `node --test 'tests/**/*.test.mjs'`：13 tests、13 pass、0 fail |
| SHA | PASS | `SHA256SUMS.txt`；S2 底座 SHA 仍为 `06047e5cd63266590547bc04e599e4a38c556d3771c0df56f9eb2ff6465762fb`；`runner/INPUTS_SHA256SUMS.txt` 全部 OK |

## 事实

- `node scripts/build_s3.mjs` 生成 S3 单文件与 `dist/site/`；`node scripts/scan_links.mjs` 通过，外链违规数为 0。
- `node scripts/offline_check.mjs` 通过，S3 service worker 缓存名为 `echo-merge-s3-ded2789397016ea171a2c757787f418bddd7f2ade861da715b8dadc9da249b4b`。
- `RUNNING.lock` 未改动、未删除；`inputs/**` 未改动；未部署、未 commit、未 push、未上传、未建账号。

## 假设

- 本机浏览器存在英文语音包时，`speechSynthesis` 点读会实际发声；本轮自动化确认的是 API 调用路径，不把声音输出当作自动化可听证据。
- 这篇材料按原创改写并标记为 CC0-1.0、个人非商用使用，作为缺少额外授权材料时的本阶段样张。

## 待验证

- Jarvis 对当前 STATUS、EXIT、SHA 与截图的两阶段抽查尚未完成。
- 若后续机器没有英文 voice，点读仍可调用 API，但实际声音由浏览器可用 voice 决定。

