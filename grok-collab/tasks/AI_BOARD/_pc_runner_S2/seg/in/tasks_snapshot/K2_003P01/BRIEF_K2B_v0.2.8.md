# BRIEF · K2_003P01 K2B v0.2.8（只重采 05c）
> 写于 2026-11-04 06:15 Asia/Shanghai｜Web 按创意静音不过开｜执行机：公司 PC BJQJPC-0853｜档 gpt-6.1-sol / max / default（禁 priority）｜新会话

## 冻结 / 底座
- 上一包 v0.2.7：`/workspace/playable/k2b_v0_2_7/K2_003P01_K2B_v0.2.7.html` SHA256 `562CB19E3B10EBCA97E5AD587F2BC9F12DD5BB9951165046696B0D5A4D6B8072`
- CONFIG 锁（**整表冻，禁改任何键**）：`1C83BC65C1CFF0C0F12242ED44A93BD0848D9C499A4B04C449B50DF524D582AA`
- zip：`/workspace/tasks/K2_003P01/out_v027/xfer_k2b027.zip`
- 创意不过点（2026-11-04）：05c「回桌肉」不可读（飞肉叠狼同点仅抬高 y）；「逃开」弱（狼仍贴桌边，相对 05b 几乎未动）。05a/05b 过。

## 本阶段只做
1. 新工程自 v0.2.7 复制（如 `k2b_v0_2_8`），**不覆盖**旧目录/旧包。
2. **只改** shots 取帧脚本（05c 时机）；**禁改** `src/**`、CONFIG、acc 断言口径、玩法。
3. 05c 必须同时满足创意可读：
   - 飞肉已离开狼嘴（非叠在狼头顶/同点）；
   - 肉块在狼↔桌之间，或刚落桌（recoveredMeat/飞行轨迹可读）；
   - 狼明显背离/离开桌边（相对 05b 有可见位移，不像仍在抢桌）。
4. 自然运行取帧，禁止事件驱动摆拍/作弊改状态。
5. 05a/05b 取帧逻辑尽量保持；若必须动 05a/05b 只为对齐时间轴，STATUS 写明。
6. 硬门：shots + acc_base/acc_new（断言不放宽）+ bot 对照；CTA_SPEED 仍只记 gap（>180s 不 FAIL、**不调数**）。
7. 产物：`dist/K2_003P01_K2B_v0.2.8.html`；STATUS；shots `K2B028_05a/b/c`；xfer zip 回 box。

## 禁止
解冻 CONFIG；CTA 调参；升 astra（本轮规则清楚用 sol）；开 priority；交创意前宣称 PASS；动 Inc-B/K2_002。

## 停止 / 交付
- EXIT PASS（或 DONE+同一 CTA gap）→ 回拉 zip → Web 交创意静音（只看 05c）。
- EXIT FAIL → 写 STATUS 停等拍，不第三轮硬撞。

## 当前一步 / 下一步 / 软注
- 当前：v0.2.8 runner 已 HEADER PASS（gpt-6.1-sol/max session=01a1a37e… wrapper_pid=186136）；等 EXIT，父端建看守。
- 下一步：创意过 → 报 Jarvis 发卡浩洋实拖。
- 软注：Jarvis 已接受 v0.2.7 DONE+gap 口径；本版只修静音可读，不碰 CTA 数值。
