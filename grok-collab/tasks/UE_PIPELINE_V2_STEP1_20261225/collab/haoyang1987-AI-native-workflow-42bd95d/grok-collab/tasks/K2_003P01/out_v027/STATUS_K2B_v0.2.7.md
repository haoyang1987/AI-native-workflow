# K2_003P01 K2B v0.2.7 状态

## 本阶段结果

本阶段只调整了 `tools_k2b_v027/shots_v027.mjs` 的 05c 取帧时机。05a、05b 取帧逻辑保持原样；未修改 `src/`、CONFIG、断言、bot 或其他锁定文件。

05c 在 05b 的 `wolfShooed` 事件后使用允许的低速 `debug.setTimeScale(.05)`，持续轮询自然运行中的候选帧。候选帧必须同时满足：狼嘴无肉、狼背离英雄（`heroToWolfDot > 0`）、回桌肉在空中或刚落桌、红 `!` 与夹尾保留，并且 `visibleWolfCount === 1` 或满足与 `acc_v027.mjs` 相同的 `dropBackFlyMid` 条件：目标狼 `state === 'shoo'`、`meatReturning === true`、当前帧距该帧最新 `wolfShooed` 事件为 `0.10` 至 `0.25` 游戏秒。命中后记录 `driveAttempt`、`waitedGameSec` 和 `dropBackFlyMid`，未命中则继续自然运行到下一次驱赶，最多 5 次驱赶或 8 游戏分钟，失败时照实报错。

## 锁定项

- `src/` 未修改。
- `src/config.ts` SHA256：`1C83BC65C1CFF0C0F12242ED44A93BD0848D9C499A4B04C449B50DF524D582AA`。
- `tools_k2b_v027/acc_v027.mjs`、`tools_k2b_v027/acc_v027_base.mjs`、`tools_k2b_v027/cfg_*.ts` 未修改。

## 已完成验证

- `node --check tools_k2b_v027/shots_v027.mjs`：通过。
- `src/config.ts` SHA256：与任务锁定值一致。
- 静态核对：05c 使用自然轮询，`dropBackFlyMid` 使用候选帧中的最新 `wolfShooed` 时间，并保留原有嘴无肉、背离英雄、飞行/刚落桌肉、红 `!`、夹尾条件及驱赶重试记录。
- 未加入状态写入、生成/移除/隐藏狼或肉、手动触发事件、`grantCash` 或改变相机来藏狼的逻辑。

## 尚未验证

当前工程没有 `dist/K2_003P01_K2B_v0.2.7.html`，因此本会话未执行冒烟运行，也未执行构建、完整截图流程、`acc_v027`、bot 或 runner 门禁。这些项目由退出后的 runner 按 BRIEF 继续完成；未把未执行项目记为 PASS。

## CTA

由 runner 按既定流程填写 CTA 归因与最终门禁结果。

## bot PAR=1 与 CTA 变慢归因（runner 自动追加，只报不调）

| 来源 | 机器 | PAR | guard CTA 均值(s) | cutter CTA 均值(s) | guard 驱赶耗时均值(游戏s) | cutter 驱赶耗时均值(游戏s) |
|---|---|---|---|---|---|---|
| v0.2.2 box 1x（STATUS_K2B_v0.2.2） | box | 待补（脚本默认 2） | 197.64 | 195.08 | - | - |
| v0.2.4 box 1x（STATUS_K2B_v0.2.4） | box | 3 | 212.97 | 204.81 | - | - |
| v0.2.4 对照（同脚本） | PC | 1 | 195.8 | 196.6 | 1.2 | 1.2 |
| v0.2.7 本包 | PC | 1 | 195.9 | 198.3 | 0.9 | 1.3 |

【事实】上表数字来自各 json；时间口径均为游戏秒（timeScale=1）。
【推断】v0.2.4 同包 PAR=1 两线均值 196.2s，对比 box PAR=3 的 208.9s 与 v0.2.2 的 196.4s：PAR=1 已回到 v0.2.2 水平 → 变慢主要来自 PAR=3 并发（注意 PC 与 box 机器不同，属待验证）。
【推断】v0.2.7 与 v0.2.4 同机同 PAR 差值：guard 0.1s，cutter 1.7s（显示层改动对 CTA 的影响）。

## 硬门收口（runner，2026-11-04 05:55 Asia/Shanghai）

- EXIT：`EXIT DONE gaps=cta_slow_gt180s(see cta_attrib_k2b027.md; numbers not tuned)`
- 硬门 PASS：shots / acc_base 41/41 / acc_new 33/33 / bot_v027_par1 / bot_ctrl_v024_par1
- CTA_SPEED：仅记 **gap**（avg>180s），不 FAIL、本轮未调数
- dist SHA256：`562CB19E3B10EBCA97E5AD587F2BC9F12DD5BB9951165046696B0D5A4D6B8072`（922,501 B）
- CONFIG 锁（未改）：`1C83BC65C1CFF0C0F12242ED44A93BD0848D9C499A4B04C449B50DF524D582AA`
- 归因表：`/workspace/playable/k2b_v0_2_7/shots_K2B_v0.2.7/cta_attrib_k2b027.md`（及 zip 内同名）
- box 可开包：`/workspace/playable/k2b_v0_2_7/K2_003P01_K2B_v0.2.7.html`
- zip：`/workspace/tasks/K2_003P01/out_v027/xfer_k2b027.zip` SHA256 `3D2C5E0A01C0861834A18744C2A5A4EA359FFCA1F1A8FA61AF9710614AEE5654`

## Jarvis 拍（2026-11-04 ~06:11）

接受 EXIT DONE+gap；**不解冻 CONFIG、不开 CTA 调参轮、不升档不开 priority**。依据：硬门均过；05c 已修住；CTA 相对 v0.2.4 同机 PAR=1 几乎持平（+0.1/+1.7s），属已知慢、不挡门。调 CTA 数值须解冻 CONFIG→要浩洋批，本轮不做。

Web：静音一对一交创意；创意过后再报 Jarvis 发卡实拖。
