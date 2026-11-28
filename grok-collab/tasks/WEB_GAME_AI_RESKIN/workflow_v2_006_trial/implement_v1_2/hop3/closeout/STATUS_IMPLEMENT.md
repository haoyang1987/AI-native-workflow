# 006「裂巷救援」IMPLEMENT 第三趟

本趟复用了工作目录中已有的垂直切片，按冻结技术说明 v1.2 重跑取证。新 `EXIT_IMPLEMENT.json` 交 runner 校验后由 Jarvis 核收。当前无未结 ASK。交付范围为本机工程验证和内部证据。

## 会话与依据

- 公司 PC BJQJPC-0853，工作区 `C:\Users\Administrator\codex-runs\006_workflow_v2_impl_v1_2`。本趟新会话 `01a221c5-9595-71e1-b190-5009f74b976e`，`hop=3`。`HEADER_IMPLEMENT.json` 记载 `gpt-6.2-sol / max / default`、`workspace-write`，北京时间 18:48:49 起至 20:18:49。
- 冻结登记、技术说明 v1.2、创意方案、CONFIG 快照和 37 键规范化子集均已复算，SHA256 与登记一致。上一趟 BRIEF 与历史 EXIT 已核对原字节。v1.0 / v1.1 备份仅作版本对照。
- 本趟修改限于 `tools/verify.mjs` 和 `tools/local-chromium.mjs`。运行 `node tools/verify.mjs evidence/hop3` 重取证，工作目录内保留独立 Chrome 数据目录和既有缓存。浏览器沿用原 Playwright 的本机 Chromium 启动模式（Chromium 进程参数 `--no-sandbox`），本趟 Codex 仍按 HEADER 的 `workspace-write` 运行。实际取证为无头 Chrome 158 和 RTX 3060 的 WebGL 渲染。

## 本趟实测

- **首屏与动作。** 活动正交相机实测 43°，正交跨度 10.8 × 19.2 m，目标 `(0, 0, 2.4)`。中立输入从 tick 0 至 180 采集 181 个实际画面姿态。首帧、抬手帧和成片抽帧中均能同框辨认 0 级仓棚、带砖图案的升棚整盘、带「10 金币」的投币整盘和英雄。门洞内可辨 A-front 实砖与崩边、左侧首屏骷髅上身晃动、右侧待救者挥手。活动相机中挥手横移约 30 px、立向约 20 px，骷髅头横移约 20 px。见 `evidence/hop3/opening/summary.json`、`opening/measurements.json`、`opening/tick-000.png`、`opening/tick-036.png`。
- **空间校核。** 牌楼可见实体最北到 Z=−0.250 m，与投砖整盘同 X 的低位实体最南到 Z=+0.330 m。仓棚北缘与盘南缘相隔 0.10 m，棚东沿与盘西缘相隔 0.05 m。南墙对升棚整盘、投币整盘和棚占地的最低回投余量依次为 3.0925 m、0.5281 m 和 15.21 mm。骷髅与待救者全身动画最南端分别为 Z=−0.747、−0.742 m，碰撞体最南端均为 Z=−0.805 m。指尖校核光线最低梁下余量为 11.51 mm，裂口上缘下方 2 mm 的试射线余量为 5.87 mm。见 `evidence/hop3/opening/measurements.json`、`geometry.json`、`contacts.jsonl`。
- **实际运行与碰撞。** 常规入口启动，运行时使用 Three.js 与 Rapier 0.19.3。坏 CONFIG SHA 和缺少 `LEVEL_LAYOUT` 的负例均停在装载。固定步为 1/60，累积欠步、失焦暂停和同入口定位均已复验。Rapier 对实物裂口两面、边角与各形体做 1,080 次扫掠，均被实砖或细筋挡在墙面原位。脚步撞柱停止，击破后满载英雄、满档铁球及链节实际过门。两种整盘分别走过两次均无交易，停稳后按账结算，狭缝扩径被拒时币余额保持 14。见 `evidence/hop3/validation.json`、`geometry.json`、`contacts.jsonl`、`live/runtime.json`。
- **三次录入与对照。** 演示在 tick 10,642 接到实际方向键并就地切到手动输入。三次运行复用同一份 10,665 tick 轨迹和玩法 SHA。逐 tick 摘要、玩法事件、结算均一致，换皮 SHA 有变化。终局破墙 12 段、清怪 6、归营 3 人、球 3 档、仓棚 2 级。金币 36 枚中消耗 22、余额 14，砖 36 块中消耗 20、入架 16。见 `evidence/hop3/input.jsonl`、`comparison.json` 及 `live/`、`replay/`、`reskin/`。
- **本地短片与校验。** `review.mp4` 实流为 H.264 MP4、1080×1920、30 fps、方形像素、90 帧。已从成片抽查第 0、45、89 帧，画面仅有局内场景、计数与盘面信息。探测与抽帧位于 `evidence/hop3/video_probe.json` 和 `review-frames/`。`evidence/hop3/sha256.json` 记录并复算 81 项输入、构建、依赖和产物 SHA。

## 采样观察

破墙后第 36 tick 仍在地面的 22 块砖中，`C-right/brick/1` 横移 0.138 m，低于 0.15 m 目标，其余 21 块落在 0.15–0.45 m。链有效约束长实测 2.16 m，轨迹中最大端距 2.1604 m，单关节最大采样偏差约 85.0 mm，出现在升球 tick 5,652。原始样本见 `evidence/hop3/geometry.json`。本趟保留这些采样结果供交接。
