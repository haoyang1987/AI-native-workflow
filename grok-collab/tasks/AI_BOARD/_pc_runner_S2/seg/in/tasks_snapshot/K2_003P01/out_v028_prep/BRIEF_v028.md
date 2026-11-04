# K2_003P01 K2B v0.2.8 BRIEF·只重采 05c；Codex 本阶段唯一任务说明；≤8KB
> 写于 2026-11-04 06:20（Asia/Shanghai），Web 岗，按创意静音不过开；档 gpt-6.1-sol / max / default（禁 priority、不升 astra）。
> 本会话只读三份：`RULES_AGENTS_s6.md`、`RULES_K2.md`、本 BRIEF（均在 `C:\Users\Administrator\k2b_v0_2_8\`）。不读 TASK 历史、不读旧 BRIEF。

## 1. 目标一句话
创意静音不过（2026-11-04）：05c「回桌肉」不可读（飞肉叠狼同点仅抬高 y）；「逃开」弱（狼仍贴桌边，相对 05b 几乎未动）。本版**只改截图脚本的 05c 取帧时机**，使自然帧同时满足：飞肉已离嘴（非叠狼头顶/同点）；肉在狼↔桌之间或刚落桌；狼明显背离/离开桌边。CONFIG/src/断言冻；CTA 只记 gap 不调数。

## 2. 当前版本与锁
- 工程：`C:\Users\Administrator\playable_k2\k2b_v0_2_8\`（Web 自 k2b_v0_2_7 robocopy；src 未改；构建脚本只把版本串/输出名改为 v0.2.8）。
- 底座包 v0.2.7 SHA：`562CB19E3B10EBCA97E5AD587F2BC9F12DD5BB9951165046696B0D5A4D6B8072`（不覆盖）。
- 产物：`dist\K2_003P01_K2B_v0.2.8.html`（`npm test` 构建）。
- CONFIG 锁：`src\config.ts` SHA `1C83BC65C1CFF0C0F12242ED44A93BD0848D9C499A4B04C449B50DF524D582AA`。
- 本版 `src\**` 全部锁定（看门狗按 SHA 核）。

## 3. 冻结与禁改（违反 = runner FAIL）
- **不改显示**：`src\**` 一字不改。
- **不动 CONFIG**：config.ts SHA 必须仍为 1C83BC65…。
- **断言不放宽**：`tools_k2b_v028\acc_v028.mjs` 与 `acc_v028_base.mjs` 锁定。先读 `acc_v028.mjs` 里 05c 判定原文，取帧必须仍过这些断言（嘴无肉、背离英雄、飞行/刚落桌肉、visibleWolfCount==1 或 dropBackFlyMid、夹尾等），**只改取帧时机**让画面更可读，不改断言。
- 禁改：`tools\*`、`tools_k2b_v028\cfg_*.ts`、`refs_*\*`、runner 目录全部文件、所有旧包旧工程（含整个 k2b_v0_2_7）。
- 只写：`tools_k2b_v028\shots_v028.mjs`、`PROGRESS_v028.md`、`STATUS_K2_003P01_K2B_v0.2.8.md`、`shots_v0_2_8\`（冒烟输出）。不安装、不上传/发布、不发消息、不杀非本会话进程；不读 runner 日志与 >1MB 文件全文。

## 4. 本阶段要做（只改 05c 取帧时机）
- 改 `tools_k2b_v028\shots_v028.mjs`（已从 v027 版复制并改好路径/前缀 K2B028_）。05a/05b 尽量保持；若必须动只为对齐时间轴，STATUS 写明。
- 05c 创意可读硬条件（同时满足，自然运行帧）：
  1. 飞肉已离开狼嘴（非叠在狼头顶/同点抬高 y）；
  2. 肉块在狼↔桌之间，或刚落桌（recoveredMeat/飞行轨迹可读）；
  3. 狼明显背离/离开桌边（相对 05b 有可见位移，不像仍在抢桌）。
- 技术上仍须过 acc 原断言；可在 dropBackFlyMid 窗口之外取「visibleWolfCount==1 + 飞行/刚落桌」的更晚帧，只要自然出现。
- **必须自然运行取帧**：轮询 state，条件满足再截。允许已用低速 `debug.setTimeScale`（下调至 .05）。禁止写 state、生删藏狼/肉、手动触发事件、grantCash、改相机摆拍。一轮未出现则继续到下次驱赶（设上限），仍取不到照实失败。
- shots_log.json 字段沿用；05c 额外记第几次驱赶、等待游戏秒、相对桌边/05b 位移若可取。
- 允许**一次**≤3 分钟冒烟（可只到 05c）；不得 wait/sleep 轮询长流程，不得跑 bot。

## 5. 你不做的（runner 在你退出后自动跑）
npm test 构建、截图完整流程、acc_base 与 acc_new（锁定版）、bot（PC 1×、PAR=1 两线各 5 局 + v0.2.4 对照）、CTA 归因、门禁、box_sync zip、EXIT flag。

## 6. 收尾（会话约 90 分钟或约 150 次调用）
- 断点：`PROGRESS_v028.md` 存在就续；每步追加一行；完成写 `ALL_DONE <时间 Asia/Shanghai>`。
- 写 `STATUS_K2_003P01_K2B_v0.2.8.md`（UTF-8 简体中文）：config SHA 写全；只改了 shots 哪几处；05c 新条件与为何自然帧；冒烟结果（事实/未验证分开）。CTA 留空给 runner。不写假 PASS。
- 不要 box_sync、不写 zip。

## 7. 仍生效的口径
- 只修静音可读；不碰 CTA 数值；不开 priority、不降级、不升 astra。
- 档位 gpt-6.1-sol / max / default，满载同档 600s 重试 ≤36。
