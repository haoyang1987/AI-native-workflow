# K2_003P01_K2B v0.1.1 显示层交付报告

## 交付结论

显示层补丁已完成，未修改经济、生产、里程碑、结算或 CONFIG 数据。`npm test` 为 PASS；`npm run build` 生成了新的单文件包 `dist/K2_003P01_K2B_v0.1.1.html`。截图脚本运行结果为 PASS，三张截图均有内容，运行期间 `pageerror` 和 `console.error` 均为 0。

## 修改范围

- 新增 `src/v12/upgrade_view.ts`：集中实现升级贴绘制、缩放表、XZ 重叠审计、金色轮廓、升级闪白/箭头/效率图标反馈，以及对应调试快照。
- `src/v12/modules.json`：把 `upgrade_view.ts` 放在 `scene.ts` 前加载。
- `src/v12/scene.ts`：仅对 `u_cutter`、`u_grill`、`u_counter` 接入新贴样式；升级贴使用 `depthTest:false`、`renderOrder:30`；建筑升级改为新的缩放表，关闭暖色 emissive 染色并挂金色轮廓；保留 d1–d5 的原绘制分支。
- `src/v12/chain.ts`：升级完成时触发显示反馈对象，未改变扣款、价格、生产和里程碑逻辑。
- `src/v12/logic.ts`：每帧推进显示反馈对象。
- `src/v12/main.ts`：增加 `levelScales()`、`upgradeFx()`、`upgradeView()`、`overlapReport()` 调试接口，保留原接口。
- `tools/build_v12.mjs`：只更新 meta generator、k2-version、title 为 `K2_003P01_K2B v0.1.1`，以及输出文件名为 `dist/K2_003P01_K2B_v0.1.1.html`；旧 v0.1 包未删除。
- 新增 `tools_k2b_v011/shots.mjs`：使用指定 `puppeteer-core` 与 Chrome 参数，在 `540×960`、`isMobile` 视口下生成截图和 `shots_log.json`。

未修改 `src/config.ts`、`docs/`、`tools/test_v12.mjs`、`tools/three_inline.mjs`、`tools/runtime_v12.mjs`；也未修改当前目录以外的文件。

## 遮挡与升级贴

升级贴沿用 CONFIG 坐标，材质设置为 `depthTest:false`、`depthWrite:false`、`renderOrder:30`，设施不再把贴的价格区域压住；英雄等对象仍按原场景渲染。新贴为白色圆角板、浅灰描边、轻微投影、建筑图标、绿色上箭头、金币和剩余价格、绿色呼吸光，以及已付比例进度弧。d1–d5 仍保持深色半透明底、白角括号和绿色钞票样式。

## 档位缩放与 overlapReport

审计对象为 6 个 station 加 `belt1`、`belt2`，使用 Three.js `Box3` 的 XZ 投影面积，判定阈值为相对 Lv0 增量 `>0.05m²`。实际采用的表如下：

| 建筑 | Lv1 | Lv2 | Lv3 | 回退 | Lv1/Lv2/Lv3 相对 Lv0 增量（m²） |
|---|---:|---:|---:|---|---|
| cutter | 1.08 | 1.16 | 1.25 | 是 | 0.0770 / 0.1846 / 0.3425 |
| grill | 1.08 | 1.16 | 1.25 | 是 | 0.4254 / 0.8835 / 1.4381 |
| counter | 1.10 | 1.22 | 1.35 | 否 | 0 / 0 / 0 |

回退前 cutter 的增量为 `0.1010 / 0.2856 / 0.5635m²`，grill 为 `0.5368 / 1.2486 / 2.1028m²`；回退后已再次测量并写入 `shots_v0_1_1/shots_log.json`。按照任务指定，cutter 与 grill 整栋采用旧值回退表，即使回退复测仍超过阈值也不再改动 CONFIG 坐标或经济参数。counter 三档保留新表。counter 三档均绘制金色轮廓；其他建筑在 Lv>0 时显示金色轮廓，emissiveTint 固定为 `false`。

## 升级瞬间反馈

每次升档创建约 0.55 秒的反馈对象：建筑材质短暂闪白（约 0.18 秒后恢复）、4 个绿色/金色上浮箭头粒子，以及切肉=刀、烤炉=火焰、售卖=金币的 canvas sprite 图标。反馈结束后对象清理；`upgradeFx()` 提供活动对象数和历史记录。

## 截图与日志

- `shots_v0_1_1/K2B11_01_firstcash_3stickers.png`
- `shots_v0_1_1/K2B11_02_lv123_compare.png`
- `shots_v0_1_1/K2B11_03_upgrade_moment.png`
- `shots_v0_1_1/shots_log.json`

三张图片大小分别为 `350178 B`、`352837 B`、`351958 B`，均通过非空白检查；日志记录了 `levelScales`、`upgradeFx`、`upgradeView`、`overlapReport`、包哈希、CONFIG 哈希和错误列表。

## 包与哈希

- 包：`dist/K2_003P01_K2B_v0.1.1.html`
- 大小：`871920 B`
- 包 SHA256：`6fc2e7668b7ed6884d2e9c36b61a548f097489971a7b9b62e3cb1d86880b05d4`
- `src/config.ts` SHA256：`3a94b0bec06d0b551c89f5084b370a28717b05f7b0b72ed7482ee453b73d7622`

## 验证结果

- `npm test`：PASS（既有静态 gate 通过，旧 v0.1 包保留）。
- `npm run build`：PASS，输出新 v0.1.1 包。
- `node tools_k2b_v011/shots.mjs`：PASS，0 pageerror、0 console.error、3 张截图均非空白。
- 前 3 秒未新增 DOM 教学文字；新贴和反馈只在后续状态或截图脚本显式触发时出现。

## 未做/冲突/假设

- overlap 规则要求 cutter/grill 在回退复测仍超阈值时继续使用指定的 `1.08/1.16/1.25`，因此没有移动 CONFIG 坐标，也没有为了消除交叠改动设施布局。
- 截图脚本为稳定复现显示层，使用页面内现有函数和状态变量准备“首次收钱”、Lv1/Lv2/Lv3 与升级瞬间；没有改变正式游戏代码的经济路径。真实经济链路仍由既有 `debug.moveTo`/生产逻辑负责。
- 没有执行完整真实经济通关时长或投放数据验证；本轮目标仅为显示层与静态/headless 验收。
