# K2_003P01_K2B v0.2.8 状态

## 本阶段结论
本阶段只调整 tools_k2b_v028/shots_v028.mjs 的 05c 自然取帧时机，未改显示、CONFIG、src 或锁定断言。

## 改动
- 05c 仍轮询运行时快照后截图，没有写 state、生成/删除/隐藏狼或肉、手动触发事件、grantCash 或暂停摆拍。
- 05c 现在要求回桌肉已在锁定断言允许的 meatRecovered 后 0.08 游戏秒内，目标狼已进入 flee 且 fleeAway 为真，狼距 P.steal 桌边至少 0.55 格，并且画面仅有一只可见狼。
- 原有嘴边无肉、背离英雄、红 !、夹尾条件保留；因此取到的是肉刚落桌、狼已经离开桌边的自然帧，避开先前飞肉与狼重叠的中段帧。
- 05c 日志保留 driveAttempt、waitedGameSec、dropBackFlyMid，并新增 justLanded、wolfDistanceFromTable。05a/05b 取帧逻辑未改。

## 锁与验证
- src/config.ts SHA256：1C83BC65C1CFF0C0F12242ED44A93BD0848D9C499A4B04C449B50DF524D582AA
- node --check tools_k2b_v028/shots_v028.mjs：通过。
- 未编辑 src/**、tools_k2b_v028/acc_v028.mjs、tools_k2b_v028/acc_v028_base.mjs、tools/*、cfg_*.ts、refs_*/* 或 runner 文件。

## 冒烟与待 runner 验证
事实：已尝试一次允许的冒烟；因 dist/K2_003P01_K2B_v0.2.8.html 尚未存在，在 page.goto 阶段以 ERR_FILE_NOT_FOUND 结束，shots_v0_2_8/shots_log.json 记录 0 张截图和该错误。

未验证：npm test 构建、完整截图、acc_v028.mjs/acc_v028_base.mjs、bot、CTA 归因和门禁，交由 runner 按 BRIEF 执行。CTA 本阶段留空；没有 box_sync 或 zip。
## bot PAR=1 与 CTA 变慢归因（runner 自动追加，只报不调）

| 来源 | 机器 | PAR | guard CTA 均值(s) | cutter CTA 均值(s) | guard 驱赶耗时均值(游戏s) | cutter 驱赶耗时均值(游戏s) |
|---|---|---|---|---|---|---|
| v0.2.2 box 1x（STATUS_K2B_v0.2.2） | box | 待补（脚本默认 2） | 197.64 | 195.08 | - | - |
| v0.2.4 box 1x（STATUS_K2B_v0.2.4） | box | 3 | 212.97 | 204.81 | - | - |
| v0.2.4 对照（同脚本） | PC | 1 | 199.4 | 192.8 | 0.9 | 0.9 |
| v0.2.8 本包 | PC | 1 | 195.1 | 196.2 | 0.7 | 1.4 |

【事实】上表数字来自各 json；时间口径均为游戏秒（timeScale=1）。
【推断】v0.2.4 同包 PAR=1 两线均值 196.1s，对比 box PAR=3 的 208.9s 与 v0.2.2 的 196.4s：PAR=1 已回到 v0.2.2 水平 → 变慢主要来自 PAR=3 并发（注意 PC 与 box 机器不同，属待验证）。
【推断】v0.2.8 与 v0.2.4 同机同 PAR 差值：guard -4.3s，cutter 3.4s（显示层改动对 CTA 的影响）。
