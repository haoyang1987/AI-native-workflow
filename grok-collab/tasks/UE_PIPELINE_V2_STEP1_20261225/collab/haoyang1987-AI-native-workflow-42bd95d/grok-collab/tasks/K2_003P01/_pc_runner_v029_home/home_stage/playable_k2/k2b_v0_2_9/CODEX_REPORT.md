# K2_003P01_K2B v0.1 实现报告

## 交付结果

已按 `TASK_CODEX.md` 和 `docs/K2_003P01_K2B_upgrade_spec.html` 完成「投币升建筑」运行时改造。未修改 `docs/`、`tools/build_v12.mjs`、`tools/test_v12.mjs`、`tools/three_inline.mjs` 或当前目录以外的文件。

最终构建产物：

- `dist/K2_003P01_K2B_v0.1.html`
- 构建字节数：857825
- dist SHA256：`42164ea58ea0d9be3760e0436afdd8e72d56dcaa85f86736aef07f3cb4a36f9c`

## 修改文件与函数

- `src/config.ts`
  - 调整 `CONFIG.v12.stickers.firstCashReveal`。
  - 新增 `u_cutter`、`u_grill`、`u_counter` 三张升级贴及三档价格/倍率。
  - 为 `d1`、`d5` 增加 `shownAtStartOfS2:false`，为 `d2` 增加 `appearOn:'milestone'`。
  - 新增 `CONFIG.v12.milestones`。
- `src/v12/scene.ts`
  - 初始化升级状态和 `u_*` 贴纸。
  - 创建升级贴网格、价格纹理和 Lv/MAX 角标。
  - 绑定建筑等级缩放、暖色自发光和升级金圈效果。
  - 每帧更新贴纸与建筑等级标签。
- `src/v12/chain.ts`
  - `v12GuideTarget`：优先未满的 `u_*`，再指向 `d2`。
  - `v12RevealFirstCash`：首收同帧显示三张升级贴并发出 `stickerShown:u_*`。
  - `v12PaySticker`：每次支付 `payStep=5`，扣款不回退，完成后升档并累计 `cumSpend`。
  - `v12ApplyMilestones`：触发 200/300/600 里程碑，分别执行油金、两条传送带和结算贴揭示。
  - `v12UpdateCutter`、`v12GrillIn`、`v12SpawnCashDrop`：接入切肉、烤炉和售卖桌倍率。
  - `v12UpgradeSnapshot`、`v12GrantCash`：提供调试状态和测试加钱入口。
- `src/v12/actors.ts`
  - 客户完成购买时，按售卖桌等级计算实收张数；`buyPerCustomer` 保持 4。
- `src/v12/logic.ts`
  - `v12State()` 增加 `upgrades` 字段。
- `src/v12/main.ts`
  - `__WOS1.debug.upgrades()`、`__WOS1.debug.grantCash(n)` 已暴露。

## CONFIG 变更键清单

| 键 | 旧值 | 新值 |
| --- | --- | --- |
| `v12.stickers.firstCashReveal` | `['d1','d5']` | `['u_cutter','u_grill','u_counter']` |
| `v12.stickers.d1.shownAtStartOfS2` | 无 | `false` |
| `v12.stickers.d5.shownAtStartOfS2` | 无 | `false` |
| `v12.stickers.d2.appearOn` | 无 | `'milestone'` |
| `v12.stickers.u_cutter` | 无 | `[16.8,2.8]`，cost `200/350/550`，`legsPerRaw` `2/2/1`，`timeMul` `0.70/0.50/0.35` |
| `v12.stickers.u_grill` | 无 | `[24.5,11.2]`，cost `300/450/650`，`roastMul` `0.75/0.55/0.40` |
| `v12.stickers.u_counter` | 无 | `[24.0,0.7]`，cost `200/400/600`，`revenueMul` `1.25/1.50/2.00` |
| `v12.milestones` | 无 | `cumSpend:[200,300,600]`，effects:`heroToYouJin/bothBelts/revealSettle` |

CONFIG SHA256：`3a94b0bec06d0b551c89f5084b370a28717b05f7b0b72ed7482ee453b73d7622`。

## 档位视觉实现（假设）

规格只要求可读变化，没有冻结具体材质参数，因此按显示层实现：建筑本体原点缩放为 `1.00 → 1.08 → 1.16 → 1.25`，等级越高暖色自发光越强，并在建筑上方显示 `Lv1/Lv2/Lv3`，满级显示 `MAX`。升档时复用现有 `v12BuildFxAt` 金色环。

布局 PNG 中升级贴与设施距离较近；设施 CONFIG 坐标保持不变，仅将 `u_*` 贴的显示平面从底座的 3.4 缩到 2.6，并提高显示层级，减少覆盖设施本体的风险。触发半径仍为底座的 2.2。

## 自测结果

- `npm test`：PASS，静态门禁 0 failures。
- `npm run build`：成功生成 `dist/K2_003P01_K2B_v0.1.html`。
- Chrome headless 动态 smoke：
  - boot 后无 page/console error。
  - 通过调试加钱并触发首收后，三张 `u_*` 同帧可见，`d1/d5` 始终隐藏。
  - 累计投币事件 `milestone:200`、`milestone:300`、`milestone:600` 均出现；`d2` 付清外观出现。
  - 三栋均可升至 Lv3，事件 `upgrade:cutter:*`、`upgrade:grill:*`、`upgrade:counter:*` 齐全，满级贴隐藏。
  - 站到 `d2` 后进入结算并到达 S5/CTA；动态测试未见页面或控制台错误。

## 假设 / 未做

- 未编写或宣称 bot 胜率、通关时长、留存或投放数据。
- 未做人工实拖和逐像素重叠验收；布局坐标沿用规格，贴面缩放属于显示层假设。
- 动态 smoke 使用 `debug.grantCash` 与内部首收触发函数快速覆盖状态机，真实现金生产链仍由底座流程驱动。
