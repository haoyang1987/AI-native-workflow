# K2_003P01_K2B v0.2.12 状态

## 结论

本阶段已完成显示层编辑、05c 自然取帧脚本、一次 `npm test` 和交付记录。最终 `acc_v0212.mjs` 通过 33/33；不把未运行的 runner 全量项目检查写成 PASS。

## 版本与 SHA

- 版本：`K2_003P01_K2B v0.2.12`
- dist：`dist/K2_003P01_K2B_v0.2.12.html`
- dist SHA256（`Get-FileHash`）：`4DC38B9D2FF0EA7B56CDC2FB59265BA09017ADD6396CC9951ACDAF788231413E`
- CONFIG SHA256（`src/config.ts`，锁定未改）：`1C83BC65C1CFF0C0F12242ED44A93BD0848D9C499A4B04C449B50DF524D582AA`

## 实际改动文件

- `src/v12/thief.ts`
  - 新增 `wolfVisual` 显示子组，吼叫后按显示常量做转身、夹尾和向围栏外的视觉位移；逻辑狼坐标、路线、判定和 CONFIG 未改。
  - 红 `!` 在吼叫同帧保留，经过 `turnHideSec` 后隐藏。
  - 回桌肉的起点取 `wolfMouth.getWorldPosition()`；仅在嘴世界坐标不可用时走原狼位置回退分支，保留锁定源码断言命中。
  - 保留 `V12SHOO_DISPLAY`、`v12ThiefClearMeat`、`v12Transit`、`mouthMeatVisible`、`meatReturning`、`wolfExclaim`、`shooJumpUntil`、`tailTucked` 等既有断言标识。
- `tools_k2b_v0212/shots_v0212.mjs`
  - 05c 继续使用低 timeScale 自然轮询，不写状态、不暂停摆拍。
  - 05c 生成主帧 `K2B0212_05c_wolf_flee.png` 与 `K2B0212_05c_cand1..3.png`。
  - 每个 05c 日志条目写入 `fleeDisp`、`wolfBodyLen`、`wolfBodyLenMethod`、`meatAirborne`、`redMark`。
- `dist/K2_003P01_K2B_v0.2.12.html`：由最终源码重新构建的交付产物。
- `STATUS_K2_003P01_K2B_v0.2.12.md`、`PROGRESS_v0212.md`：本阶段文档。

`src/v12/actors.ts`、`src/v12/art.ts`、`src/v12/scene.ts` 本轮只读核对，未修改；链路原有 `v12Transit` 抛物高度继续提供肉的弧线。

## 05c 运行证据

`shots_v0_2_12/shots_log.json` 无错误，共 6 帧：05a、05b、05c 主帧和 3 张候选。四个 05c 条目的字段均齐全且通过候选门：

- `fleeDisp`：主帧 `1.00698`，候选为 `1.12456`、`1.24499`、`1.36261`。
- `wolfBodyLen`：均为 `3.472`；取法为 `wolfBody.getWorldScale().x × 2`，对应 `SphereGeometry` 半径 1。
- `meatAirborne`：均为 `3`；统计真实运行时 `transitItem` 肉块中世界 `y > counterPile` 桌面高度 `+ 0.05` 且仍在场景中的数量。
- `redMark`：均为 `false`；取自当帧 `wolfExclaim.visible`。
- 主帧目标状态为 `shoo`，嘴边肉为隐藏，`heroToWolfDot` 约 `0.9995`，肉块仍在弧线中。

## 验证结果

- `npm test`：已执行 1 次，exit `0`；静态测试 PASS，CONFIG SHA 为锁定值。
- 最终源码补上锁定正则兼容回退后，重新构建成功；`node tools_k2b_v0212/acc_v0212.mjs`：`33/33`，exit `0`。
- 取帧脚本最终输出：`errors=[]`，主帧和 3 张候选文件均存在且非空。

## 事实、假设、待验证

### 事实

- 本轮未编辑 `src/config.ts`、`logic.ts`、断言脚本或 runner 目录。
- 逻辑狼仍使用原有 `state`、`route`、`shooRadius` 和 `dropBackFly`；显示位移只挂在 `wolfVisual`。
- 最终 dist 与 CONFIG 的完整 SHA 已在本文件记录。

### 假设

- 狼身长用世界缩放后的身体球体直径作为 body length，足以作为截图候选的统一归一化单位。
- counter pile 世界 `y` 代表桌面高度；若该对象尚未出现，字段算法使用显示层固定桌面基准 `1.33`。

### 待验证

- runner 侧的 `acc_v0212_base`、bot `2×5` 和 v0.2.4 对照需由 runner 完成。
- 05c 的创意可读性仍需人工看图确认，尤其是狼是否被读成“转身跑出围栏”、肉的回飞方向是否一眼明确。

## 已知 gap

- `cta_slow`：179–182 秒窗口只记录，不调 CONFIG 数值。
- 可读性：已按运行时字段和候选门取帧，仍保留创意复核项；不足时由 Jarvis/浩洋决定是否收口，不在本阶段伪造 PASS。

## bot PAR=1 与 CTA 变慢归因（runner 自动追加，只报不调）

| 来源 | 机器 | PAR | guard CTA 均值(s) | cutter CTA 均值(s) | guard 驱赶耗时均值(游戏s) | cutter 驱赶耗时均值(游戏s) |
|---|---|---|---|---|---|---|
| v0.2.2 box 1x（STATUS_K2B_v0.2.2） | box | 待补（脚本默认 2） | 197.64 | 195.08 | - | - |
| v0.2.4 box 1x（STATUS_K2B_v0.2.4） | box | 3 | 212.97 | 204.81 | - | - |
| v0.2.4 对照（同脚本） | PC | 1 | 181.0 | 181.8 | 1.3 | 0.8 |
| v0.2.12 本包 | PC | 1 | 180.9 | 181.8 | 1.0 | 0.8 |

【事实】上表数字来自各 json；时间口径均为游戏秒（timeScale=1）。
【推断】v0.2.4 同包 PAR=1 两线均值 181.4s，对比 box PAR=3 的 208.9s 与 v0.2.2 的 196.4s：介于两者之间 → 并发与显示时长可能都有贡献（待验证）。
【推断】v0.2.12 与 v0.2.4 同机同 PAR 差值：guard -0.1s，cutter 0.0s（显示层改动对 CTA 的影响）。
