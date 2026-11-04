# K2_003P01_K2B v0.2.3 状态

包：`dist\K2_003P01_K2B_v0.2.3.html`

- 包 SHA256：`66CECCC82E10D035938D843DB742731CCBBEFAC0D7B983FE8B991956103ECFD9`
- 包字节数：`915741`（≤ 2,000,000）
- CONFIG SHA256：`1C83BC65C1CFF0C0F12242ED44A93BD0848D9C499A4B04C449B50DF524D582AA`
- 版本串：`K2_003P01_K2B v0.2.3`

本轮只改显示层，未改价格、坐标、波次、护店半径、支付节奏或其他逻辑。`src\config.ts` 保持锁定 SHA；`npm test` PASS，锁定 `tools_k2b_v023\acc_v023_base.mjs` 最终结果为 41/41 PASS，包含 CONFIG、payDwell、旧包 SHA、D2 顺序和 CTA 可点击检查。

显示层改动：

- `src\v12\thief.ts`：狼保留灰白低模、英雄体型级比例和红色 `!`；叼肉保持 `1.3x`，将嘴位抬高并前移，肉改为亮红并加白骨小件，减少与售卖桌肉堆的遮挡。
- `src\v12\scene.ts`：护店组保留犬与篝火，买后新增半透明暖橙覆盖圈并保留橙色边环；购买状态仍由已有 `level > 0` 显示切换驱动。
- `src\v12\upgrade_view.ts`：沿用犬头 vs 刀两贴图标和价格绘制；本轮未改 CONFIG 数值。

证据：

- `shots_v0_2_3\acc_v023.json`：18/18 PASS，覆盖狼视觉源断言、护店买后犬/火/暖圈、两贴图标与价格，以及指定截图和日志字段。
- `shots_v0_2_3\acc_v023_base.json`：41/41 PASS。
- `shots_v0_2_3\K2B023_01a_steal_enter.png`、`K2B023_01b_steal_bite.png`、`K2B023_01c_steal_escape.png`：真实流程狼进→叼→逃三连拍；叼帧记录 `carry=1` 与 `wolfBite` 事件。
- `shots_v0_2_3\K2B023_02_guard_bought.png`：已买护店后的犬、篝火和暖橙圈。
- `shots_v0_2_3\K2B023_02_cook_bought.png`、`K2B023_02_guard_vs_cook.png`：买提速同构图及守/做对照。
- `shots_v0_2_3\K2B023_03_choice_two_pads.png`：两贴同帧，犬头/刀图标与 `$150` 可读。
- `shots_v0_2_3\K2B023_04_d2_lit.png`、`shots_v0_2_3\shots_log.json`：D2 真实流程截图与事件日志。

Bot：本轮没有逻辑路径改动，`shots_v0_2_3\bot_v023.json` 使用 reuse 标记，沿用 `refs_v0_2_3\bot_box_v022_table.md` 的 v0.2.2 box 10/10；未重跑锁定 bot。

GAP：CTA 平均约 196 秒，高于约 150 秒目标。本轮按任务书不改 CONFIG 数值，CTA 慢只记录为 gap，不作为显示层失败。

边界与假设：截图脚本只使用 `debug.moveTo`、`debug.setTimeScale`、`debug.state`、`debug.stop`，未调用 `grantCash`、未写 state；`acc_v023_base.mjs` 的锁定自带 grant 仅用于其支付门槛测试。未创建 `box_sync` 或 zip，未触碰旧包、锁定脚本和其他进程。
