# K2_003P01_K2B v0.1.3 STATUS（收尾）
更新：2026-10-29 11:35（Asia/Shanghai）｜Web前端开发 收尾执行端｜待一对一交 Jarvis，未发群

## 包
- box：`/workspace/playable/wos1/K2_003P01_K2B_v0.1.3.html`
- 890,013 B（≤2 MiB）｜SHA256 `2dffca7d43d80c7fa5be8d183ec06f7d0df17bd245d928ad49ec4cf95e41363b`
- PC 原件 `C:\Users\Administrator\playable_k2\k2b_v0_1_3\dist\K2_003P01_K2B_v0.1.3.html`：同 SHA/同字节，= runner 日志 DIST 行。进度文件里旧记录的 `DCDB9115…/885507B` 是中途产物，最终以 runner 日志为准，已核一致。
- runner：`codex_k2b_v013.runner.log` r11 `EXIT PASS 2026-10-29 02:44:44`（Asia/Shanghai），满载重试 10 次；GATE：codex_exit=0 / npm_test / tools_unchanged / config_ok / packages_ok / dist_v013 全真；8 张 SHOT 齐
- 模型：gpt-6.1-sol / max

## 硬门
| 项 | 结果 |
|---|---|
| CONFIG `src/config.ts`（PC 现值） | `3a94b0bec06d0b551c89f5084b370a28717b05f7b0b72ed7482ee453b73d7622` ✅ 未变 |
| 包内 meta config sha | 同上 ✅ |
| 旧包 v0.1 `42164ea5…` / v0.1.1 `725d507a…` / v0.1.2 `2e8d8871…` | PC 原件与 box 都没变 ✅ |
| 外链 | 静态 0 / 运行时请求 0 ✅ |
| pageerror / console.error | 0 ✅ |

## box 自测：29/31（2 项不过）
脚本 `/workspace/_k2b_v011/test/acc_k2b_v013.mjs` + `viz_v013.mjs`（复制 acc_k2b_v012；V2c 门槛改为 <15%，新增 V2d Lv2 可见性，V4 拆成 V4a 尺寸、V4b 笔画/颜色）；日志 `/workspace/_k2b_v011/test/run_v013.log`、`shots_K2B_v0.1.3/box/_acc/acc_k2b_v013.json`。真实流程：用 debug.moveTo 走到首收，升级费用由 debug.grantCash 补（只是测试现金，和 v0.1.2 同法）。
- 通过：S1 S2 O1 C0 C1 C2 K1 K2a K2b N1 K3 K4 K5 K6 K7 K8 N2 N3 V2a V2b **V2c** V5 **V4b** R3 R2 R1 K9 S3 S4
- **V2c 内部金线占比 <15%：过**（box outlineProbe 独立复算）
  | 建筑 | Lv2 box | Lv2 Codex 报告 | Lv2 包内 outlineStats(box 跑) | Lv3 box | Lv3 Codex |
  |---|---:|---:|---:|---:|---:|
  | 切肉机 | **13.4%**（103/771） | 3.26% | 7.4% | 9.2%（203/2198） | 1.18% |
  | 烤炉 | 2.2%（22/990） | 0.14% | 0.14% | 1.0%（26/2543） | 0.04% |
  | 售卖桌 | 0%（0/579） | 0% | 0% | 0%（0/1237） | 0% |
  v0.1.2 box 同法：切肉机 52%/70%、烤炉 19%/29%、售卖桌 71%/67%，这轮大幅下降。切肉机 Lv2 在 box 口径下离门槛只差 1.6 个百分点（不同机位/时刻数值有浮动）。
- **V2d Lv2 一眼可见：不过**（门槛是执行端定的：覆盖率 ≥60%、平均宽 ≥2px）
  | 建筑 Lv2 | box 外边界覆盖率 | box 平均宽 | Codex 凸包覆盖率 | Codex 平均宽 |
  |---|---:|---:|---:|---:|
  | 切肉机 | 80.5% | 3.40px | 86.8% | 3.25px |
  | 烤炉 | **47.2%** ✗ | 5.62px | 79.2% | 3.18px |
  | 售卖桌 | 66.3% | 2.59px | 71.4% | 2.33px |
  原因：外壳是按屏幕凸包生成的一圈，凹进去的部分（烤炉腿、贴纸两侧）不会贴边。box 按真实剪影外边界算，所以烤炉 Lv2 只有 47%；按 Codex 的凸包周长口径是 79%，算过。Lv3 宽度三栋都比 Lv2 粗（7.5 / 7.5 / 6.0px）✅。看图：Lv2 金线在 540×960 下只有 2–3px 宽，能看见但偏细；烤炉 Lv2 右侧大段没有金线。
- **V4a 刀尺寸与 v0.1.2 一致：不过（贴上刀）**
  - 弹出刀屏幕高度 14.54px，v0.1.2 是 14.89px（−2.4%）✅；sprite 缩放 0.85 没改
  - **升级贴上的刀** 16.93px，v0.1.2 是 16.10–16.31px（+4–5%）✗。查纹理：贴纸 canvas 上刀的笔画从 6.9px 加粗到 11.2px，包围盒每边多出约 2px。Codex 把贴上刀和弹出刀改成了共用一条路径和笔画（11px，#1d3047），所以按 Jarvis 定的口径（只改弹出刀，向贴上刀看齐），贴上刀本身也被改了，超出了范围
- **V4b 弹出刀与贴上刀一致：过**。屏幕笔画 2.13 对 2.38px（比 0.89），深色均值 #1d3047 对 #1f3248（色差 5）。v0.1.2 弹出刀纹理笔画 8.8px（128 纹理），这版 12.0px，加粗加深确认生效。
- ⑤ V5 Lv 角标不压价格（36 个样本 0 重叠）✅；v0.1.1 修好的三条没有回退：R1 不永久变白 ✅、R2 旧金圈不残留 ✅、R3 英雄在升级贴之上 ✅

## 截图
- `/workspace/playable/wos1/shots_K2B_v0.1.3/`：Codex 交的 `K2B13_00_firstcash_3stickers` / `01a_cutter_lv123` / `01b_grill_lv123` / `01c_counter_lv123`（图上标了内部金线占比）/ `02_knife_closeup` / `03_grill_badge_price` / `04_upgrade_moment` / `05_after_fx_1s` + `shots_log.json`
- box 自截：`shots_K2B_v0.1.3/box/`（三栋并排裁切图 `K2B13box_{cutter,grill,counter}_lv123_crop.png`、刀瞬间 `K2B13box_knife_moment_Lv1-3`、角标 `K2B13box_grill_badge_Lv1-3`、开场/首收/CTA；`_acc/` 里有各档原图和刀纹理）
- 看图备注：
  - 烤炉 Lv2 金线有一段压在价格贴上面（外壳 renderOrder 35 高于贴纸 30），是观感小问题，不挡
  - 售卖桌 Lv3 金框只框住桌子，没包住上面的盘子堆
  - Codex 的刀特写里，弹出刀在升级瞬间还处在淡入中，看起来偏浅；纹理本身已经是 #1d3047

## 未过项（如实）
1. V2d：烤炉 Lv2 外轮廓覆盖率按 box 外边界口径是 47%（<60%）；按 Codex 凸包口径是 79%，算过。门槛是执行端自己定的，请 Jarvis 判是否接受凸包口径
2. V4a：升级贴上的刀也被加粗，笔画 6.9→11.2px，刀高 +4–5%。弹出刀尺寸没变。偏离「只改弹出刀」的口径
- 两项都不是硬门（SHA、CONFIG、外链、体积都过）

## 参考
- Codex 报告：PC `C:\Users\Administrator\playable_k2\k2b_v0_1_3\CODEX_REPORT_v0_1_3.md`（box 副本 `/workspace/_k2b_v013/pc_out/CODEX_REPORT_v0_1_3.md`）
- PC npm test：`npm_test_after_v013.txt` PASS
