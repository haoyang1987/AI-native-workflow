# K2_003P01_K2B v0.1「投币升建筑」STATUS
更新：2026-10-28 11:20（Asia/Shanghai）· 依据：浩洋 2026-10-28 10:18「两条都批」；规格 K2_003P01_K2B_upgrade_spec.html（SHA 095ce3c0… 已核）；布局 e579a544…（已核）

## 1. 包
| 项 | 值 |
|---|---|
| 包 | `/workspace/playable/wos1/K2_003P01_K2B_v0.1.html`（新文件，未覆盖任何旧包） |
| 大小 | 857,825 B |
| 包 SHA256 | `42164ea58ea0d9be3760e0436afdd8e72d56dcaa85f86736aef07f3cb4a36f9c` |
| CONFIG SHA256（src/config.ts） | `3a94b0bec06d0b551c89f5084b370a28717b05f7b0b72ed7482ee453b73d7622`（包内 meta wos1-config-sha 与 `__WOS1_CONFIG_SHA` 一致） |
| 版本串 | meta k2-version / generator / title = `K2_003P01_K2B v0.1` |
| 底座 | K2_003P01 v1.2.10（da239bed…，未改动） |
| 源码 | `/workspace/_k2b_incb/back_k2b/`（PC：`C:\Users\Administrator\playable_k2\k2b_v0_1\`），Codex 报告 `back_k2b/CODEX_REPORT.md` |
| Codex | gpt-6.1-sol · reasoning ultra · service_tier fast；r1 10:23 满载（10:25）→ 等 10 分钟 → r2 10:35 跑通，10:56 完成；**满载重试 1 次**；npm test PASS，Web 构建/测试脚本 SHA 未变 |

## 2. 相对 v1.2.10 的 CONFIG 变更键（box 上逐键 deep-diff 得出，只有以下 8 项）
| 键 | 旧 | 新 |
|---|---|---|
| v12.stickers.firstCashReveal | ['d1','d5'] | ['u_cutter','u_grill','u_counter'] |
| v12.stickers.u_cutter | 无 | pos [16.8,2.8], building cutter_qierouji, levels 200/350/550 · legsPerRaw 2/2/1 · timeMul 0.70/0.50/0.35 |
| v12.stickers.u_grill | 无 | pos [24.5,11.2], building grill_kaorouji, levels 300/450/650 · roastMul 0.75/0.55/0.40 |
| v12.stickers.u_counter | 无 | pos [24.0,0.7], building counter_shoumaizhuo, levels 200/400/600 · revenueMul 1.25/1.50/2.00 |
| v12.stickers.d1.shownAtStartOfS2 | 无 | false |
| v12.stickers.d5.shownAtStartOfS2 | 无 | false |
| v12.stickers.d2.appearOn | 无 | 'milestone'（cost 600 / effect settle 不变） |
| v12.milestones | 无 | cumSpend [200,300,600] → effects [heroToYouJin, bothBelts, revealSettle] |
stations / camera / hero / bear / payStep(5) / proc / queue 基线均未改（deep-diff 证实）。levelEffects 按规格 §6#3「或写进 levels」写入 levels，没有另建 upgrades 键。

## 3. box 自测（headless Chrome，`/workspace/_k2b_incb/test/acc_k2b.mjs`，11:13–11:16）：**18/18 PASS**
S1 大小/版本 · S2 CONFIG SHA · S3 0 外链（静态 + 运行时 0 请求） · S4 0 pageerror/console.error · O1 前 3s 同 v1.2.10（DOM 文本与底座逐条相同）· C0 CONFIG 只改已批键 · C1 新键=规格 §6 · C2 d1/d5/d2/payStep · K1 首收同帧亮三贴、d1/d5/d2 不亮 · K2a 贴在地面层（y=0.14，开 depthTest），设施绘制在贴之上 · K2b 三贴中心射线先命中贴 · K3 三栋按 payStep 5 投币到 Lv3（累计 3700） · K4 切肉每 6 腿出生肉 2→3→3→6（legsPerRaw 3→2→2→1） · K5 烤一块用时 0.967/0.75/0.534/0.40s（≈0.933×1/.75/.55/.40，±0.06） · K6 单客实收 4→5→6→8 张 · K7 累计 200 变油金、300 落两段传送带、600 出 d2（全程没有 d1/d5 的 stickerDone） · K8 建筑逐档缩放 1.08/1.16/1.25 · K9 踩 d2 → 结算（d3/d4 只展示）→ CTA 1 次
- 前两轮 FAIL 都是测试脚本的问题，已修正：run1 量测时英雄站在升级贴上继续付钱；run2 把英雄背上的钞票塔当成了遮挡物。包没有改过。
- 首收前走真实厨环（debug.moveTo，约 35s 墙钟）；升级用的钱是 `debug.grantCash(5000)` 测试加的，没有走真实经济。

## 4. 截图（/workspace/playable/wos1/shots_K2B_v0.1/）
- 开场 t≈1s：`K2B_01_open_t1s.png`；t=3s：`K2B_01b_open_t3s.png`
- 核心操作（首收同帧三升级贴）：`K2B_02_firstcash_3stickers.png`
- 结算/CTA：`K2B_03_settle_cta.png`
- 同一建筑 Lv1/Lv2/Lv3 对比：`K2B_04_lv123_cutter.png` / `_grill.png` / `_counter.png`，合图 `K2B_04_lv123_compare_all.png`（原始单帧在 `_acc/`）
- 日志：`_acc/acc_k2b.json`、`_acc/acc_k2b.log`

## 5. 创意静音门
1. 首收三张升级贴同时亮、不压设施：**过**（K1、K2a；`K2B_02_firstcash_3stickers.png`）。【冲突/观察】规格坐标离设施很近：u_cutter 与切肉台 XZ 重叠 2.86/6.76，u_counter 与售卖桌重叠 0.91/6.76。贴不会盖住设施，但反过来设施会挡住贴的一部分：u_cutter 上缘被切肉台/短带遮住，u_counter 下半（价格数字一带）被售卖桌熟肉盘部分遮住。Codex 只把显示面从 3.4 缩到 2.6，没有动坐标。坐标按规格保留，要不要挪由产品/浩洋定。
2. 每升一档建筑本身有可见变化：**过**（K8；`K2B_04_lv123_*.png`）。【假设】规格没定义档位视觉，做法只在显示层：本体缩放 1.00→1.08→1.16→1.25，逐档加暖自发光，头顶角标 Lv1/Lv2/MAX（Lv3 显示 MAX），升档时有金圈；CONFIG 数值没动。
3. d1/d5 不再作为购买贴出现：**过**（K1 + 全程无 stickerShown/Done:d1/d5；源码里只有 firstCashReveal 循环、d2 里程碑和 d3/d4 结算会调 SetStickerShown）
4. 前 3 秒只有一个可读动作、沿用 v1.2.10、不加新教学字：**过**（O1；`K2B_01_open_t1s.png`、`K2B_01b_open_t3s.png`）

## 6. 已知缺口 / 假设
- 【假设】档位视觉做法见上；建筑 Lv3 角标写 MAX 而不是 Lv3。
- 【假设】只做主推「累计≥600 出 d2」；备选「任意两栋≥Lv2」没做（按价目算 600 一定先到）。
- 【假设】d2 用「已付清外观」，CONFIG 里 cost 仍是 600。
- 【待验证】没有真实经济下的通关时长和吸量数据，不编；等创意静音、浩洋实拖。
- K5 量出的烤时比理论多约 0.02–0.03s，来自 grillBusy 排队和测试轮询粒度，在容差内。
