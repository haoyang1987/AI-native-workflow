# ECHO_MERGE_S1 状态

时间（Asia/Shanghai）：2026-11-04
阶段：S1a 实现
执行机：Haoyang / Win11（runner 工作目录 `C:\\Users\\Admin\\Documents\\Codex\\echo_merge`）
会话 id：`01a1a1c7-c525-71a0-bce6-61899915aed5`
HEADER：`HEADER S1a model=gpt-6-astra reasoning_effort=max tier=default 2026-11-03T22:20:00+08:00`

## 结论表

| 门 | 结果 | 证据路径 |
|---|---|---|
| A1 统一调度 | PASS | `src/core/scheduler.mjs`；`tests/scheduler.test.mjs` |
| A2 schema v2 与题库校验 | PASS | `schema/content-bank.v2.schema.json`；`src/core/bank.mjs`；`content/bank.v2.json` |
| A3 题库迁移/校验与旧数据迁移 | PASS | `scripts/migrate_bank.mjs`；`scripts/validate_bank.mjs`；`src/core/migrate.mjs`；`tests/bank.test.mjs`、`tests/migrate.test.mjs` |
| A4 统一队列/存储/统计/导入导出 | PASS | `src/core/queue.mjs`；`src/core/storage.mjs`；`tests/queue_storage.test.mjs` |
| A5 站点骨架 | PASS | `src/app/index.html`；`src/app/app.mjs`；`src/app/views/render.mjs`；`src/app/styles.css` |
| A6 单测 | PASS | `runner/logs/s1a.node-test.log`（11 tests，11 pass，0 fail） |
| 输入 SHA 复核 | PASS | `runner/INPUTS_SHA256SUMS.txt`（本轮只读复核） |
| S1b 构建/截图/断网/外链/SHA | S1b 补 | S1b 补 |

## 改动文件列表

- `src/core/scheduler.mjs`
- `src/core/bank.mjs`
- `src/core/migrate.mjs`
- `src/core/queue.mjs`
- `src/core/storage.mjs`
- `scripts/migrate_bank.mjs`
- `scripts/validate_bank.mjs`
- `schema/content-bank.v2.schema.json`（沿用，未改；作为 A2 约束文件）
- `content/bank.v2.json`
- `src/app/index.html`、`src/app/app.mjs`、`src/app/views/render.mjs`、`src/app/styles.css`、`src/app/sw.js`、`src/app/manifest.webmanifest`
- `tests/scheduler.test.mjs`、`tests/bank.test.mjs`、`tests/migrate.test.mjs`、`tests/queue_storage.test.mjs`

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

题库共 8 项：MBA sample 的 3 道选择题和 v3 场景的 5 个原创词卡；题库级 `sourceUrl` 按约定写为 `urn:local:original`。

## delta.json 摘要

S1b 补：本阶段未构建、未截图、未生成 `shots/delta.json`。

## 事实/假设/待验证（C8）

- 事实：`node v24.16.0`，`node --test` 共 11 个测试全部通过；输入清单 SHA 只读复核通过。
- 事实：站点代码为零运行时依赖，统一数据键为 `echo.merge.v1`，旧键迁移为 `echo-scene-v3` 与 `mba-family-pwa-v2`。
- 假设：S1b 的静态构建会把题库、场景图和脚本路径改写为可供 `localhost` 与 `file://` 使用的产物。
- 待验证：S1b Playwright 截图、断网刷新、外链白名单扫描、单文件内联和最终 SHA。

## 未做/约束

未部署、未改账号、未上传/提交/发布、未推远程、未安装依赖、未扩充词库、未改 `inputs/**`、未运行构建和截图；`RUNNING.lock` 由 runner 持有，本会话未改动或删除。

## 审查栏（规格对照/质量，供父端填）

S1b 补：由下一会话父端依据当前 BRIEF、diff、STATUS、EXIT 和 runner 证据完成两阶段审查。
