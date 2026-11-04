# K2_003P01_K2B v0.2.2 任务书（Codex，公司 PC BJQJPC-0853）

更新：2026-10-29 23:1x（Asia/Shanghai）｜派单：Web 执行端｜模型：gpt-6-astra / ultra / fast（runner 核会话头，不符即 FAIL，不降级）
批准：浩洋 2026-10-29 23:09（任务卡 /workspace/tasks/K2_003P01/TASK.md）——只新增 `v12.stickers.payDwell`=0.4；价格不动。
基线选择：**分支 2**（v0.2.1 尚未 EXIT，不杀 wrapper 173728）——工程自 `k2b_v0_2` robocopy；任务书同时含 (A) 创意五项修版 + (B) payDwell。

## 0. 工作方式（必须遵守）
- 大文件分段用 apply_patch 小块修改，一次只改一处；单次输出别太长；不要整文件重写；不要一次性读完大文件，用 Select-String / 按行号区间读。
- 不要读 runner 脚本（C:\Users\Administrator\k2b_v0_2_2\*.ps1、*.cmd、gate_json_k2b022.cjs）和大日志（codex_k2b022.log*、*.runner.log、任何 >1MB 的日志/JSON）；看 JSON 只取需要的字段。
- 断点续做：工程根目录维护 PROGRESS_v022.md（每完成一步追加一行：时间、步骤、产物路径、结论）。开工先看它在不在：在就从断点继续，不要重做已有证据的步骤。全部完成后在末尾写一行 `ALL_DONE <时间> dist_sha=<SHA>`。
- 只许写：本工程 C:\Users\Administrator\playable_k2\k2b_v0_2_2\ 和 runner 目录 C:\Users\Administrator\k2b_v0_2_2\（只放草稿）。不联网、不装软件、不发消息。不要结束或干扰不是你启动的 codex.exe / node / chrome / powershell 进程（本机还有 v0.2.1 wrapper 173728、v3.6.9.1、Inc-B 等 runner 在跑——**禁止碰**）。
- ripgrep 没装，用 PowerShell Select-String 或 findstr。文本一律 UTF-8 无 BOM。

## 1. 工程、路径、锁定
- 新工程（runner 已准备好，robocopy 自 k2b_v0_2，只排除顶层 dist\、shots*\、_bak*；node_modules 已拷）：C:\Users\Administrator\playable_k2\k2b_v0_2_2\
- 输出包：dist\K2_003P01_K2B_v0.2.2.html（`npm run build` 生成；版本串 meta/title = `K2_003P01_K2B v0.2.2`，已在 tools\build_v12.mjs 里改好）。
- **CONFIG（唯一新键）**：基线 src\config.ts SHA256 = `460B7249E8F8C934EE2871A2DB659287A5AFE971BE6C266E557FDBFC8380A560`（副本锁在 tools_k2b_v022\cfg_base_460B7249.ts）。**只许新增** `stickers.payDwell: 0.4`（即产品键 `v12.stickers.payDwell`）。价格不动：u_guard.cost=150、u_cutter.levels 150/200、milestones.cumSpend=[300,300]。创意五项不得改任何 CONFIG 数值键。收尾：相对基线剥掉 payDwell 行后 SHA 必须回到 460B7249…。
- **锁定脚本（runner 所有，你不许改、删、改名，也不许另写一份替代它们来“证明通过”）**：tools\*（build_v12.mjs、test_v12.mjs、runtime_v12.mjs、three_inline.mjs）、tools_k2b_v022\acc_v022_base.mjs、tools_k2b_v022\bot_v022.mjs、tools_k2b_v022\cfg_base_460B7249.ts、refs_v0_2_2\*。改了即 FAIL。
- 受保护旧包（看门狗核）：K2B v0.1 ~ v0.2 全部已交付包（含 v0.2 E9EBDE83…、v0.1.4 4cd85f56…）、v0.2 / v0.2.1 工程 config（仍为 460B7249）。旧工程只读。若之后 v0.2.1 也 PASS，两包并存，不合并不覆盖。
- 参考（只读）：refs_v0_2_2\K2_003P01_K2B_v0.2_rules_spec.html（规格，SHA c68f6314…）、refs_v0_2_2\K2_003P01_K2B_v0.2_layout_global.png（**点位以它为准**，aaff4bc8…）、refs_v0_2_2\K2_003P01_K2B_v0.2_beat_steal.png、refs_v0_2_2\K2_003P01_K2B_v0.2_beat_choice.png（r2）。

## 2A. 创意策划原文（整段照抄，按此顺序修；全部不改 CONFIG 数值）
```
这版要验证的是「守店还是做饭」，但画面上看不出这个抢劫。按下面顺序修，全部不改 CONFIG：
1.【先查逻辑，可能是结算走错路】bot 的事件里只有 stickerShown:d3/d4→settleStart，没有 d2。spent 已经达到 $310–330，但 CTA 拖到了约 510s。请核对：累计投币 ≥$300 后，是否走了「油金→等 4s→亮 d2→踩上结算」这条路。如果没接上，就是需求要求的逻辑没做完，照规格接上即可，不算数值改动。d3/d4 的 $500 贴沿用底包可以，但不能代替 d2 当结算入口。接上后重跑 bot，每条线各 5 局。如果到 CTA 仍然远大于约 150s，把卡点和数据报给 Jarvis 和产品，不要自己调数值。
2.【量法】income30s 全是 0，说明计数没挂上。请改成从买贴那一帧起累加 sale 和 cashPick 的金额，重量一遍。
3.【叼肉要一眼读懂】狼放大到大约英雄的体型，和猪、熊拉开区别（灰狼加深色背线）。嘴上叼的肉按 ×1.3 叠着显示，肉堆同一帧少一层，空出来的位置放灰盘。狼头上加红色「!」。
4.【护店要看得见】买了篝火线以后，篝火、卧着的雪橇犬和暖橙色守护圈要一眼看到。狼进圈时犬吠，犬头上冒吠叫气泡。重拍对比图：一边是狼在圈里只叼走 1 块，另一边是提速线上 2 只狼同时在叼。
5.【二选一贴】u_guard 的价格贴放到肉堆上层，或者让开肉堆。两张贴的图标要一眼分得出「守」和「做」（犬头对刀）。
交付：叼肉连拍 3 帧（进店、叼、逃）、守/做对比 1 张、两贴同帧 1 张、结算 d2 亮起那一帧、新 bot 表。
```
（"报给 Jarvis 和产品"由上层负责：你只要把卡点和数据写进 STATUS，**不要发任何消息**。）

## 2B. 本次批准：payDwell（唯一 CONFIG 新键）
- 新增 `v12.stickers.payDwell = 0.4`（秒，游戏时间）。
- 两张投币贴 u_guard / u_cutter：英雄站在贴上累计满 0.4s 才开始按 payStep 扣钱；离开贴后**已投的钱保留**（paid 不回退）；路过停留 <0.4s **不扣**。
- 实现建议（非强制，逻辑等价即可）：在 `v12PaySticker` / `v12InteractAtCurrent` 为每张升级贴维护 dwell 计时——在贴半径内累加 dt，≥payDwell 才允许扣款；离开贴把 dwell 清零但保留 `s.paid`。d2 / 其它贴不受影响。
- 价格 / 里程碑 / 狼 / 波次 / 坐标 **一律不动**。

## 3. 执行端开跑前已查到的事实（box 上用 v0.2 包 E9EBDE83 实测 + 读源码，供你核对，不要盲信）
- v0.2 其实**会**发 `stickerShown:d2`：`v12ApplyMilestones()` 里 milestones `cumSpend [300,300] → ['heroToYouJin','revealSettle']` 同帧触发，d2 跟油金同帧亮，**没有「油金后 4s」**（CONFIG 有 `stickers.d1.d2Delay: 4`，代码没用）。
- v0.2 bot 只存最后 20 个事件名，表里看不到 d2 —— 量法问题。
- 引导手指 `v12GuideTarget()` 写死 `cumSpend>=600` 才指向 d2（v0.1.4 残留）；改为「d2 已亮起就指向 d2」。
- 路过误投：g1→熊区直线离 u_guard 约 0.5–0.88 格，这正是 payDwell 要修的体验（本版用 dwell，不挪坐标）。
- income30sAfterChoice=0：改量法见第 2 项。

## 4. 逐项要求
### A1 d2 结算路径
- 累计 ≥$300 → 油金 → 等 4s（用已有 `stickers.d1.d2Delay`，不得新增键、不得写死别的值）→ 亮 d2 → 踩上 → settleStart → CTA。
- d3/d4 不得早于 d2 / settleStart 当入口。d2 亮后引导指向 d2。
### A2 income30sAfterChoice 新量法
- 从**买贴那一帧**起 30s 游戏时间累加 sale + cashPick；另给 choiceT、income30Detail。
### A3–A5 渲染层
- 狼≈英雄体型 + 深色背线；叼肉 ×1.3 叠；肉堆同帧减层 + 灰盘；狼头红「!」。
- 篝火 / 卧犬 / 暖橙守护圈可见；进圈吠叫 + 气泡。
- u_guard 价格贴不被肉堆挡；犬头 vs 刀图标。
### B payDwell
- CONFIG 仅加 `payDwell: 0.4`；两贴行为见 §2B。锁定 acc 会测：站 <0.4s 不扣 / ≥0.4s 才扣 / 离开保留。

## 5. 自测与截图（真实流程；截图禁止摆拍：不调 grantCash、不写 state；只用 debug.moveTo/stop/setTimeScale/state；锁定 acc 自带的 grant 例外）
1. `npm test` PASS。
2. `node tools_k2b_v022\acc_v022_base.mjs`（锁定）→ shots_v0_2_2\acc_v022_base.json，pass=true（含 payDwell 三项、D2a–D2d、CTA 可点、CONFIG 只多 payDwell）。
3. 你自己写 `tools_k2b_v022\acc_v022.mjs` → shots_v0_2_2\acc_v022.json，覆盖 A2–A5 可读性项。runner 收尾会重跑。
4. `node tools_k2b_v022\bot_v022.mjs`（锁定，两线各 5 局）→ bot_v022.json。要求 10 局到 CTA、d2ToSettle=true、configOk（含 payDwell）。**到 CTA 平均远大于 150s 不算 FAIL**（PC 锁定 bot 有 8 倍速/墙钟问题，只标 gap）；卡点写 STATUS。
5. 截图 shots_v0_2_2\：
   - K2B022_01a_steal_enter.png / 01b_steal_bite.png / 01c_steal_escape.png
   - K2B022_02_guard_vs_cook.png
   - K2B022_03_choice_two_pads.png
   - K2B022_04_d2_lit.png
   - shots_log.json
6. 最终包定稿后 1–5 按最终包重跑。

## 6. STATUS（工程根目录 STATUS_K2_003P01_K2B_v0.2.2.md，简体中文）
- 开头：包 SHA256 全长、字节数（≤2,000,000）、CONFIG SHA256 全长（新 SHA，并写明基线 460B7249… + 仅 payDwell）、版本串。
- A1–A5 + B：改动位置、证据、acc/bot 结果；CTA 若仍慢写卡点，标【需 Jarvis/产品】。
- gaps / 【假设】照实写。不要建 box_sync/ 或 zip：runner 在你退出后打包。
