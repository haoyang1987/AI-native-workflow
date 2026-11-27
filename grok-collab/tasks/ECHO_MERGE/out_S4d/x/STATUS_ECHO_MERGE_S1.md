# ECHO_MERGE_S1 状态

时间（Asia/Shanghai）：2026-11-04 04:46:36
阶段：S1b 自检出证
执行机：Haoyang / Win11（runner 工作目录 `C:\Users\Admin\Documents\Codex\echo_merge`）
会话 id：`01a1a267-bcdc-73d3-bce8-f05016f305d9`
HEADER：`HEADER S1b model=gpt-6.1-sol reasoning_effort=max tier=default 2026-11-04T01:14:44+08:00`

## 结论表

| 门 | 结果 | 证据路径 |
|---|---|---|
| A1 统一调度 | PASS | `src/core/scheduler.mjs`；`tests/scheduler.test.mjs` |
| A2 schema v2 与题库校验 | PASS | `schema/content-bank.v2.schema.json`；`src/core/bank.mjs`；`content/bank.v2.json` |
| A3 题库迁移/校验与旧数据迁移 | PASS | `scripts/migrate_bank.mjs`；`scripts/validate_bank.mjs`；`src/core/migrate.mjs`；`tests/bank.test.mjs`、`tests/migrate.test.mjs` |
| A4 统一队列/存储/统计/导入导出 | PASS | `src/core/queue.mjs`；`src/core/storage.mjs`；`tests/queue_storage.test.mjs` |
| A5 站点骨架 | PASS | `src/app/index.html`；`src/app/app.mjs`；`src/app/views/render.mjs`；`src/app/styles.css` |
| A6 单测 | PASS | `runner/logs/s1a.node-test.log`（11 tests，11 pass，0 fail） |
| B1 静态目录与单文件构建 | PASS | `scripts/build.mjs`；`dist/site/`；`dist/ECHO_MERGE_S1_v0.1.html`；build SHA=`012b649f07bec0562a32a72e97dd5dae5024ae1df4eecb90543b3dff2c4a7c5a` |
| B2 版本化离线缓存与本地图标 | PASS | `dist/site/sw.js`；`dist/site/manifest.webmanifest`；`dist/site/icon.svg` |
| B3 外链白名单扫描 | PASS | `scripts/scan_links.mjs`；`shots/links.json`（violations=0） |
| B4 单文件截图与答题 delta | PASS | `shots/shots.json`；`shots/01_today.png`～`shots/05_progress.png`；`shots/delta.json` |
| B5 断网刷新 | PASS | `scripts/offline_check.mjs`；`shots/offline.json` |
| B6 单测与 SHA | PASS | `runner/logs/s1b.node-test.log`（11 tests，11 pass，0 fail）；`SHA256SUMS.txt`（56 files） |

## 改动文件列表

- `scripts/build.mjs`、`scripts/scan_links.mjs`、`scripts/playwright_runtime.mjs`、`scripts/shots.mjs`、`scripts/offline_check.mjs`
- `package.json`
- `src/app/views/render.mjs`（设置页显示 build SHA）
- B1 产物：`dist/site/`、`dist/ECHO_MERGE_S1_v0.1.html`
- B4/B5 证据：`shots/`
- `runner/logs/s1b.node-test.log`、`SHA256SUMS.txt`

## 构建与离线缓存

- `dist/site/` 为可由本地静态服务提供的站点，`dist/ECHO_MERGE_S1_v0.1.html` 内联 JS/CSS/题库/场景 JSON，场景 JPG 已转 `data:image/jpeg;base64`；单文件不注册 Service Worker。
- 设置页显示 build SHA：`012b649f07bec0562a32a72e97dd5dae5024ae1df4eecb90543b3dff2c4a7c5a`。
- `sw.js` 的缓存名为 `echo-merge-s1-012b649f07bec0562a32a72e97dd5dae5024ae1df4eecb90543b3dff2c4a7c5a`，install 预缓存清单含站点全部生成文件，activate 清理旧缓存，fetch 采用缓存优先并对导航回落 `./index.html`。
- manifest 已补 `./icon.svg` 本地图标。B5 的缓存证据见 `shots/offline.json`。

## 调度选型与评分映射

统一使用内联 `ts-fsrs 5.3.1`，站点调度参数为 `generatorParameters({ enable_fuzz: true })`；单测通过 `enable_fuzz:false` 固定结果。三选一和选择题答对映射 `Rating.Good`，答错映射 `Rating.Again`，卡片字段与 Echo `FSRSCardData` 保持毫秒时间戳和 `state 0–3` 形状一致。

## schema 迁移差异表

| 旧字段/口径 | v2 字段/口径 |
|---|---|
| `questions` | `items[]`，每项补 `kind:"mcq"` |
| `answer` | `answerIndex` |
| `英语/数学/逻辑` | `english/math/logic` |
| 题库缺少元数据 | 补 `schemaVersion:"2.0"`、`bankId`、`version`、`license` |
| v3 `w/ph/pos/cn/ex/opts/x/y/zx/zy` | `kind:"vocab"` 的 `word/phonetic/pos/meaningZh/example/options/hotspot` |
| 旧词卡状态 `new/review/relearning` | FSRS `state 0/2/3`，`lastReview` → `last_review` |

题库共 8 项：MBA sample 的 3 道选择题和 v3 场景的 5 个原创词卡；题库级 `sourceUrl` 按约定为 `urn:local:original`。

## delta.json 摘要

- `shots/delta.json`：答题项 `vocab:vocab-interview-v3-01`。
- 答题前：存储为 `{schemaVersion:"1.0", cards:{}, log:[]}`；复习队列 `8 项到期`；进度 `0/8`，今日已答 `0`，累计作答 `0`，正确率 `—`。
- 答题后：新增 1 张 FSRS 卡（`state:1`、`rating:3`、`correct:true`）；复习队列 `7 项到期`；进度 `1/8`，今日已答 `1`，累计作答 `1`，正确率 `100%`。`changed=true`。

## 截图审查

使用 Playwright Chromium API（本机 Chrome executable），`viewport=390×844`、`deviceScaleFactor=3`、`isMobile=true`，目标为单文件 `file://`。已逐张肉眼核对：`01_today.png` 为今天页，`02_english_scene.png` 为求职面试场景并显示 5 个词，`03_quiz.png` 为英语三选一并显示答后反馈，`04_review.png` 显示复习队列 7 项到期，`05_progress.png` 显示进度 1/8。

## 事实/假设/待验证（C8）

- 事实：`node v24.16.0`；S1b `node --test` 为 11 tests、11 pass、0 fail；外链扫描违规数为 0；断网刷新 today/english/review 三页均通过。
- 事实：`RUNNING.lock` 由 runner 持有，本会话未改动或删除；`inputs/**` 未改动；未注册单文件 Service Worker。
- 事实：Win11 当前未提供 `python3` 命令，B5 使用脚本内置 Node `http.server` 完成同等静态服务与断网证据，详情记录在 `shots/offline.json`。
- 假设：父端抽查与浩洋实拖会沿用本轮产物路径和 SHA；若需严格复现，可直接运行 `node scripts/build.mjs`、`node scripts/shots.mjs`、`node scripts/offline_check.mjs`。
- 待验证：父端对本轮 STATUS/EXIT/证据的两阶段审查，以及后续是否进入阶段二；不影响 S1b 自检出证结论。

## 未做/约束

未部署、未改账号、未上传/提交/发布、未推远程、未扩充词库、未改 `inputs/**`、未改 `RUNNING.lock`；未做阶段二 Echo Next.js/Dexie 并入。

## 审查栏（规格对照/质量，供父端填）

- 规格对照：PASS。会话档位为 `gpt-6.1-sol max`、`tier=default`、priority 未开；B1–B6 各有本轮证据，产物路径与 BRIEF 一致，单文件与静态目录均完成。
- 质量：PASS。构建、截图、断网和外链扫描由脚本一次跑完；答题前后存储/复习/进度均有数字变化；五张截图已肉眼核对；没有把旧 `prev_` EXIT 当本轮证据。
- 新鲜证据：本轮实际回读 `runner/logs/s1b.node-test.log`、`shots/delta.json`、`shots/offline.json`、`shots/links.json`、`shots/shots.json`、`SHA256SUMS.txt`。
