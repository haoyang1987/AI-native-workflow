# K2_003P01_K2B v0.1.4（小修，只改显示层）

基线：v0.1.3 交付包（`dist/K2_003P01_K2B_v0.1.3.html`，890,013 B，SHA256 `2dffca7d43d80c7fa5be8d183ec06f7d0df17bd245d928ad49ec4cf95e41363b`），源码就是当前目录（复制自 k2b_v0_1_3）。上一轮任务书 `TASK_CODEX_v0_1_3.md`、报告 `CODEX_REPORT_v0_1_3.md`、截图脚本 `tools_k2b_v013\shots.mjs`。
box 对 v0.1.3 的验收：`refs_v0_1_4\box_STATUS_v0_1_3.md`（29/31，两项不过：V2d 烤炉 Lv2 外边界覆盖率、V4a 贴上刀被加粗），box 测试脚本 `refs_v0_1_4\box_acc_k2b_v013.mjs`、`box_viz_v013.mjs`、`box_lib.mjs`，box 截图 `refs_v0_1_4\K2B13box_*.png`、刀纹理 `pad_u_cutter_Lv1.png` / `fxicon_knife_Lv1.png`，数据 `acc_k2b_v013.json`。
v0.1.1 源码副本（只读参考，贴上刀原画法在这里）：`refs_v0_1_4\src_v0_1_1\`；v0.1.1 包：`dist/K2_003P01_K2B_v0.1.1.html`。

## 硬约束（违反即作废）
- `src/config.ts` 一字节都不许动，SHA256 必须仍是 `3a94b0bec06d0b551c89f5084b370a28717b05f7b0b72ed7482ee453b73d7622`。外部看门狗定时核，变了立刻杀会话。
- `dist/` 里的 `K2_003P01_K2B_v0.1.html`、`v0.1.1.html`、`v0.1.2.html`、`v0.1.3.html` 不许改、不许删、不许重建（看门狗同样盯这几份和其它目录里的原件/备份）。
- 构建输出是 `dist/K2_003P01_K2B_v0.1.4.html`（`tools/build_v12.mjs` 已由执行端改好：输出名与 meta/title 版本串都是 `K2_003P01_K2B v0.1.4`，不要再改）。
- 不改 `docs/`、`tools/` 下任何文件（含 `test_v12.mjs`、`three_inline.mjs`、`runtime_v12.mjs`、`build_v12.mjs`）；不改 `refs_*`。新脚本放 `tools_k2b_v014\`。
- 只改显示层；不改经济/逻辑/数值/建筑尺寸；单文件不外链；前 3 秒画面与文本不变。
- 只在当前目录里干活（box_sync 也在当前目录下），不碰这台 PC 上其它任何目录和进程；不要结束任何不是你自己启动的 node/codex/powershell/chrome 进程。
- 这台 PC 没有 `rg`，搜索用 PowerShell `Select-String` 或 `findstr`。

## 本轮只改四项（Jarvis 已定），其他一律不动
1. **覆盖率口径改为凸包/外接口径，不再返工描边。** 金框的定义是「包住建筑的框」，不是贴剪影的描边。v0.1.3 的凸包外壳做法保留（Codex 凸包口径烤炉 Lv2 已是 79%，算过）。自测里把 Lv2 金线覆盖率门（含烤炉 Lv2）改为凸包口径：覆盖率 = 建筑屏幕 mask 凸包边界上 4px 内有描边像素的周长占比，门槛 ≥60%；平均宽 ≥2px；Lv3 宽 > Lv2；Lv1 金线 0 像素；内部金线占比 <15%（v0.1.3 方法不变）继续保持。不要为了贴剪影去改外壳形状。
2. **升级贴（u_cutter）上贴着的刀图标：笔画退回 v0.1.1 的样式**（尺寸、笔画粗细、颜色都回到 v0.1.1；v0.1.3 把它和弹出刀共用了 11px/#1d3047 路径，box 测得贴上刀纹理笔画 6.9→11.2px、屏幕高度 16.1–16.3→16.93px，这是越界）。**只保留升级瞬间弹出刀的加粗加深**（弹出刀 v0.1.3 的 11px/#1d3047、缩放 0.85、屏幕高度 ~14.5px 不动）。两者拆成各自独立的画法/参数。
3. **烤炉 Lv2 金线让开价格贴**：金线不能压在烤炉升级贴（u_grill）的价格区域上（v0.1.3 外壳 renderOrder 35 高于贴纸 30，金线有一段压在价格贴上面）。做法自选（如外壳在价格贴区域内不画/裁掉、或调整绘制顺序让贴纸在金线之上、或局部内缩），但不得破坏第 1 项的凸包覆盖率门与 Lv 角标不压价格。其他两栋/其他档如也有金线压价格贴，一并让开。
4. **售卖桌 Lv3 金框要包住盘子堆**：v0.1.3 售卖桌 Lv3 金框只框住桌子，上面的盘子堆出框了。凸包计算要把售卖桌上的盘子堆（及其它属于售卖桌的可见子物体）纳入，盘子堆的屏幕像素全部在 Lv3 金框（外壳外边界）之内。Lv2 同理尽量包住。

## 不许回退
- Lv 角标不压价格：`__WOS1.debug.labelOverlap()` 三栋每一档 `overlap:false`。
- 闪白后建筑不永久变白（materialAudit 升级前后一致）；旧金圈升级后不残留；英雄画在升级贴之上。
- 无 LineSegments/EdgesGeometry/BoxHelper/Line；`upgradeOutline_<key>` 组与 `userData.role='primary'|'glow'` 命名保持；`__WOS1.debug.outlineStats(key)` 保留。
- 弹出刀尺寸与 v0.1.3 一致（±2%），火焰/金币图标不动。

## 自测（新建 `tools_k2b_v014\acc_v014.mjs` 与 `tools_k2b_v014\shots.mjs`，可从 `tools_k2b_v013\shots.mjs`、`refs_v0_1_4\box_acc_k2b_v013.mjs` 改；走真实流程，只允许 debug.moveTo/stop/setTimeScale/state/grantCash(5000)，禁止改内部状态摆拍）
全套跑（box_acc_k2b_v013 的全部项都要跑，口径按本轮调整），并新增/改成以下检查，结果写 `shots_v0_1_4\acc_v014.json`：
- S：单文件无外链（静态 + 运行时请求 0）、0 pageerror/console.error、体积报字节（≤2 MiB）、版本串 `K2_003P01_K2B v0.1.4`、CONFIG SHA 不变（`src/config.ts` 与包内 meta 都是 3a94b0be…）、v0.1–v0.1.3 包 SHA 不变。
- C1 凸包覆盖率：三栋 Lv2 凸包口径覆盖率 ≥60%、平均宽 ≥2px；Lv3 宽 > Lv2；Lv1 0 像素；三栋 Lv2/Lv3 内部金线占比 <15%。报表列出每栋每档数值。
- K1 贴上刀高度与 v0.1.1 一致 ±2%：用同一方法分别在 v0.1.1 包（`dist/K2_003P01_K2B_v0.1.1.html`）与 v0.1.4 包里，同档同机位测 u_cutter 升级贴上刀的屏幕高度；同时比纹理笔画粗细（±10%）和主色（色差 ≤30）。
- K2 弹出刀仍加粗：弹出刀纹理笔画 ≥ v0.1.3 的 95%（约 11px/128 纹理）、主色仍为深色 #1d3047 附近（色差 ≤30）、屏幕高度与 v0.1.3 一致 ±2%；且弹出刀笔画明显粗于贴上刀（纹理笔画比 ≥1.3）。
- K3 价格贴无金线遮挡：三栋 Lv1/Lv2/Lv3（重点烤炉 Lv2），在升级贴价格文字的屏幕矩形内（外扩 2px），隐藏/显示 `upgradeOutline_<key>` 的像素差 = 0（或描边像素数 0）。
- K4 盘子堆在 Lv3 金框内：售卖桌 Lv3，盘子堆子网格的屏幕投影像素（隐藏盘子堆前后差分得到）100% 落在外壳外边界多边形之内（允许 1px AA）；同时报告 Lv2 的比例。
- 回退项：labelOverlap、materialAudit、金圈残留、英雄在贴之上、无线框对象。
任何一项没过就继续改，不要写“通过”。

## 截图（输出到 `shots_v0_1_4\`，原始帧存 `shots_v0_1_4\_raw\`，540×960 真实流程）
必出（缺一不可）：
1. `K2B14_01_lv123_three_buildings.png`：三栋（切肉机/烤炉/售卖桌）各 Lv1/Lv2/Lv3 并排（3 行×3 列，同机位，放大 ≥3 倍），每格标凸包覆盖率与内部金线占比。
2. `K2B14_02_grill_lv2_price_closeup.png`：烤炉 Lv2 价格贴特写（放大 ≥4 倍），标出价格矩形、矩形内描边像素数（应为 0）；最好附 v0.1.3 同位置对照（`refs_v0_1_4\K2B13box_grill_badge_Lv2.png`）。
3. `K2B14_03_counter_lv3_closeup.png`：售卖桌 Lv3 特写（放大 ≥3 倍），标出盘子堆包围盒与金框外边界、框内占比；可附 v0.1.3 对照（`refs_v0_1_4\K2B13box_counter_Lv3.png`）。
4. `K2B14_04_knife_pad_vs_fx.png`：贴上刀 vs 弹出刀对比（放大 ≥3 倍），标出各自屏幕高度、纹理笔画粗细、主色；附 v0.1.1 贴上刀与 v0.1.3 贴上刀作对照。
5. `shots_v0_1_4\shots_log.json`：每栋每档 outlineStats、凸包覆盖率/平均宽、价格矩形内描边像素、盘子堆框内比例、刀图标数据（v0.1.1/v0.1.3/v0.1.4 贴上刀，v0.1.3/v0.1.4 弹出刀）、labelOverlap、materialAudit、errors。

## 交付
1. `npm test` PASS；`npm run build` 生成 `dist/K2_003P01_K2B_v0.1.4.html`；跑 acc_v014 与 shots。
2. 当前目录写 `STATUS_K2_003P01_K2B_v0.1.4.md`（简体中文，UTF-8）：包 SHA256 全长/字节；四项改法；自测结果逐项（含数值）；未过项如实列出；CONFIG SHA；v0.1–v0.1.3 包 SHA；截图清单；【假设】。
3. box 同步区（由 box 端拉取）：把下列文件复制到当前目录 `box_sync\`（保持子目录），并写 `box_sync\box_sync_manifest.json`（数组，每项 `src`、`dst_box`、`sha256`、`bytes`）：
   - `dist\K2_003P01_K2B_v0.1.4.html` → `/workspace/playable/wos1/K2_003P01_K2B_v0.1.4.html`
   - `shots_v0_1_4\*`（含 `_raw\`、`shots_log.json`、`acc_v014.json`）→ `/workspace/playable/wos1/shots_K2B_v0.1.4/`
   - `STATUS_K2_003P01_K2B_v0.1.4.md` → `/workspace/playable/wos1/STATUS_K2_003P01_K2B_v0.1.4.md`
   同时打一个 `box_sync\xfer_k2b_v014.zip`（含以上全部，保持子目录）。然后结束。
