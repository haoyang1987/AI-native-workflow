# K2_003P01_K2B v0.1.2 显示层报告

本轮只改显示层，构建产物为 `dist/K2_003P01_K2B_v0.1.2.html`。`npm test`、`npm run build` 和真实流程截图脚本均通过。

## ② 只描外轮廓

`src/v12/upgrade_view.ts` 已移除描边用的 `EdgesGeometry`、`LineSegments` 和 `BoxHelper`，改为每个建筑 mesh 的背面外壳：克隆几何、沿法线外扩、`ShaderMaterial.side=THREE.BackSide`，本体材质和颜色不写入。Lv1 不显示外壳；Lv2 使用金色主外壳，外扩量 `0.035`；Lv3 使用金色主外壳外扩 `0.075`，并叠加半透明 additive 外壳，外扩 `0.13`，作为轻微发光。售卖桌使用同一套逻辑。

运行时 `levelScales()` 数据为：切肉机 `[1,1.08,1.16,1.25]`、烤炉 `[1,1.08,1.16,1.25]`、售卖桌 `[1,1.10,1.22,1.35]`。前两栋沿用既有几何重叠保护触发的回退表，三档仍保持单调放大且可区分；未改经济和升级逻辑。

对应证据：`shots_v0_1_2/K2B12_01_lv123_side_by_side.png`、`K2B12_01b_grill_side_by_side.png`、`K2B12_01c_counter_side_by_side.png`；日志中的 `compare.outlineParams` 与 `compare.levelScales`。

## ④ 刀图标与价格字高

升级贴和升级瞬间的图标分别记录在 `debug.iconParams()`：刀图标缩放为 `pad=0.94`、`fx=0.85`；火焰为 `0.90/1.10`；金币为 `1.35/1.25`，火焰和金币没有缩小。

在 540×960 真实截图中，升级瞬间刀图标屏幕高度为 `14.88 px`，升级贴价格深色字形高度为 `14.44 px`，高度比 `1.03`，落在 ±10% 要求内。截图为 `shots_v0_1_2/K2B12_02_knife_vs_price.png`，原始测量写入 `shots_log.json.knifeVsPrice`，脚本以 `visualChecks.knifePriceRatioPass=true` 作断言。

## ⑤ Lv 角标与价格不重叠

`src/v12/scene.ts` 将三栋升级角标移到建筑侧：切肉机 `-70 px`、烤炉 `+70 px`、售卖桌 `-70 px`。`__WOS1.debug.labelOverlap()` 返回每栋 `{id, level, badgeRect, priceRect, overlap}`，矩形均为屏幕像素。

截图脚本在三栋建筑各 Lv1/Lv2/Lv3 真实升级后采样，共 9 组；`shots_log.json.visualChecks.labelOverlapSamples` 中每一项的三栋结果均为 `overlap:false`。烤炉特写为 `shots_v0_1_2/K2B12_03_grill_badge_price.png`。

## v0.1.1 三项不回退检查

1. **闪白后材质恢复**：真实流程 `materialAudit.before/after` 的 `after.changed=[]`，建筑源 mesh 的材质引用和颜色没有被白闪克隆替换。证据为 `K2B12_04_upgrade_moment.png` 与 `K2B12_05_after_fx_1s.png`。
2. **金圈清理**：升级后英雄走开，等待最近一次升级事件世界时间至少 1 秒；`visualChecks.goldRingResidual=0`。
3. **英雄绘制顺序**：`visualChecks.heroPadOrder` 为 `heroMinRenderOrder=40`、`heroMaxRenderOrder=40`、`padRenderOrder=30`、`heroAbovePad=true`，英雄本体与背负物在升级贴之上。

## 截图与流程

- `K2B12_00_firstcash_3stickers.png`：首收后真实流程帧，`cash=120`、`cashPickup=true`。
- `K2B12_01_lv123_side_by_side.png`：切肉机 Lv1/Lv2/Lv3 并排。
- `K2B12_01b_grill_side_by_side.png`：烤炉 Lv1/Lv2/Lv3 并排。
- `K2B12_01c_counter_side_by_side.png`：售卖桌 Lv1/Lv2/Lv3 并排。
- `K2B12_02_knife_vs_price.png`：刀图标与价格字高特写。
- `K2B12_03_grill_badge_price.png`：烤炉角标与价格特写。
- `K2B12_04_upgrade_moment.png`：真实升级反馈瞬间。
- `K2B12_05_after_fx_1s.png`：升级后至少 1 秒、英雄走开后的恢复帧。
- `_raw/` 中保存 18 张三栋建筑各 Lv1/Lv2/Lv3 原始帧和裁剪帧。

`shots_log.json` 记录 `status=PASS`、`errors=[]`，无 `pageerror`、`console.error` 或外部请求；截图流程的控制/状态写操作只调用 `__WOS1.debug.moveTo/stop/setTimeScale/state` 及获准的 `grantCash(5000)`，其余 `stats`、`upgradeFx`、`materialAudit`、`labelOverlap` 和 Three.js 读取仅用于审计，没有直接写入升级、贴纸或现金内部状态。

## 构建与哈希

- v0.1.2 包：`881378` B，SHA256 `2e8d8871fd893e542d5e5842e47bca79fe038bad8aa76fe73ec2acb46470e75e`。
- `src/config.ts` SHA256：`3a94b0bec06d0b551c89f5084b370a28717b05f7b0b72ed7482ee453b73d7622`。
- `dist/K2_003P01_K2B_v0.1.html` SHA256：`42164EA58EA0D9BE3760E0436AFDD8E72D56DCAA85F86736AEF07F3CB4A36F9C`，未改动。
- `dist/K2_003P01_K2B_v0.1.1.html` SHA256：`725D507A20309C9F3A05D751193FC6040E913CB41952814D7CD808DBE0B29985`，未改动。
- `npm test`：PASS；`npm run build`：生成 `dist/K2_003P01_K2B_v0.1.2.html`。

## 未做与假设

- 未执行完整生产通关、长时间经济平衡、投放数据或性能压力测试；本轮验收范围是显示层和真实流程截图。
- `grantCash(5000)` 只用于解锁三栋升级和截图，报告中的测试现金不代表经济配置。
- 未做前 3 秒逐像素基线 diff；启动流程、d1–d5 购买贴和 `src/config.ts` 均未改动。
