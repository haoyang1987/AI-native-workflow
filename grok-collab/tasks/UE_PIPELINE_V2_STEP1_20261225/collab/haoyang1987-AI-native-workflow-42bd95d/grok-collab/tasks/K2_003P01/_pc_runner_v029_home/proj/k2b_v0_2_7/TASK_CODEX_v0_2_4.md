# K2_003P01_K2B v0.2.4 任务书（Codex，公司 PC BJQJPC-0853）

更新：2026-10-30 ~15:20（Asia/Shanghai）｜派单：Web 执行端｜模型：gpt-6-astra / ultra / fast（runner 核会话头，不符即 FAIL，不降级）
批准：浩洋 2026-10-30 15:10 实拖 v0.2.3 反馈「这个狼出现之后主角好像也没法战斗啊」→ 决定：**保留靠近吓跑规则，把驱赶反馈做明显**（挥手/吼叫动作 + 狼受惊跳开）。经 Jarvis 转达。
基线：v0.2.3（包 SHA 66CECCC8…ECFD9，915741B）。本轮升版 **v0.2.4**，不改 v0.2.3 已交付包。**只改显示层**。

## 0. 工作方式（必须遵守）
- 大文件分段用 apply_patch 小块修改，一次只改一处；单次输出别太长；不要整文件重写；不要一次读完大文件，用 Select-String / 按行号区间读。
- 不要读 runner 脚本（C:\Users\Administrator\k2b_v0_2_4\*.ps1、*.cmd、gate_json_k2b024.cjs）和大日志（codex_k2b024.log*、*.runner.log、任何 >1MB 的日志/JSON）。
- 断点续做：工程根目录维护 PROGRESS_v024.md（每完成一步追加一行：时间、步骤、产物、结论）。开工先看它在不在：在就从断点继续。全部完成后末尾写 `ALL_DONE <时间> dist_sha=<SHA>`。
- 只许写：本工程 C:\Users\Administrator\playable_k2\k2b_v0_2_4\ 和 runner 目录 C:\Users\Administrator\k2b_v0_2_4\（只放草稿）。不联网、不装软件、不发消息。不要结束或干扰不是你启动的进程。
- ripgrep 没装，用 PowerShell Select-String 或 findstr。文本一律 UTF-8 无 BOM。

## 1. 工程、路径、锁定
- 工程：C:\Users\Administrator\playable_k2\k2b_v0_2_4\（自 k2b_v0_2_3 robocopy，已排除 dist/shots_v0_2_3）
- 输出包：dist\K2_003P01_K2B_v0.2.4.html（`npm run build`；版本串 meta/title = `K2_003P01_K2B v0.2.4`，已在 tools\build_v12.mjs）
- **CONFIG 锁死**：src\config.ts SHA256 必须保持 `1C83BC65C1CFF0C0F12242ED44A93BD0848D9C499A4B04C449B50DF524D582AA`。`v12.thief.pace.shooRadius=4.0`（4 格驱赶半径）及 speedFlee/dropBackFly 等**全冻**。需要的新显示参数（动作时长、波纹大小等）写成显示层模块内常量，**不许进 config.ts**。改 CONFIG 即 FAIL。
- **锁定脚本（不许改/删/改名/另写替代）**：tools\*、tools_k2b_v024\acc_v024_base.mjs、tools_k2b_v024\bot_v024.mjs、tools_k2b_v024\cfg_lock_1C83BC65.ts、tools_k2b_v024\cfg_base_460B7249.ts、refs_v0_2_2\*、refs_v0_2_4\*。看门狗每 15s 核 SHA，含全部旧包（v0.2.3 66CECCC8、v0.2.2 4DD97E27、v0.2 E9EBDE83、v0.1.4 4cd85f56 等）和旧工程 config，变了立即杀进程。
- 旧目录 tools_k2b_v023\ 等只读参考，别用它们出证据。

## 2. 需求（只改显示层；规则、半径、数值不动）
现状：英雄靠近狼 4 格内狼就被吓跑（src\v12\thief.ts `v12ThiefUpdateOne` / `v12ThiefDropRecovered` 等），但画面上没有任何「英雄在赶狼」的反馈，浩洋以为主角没法战斗。**不加战斗、不加血条、不加伤害数字、不加金额字。**
1. **英雄吼叫/挥手**：英雄进入狼 4 格范围（与现有吓跑判定**同一帧**、用同一判定结果，不另起判定）时，英雄播挥手或吼叫动作 + 吼叫气泡（如「吼!」图标/符号气泡，**不要金额字**）或向外扩散的波纹，持续约 0.3–0.5s。预期改 src\v12\thief.ts / actors.ts / art.ts 的显示部分。
2. **狼受惊**：同帧狼头顶弹出「!」，身体先往后弹跳一下（小跳 + 压缩回弹），然后**夹尾逃跑**（尾巴下垂贴身、身体前倾、背向英雄/朝画面外），要一眼看出是**逃离画面**，不是被赶回原路（修掉 v0.2.3 截图 refs_v0_2_4\BAD_v023_01c_escape_looks_driven_back.png 的问题）。逃跑方向/朝向/出画属于表现，可以在 thief.ts 显示层调整；但**不得改变**吓跑判定、半径、咬肉次数、丢肉/回收结算、波次和 CONFIG。
3. **松口的肉跳回桌上**：狼被吓时叼着的肉要明显弹跳回售卖桌（弧线 + 落桌小弹），桌上肉堆同帧恢复可见。沿用已有 dropBackFly 时长（CONFIG 不动），只加强表现。
4. 若你改动了逃跑路径终点/时序等任何会影响模拟结果的地方，在 STATUS 写明，且 bot_v024.json **不许**写 reuse 标记（runner 会跑锁定 bot）。纯表现改动则可写 reuse 标记（见 §3.4）。

## 3. 自测与截图（真实流程；禁止摆拍 grantCash/写 state；只用 debug.moveTo/stop/setTimeScale/state；锁定 acc 自带 grant 除外）
1. `npm test` PASS（含 CONFIG 精确锁 1C83BC65）。
2. `node tools_k2b_v024\acc_v024_base.mjs`（锁定，原 41 项）→ shots_v0_2_4\acc_v024_base.json，pass=true。**勿放宽**。
3. `tools_k2b_v024\acc_v024.mjs`（已从 v0.2.3 的 18 项复制并改好路径；你负责扩充）→ shots_v0_2_4\acc_v024.json：**保留原 18 项**，再加**至少 3 项**驱赶断言，例如：吼叫/挥手与吓跑同帧触发（事件日志同帧/同 tick）、动作时长 0.3–0.5s、狼「!」+后跳+逃跑朝向背离英雄并出画、肉回桌事件与桌上肉数恢复、CONFIG 中 shooRadius 仍 4.0、包内无血条/伤害数字/金额字新增。runner 要求 total ≥ 21 且全过。runner 收尾会重跑。
4. Bot：纯表现改动时写 `shots_v0_2_4\bot_v024.json`：
   ```json
   {"reuseV022Box":true,"note":"逻辑未改、驱赶仅显示层；bot 表沿用 v0.2.2/v0.2.3 box 10/10，待 box 1× 重测","source":"refs_v0_2_4/bot_box_v022_table.md"}
   ```
   否则跑锁定 `bot_v024.mjs` 两线各 5 局并报变更。最终 bot 以 box 1× 重测为准（Web 做），PC 只作参考。
5. 截图 shots_v0_2_4\（命名必须，真实流程拍）：
   - **驱赶三连拍**：K2B024_05a_approach.png（英雄走近叼肉的狼，刚到 4 格边缘前）、K2B024_05b_roar.png（进入 4 格那一刻：英雄吼叫/挥手 + 气泡/波纹 + 狼「!」后跳 + 肉弹起）、K2B024_05c_wolf_flee.png（狼夹尾逃离画面、肉已回桌）。
   - 回归：K2B024_01a_steal_enter.png / 01b_steal_bite.png / 01c_steal_escape.png、K2B024_02_guard_bought.png、K2B024_02_cook_bought.png、K2B024_02_guard_vs_cook.png、K2B024_03_choice_two_pads.png、K2B024_04_d2_lit.png
   - shots_log.json（每张图的游戏时间、英雄-狼距离、事件，05b 须记录同帧的吓跑事件和吼叫事件）
   - 截图脚本 tools_k2b_v024\shots_v024.mjs 已从 v0.2.3 复制改好路径，你补 05a/05b/05c。
6. 最终包定稿后 1–5 按最终包重跑/重拍。

## 4. STATUS（工程根 STATUS_K2_003P01_K2B_v0.2.4.md，简体中文）
- 开头：包 SHA256 全长、字节数（≤2,000,000）、CONFIG SHA256 全长（必须 1C83BC65…）、版本串、外链数（必须 0）。
- 显示层改动位置、驱赶反馈说明（时长、同帧机制）、证据路径、acc 结果（base x/41、new x/≥21）、bot 说明（reuse 或满跑；box 1× 重测待 Web）、截图清单。
- CTA GAP：只报不调（约 196s）。gaps / 【假设】照实写。不要建 box_sync/ 或 zip：runner 在你退出后打包。
