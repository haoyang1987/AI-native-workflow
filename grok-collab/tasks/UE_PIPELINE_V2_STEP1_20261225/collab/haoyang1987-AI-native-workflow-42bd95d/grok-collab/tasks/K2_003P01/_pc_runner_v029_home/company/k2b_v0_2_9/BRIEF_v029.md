# K2_003P01 K2B v0.2.9 BRIEF·只改 shots 05c 取帧条件；Codex 本阶段唯一任务说明；≤8KB
> 写于 2026-11-04 08:59（Asia/Shanghai），Web 岗，按 Jarvis 拍板开；档 gpt-6.1-sol / max / default（禁 priority、不升 astra）。
> 本会话只读三份：`RULES_AGENTS_s6.md`、`RULES_K2.md`、本 BRIEF（均在 `C:\Users\Administrator\k2b_v0_2_9\`）。不读 TASK 历史、不读旧 BRIEF。
> 背景：v0.2.8 EXIT FAIL（缺 K2B028_05c_wolf_flee.png）。根因把「meatRecovered 后 0.08s」与「已离桌≥0.55 + fleeAway + 单狼」同时硬交。本版只改 05c 条件，不开同 BRIEF 第三撞。

## 1. 目标一句话
只改截图脚本的 **05c 取帧条件**：创意可读用 **OR**——肉在狼↔桌之间 **或** 已落桌可读；**且** 狼明显背离桌边（fleeAway 或离桌可见位移）。**不要**再要求 justLanded≤0.08s 与离桌≥0.55 **同时**成立。05c 等待提到 **12–15 游戏分钟**。CONFIG/src/断言冻；CTA 只记 gap 不调数。

## 2. 当前版本与锁
- 工程：`C:\Users\Administrator\playable_k2\k2b_v0_2_9\`（Web 自 k2b_v0_2_7 robocopy；src 未改；构建脚本只把版本串/输出名改为 v0.2.9）。
- 底座包 v0.2.7 SHA：`562CB19E3B10EBCA97E5AD587F2BC9F12DD5BB9951165046696B0D5A4D6B8072`（不覆盖 v0.2.7/v0.2.8）。
- 产物：`dist\K2_003P01_K2B_v0.2.9.html`（`npm test` 构建）。
- CONFIG 锁：`src\config.ts` SHA `1C83BC65C1CFF0C0F12242ED44A93BD0848D9C499A4B04C449B50DF524D582AA`。
- 本版 `src\**` 全部锁定（看门狗按 SHA 核）。

## 3. 冻结与禁改（违反 = runner FAIL）
- **不改显示**：`src\**` 一字不改。
- **不动 CONFIG**：config.ts SHA 必须仍为 1C83BC65…。
- **断言不放宽**：`tools_k2b_v029\acc_v029.mjs` 与 `acc_v029_base.mjs` 锁定。先读 `acc_v029.mjs` 里 05c 判定原文，取帧必须仍过这些断言，**只改取帧时机/等待条件**让画面更可读，不改断言。
- 禁改：`tools\*`、`tools_k2b_v029\cfg_*.ts`、`refs_*\*`、runner 目录全部文件、所有旧包旧工程（含整个 k2b_v0_2_7 / k2b_v0_2_8）。
- 只写：`tools_k2b_v029\shots_v029.mjs`、`PROGRESS_v029.md`、`STATUS_K2_003P01_K2B_v0.2.9.md`、`shots_v0_2_9\`（冒烟输出）。不安装、不上传/发布、不发消息、不杀非本会话进程；不读 runner 日志与 >1MB 文件全文。

## 4. 本阶段要做（只改 05c 取帧条件）
- 改 `tools_k2b_v029\shots_v029.mjs`（已从 v027 版复制并改好路径/前缀 K2B029_）。05a/05b 尽量保持；若必须动只为对齐时间轴，STATUS 写明。
- **05c 创意可读条件（自然运行帧）**：
  1. 飞肉已离开狼嘴（非叠在狼头顶/同点抬高 y）；
  2. 肉块在狼↔桌之间 **或** 已落桌可读（OR，不要同时硬交刚落桌≤0.08s 与离桌≥0.55）；
  3. **且** 狼明显背离/离开桌边（fleeAway 或离桌可见位移，相对 05b 有可见位移）。
- 05c 等待上限提到 **12–15 游戏分钟**（自然局多等几次驱赶）；仍取不到照实失败。
- 技术上仍须过 acc 原断言；可在更宽自然窗口取帧，只要断言仍过。
- **必须自然运行取帧**：轮询 state，条件满足再截。允许已用低速 `debug.setTimeScale`（下调至 .05）。禁止写 state、生删藏狼/肉、手动触发事件、grantCash、改相机摆拍。
- shots_log.json 字段沿用；05c 额外记第几次驱赶、等待游戏秒、相对桌边/05b 位移若可取、选用的 OR 分支。
- 允许**一次**≤3 分钟冒烟（可只到 05c）；不得 wait/sleep 轮询长流程，不得跑 bot。

## 5. 你不做的（runner 在你退出后自动跑）
npm test 构建、截图完整流程、acc_base 与 acc_new（锁定版）、bot（PC 1×、PAR=1 两线各 5 局 + v0.2.4 对照）、CTA 归因、门禁、box_sync zip、EXIT flag。

## 6. 收尾（会话约 90 分钟或约 150 次调用）
- 断点：`PROGRESS_v029.md` 存在就续；每步追加一行；完成写 `ALL_DONE <时间 Asia/Shanghai>`。
- 写 `STATUS_K2_003P01_K2B_v0.2.9.md`（UTF-8 简体中文）：config SHA 写全；只改了 shots 哪几处；05c 新 OR 条件与等待上限与为何自然帧；冒烟结果（事实/未验证分开）。CTA 留空给 runner。不写假 PASS。
- 不要 box_sync、不写 zip。

## 7. 仍生效的口径
- 只修 05c 取帧可读；不碰 CTA 数值；不开 priority、不降级、不升 astra。
- 档位 gpt-6.1-sol / max / default，满载同档 600s 重试 ≤36。
- EXIT FAIL → 停等拍，不第三撞同 BRIEF。
