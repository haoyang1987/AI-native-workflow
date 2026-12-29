# BRIEF · K2_003P01 K2B v0.2.9（只改 shots 05c 取帧条件）
> 写于 2026-11-04 08:59 Asia/Shanghai｜Web 按 Jarvis 拍板开｜执行机：公司 PC BJQJPC-0853｜档 gpt-6.1-sol / max / default（禁 priority）｜新会话
> v0.2.8 EXIT FAIL：缺 `K2B028_05c_wolf_flee.png`；根因把「meatRecovered 后 0.08s」与「已离桌 ≥0.55 + fleeAway + 单狼」同时硬交，自然局几乎采不到。本版只改 shots 条件，不开同 BRIEF 硬撞。

## 冻结 / 底座
- 底座优先 v0.2.7 干净复制：包 SHA `562CB19E3B10EBCA97E5AD587F2BC9F12DD5BB9951165046696B0D5A4D6B8072`；工程名 `k2b_v0_2_9`；**不覆盖** v0.2.7 / v0.2.8 目录。
- CONFIG 锁（**整表冻，禁改任何键**）：`1C83BC65C1CFF0C0F12242ED44A93BD0848D9C499A4B04C449B50DF524D582AA`
- 未批不开创意；勿惊浩洋、勿发群。

## 本阶段只做
1. 自 v0.2.7 robocopy 新工程 `k2b_v0_2_9`，再**只改** shots 05c 取帧条件。
2. **05c 创意可读用 OR**：肉在狼↔桌之间 **或** 已落桌可读；**且** 狼明显背离桌边（fleeAway 或离桌可见位移）。**不要**再要求 justLanded≤0.08s 与离桌≥0.55 **同时**成立。
3. 05c 等待提到 **12–15 游戏分钟**；05a/05b 尽量不动。
4. 自然运行取帧，禁摆拍；禁改 `src/**`、CONFIG、acc 断言口径。
5. 硬门仍 shots + acc_base/acc_new（断言不放宽）+ bot；CTA gap 只记不调。
6. 产物前缀：K2B029 / tools_k2b_v029 / shots_v0_2_9 / BRIEF_v029；`dist/K2_003P01_K2B_v0.2.9.html`。

## 禁止
解冻 CONFIG；CTA 调参；升 astra；开 priority；交创意前宣称 PASS；动 Inc-B/K2_002；第三撞同 BRIEF。

## 停止 / 交付
- EXIT PASS → 回拉 zip → Web 等拍是否交创意静音（只看 05c）。
- EXIT FAIL → 写 STATUS **停等拍**，不第三轮硬撞。

## 当前一步 / 下一步 / 软注
- 当前：派公司 PC prep+启动 Codex runner（gpt-6.1-sol/max）。
- 下一步：等 EXIT；父端建看守；FAIL→停等拍。
- 软注：相对 v0.2.8 只放宽 05c 取帧 OR 条件与等待上限，不断言放宽、不改玩法。
