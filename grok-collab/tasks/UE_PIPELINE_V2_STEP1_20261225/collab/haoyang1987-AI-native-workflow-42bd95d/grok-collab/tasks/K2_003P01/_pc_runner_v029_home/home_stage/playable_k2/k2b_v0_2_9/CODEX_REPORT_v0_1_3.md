# K2_003P01_K2B v0.1.3 显示层报告

本轮只修改显示层，构建产物为 `dist/K2_003P01_K2B_v0.1.3.html`。`npm test`、`npm run build` 和真实流程截图脚本均为 `PASS`。`src/config.ts`、v0.1/v0.1.1/v0.1.2 三个旧包均未改动。

## ② 建筑外轮廓描边

`src/v12/upgrade_view.ts` 为每栋建筑创建一个 `upgradeOutline_<key>` 组。组内只有 `userData.role='primary'|'glow'` 的两个 `Mesh`：把该建筑所有可见子网格的世界坐标投影到当前正交相机，按屏幕点求一个凸包，再生成一圈内外边界四边形。外壳使用金色 `ShaderMaterial`、`BackSide`、`depthTest=true`，本体先绘制并遮挡内部；没有 `LineSegments`、`EdgesGeometry`、`BoxHelper` 或线对象，也不改本体材质引用。

三档参数为：Lv1 `expand=0`、不显示；Lv2 主外壳 `expand=0.14`；Lv3 主外壳 `expand=0.28`，另加 `glow` `expand=0.36` 的低透明 additive 层。Lv3 主外扩是 Lv2 的 2 倍，保持轻微发光。建筑缩放仍由原有表驱动：切肉机/烤炉沿用重叠保护后的 `[1,1.08,1.16,1.25]`，售卖桌为 `[1,1.10,1.22,1.35]`；经济数值、购买贴和建筑尺寸没有改动。

### 可复现的像素统计方法

截图脚本在同一档、同一相机、英雄走离后调用 `__WOS1.debug.outlineStats(key)`，逐步执行：

1. 正常渲染得到 C；只隐藏 `upgradeOutline_<key>` 组得到 A；保持描边隐藏，再隐藏建筑本体得到 B。
2. 在建筑屏幕包围盒外扩 25 px 的窗口内，逐像素计算 RGB 绝对差和：`mask = sum(abs(A-B)) > 24`，`outline = sum(abs(C-A)) > 30`。
3. 对 `mask` 做 3 px 腐蚀，即 7×7 方窗内 49 个像素都属于 mask 才保留；`interiorPx` 是落在腐蚀后 mask 内的描边像素，`内部金线占比 = interiorPx / outlinePx`。
4. 为了测“外轮廓周长”而不把建筑内部孔洞算进去，对 mask 像素求屏幕凸包并光栅化其边界；`perimeterCoverage` 是边界附近 4 px 内存在描边像素的周长占比，`avgWidthPx = outlinePx / coveredPerimeterPx`。这些是显示可见性审计字段，原始 `outlinePx/interiorPx` 仍按第 1–3 步计算。

### 三栋建筑数据

| 建筑 | 档位 | 内部金线占比 | 像素（interiorPx/outlinePx） | 外轮廓覆盖率 | 平均屏幕宽度 | 主外扩 | glow 外扩 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 切肉机 | Lv2 | **3.26%** | 13/399 | 66.5% | 2.714 px | 0.14 | 0 |
| 切肉机 | Lv3 | **1.18%** | 20/1691 | 85.2% | 7.165 px | 0.28 | 0.36 |
| 烤炉 | Lv2 | **0.14%** | 1/709 | 73.0% | 3.442 px | 0.14 | 0 |
| 烤炉 | Lv3 | **0.04%** | 1/2342 | 96.0% | 7.531 px | 0.28 | 0.36 |
| 售卖桌 | Lv2 | **0.00%** | 0/552 | 90.9% | 2.037 px | 0.14 | 0 |
| 售卖桌 | Lv3 | **0.00%** | 0/2017 | 92.7% | 6.592 px | 0.28 | 0.36 |

三栋 Lv2/Lv3 的内部金线占比均低于 15%；Lv2 平均宽度均不低于 2 px，外轮廓覆盖率均不低于 60%。对应图为：

- [`K2B13_01a_cutter_lv123.png`](shots_v0_1_3/K2B13_01a_cutter_lv123.png)
- [`K2B13_01b_grill_lv123.png`](shots_v0_1_3/K2B13_01b_grill_lv123.png)
- [`K2B13_01c_counter_lv123.png`](shots_v0_1_3/K2B13_01c_counter_lv123.png)

三张图每格均写有“内部金线占比 xx.x%（interiorPx/outlinePx）”和外扩量；`shots_v0_1_3/_raw/` 保存了每栋每档的原始帧。

## ④ 升级瞬间刀图标

弹出刀和升级贴刀现在共用同一条路径、同一颜色和笔画：主色 `#1d3047`，笔画 `11 px`。v0.1.2 弹出刀为 `7 px`、`#26364a`；本轮只加粗并加深颜色，弹出刀精灵缩放仍为 `0.85`，贴上刀所在升级贴仍为 `0.94`，尺寸没有改动。

在 540×960 真实流程中，弹出刀高度为 `14.55 px`，升级贴价格字高为 `14.47 px`，高度比 `1.006`；同档无遮挡升级贴刀的高度为 `16.95 px`。截图 [`K2B13_02_knife_closeup.png`](shots_v0_1_3/K2B13_02_knife_closeup.png) 左侧取升级瞬间帧，右侧取同一 Lv1 升级完成后英雄走离帧，并标注了高度、笔画和主色；原始两帧保存在 `_raw/knife_popup_frame.png`、`_raw/knife_pad_frame.png`。

## ⑤ 角标与既有修复不回退

- `labelOverlap()` 在切肉机、烤炉、售卖桌的 Lv1/Lv2/Lv3 共 9 次真实升级采样中均返回 `overlap:false`。
- `materialAudit()` 升级前 `changed=[]`，升级 1 秒后 `changed=[]`；建筑源 mesh 的材质引用和颜色未被白闪替换。证据图为 [`K2B13_04_upgrade_moment.png`](shots_v0_1_3/K2B13_04_upgrade_moment.png) 和 [`K2B13_05_after_fx_1s.png`](shots_v0_1_3/K2B13_05_after_fx_1s.png)。
- 金圈残留检查为 `0`。
- 英雄与背负物 `renderOrder` 为 40，升级贴为 30，`heroAbovePad=true`，英雄绘制在升级贴之上。

烤炉角标/价格特写为 [`K2B13_03_grill_badge_price.png`](shots_v0_1_3/K2B13_03_grill_badge_price.png)。首收真实流程图为 [`K2B13_00_firstcash_3stickers.png`](shots_v0_1_3/K2B13_00_firstcash_3stickers.png)。

## 流程与验证

截图脚本 `tools_k2b_v013/shots.mjs` 只使用真实流程控制：`__WOS1.debug.moveTo`、`stop`、`setTimeScale`、`state` 和获准的 `__WOS1.debug.grantCash(5000)`；`grantCash(5000)` 仅作为测试现金并已在本报告注明。描边统计临时隐藏/恢复描边组和建筑组只用于 C/A/B 像素测量，没有用内部升级、贴纸或现金对象摆拍。脚本记录 `errors=[]`，没有 `pageerror`、`console.error` 或外部请求。

- `npm test`：`PASS`。
- `npm run build`：生成 `dist/K2_003P01_K2B_v0.1.3.html`。
- 截图脚本：`shots_log.json` `status=PASS`，8 张交付图、20 张原始 PNG（含 18 张建筑帧和 2 张刀帧）。

## 包与哈希

- v0.1.3：`890013` B，SHA256 `2dffca7d43d80c7fa5be8d183ec06f7d0df17bd245d928ad49ec4cf95e41363b`。
- `src/config.ts`：SHA256 `3a94b0bec06d0b551c89f5084b370a28717b05f7b0b72ed7482ee453b73d7622`。
- `dist/K2_003P01_K2B_v0.1.html`：SHA256 `42164ea58ea0d9be3760e0436afdd8e72d56dcaa85f86736aef07f3cb4a36f9c`。
- `dist/K2_003P01_K2B_v0.1.1.html`：SHA256 `725d507a20309c9f3a05d751193fc6040e913cb41952814d7cd808dbe0b29985`。
- `dist/K2_003P01_K2B_v0.1.2.html`：SHA256 `2e8d8871fd893e542d5e5842e47bca79fe038bad8aa76fe73ec2acb46470e75e`。

## 未做与假设

- 未执行完整生产通关、长时间经济平衡、性能压力或投放数据测试；本轮验收范围是显示层和真实升级流程。
- 像素比例是 540×960、设备像素比 1 的 Chromium 截图结果；换分辨率后应重新运行 `shots.mjs`，不能直接复用数值。
- 报告中的“平均屏幕宽度/外轮廓覆盖率”是为验收增加的显示审计指标；硬阈值的内部金线占比仍严格使用 C/A/B 与 3 px 腐蚀方法。
