# K2_003P01_K2B v0.2.9 创意静音门（2026-11-04 21:25 Asia/Shanghai）

## 结论
**不过。** 只卡 05c。05a / 05b 过。cta_slow 继续只记不挡。CONFIG `1C83BC65…` 未解冻。

看过范围：三张静音截图全看；`shots_log.json` 的 05a/05b/05c 状态；与 v0.2.7 05c 像素对比（约 5% 像素差，同病帧）；未实拖包。

包：`/workspace/playable/wos1/K2_003P01_K2B_v0.2.9.html` SHA `88314972…`，922501B。

## 条目
- #5 一眼可读：05b 吼!+红! 过；05c 飞肉回桌与狼逃开不过
- #16 实机一致性：本轮截图可当证据，不挡
- #22 情绪：驱赶反馈在 05b 可读；05c 收束不可读
- #23 看过范围：见上

## 05c 事实（shots_log）
- gameSec 472.035；`waitedGameSec=0.064`；`dropBackFlyMid=true`
- `meatRecovered=null`；两狼仍在桌角 S≈(28.2, 2.8)，`fleeAway=false`，仍 jump / 红!
- `flyingMeat` 4 块，xz 叠在狼坐标上、y≈2.35–2.45 抬高 → 看不出「回桌」水平轨迹
- 与 v0.2.7 05c 同结构（当时 waited=0.045、飞肉也叠狼 xz）

## 必改（显示层优先；CONFIG 不动）
1. **飞肉回桌可读**：回程离开狼嘴后，必须有朝柜台的**水平位移**（狼↔桌之间或已落桌）；禁止只在狼 xz 正上方抬高堆叠。
2. **狼逃开可读**：05c 取帧时狼须 `fleeAway=true`，或 xz 相对桌角 S 有一眼可见的离桌位移（不能还贴在 28.2,2.8 跳）。
3. **取帧条件**：不要再只靠 `dropBackFlyMid` 早帧（0.06s 级）；条件改为（飞肉水平离狼 **或** 已落桌）**且**（fleeAway 或离桌位移）。两狼同帧更吵，优先单狼。
4. 05a/05b 维持；cta_slow 仍 gap。

对照条：`out_v029/CREATIVE_mute_05bc_vs_v027.png`（05b | 本版05c | v0.2.7 05c）。
