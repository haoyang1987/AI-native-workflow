# K2_003P01_K2B v0.1.2（只改显示层）

基线：v0.1.1 r2 收尾包（`dist/K2_003P01_K2B_v0.1.1.html`，SHA256 `725d507a20309c9f3a05d751193fc6040e913cb41952814d7cd808dbe0b29985`），源码就是当前目录。上一轮报告见 `CODEX_REPORT_v0_1_1_r2.md`，任务书见 `TASK_CODEX_v0_1_1.md`、`TASK_CODEX_v0_1_1_r2.md`；v0.1.1 截图在 `refs_v0_1_2\v011_*.png`，真实流程辅助函数在 `refs_v0_1_1\box_lib.mjs`。

## 硬约束（违反即作废）
- `src/config.ts` 一字节都不许动，SHA256 必须仍是 `3a94b0bec06d0b551c89f5084b370a28717b05f7b0b72ed7482ee453b73d7622`。外部看门狗每 30 秒核一次，变了立刻杀会话。
- `dist/K2_003P01_K2B_v0.1.html` 与 `dist/K2_003P01_K2B_v0.1.1.html` 不许改、不许删、不许重建（`npm test` 要读 v0.1 那份；看门狗同样盯这两份和其它目录里的原件）。
- 构建输出改为 `dist/K2_003P01_K2B_v0.1.2.html`（`tools/build_v12.mjs` 已改好：输出名与 meta/title 版本串都是 `K2_003P01_K2B v0.1.2`，不要再改回去）。
- 只改显示层；不改经济/逻辑/数值；d1–d5 购买贴不动；单文件不外链；前 3 秒画面与文本不变。
- 不改 `docs/`、`tools/test_v12.mjs`、`tools/three_inline.mjs`、`tools/runtime_v12.mjs`。
- 只在当前目录里干活，不碰这台 PC 上其它任何目录和进程（尤其 incb_p01_v0_1_2、k2_phaser_v3_6_8_2、UE 导出、k2_005a01 相关目录与进程）。

## 本轮只改三项（Jarvis 20:32 原文）
② 描边改成只描外轮廓：比如反向外壳描边（inverted hull，只渲染背面、沿法线外扩），不画内部棱和背面棱，看起来不能像线框。三档一眼能分开：Lv1 无描边，Lv2 细金边，Lv3 粗金边加轻微发光，配合现有 1.10/1.22/1.35 缩放。
④ 刀图标放大到和价格数字一样高。
⑤ Lv 角标不能压到价格数字（烤炉最明显），换到建筑另一侧，或者和价格分两行。

### 实现提示（不是额外需求）
- ②：现在 `src/v12/upgrade_view.ts` 的 `v12EnsureUpgradeOutline` 用的是 `EdgesGeometry`+`LineSegments`，会画出内部棱/背面棱，观感像线框——整体换掉，不要保留任何 LineSegments/EdgesGeometry/BoxHelper 描边。推荐：对建筑各 mesh 克隆几何，金色 #FFC83D 的 `MeshBasicMaterial({side:THREE.BackSide})`，在顶点着色器里沿法线外扩（`onBeforeCompile` 或 ShaderMaterial；硬边几何先做平滑法线/合并顶点，避免外壳裂缝），只露出外轮廓。Lv2 细（外扩小），Lv3 粗（外扩约为 Lv2 的 2 倍以上）并加轻微发光（例如再套一层更大、半透明 additive 的外壳，或轻微提亮），不给本体染色，不改本体材质。售卖桌也按同样三档。描边 mesh 不能影响 `materialAudit()` 对本体的比对（描边 mesh 仍可排除）。
- ④：“刀图标”指切肉机相关的刀图标（升级瞬间弹出的效率图标；升级贴上若有刀图标也一样），在 540×960 截图里屏幕高度要不小于同一帧中升级贴价格数字的屏幕高度（两者相差不超过 ±10%）。火焰/金币图标不得比现在小，可按同样规则同步放大。
- ⑤：升级后显示的 `Lv1/Lv2/MAX` 角标和下一档升级贴的价格数字在屏幕上包围盒不能有任何重叠（三栋、每一档都要满足，烤炉最明显）。做法任选：角标挪到建筑另一侧，或与价格分两行。在 `__WOS1.debug` 加 `labelOverlap()`，返回每栋 `{id, level, badgeRect, priceRect, overlap:boolean}`（屏幕像素），供 box 核对。

## v0.1.1 已修好的问题不许回退
1. 闪白后建筑永久变白（`materialAudit()` 升级 1 秒后本体 material 引用与 color 十六进制必须和升级前一致）。
2. 旧升级金圈不消失（升级后约 0.5s 内不能在地上留金圈）。
3. 英雄被升级贴盖住（英雄本体和背上钞票/肉堆必须画在升级贴之上）。

## 截图（新建 `tools_k2b_v012\shots.mjs`，可从 `tools_k2b_v011\shots.mjs` 改；输出到 `shots_v0_1_2\`）
全部走真实流程：只允许 `__WOS1.debug.moveTo/stop/setTimeScale/state` 和 `__WOS1.debug.grantCash(5000)`（测试钱，报告注明）；**禁止直接改 V12Upgrades/V12Stickers/V12Cash 等内部状态摆拍**。英雄真实走到贴上投币升级，每升一档后英雄走开再截。全程 0 pageerror/console.error。
必出：
1. `K2B12_01_lv123_side_by_side.png`：Lv1/Lv2/Lv3 三张并排对比帧——同一建筑、同一机位（相机参数一致），从左到右 Lv1/Lv2/Lv3。至少做切肉机一组；烤炉、售卖桌各一组更好（`K2B12_01b_*`、`K2B12_01c_*`）。原始帧存 `shots_v0_1_2\_raw\`。
2. `K2B12_02_knife_vs_price.png`：刀图标与价格数字同高的特写（同一帧里同时能看到刀图标和价格数字；在 `shots_log.json` 写两者屏幕高度像素）。
3. `K2B12_03_grill_badge_price.png`：烤炉 Lv 角标与价格数字不重叠的特写（附 `labelOverlap()` 结果）。
另外建议：`K2B12_04_upgrade_moment.png`（升级瞬间）、`K2B12_05_after_fx_1s.png`（1 秒后颜色恢复、无金圈、英雄不被贴盖）。
`shots_v0_1_2\shots_log.json` 写：levelScales、描边参数（每档外扩量/是否发光）、刀图标与价格屏幕高度、labelOverlap、materialAudit 升级前后对比、金圈残留检查、英雄与贴的绘制顺序、errors。

## 收尾
`npm test` PASS；`npm run build` 生成 `dist/K2_003P01_K2B_v0.1.2.html`；跑截图脚本；写 `CODEX_REPORT_v0_1_2.md`（简体中文）：
- 逐项自检 ②④⑤：怎么改的、数据（外扩量、像素高度、重叠检测结果）、对应截图；
- 三条不回退逐条自检（数据+截图）；
- 截图清单、包大小与 SHA256、config.ts SHA256、v0.1/v0.1.1 包 SHA256（应未变）、未做/【假设】。
