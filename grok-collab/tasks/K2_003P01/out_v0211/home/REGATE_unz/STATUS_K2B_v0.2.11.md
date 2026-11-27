> Jarvis 00:30 授权补抄：仅补全 dist SHA（原抄 45F0F8634505D0247FF9D25EB52C51323A7E832991DF5A0114795EF6C1CB728，末位漏抄）；值由 runner 对 dist 重算=45F0F8634505D0247FF9D25EB52C51323A7E832991DF5A0114795EF6C1CB7282（2026-11-05T00:32:19.3459724+08:00），其余字段与 STATUS.orig 一致。

# K2_003P01_K2B v0.2.11 状态

版本：`K2_003P01_K2B v0.2.11`

## 锁定结果

- `dist/K2_003P01_K2B_v0.2.11.html` SHA256：`45F0F8634505D0247FF9D25EB52C51323A7E832991DF5A0114795EF6C1CB7282`
- `src/config.ts` SHA256：`1C83BC65C1CFF0C0F12242ED44A93BD0848D9C499A4B04C449B50DF524D582AA`
- `npm test`：本阶段执行一次，退出码 `0`；构建和测试输出均与上述锁定值一致。

## 改动文件

- 直接编辑：`tools_k2b_v0211/shots_v0211.mjs`
- 新建本状态文档：`STATUS_K2_003P01_K2B_v0.2.11.md`
- 新建进度文档：`PROGRESS_v0211.md`（原文件不存在，因此以本阶段步骤建立）
- `dist/K2_003P01_K2B_v0.2.11.html` 由 `npm test` 重建，内容 SHA 未变化。
- 未编辑 `src/**`、`src/config.ts`、`tools_k2b_v0211/acc_*`、`runner/**` 和其他项目文件。

## 05c 取帧变化

脚本保持 05a、05b 流程，并在低速 `timeScale=0.05` 下以 15 ms 间隔自然轮询 05c：

1. 优先路径 `path: "dropBackFlyMid"`：目标狼必须处于 `shoo`，`display.meatReturning=true`，`wolfShooed` 后游戏时间为 `0.10–0.25` 秒；飞肉仍可见，且飞肉相对目标狼的水平距离至少 `0.45`。同时继续检查狼嘴无肉、背离英雄、红 `!` 和夹尾。
2. 兜底路径 `path: "singleLeave"`：目标狼可见、可见狼数为 `1`，目标狼相对 `CONFIG.thief.route.steal` 的实际 xz 位移至少 `0.9`，并记录 `leaveTableVisible=true`；飞肉仍可见或在 `meatRecovered` 后 `0.08` 秒内刚落桌。两条路径都只接受自然轮询到的画面，不写状态、不摆拍。

仅在 05c 轮询中提高目标狼选择优先级，优先选回程肉/`shoo` 状态，避免双狼重叠时误选；05a/05b 保持原目标选择；05c 日志会写入实际使用的 `path`。

## 事实

- 本阶段只改了 `tools_k2b_v0211/shots_v0211.mjs` 的 05c 取帧逻辑。
- `npm test` 已执行一次并退出码为 `0`。
- `dist` 和 `CONFIG` 的完整 SHA256 均保持锁定值。

## 假设

- runner 从本项目目录运行 shots 时，锁定运行时仍提供现有的 `flyingMeat`、`meatReturning` 和事件时间字段。
- `P.steal` 读取的 `CONFIG.thief.route.steal` 与 acc 的位移口径一致。

## 待验证

- runner 实际生成的 `K2B0211_05c_wolf_flee.png` 是否走 `dropBackFlyMid` 或 `singleLeave`，以及 `shots_log.json` 是否记录对应 `path`。
- runner 的 `acc_new` 05c 全部断言、单狼可见性和画面可读性；本会话未运行 shots、acc 或 bot，因此不宣称最终门通过。

## 已知 gap

- `cta_slow`：仅记录为 gap，不作为本阶段通过或失败依据。

## bot PAR=1 与 CTA 变慢归因（runner 自动追加，只报不调）

| 来源 | 机器 | PAR | guard CTA 均值(s) | cutter CTA 均值(s) | guard 驱赶耗时均值(游戏s) | cutter 驱赶耗时均值(游戏s) |
|---|---|---|---|---|---|---|
| v0.2.2 box 1x（STATUS_K2B_v0.2.2） | box | 待补（脚本默认 2） | 197.64 | 195.08 | - | - |
| v0.2.4 box 1x（STATUS_K2B_v0.2.4） | box | 3 | 212.97 | 204.81 | - | - |
| v0.2.4 对照（同脚本） | PC | 1 | 180.1 | 182.6 | 1.3 | 1.1 |
| v0.2.11 本包 | PC | 1 | 179.3 | 182.0 | 0.9 | 0.8 |

【事实】上表数字来自各 json；时间口径均为游戏秒（timeScale=1）。
【推断】v0.2.4 同包 PAR=1 两线均值 181.4s，对比 box PAR=3 的 208.9s 与 v0.2.2 的 196.4s：介于两者之间 → 并发与显示时长可能都有贡献（待验证）。
【推断】v0.2.11 与 v0.2.4 同机同 PAR 差值：guard -0.8s，cutter -0.6s（显示层改动对 CTA 的影响）。
