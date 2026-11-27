# K2_003P01 K2B v0.2.12 BRIEF（家里 PC）
> 写于 2026-11-05 00:50 Asia/Shanghai｜Web 按 Jarvis 00:35 拍板｜机 Haoyang｜档 gpt-6-astra / max / default（禁 priority/fast）｜新会话｜hop=1
> 起因：v0.2.11 重判 DONE（硬门全过），但创意静音不过 05c：狼贴桌、红 ! 还在、头朝桌、肉堆在桌上、看不到回飞。本轮是 05c 第 5 轮、最后一轮自拍。

## 1. 目标一句话
只改显示层，让 05c 一眼看出「狼吼完转身逃离围栏 + 肉沿弧线飞回桌面」，并产出 2–3 张机器可判候选帧。

## 2. 版本与锁
- 工程：C:\Users\Admin\playable_k2\k2b_v0_2_12\（自 v0.2.11 复制；v0.2.11 目录和旧包只读，不覆盖）
- 底座 v0.2.11 dist：45F0F8634505D0247FF9D25EB52C51323A7E832991DF5A0114795EF6C1CB7282
- 本版只升版本串的预构建 dist/K2_003P01_K2B_v0.2.12.html = 616A943DC4F337F205597323F0ED308772B0D5375439C7391DCF2EC0DE8DBEA7；本轮改完显示层后 dist 必须变（等于此值 = 没改，FAIL）
- CONFIG src/config.ts 锁：1C83BC65C1CFF0C0F12242ED44A93BD0848D9C499A4B04C449B50DF524D582AA（整表冻；runner 前后现场重算）
- 前缀 K2B0212；截图目录 shots_v0_2_12；工具 tools_k2b_v0212

## 3. 本阶段只做（一个会话：改显示层 + 改取帧脚本 + npm test + STATUS）
1) 显示层（只许改 src\v12\thief.ts、actors.ts、art.ts、scene.ts；数值不进 CONFIG，显示常量放 thief.ts 的 V12SHOO_DISPLAY 一类显示表）：
   ① 吼后目标狼**转身**（头朝围栏外、背离英雄/桌），明显往围栏外跑开；红 ! 在转身后消失（不再画）。逃跑轨迹只是显示插值，不改 logic/判定/CONFIG 路线和时长。
   ② 飞肉从狼嘴位置沿**弧线**（有抛物高度）飞回桌面落点；回飞期间至少 1 块肉在半空可见。
   ③ 保留：嘴无肉、夹尾、heroToWolfDot>0、吼!气泡/波纹（05b 不变）。
2) 取帧 tools_k2b_v0212\shots_v0212.mjs：
   - 05a/05b 维持；05c 取在**逃开中段**。低 timeScale（≥0.05）细轮询，自然运行，禁止摆拍/写状态/grantCash/pause-and-pose。
   - 05c 产出：主帧 K2B0212_05c_wolf_flee.png + 候选 K2B0212_05c_cand1..3.png（主帧可与最佳候选同帧），全部写进 shots_v0_2_12\shots_log.json 的 shots 数组（每帧仍带原有时间/事件差值/可见性字段）。
   - 05c 每帧（主帧+候选）必须写三项机器字段：`fleeDisp`（number，目标狼相对 CONFIG route.steal 的 xz 位移 ÷ 狼身长；同时写 `wolfBodyLen` 及其取法）、`meatAirborne`（整数，离桌面高度 >0.05 且未落定的飞肉块数）、`redMark`（boolean，红 ! 当帧是否可见）。值按运行时真实状态算，不编。
   - 候选判定（runner 用 cand_k2b0212.cjs 读日志判）：fleeDisp≥1 且 meatAirborne≥1 且 redMark=false。目标 2–3 张；不到 2 张如实写 STATUS（gap，不放宽字段算法）。
3) npm test 一次（≤3 分钟），确认 exit 0、CONFIG 仍 1C83BC65…；可跑 acc_v0212_base / acc_v0212 / shots 冒烟各一次（每次≤5 分钟），全量由 runner 跑。
4) 写 C:\Users\Admin\playable_k2\k2b_v0_2_12\STATUS_K2_003P01_K2B_v0.2.12.md（中文 UTF-8）：版本、完整 dist SHA、完整 CONFIG SHA、改动文件清单、①②③ 各怎么做、05c 字段算法、事实/假设/待验证分栏、已知 gap（cta 179–182s 只记不调数；可读性交创意）。不得假 PASS。PROGRESS_v0212.md 记步骤，最后一行 `ALL_DONE <时间 Asia/Shanghai>`。

## 4. acc 口径（Web 预改并锁，Codex 禁改）
- acc_v0212.mjs：日志允许 05a/05b/05c 主帧 + 0–3 张 05c 候选；原「dropBackFly 或 单狼离桌」改为「05c 各帧三字段齐全」；其他 05c 断言不变（主帧嘴无肉+背离、主帧飞肉可见或刚落桌、主帧夹尾+背离）。
- acc 里对 thief.ts 的源码正则（V12SHOO_DISPLAY、ringMax:6.4、v12ThiefClearMeat、v12Transit、mouthMeatVisible、meatReturning、wolfExclaim、shooJumpUntil、tailTucked 等）必须继续命中——改代码时保留这些标识。
- acc_v0212_base（41 项）锁定不变。

## 5. 禁改
src\config.ts 及 CONFIG 任何数值；src 其余文件（logic/chain/main/hud/settle/styles/upgrade_view/modules/globals/smoud-three）；tools\*；tools_k2b_v0212\acc_*、cfg_*；refs_*；runner 目录（只读）；k2b_v0_2_11 及更早工程；其他任务（echo_merge、echo_s5a_design、ai_board_s2 等）的目录和进程。禁安装、上传、发布、发消息、push、部署。

## 6. 硬门与停止
runner：npm test + CONFIG 前后锁 + dist 已变 + shots + acc_base≥41 + acc_new 全过 + bot 2×5 + v0.2.4 对照。gap（不挡）：cta_slow、候选<2、可读性。
EXIT DONE/PASS → 报 Jarvis 交创意静音；FAIL → 报 Jarvis。v0.2.12 创意再不过：不再自开，Jarvis 整理 05c 报浩洋定。
