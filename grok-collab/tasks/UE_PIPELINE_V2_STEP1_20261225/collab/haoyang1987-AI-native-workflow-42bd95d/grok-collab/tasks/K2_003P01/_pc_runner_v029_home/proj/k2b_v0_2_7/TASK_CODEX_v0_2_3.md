# K2_003P01_K2B v0.2.3 任务书（Codex，公司 PC BJQJPC-0853）

更新：2026-10-30 ~10:36（Asia/Shanghai）｜派单：Web 执行端｜模型：gpt-6-astra / ultra / fast（runner 核会话头，不符即 FAIL，不降级）
批准：创意策划 2026-10-30 ~10:36 一对一——**v0.2.2 静音不过（显示层；硬门不挡）**。硬门过，**不要重开逻辑/数值/CONFIG**。只修显示层并重采证据。升版 **v0.2.3**（改包必升，不覆盖 v0.2.2）。
Jarvis 边界：不改 CONFIG 的表达类小项可做；本轮 CONFIG 锁死。

## 0. 工作方式（必须遵守）
- 大文件分段用 apply_patch 小块修改，一次只改一处；单次输出别太长；不要整文件重写；不要一次性读完大文件，用 Select-String / 按行号区间读。
- 不要读 runner 脚本（C:\Users\Administrator\k2b_v0_2_3\*.ps1、*.cmd、gate_json_k2b023.cjs）和大日志（codex_k2b023.log*、*.runner.log、任何 >1MB 的日志/JSON）；看 JSON 只取需要的字段。
- 断点续做：工程根目录维护 PROGRESS_v023.md（每完成一步追加一行：时间、步骤、产物路径、结论）。开工先看它在不在：在就从断点继续，不要重做已有证据的步骤。全部完成后在末尾写一行 `ALL_DONE <时间> dist_sha=<SHA>`。
- 只许写：本工程 C:\Users\Administrator\playable_k2\k2b_v0_2_3\ 和 runner 目录 C:\Users\Administrator\k2b_v0_2_3\（只放草稿）。不联网、不装软件、不发消息。不要结束或干扰不是你启动的进程（本机还有 E1=k2b_v0_2_1 wrapper **181136**、及其他 runner——**禁止碰**，尤其勿碰 EXIT_k2b021 / start_k2b_v0_2_1 / k2_v3_6_9_2 / inc_b_v0_2_1_soft）。
- ripgrep 没装，用 PowerShell Select-String 或 findstr。文本一律 UTF-8 无 BOM。

## 1. 工程、路径、锁定
- 工程：C:\Users\Administrator\playable_k2\k2b_v0_2_3\（自 k2b_v0_2_2 robocopy，已排除顶层 dist/shots）
- 输出包：dist\K2_003P01_K2B_v0.2.3.html（`npm run build`；版本串 meta/title = `K2_003P01_K2B v0.2.3`，已在 tools\build_v12.mjs）
- **CONFIG 锁死**：src\config.ts SHA256 必须保持 `1C83BC65C1CFF0C0F12242ED44A93BD0848D9C499A4B04C449B50DF524D582AA`（= v0.2.2；相对基线 460B7249… 只多 payDwell:0.4）。副本锁在 tools_k2b_v023\cfg_lock_1C83BC65.ts。价格/坐标/波次/护店半径等**全冻**。改 CONFIG 即 FAIL。
- **锁定脚本（不许改/删/改名/另写替代）**：tools\*（build/test/runtime/three_inline）、tools_k2b_v023\acc_v023_base.mjs、tools_k2b_v023\bot_v023.mjs、tools_k2b_v023\cfg_lock_1C83BC65.ts、tools_k2b_v023\cfg_base_460B7249.ts、refs_v0_2_2\*、refs_v0_2_3\*。
- 受保护旧包（看门狗）：含已交付 v0.2.2（4DD97E27…）、v0.2（E9EBDE83…）、v0.1.4（4cd85f56…）等。旧工程只读。

## 2. 创意拒因（照做；全部不改 CONFIG）
问题证据（只读）：refs_v0_2_3\BAD_v022_01b_orange_ball.png（售卖桌前橙色小球体+白冠/!）、refs_v0_2_3\BAD_v022_02_guard_unbought.png（仍停在两张 $150 未买态）。

1. **叼肉三连拍仍一眼读不出**：重做狼视觉——咬帧须 **狼体≈英雄体型、嘴上肉摞×1.3、红!**，并重采 **进→叼→逃** 三连拍；桌层变矮须同帧可见。路线/咬肉次数/速度/波次 CONFIG **不改**。预期改 `src\v12\thief.ts` / `art.ts` / `scene.ts` 等显示层。
2. **护店买后不可见**：旧 02 停在未买 $150。须补：**买篝火后一帧**（雪橇犬+篝火+暖橙圈，最好狼进圈吠退）+ **买提速后同构图一帧**，作守/做对比。
3. 两贴同帧价格可读、未被肉堆完全挡住 —— ⑤软过；图标尽量 **犬头 vs 刀**（现状偏工具/厨帽，顺手改，不单卡）。
4. CTA avg≈196s 高于约 150：记 GAP，不挡本门；**改数值须浩洋批，本轮禁止**。

## 3. 自测与截图（真实流程；禁止摆拍 grantCash/写 state；只用 debug.moveTo/stop/setTimeScale/state；锁定 acc 自带 grant 除外）
1. `npm test` PASS（含 CONFIG 精确锁 1C83BC65）。
2. `node tools_k2b_v023\acc_v023_base.mjs`（锁定）→ shots_v0_2_3\acc_v023_base.json，pass=true（含 payDwell 三项、D2a–D2d、CTA 可点、CONFIG=锁）。**勿放宽**。
3. 自写 `tools_k2b_v023\acc_v023.mjs` → acc_v023.json，覆盖狼可读 / 护店买后可见 / 两贴图标与价格可读。runner 收尾重跑。
4. Bot：本轮应**零逻辑变更**。优先写 `shots_v0_2_3\bot_v023.json` 为 reuse 标记：
   ```json
   {"reuseV022Box":true,"note":"逻辑未改、bot 表沿用 v0.2.2 box 10/10","source":"refs_v0_2_3/bot_box_v022_table.md"}
   ```
   并在 STATUS 写明「逻辑未改、bot 表沿用 v0.2.2 box 10/10」。若你改动了任何逻辑路径，则必须跑锁定 `bot_v023.mjs` 两线各 5 局且报变更。
5. 截图 shots_v0_2_3\（命名必须）：
   - K2B023_01a_steal_enter.png / 01b_steal_bite.png / 01c_steal_escape.png（进→叼→逃；咬帧达标；桌层变矮同帧）
   - K2B023_02_guard_bought.png（**已买**篝火后：犬+火+暖橙圈，最好狼进圈吠退）
   - K2B023_02_cook_bought.png（买提速后同构图）
   - K2B023_02_guard_vs_cook.png（守/做对比）
   - K2B023_03_choice_two_pads.png（两贴同帧价格可读）
   - K2B023_04_d2_lit.png
   - shots_log.json
6. 最终包定稿后 1–5 按最终包重跑/重拍。

## 4. STATUS（工程根 STATUS_K2_003P01_K2B_v0.2.3.md，简体中文）
- 开头：包 SHA256 全长、字节数（≤2,000,000）、CONFIG SHA256 全长（必须 1C83BC65…）、版本串。
- 显示层改动位置（thief/art/scene 等）、证据路径、acc 结果；bot 沿用说明；CTA GAP。
- gaps / 【假设】照实写。不要建 box_sync/ 或 zip：runner 在你退出后打包。
