# K2_003P01 K2B v0.2.11 BRIEF（家里 PC）
> 写于 2026-11-04 Asia/Shanghai｜Web 按 Jarvis 拍板｜机 Haoyang｜档 gpt-6-astra / max / default（禁 priority）｜新会话｜hop=1
> 起因：v0.2.10 EXIT FAIL hard_gate=acc_new 32/33（05c visibleWolfCount=2, dropBackFlyMid=false, delta=0.044）；另 bot 门因 puppeteer 路径指向 C:/Users/Administrator 未跑。

## 1. 目标一句话
只改 05c 取帧，让 05c 画面看得出飞肉回程或狼离桌，并过 acc_new；src/CONFIG 不动。

## 2. 版本与锁
- 工程：C:\Users\Admin\playable_k2\k2b_v0_2_11\（自 v0.2.10 复制；不覆盖 v0.2.10 目录与旧包）
- 底座 v0.2.10 dist：BC539BCFD49598DEF5B5C56DEF31C2050AB629C3596EFAE0BDE4FDD797EE32FC（922516B）
- 本版 dist 只升版本串：dist/K2_003P01_K2B_v0.2.11.html = 45F0F8634505D0247FF9D25EB52C51323A7E832991DF5A0114795EF6C1CB7282（npm test 后必须仍等于此值）
- CONFIG src/config.ts 锁：1C83BC65C1CFF0C0F12242ED44A93BD0848D9C499A4B04C449B50DF524D582AA（整表冻，禁改）
- 前缀 K2B0211；shots_v0_2_11；tools_k2b_v0211

## 3. 本阶段只做（一个会话）
1) 改 tools_k2b_v0211\shots_v0211.mjs 的 05c 取帧：
   - 优先：飞肉水平回程中段取帧（飞肉可见、已水平离狼 ≥0.45、尚未落桌；目标狼 state=shoo 且 meatReturning，wolfShooed 后 0.10–0.25 游戏秒内 = acc 的 dropBackFlyMid）。
   - 取不到：等目标狼实际位移 ≥0.9（相对 CONFIG route.steal 实测 xz），且画面单狼优先（visibleWolfCount=1、两狼不重叠）；该帧 shots_log 的 leaveTableVisible 必须为 true。
   - 05c 画面必须看得出回程或离桌。自然运行取帧，禁止摆拍/写状态。05a/05b 维持。
   - 两条路径都还须同时满足 acc 其他 05c 断言（嘴无肉且背离英雄、飞肉可见或落桌≤0.08s、红 !/夹尾）；取不到就写 STATUS 如实报，不得放宽。
2) bot_box1x_v0211.mjs 第 11 行 puppeteer 路径 Web 已改为按 os.homedir 自动取；Codex 不必动，确有问题只许改第 11 行（其他行 runner 守护）。
3) npm test 一次；写 STATUS（中文 UTF-8，含 dist/CONFIG 全 SHA、改动清单、事实/假设/待验证）；PROGRESS 末行 ALL_DONE。

## 4. acc 口径（Web 已按 Jarvis 拍板预改并锁定，Codex 禁改）
acc_v0211.mjs L86：dropBackFlyMid 条件不放宽，只与「单狼 + 目标狼位移≥0.9 + 离桌可见」并列成二选一。其余断言与 acc_v0211_base 不变。

## 5. 禁改
src/**（含 thief.ts）、CONFIG/CTA、tools\build|test|runtime|three_inline、acc_*、cfg_*、refs_*、runner 目录（bot 第 11 行除外）、其他工程/进程（ECHO_MERGE/AI_BOARD/Inc-B/K2_002/旧 k2b）。禁上传发布。

## 6. 硬门与停止
runner：npm test + shots + acc_base≥41 + acc_new 全过 + bot 2×5 + v0.2.4 对照；cta_slow 只记不挡。
EXIT PASS→报 Jarvis 再静音交创意；FAIL→停下报 Jarvis，不开下一轮。
