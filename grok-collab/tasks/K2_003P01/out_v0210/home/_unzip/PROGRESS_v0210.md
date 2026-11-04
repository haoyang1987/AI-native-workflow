# PROGRESS K2B v0.2.10

- 2026-11-04 22:19 Asia/Shanghai：读取指定规则与 BRIEF；确认只处理显示层、05c、STATUS/PROGRESS，CONFIG 锁值保持不动。
- 2026-11-04 22:22 Asia/Shanghai：`src/v12/thief.ts` 将回收飞肉目标从 `V12ThiefCfg.route.steal` 改为 `V12Cfg.stations.counter_shoumaizhuo`，保留 `dropBackFly` 时长。
- 2026-11-04 22:23 Asia/Shanghai：`tools_k2b_v0210/shots_v0210.mjs` 的 05c 改为水平离狼/落桌与离桌位移/`fleeAway` 组合条件；重试窗口改为 15 游戏分钟，05a/05b 保留。
- 2026-11-04 22:24 Asia/Shanghai：运行 `npm test`，exit 0；CONFIG SHA=`1C83BC65C1CFF0C0F12242ED44A93BD0848D9C499A4B04C449B50DF524D582AA`；dist SHA=`BC539BCFD49598DEF5B5C56DEF31C2050AB629C3596EFAE0BDE4FDD797EE32FC`。
- 2026-11-04 22:25 Asia/Shanghai：`node --check tools_k2b_v0210/shots_v0210.mjs` 通过；已写 STATUS，runner 终验仍待执行。
ALL_DONE 2026-11-04 22:25:12 Asia/Shanghai
