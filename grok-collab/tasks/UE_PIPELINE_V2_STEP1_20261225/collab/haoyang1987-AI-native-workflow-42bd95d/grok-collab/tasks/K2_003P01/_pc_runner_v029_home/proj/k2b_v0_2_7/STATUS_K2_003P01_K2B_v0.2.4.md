# K2_003P01_K2B v0.2.4 状态

## 包与锁定

- 输出包：`dist/K2_003P01_K2B_v0.2.4.html`
- 包 SHA256：`64D5ECCA2FC39CE1B38806F303670F9650289527C9176FF9A9704FFD9713B5CC`
- 包字节数：`921194`（不超过 2,000,000）
- `src/config.ts` SHA256：`1C83BC65C1CFF0C0F12242ED44A93BD0848D9C499A4B04C449B50DF524D582AA`
- 版本串：`K2_003P01_K2B v0.2.4`
- 外链数：`0`（`npm test` 门禁通过）
- 未改动 CONFIG、价格、坐标、波次、`shooRadius=4.0`、`speedFlee`、`dropBackFly` 和锁定脚本。

## 显示层改动

- `src/v12/thief.ts`：在原有 `v12Dist(...) <= p.shooRadius` 唯一判定分支内先触发 `heroRoar`，再沿用原 `wolfShooed`、`v12ThiefDropRecovered` 和逃跑状态；没有新增第二套半径判定。
- 显示常量留在 `thief.ts`：吼叫反馈 `0.42s`、狼后跳 `0.18s`、感叹号尾留 `0.18s`、波纹最大半径 `4.8`，未写入 CONFIG。
- 英雄显示：`heroRoarBubble`（“吼!”）和 `heroShooRipple` 扩散，`actors.ts` 对英雄根节点和斧头做短时挥手/摆动。
- 狼显示：初始隐藏 `wolfExclaim`；驱赶同帧显示红色 `!`、后跳压缩回弹、`wolfTail` 下垂贴身，并固定模型朝背离英雄的显示朝向。实际逃跑坐标路径和状态时序保持原 CONFIG 路径。
- 肉回桌：继续使用原 `dropBackFly=0.35` 和 `v12Transit`，回桌回调递减显示中的 `dropPending`，桌面堆由原计数同步恢复。

## 验证结果

- `npm test`：PASS（32/32，包含 CONFIG 精确 SHA、无外链、包大小与版本串）。
- 锁定基线：`node tools_k2b_v024\\acc_v024_base.mjs` 第二次真实流程 `41/41 PASS`；首轮仅出现一次未改动的支付门槛时序波动，重跑通过。
- 新增 acc：`shots_v0_2_4/acc_v024.json`，`25/25 PASS`，保留原 18 项并增加三连拍存在、同帧、时长/半径、夹尾/回桌等断言。
- Bot：`shots_v0_2_4/bot_v024.json` 使用任务允许的 `reuseV022Box=true`；本轮只有显示层改动，box 1× 重测待 Web。

## 截图与日志

`shots_v0_2_4/` 已生成 11 张 PNG、`shots_log.json`、`acc_v024_base.json`、`acc_v024.json`、`bot_v024.json`，日志 `errors=[]`。

- `K2B024_05a_approach.png`：`t=307.808`，英雄—叼肉狼距离 `4.45`，叼肉 `2` 块，尚无驱赶事件。
- `K2B024_05b_roar.png`：`t=308.508`，记录 `heroRoar@308.508` 与 `wolfShooed@308.508` 同帧；气泡、波纹、`!`、后跳、夹尾和背离显示均为真。截图时狼仍在移动，记录距离为 `4.898`；同帧事件来自原 `<=4.0` 判定。
- `K2B024_05c_wolf_flee.png`：`t=308.942`，记录 `meatRecovered@308.892`（两块）及狼 `fleeVisual/tailTucked`；截图距离 `6.60`，狼朝画面外逃离。该时点另一只并发狼也触发了显示反馈，日志保留了全部事件，没有把它们合并为单一事件。
- 回归截图：`K2B024_01a_steal_enter.png`、`K2B024_01b_steal_bite.png`、`K2B024_01c_steal_escape.png`、`K2B024_02_guard_bought.png`、`K2B024_02_cook_bought.png`、`K2B024_02_guard_vs_cook.png`、`K2B024_03_choice_two_pads.png`、`K2B024_04_d2_lit.png`。

## GAP 与边界

- CTA 仍约 `196s`，按任务要求只记录为 gap，未改 CONFIG。
- 【假设】Bot 复用项仅代表逻辑未改；box 1× 重测需要 Web 流程，PC 本轮未伪造满跑结果。
- 本轮已复核 CONFIG 与四个 v0.2.4 锁定入口文件哈希；没有写入 `tools/*`、`refs_v0_2_2/*`、`refs_v0_2_4/*` 或旧包；没有创建 `box_sync` 或 zip，也未调用 `grantCash`、写入 `state` 或触碰 runner/大日志。
