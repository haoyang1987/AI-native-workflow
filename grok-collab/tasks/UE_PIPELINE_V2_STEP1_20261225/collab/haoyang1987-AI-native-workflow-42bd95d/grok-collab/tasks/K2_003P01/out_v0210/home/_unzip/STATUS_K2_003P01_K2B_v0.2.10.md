# K2_003P01_K2B v0.2.10 状态

## 版本与构建

- 版本：`K2_003P01_K2B v0.2.10`
- dist：`dist/K2_003P01_K2B_v0.2.10.html`
- 本次 dist SHA256（完整）：`BC539BCFD49598DEF5B5C56DEF31C2050AB629C3596EFAE0BDE4FDD797EE32FC`
- CONFIG SHA256（完整锁值）：`1C83BC65C1CFF0C0F12242ED44A93BD0848D9C499A4B04C449B50DF524D582AA`
- `npm test`：exit 0；构建与项目内置检查均完成。尚未把 runner 的 shots/acc/bot 结果写成最终 PASS。

## 本轮改动文件

- `src/v12/thief.ts`：`v12ThiefDropRecovered` 的回收飞肉落点改为 `V12Cfg.stations.counter_shoumaizhuo`，保留 `V12ThiefCfg.pace.dropBackFly` 时长；不改 CONFIG、咬肉/逃跑速度或玩法数值。
- `tools_k2b_v0210/shots_v0210.mjs`：只调整 05c 的取帧观测条件与等待窗口；05a/05b 行为保留。
- `dist/K2_003P01_K2B_v0.2.10.html`：由本次 `npm test` 生成。
- `STATUS_K2_003P01_K2B_v0.2.10.md`、`PROGRESS_v0210.md`：本轮交接记录。

## 05c 条件变更

05c 现在要求同时满足以下两组条件：

1. 飞肉可读：存在飞肉相对目标狼的 xz 水平位移（阈值 0.45），或最近 1.2 游戏秒内已触发 `meatRecovered`、飞肉已消失且柜台堆/桌面计数可读。
2. 狼已离开桌角：`fleeAway=true`，或目标狼相对 `P.steal` 的 xz 位移至少 0.9。

吼叫、嘴边无肉、尾巴收紧和朝英雄背离等原有可读性门仍保留。05c 的重试截止扩为 900 游戏秒（15 游戏分钟），单次自然取帧等待扩为 15 秒墙钟。`dropBackFlyMid` 仅保留为日志诊断字段，不参与通过条件。

## 事实

- v0.2.9 的静音问题只卡 05c：飞肉与狼叠在同一 xz，仅有 y 抛弧；狼仍在桌角，`fleeAway=false`。
- 根因是原回收调用把 `V12ThiefCfg.route.steal`（与狼当前 xz 相同）作为目标。
- 本轮未编辑 `src/config.ts`；核验得到 CONFIG SHA 与锁值完全一致。
- `npm test` 实际 exit 0；dist SHA 已记录，且与 v0.2.9 底座 SHA 不同。

## 假设

- `V12Cfg.stations.counter_shoumaizhuo` 是回收飞肉应落到的柜台/桌面 xz；现有 `v12Transit` 会沿该 xz 目标显示水平飞行。
- `counterPile` 或 `state.table.counter` 在落桌后可作为自然可读性证据；不写状态、不摆拍。

## 待验证

- runner 后续执行 05a/05b/05c、acc 与 bot 后，核对 05c 截图是否实际捕获到水平离狼或落桌，并且狼已经离开桌角。
- 核对单狼优先的自然流程、输出文件和其他硬门结果；本 STATUS 不代替 runner 终验。

## 已知缺口

- `cta_slow`：仅记录为 gap，本轮未调参。

## bot PAR=1 与 CTA 变慢归因（runner 自动追加，只报不调）

| 来源 | 机器 | PAR | guard CTA 均值(s) | cutter CTA 均值(s) | guard 驱赶耗时均值(游戏s) | cutter 驱赶耗时均值(游戏s) |
|---|---|---|---|---|---|---|
| v0.2.2 box 1x（STATUS_K2B_v0.2.2） | box | 待补（脚本默认 2） | 197.64 | 195.08 | - | - |
| v0.2.4 box 1x（STATUS_K2B_v0.2.4） | box | 3 | 212.97 | 204.81 | - | - |
| v0.2.4 对照 | PC | 1 | 待补（对照未跑成） | 待补 | - | - |
| v0.2.10 本包 | PC | 1 | 待补（bot 未跑成） | 待补 | - | - |

【事实】上表数字来自各 json；时间口径均为游戏秒（timeScale=1）。
【待补】缺 v0.2.4 PAR=1 对照，无法区分并发与显示时长。
