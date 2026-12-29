# K2_003P01_K2B v0.1.1 修正轮 r2 显示层报告

## 交付结论

本轮只处理显示层与截图验收。升级闪白改为临时白色材质克隆，原建筑材质引用与颜色不再被写入；升级描边改为贴合建筑几何的 `EdgesGeometry` 金色线；升级反馈不再调用 `v12BuildFxAt`，传送带落下的原有效果仍保留。升级贴、英雄遮挡、反馈尺寸和截图时序均已调整。

`npm test`、`npm run build` 和真实流程截图脚本均通过。未修改 `src/config.ts`，其 SHA256 仍为任务指定值。

## 必修项落实

1. **闪白材质恢复**：`v12StartUpgradeFx` 为建筑每个 mesh 创建短时白色 `MeshBasicMaterial` 克隆，克隆挂在原 mesh 的父节点上，结束时移除并释放；源 mesh 的 `material` 引用和 `material.color` 不写入。`__WOS1.debug.materialAudit()` 对比 mesh UUID、材质 UUID 和颜色。真实流程日志中 `materialAudit.after.changed=[]`。
2. **金色建筑描边**：`v12EnsureUpgradeOutline` 使用 `THREE.EdgesGeometry` 和金色 `LineBasicMaterial`，不再使用 `THREE.BoxHelper`。Lv1/Lv2/Lv3 通过透明度、颜色亮度和线宽参数逐级增强；售卖桌也建立同样的轮廓组。
3. **金圈生命周期**：升级支付路径只触发升级反馈，不调用 `v12BuildFxAt`；`v12BuildFxAt` 仍仅由传送带落下路径调用并按原动画清理。after-fx 截图在真实移动离开升级贴、事件后至少 1 秒取得，画面无升级残留金圈。
4. **升级反馈**：闪白持续约 0.18 秒；每次升级 8 个向上箭头粒子；刀、火焰、金币均由 canvas 绘制，金币为圆形、高光和内圈，没有文字或 `$`。效率图标缩放为约 1.1 世界单位，在 540×960 画面约 48–64px；箭头和图标从建筑下部/顶部上浮并在约 0.55 秒内淡出。
5. **英雄遮挡顺序**：英雄和 `carryStack` 的 mesh 保持 `transparent:true`、`opacity:1`、`depthWrite:true`、`renderOrder:40`；升级贴使用 `depthTest:false`、`renderOrder:30`，英雄与背负物可以压在贴之上。
6. **贴可读性**：升级贴尺寸为 2.8 世界单位（不超过 3.0），价格数字放大，建筑图标和绿色向上箭头位于上半部，底板外圈和进度弧保留绿色呼吸光。d1–d5 的购买贴绘制与支付分支未改动。

## 真实流程截图与日志

截图脚本只使用 `__WOS1.debug.moveTo`、`setTimeScale`、`state`、`stats` 和允许的 `grantCash(5000)`。未直接写入 `V12Upgrades`、`V12Stickers` 或 `V12Cash`。升级瞬间先等待真实 `upgradeFx.active`，再启动真实移动离开贴后截图；after-fx 截图等待同一升级事件后的世界时间至少 1 秒。

最终 `shots_v0_1_1/shots_log.json`：

- `status`: `PASS`
- `firstCash.cash`: `120`
- `firstCash.cashPickup`: `true`
- `rawFiles`: 18 张（切肉/烤/售卖各 Lv1/Lv2/Lv3 的原始帧与裁剪帧）
- `errors`: 0（0 pageerror、0 console.error、0 外部请求）
- `materialAudit.after.changed`: 0
- `momentVisual.timeScale`: `1`
- `momentVisual.flashes`: 15 个建筑闪白克隆 mesh
- `compare.upgradeFx.history`: 9 次升级反馈，箭头数均为 8，图标为 `knife`、`flame`、`coin`
- `levelScales`：`cutter=[1,1.08,1.16,1.25]`、`grill=[1,1.08,1.16,1.25]`、`counter=[1,1.10,1.22,1.35]`

截图文件：

- [K2B11_01_firstcash_3stickers.png](shots_v0_1_1/K2B11_01_firstcash_3stickers.png)，360,244 B
- [K2B11_02_lv123_compare.png](shots_v0_1_1/K2B11_02_lv123_compare.png)，295,978 B
- [K2B11_03_upgrade_moment.png](shots_v0_1_1/K2B11_03_upgrade_moment.png)，361,951 B
- [K2B11_04_after_fx_1s.png](shots_v0_1_1/K2B11_04_after_fx_1s.png)，362,134 B
- raw 帧位于 `shots_v0_1_1/_raw/`，共 18 张 PNG。

## 构建与哈希

- 输出包：[dist/K2_003P01_K2B_v0.1.1.html](dist/K2_003P01_K2B_v0.1.1.html)
- 包大小：`876862` B
- 包 SHA256：`725d507a20309c9f3a05d751193fc6040e913cb41952814d7cd808dbe0b29985`
- `src/config.ts` SHA256：`3a94b0bec06d0b551c89f5084b370a28717b05f7b0b72ed7482ee453b73d7622`
- 版本串保持 `K2_003P01_K2B v0.1.1`
- 静态 gate：无外链脚本、样式或 iframe；无 `fetch`/XHR/动态 `import()`；使用 `OrthographicCamera`；配置哈希嵌入正确。

## 文件边界

本轮未修改 `src/config.ts`、`docs/`、`tools/test_v12.mjs`、`tools/three_inline.mjs`、`tools/runtime_v12.mjs`，也未写入当前目录以外的路径。升级显示实现位于现有 `src/v12/upgrade_view.ts`，调试快照补充在 `src/v12/main.ts`，真实流程截图和日志位于 `tools_k2b_v011/shots.mjs` 与 `shots_v0_1_1/`。

## 未做与假设

- 未执行完整生产通关、投放数据或长时间经济平衡测试；本轮验收范围是显示层和真实流程截图。
- `grantCash(5000)` 只用于 Lv1/Lv2/Lv3 与升级瞬间截图，首收截图未注入测试钱，金额 120 来自真实首收事件。
- overlapReport 按任务指定保留 cutter/grill 的 1.08/1.16/1.25 回退表；报告不把相邻设施几何交叠重新解释为经济或 CONFIG 改动。
- 未做独立的前 3 秒逐像素基线 diff；本轮没有修改启动流程、版本串或 d1–d5 购买逻辑。
