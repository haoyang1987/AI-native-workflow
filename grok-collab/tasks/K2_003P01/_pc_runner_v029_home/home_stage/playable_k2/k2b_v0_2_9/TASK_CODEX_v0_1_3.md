# K2_003P01_K2B v0.1.3（只改显示层）

基线：v0.1.2 收尾包（`dist/K2_003P01_K2B_v0.1.2.html`，SHA256 `2e8d8871fd893e542d5e5842e47bca79fe038bad8aa76fe73ec2acb46470e75e`），源码就是当前目录。上一轮任务书 `TASK_CODEX_v0_1_2.md`、报告 `CODEX_REPORT_v0_1_2.md`。box 对 v0.1.2 的验收结论与截图在 `refs_v0_1_3\`（`box_STATUS_v0_1_2.md`、`K2B12box_*.png`），box 的描边像素探针源码 `refs_v0_1_3\box_viz_v012_outline_probe.mjs`（`outlineProbe`）。真实流程辅助函数 `refs_v0_1_1\box_lib.mjs`，上轮截图脚本 `tools_k2b_v012\shots.mjs`。

## 硬约束（违反即作废）
- `src/config.ts` 一字节都不许动，SHA256 必须仍是 `3a94b0bec06d0b551c89f5084b370a28717b05f7b0b72ed7482ee453b73d7622`。外部看门狗每 30 秒核一次，变了立刻杀会话。
- `dist/K2_003P01_K2B_v0.1.html`、`dist/K2_003P01_K2B_v0.1.1.html`、`dist/K2_003P01_K2B_v0.1.2.html` 不许改、不许删、不许重建（`npm test` 要读 v0.1 那份；看门狗同样盯这三份和其它目录里的原件/备份）。
- 构建输出改为 `dist/K2_003P01_K2B_v0.1.3.html`（`tools/build_v12.mjs` 已由执行端改好：输出名与 meta/title 版本串都是 `K2_003P01_K2B v0.1.3`，不要再改）。
- 只改显示层；不改经济/逻辑/数值；建筑尺寸（1.10/1.22/1.35 缩放及回退档）不改；d1–d5 购买贴不动；单文件不外链；前 3 秒画面与文本不变。
- 不改 `docs/`、`tools/test_v12.mjs`、`tools/three_inline.mjs`、`tools/runtime_v12.mjs`、`tools/build_v12.mjs`。
- 只在当前目录里干活，不碰这台 PC 上其它任何目录和进程（尤其 Inc-B v0.1.3（incb_p01_v0_1_3 / run_incb_v0_1_3.ps1）、002 v3.6.8.2（k2_phaser_v3_6_8_2 / run_k2_v3_6_8_2.ps1）、UE 导出、k2_005a01 相关目录与进程）。不要结束任何不是你自己启动的 node/codex/powershell 进程。
- 这台 PC 没有 `rg`（ripgrep），不要用；搜索用 PowerShell `Select-String` 或 `findstr`。

## 本轮只改两项（Jarvis 21:32 原文）
② 描边：整栋建筑做一个剪影外壳（合并子网格或平滑法线），金线只在外轮廓上。切肉机和售卖桌金线落在内部的占比要降到 15% 以下；Lv2 加粗到三栋都一眼看得见。Lv1 无描边、Lv3 粗金边+轻微发光保持。
④ 尺寸按现在的算过，不改大小。只把升级时弹出刀图标的线条加粗、颜色加深，和升级贴上的刀一致。
其他不动：⑤ Lv 角标不压价格、v0.1.1 修好的三条（闪白永久变白、旧金圈不消失、英雄被升级贴盖住）都不许回退。
交付：三栋建筑（切肉机/烤炉/售卖桌）各一张 Lv1/Lv2/Lv3 并排对比图，图上标出内部金线占比（要有可复现的像素统计方法，写进报告）；刀图标特写一张；走真实流程，禁止改内部状态摆拍。自检全过才报。

### 实现提示（不是额外需求）
- ② 现状（box 判定）：`src/v12/upgrade_view.ts` 给每个子网格单独套反向外壳（切肉机 15 个、烤炉 27 个、售卖桌 9 个），前面零件的外壳画在后面零件上，所以内部出现金线；硬法线方块外扩在转角处断开。v0.1.2 box 实测内部占比：切肉机 Lv2 52% / Lv3 70%，售卖桌 Lv2 71% / Lv3 67%，烤炉 Lv2 19% / Lv3 29%。
  - 做法：每栋只做"一个"剪影外壳——例如把建筑所有子网格按世界(组)矩阵合并成一个几何（`BufferGeometryUtils.mergeGeometries` 或手工拼），`mergeVertices` + 按位置聚合的平滑法线后沿法线外扩，BackSide 金色 #FFC83D；或用屏幕空间剪影（先把整栋画进 mask 再膨胀取外环）。关键是外壳要被整栋建筑本体正确遮挡（depthTest 开、外壳 renderOrder 在本体之前或之后都要保证内部看不到金线），只在外轮廓露出。
  - 三栋统一达标：内部金线占比（定义见下）**三栋 Lv2、Lv3 都 < 15%**（Jarvis 硬要求是切肉机和售卖桌 <15%，烤炉不得比 v0.1.2 更差，目标也 <15%）。
  - Lv2 加粗：540×960 下三栋 Lv2 外轮廓金线平均屏幕宽度 ≥ 2px，且金线像素数不少于建筑剪影周长的 60%（"一眼看得见"）；Lv3 外扩至少为 Lv2 的 1.8 倍并保留轻微发光层；Lv1 金线像素 0。
  - 保持场景对象命名：描边组仍叫 `upgradeOutline_<key>`，外壳 mesh 用 `userData.role='primary'|'glow'`，不要出现 LineSegments/EdgesGeometry/BoxHelper/Line；描边 mesh 仍被 `materialAudit()` 排除，不给本体染色、不换本体材质。
- 内部金线占比（可复现的像素统计方法，box 会用同一方法独立复算，报告里必须写清）：
  1. 同一帧、相机不动，渲染三张：C=正常；A=隐藏 `upgradeOutline_<key>` 组；B=再隐藏建筑本体组。
  2. 建筑剪影 mask = A 与 B 的逐像素 RGB 绝对差之和 > 24；描边像素 = C 与 A 的差之和 > 30。
  3. 对 mask 做 3px 腐蚀（7×7 方窗内全在 mask 内才算内部）；内部金线占比 = 落在腐蚀后 mask 内的描边像素 / 描边像素总数。统计范围 = 建筑屏幕包围盒外扩 25px。实现见 `refs_v0_1_3\box_viz_v012_outline_probe.mjs` 的 `outlineProbe`，请直接复用到截图脚本里，并在 `__WOS1.debug` 加 `outlineStats(key)` 返回 `{outlinePx, interiorPx, interiorFrac, goldPx, buildingMaskPx, expand:{primary,glow}}`。
  4. 采样帧：每档升级后英雄走开、升级特效结束（≥1s）后；英雄/钞票/升级贴不得挡住被测建筑（必要时把英雄真实走到远处再测）。
- ④ 不改刀图标尺寸（弹出刀和贴上刀的高度、精灵大小、缩放全部维持 v0.1.2）。只改升级瞬间弹出的刀图标（效率图标精灵/贴图）：线条加粗、颜色加深，和升级贴（u_cutter）上的刀画法一致——同样的笔画粗细（按同屏像素比）、同样的深色/描边配色。报告里给出改前/改后笔画粗细与主色十六进制，以及弹出刀与贴上刀的对比数据。火焰/金币图标不动。

## v0.1.2 / v0.1.1 已修好的问题不许回退
1. ⑤ Lv 角标不压价格：`__WOS1.debug.labelOverlap()` 三栋每一档都 `overlap:false`。
2. 闪白后建筑永久变白（`materialAudit()` 升级 1 秒后本体 material 引用与 color 十六进制必须和升级前一致）。
3. 旧升级金圈不消失（升级后约 0.5s 内不能在地上留金圈）。
4. 英雄被升级贴盖住（英雄本体和背上钞票/肉堆必须画在升级贴之上）。

## 截图（新建 `tools_k2b_v013\shots.mjs`，可从 `tools_k2b_v012\shots.mjs` 改；输出到 `shots_v0_1_3\`）
全部走真实流程：只允许 `__WOS1.debug.moveTo/stop/setTimeScale/state` 和 `__WOS1.debug.grantCash(5000)`（测试钱，报告注明）；**禁止直接改 V12Upgrades/V12Stickers/V12Cash 等内部状态摆拍，禁止手动设置描边组可见性/档位来摆拍**（统计时按上面方法临时隐藏再恢复除外）。英雄真实走到贴上投币升级，每升一档后英雄走开再截。全程 0 pageerror/console.error。
必出（缺一不可）：
1. `K2B13_01a_cutter_lv123.png`、`K2B13_01b_grill_lv123.png`、`K2B13_01c_counter_lv123.png`：同一建筑、同一机位（相机参数一致），从左到右 Lv1/Lv2/Lv3，建筑区域放大 ≥3 倍；每格上方/下方用文字标出该档 `内部金线占比 xx.x%（interiorPx/outlinePx）`、外扩量。原始帧存 `shots_v0_1_3\_raw\`。英雄不得挡住建筑。
2. `K2B13_02_knife_closeup.png`：刀图标特写——左边升级瞬间弹出的刀（改后），右边同帧或同档升级贴上的刀，放大 ≥3 倍，标出两者屏幕高度、笔画粗细、主色；最好再附 v0.1.2 弹出刀（来自 `refs_v0_1_3\K2B12box_02_knife_vs_price_closeup.png`）作改前对照。
建议：`K2B13_03_grill_badge_price.png`（⑤ 不回退）、`K2B13_04_upgrade_moment.png`、`K2B13_05_after_fx_1s.png`（颜色恢复、无金圈、英雄不被贴盖）。
`shots_v0_1_3\shots_log.json` 写：每栋每档 outlineStats、Lv2 金线平均宽度与覆盖周长比、描边参数、刀图标高度/笔画粗细/主色（弹出刀 vs 贴上刀，改前 vs 改后）、labelOverlap、materialAudit 升级前后、金圈残留检查、英雄与贴的绘制顺序、errors。

## 收尾（自检全过才算完成）
`npm test` PASS；`npm run build` 生成 `dist/K2_003P01_K2B_v0.1.3.html`；跑截图脚本；写 `CODEX_REPORT_v0_1_3.md`（简体中文）：
- ② 怎么改的（合并/平滑法线方式、外扩量）、内部金线占比的像素统计方法（逐步写清，可复现）与三栋 Lv2/Lv3 数据表（必须写"内部金线占比"字样）、Lv2 可见性数据、对应截图；
- ④ 尺寸未变的证据（改前改后高度）、笔画粗细/颜色改前改后、与贴上刀一致性；
- ⑤ 与三条不回退逐条自检（数据+截图）；
- 截图清单、包大小与 SHA256、config.ts SHA256、v0.1/v0.1.1/v0.1.2 包 SHA256（应未变）、未做/【假设】。
任何一项没过就继续改，不要在报告里写"通过"。
