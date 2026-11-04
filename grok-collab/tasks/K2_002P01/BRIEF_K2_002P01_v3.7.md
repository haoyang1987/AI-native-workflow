# BRIEF · K2_002P01 v3.7 击退（改包阶段）
> 本会话只做改包；硬门（acc+bot）另开。≤8KB。冲突以 TASK.md 为准。
> 写于 2026-11-01 18:04 Asia/Shanghai｜Jarvis 派｜Web 执行端｜档 gpt-6.1-sol / max / default（禁 priority/fast）

## 1. 目标
在底座 v3.6.9.2 上**只加击退单变量**，升版本 **v3.7**，出新包不覆盖旧包。

## 2. 当前版本 / 锁
- 底座包：`/workspace/playable/k2_v3_6/K2_002P01_v3.6.9.2.html`
- 包 SHA：`4D9C02524E2C60C586F893D69E35EFCBB417A310C493F7A5D568968AB86AC075`（1,907,561 B）
- CONFIG 旧锁：`69BF31D887E9F8EE81B4D29BB4406D87F77A301ABB2537F20D6FB4BFC96EC190`（相对此锁**仅增量 knockback 块**）
- 规则锁：`/workspace/playable/K2_v3_7_knockback_rules.html`（SHA `01B7C5D070888727B2D6255096B14E12123AE80C79D13D44E69A66616B88535A`）
- 执行机：BJQJPC-0853（machineId d812de87-cbd5-4df2-999c-d02ba6616ca1）
- 新工程：`C:\Users\Administrator\playable_k2\k2_phaser_v3_7`（自 k2_phaser_v3_6_9_2 复制，不覆盖旧目录）
- runner：`C:\Users\Administrator\k2_002_v3_7\`
- EXIT：`C:\Users\Administrator\k2_002_v3_7\EXIT_k2002_v37_build.flag`
- session：`k2002_v37_build`
- 产物包名：`dist\K2_002P01_v3.7.html`；版本串 `K2_002P01 v3.7 (CONFIG <新SHA前8>)`

## 3. 冻结与禁改
- 禁改：移速、血量、波次、地贴、扩圈、金币、布局坐标、wall.y、fixedCam、vis.*、射程、费用、友军/图集/绘制层美术
- 禁叠美术；Inc-B / K2B 本轮不碰
- 旧包/旧工程只读；不得真实上传/提交/发布（C14）
- 其余 CONFIG 相对 v3.6.9.2 **全冻**；只许新增 `knockback` 顶层块

## 4. CONFIG 增量（仅此）
```
knockback: {
  dist: { grunt: 16, heavy: 8, boss: 0 },
  duration: 0.10,
  cooldown: 0.12,
  interruptAttack: false,
  flashWhite: 0.08,
  sources: ['soldier','mg','cannon']  // 若代码英雄有直伤则并入 'hero'
}
```
规则摘要：方向=伤害来源→怪推开；不打断攻击；boss 0；闪白≤0.08 + 1 帧压扁弹回；同怪 CD 内不叠；机枪「一顿一顿推」非高频抖。

## 5. 硬门与验收（本阶段）
- 改包 EXIT PASS：新包存在、版本串 v3.7、cfg_diff 仅 knockback、外链 0、npm test 过、STATUS 中文 UTF-8、CONFIG 新 SHA ≠ 旧锁
- 静音口径（写 STATUS，硬门/创意另开）：贴怪砍/扫可读「打中+往回弹」；机枪一顿一顿推
- **本阶段不交创意、不发卡、不宣称可交浩洋实拖**

## 6. 浩洋授权
- 2026-11-01：浩洋批 CONFIG 开改包（Jarvis 派活）→ v3.7 击退
- 产品规则锁见上（2026-10-19）

## 7. 当前一步 / 下一步
- 当前（2026-11-02 08:24:09 Asia/Shanghai）：**改包已重启**。上轮 PC EXIT **FAIL** `BLOCKED all capacity 36 rounds` @ 2026-11-02 03:49:30+08；wrapper/cmd 已死。Web 清残留锁后以 gpt-6.1-sol/max/default 重启：wrapper **180480** cmd **139992**；HEADER PASS @ 08:23:47。工程续做（已有 knockback CONFIG `60AD5D62…` + dist 未过 GATE；缺 STATUS_v3_7/deliverables）。Inc-B 仍排队。
- 下一步：等本轮 EXIT → PASS 则回拉 dist/STATUS/shots → **另开**硬门（acc+bot）；FAIL 再按项修。不交创意、不发卡。

- 2026-11-03 15:44:36 Asia/Shanghai｜Web｜**v3.7 硬门开跑**（session `k2002_v37_gate`，gpt-6.1-sol/max/default，priority 关，新会话不 resume）。PC 15:31:10 释机（r1b CHAIN_FAIL）后确认无 blender/runner/codex exec。runner `C:\Users\Administrator\k2_002_v3_7_gate\`（仿 inc_b_v0_2_4_gate：WAIT600 同档 ≤36、写 EXIT flag、打 box_sync zip）；wrapper 125212，r1 cmd 174520；HEADER `HEADER r1 model=gpt-6.1-sol reasoning_effort=max 2026-11-03T15:44:52+08:00`；r1 46s 撞满载 → WAIT600 #1/36。锁包 690CDDE9… / CONFIG 60AD5D62…；旧 EXIT 归档 `EXIT_k2002_v37_build_prev.flag`。锁：PC `k2_002_v3_7_gate\RUNNING.lock`、box `/workspace/tasks/K2_002P01/RUNNING.lock`。等 `EXIT_k2002_v37_gate.flag`；未交创意、未发卡。

## 8. 已知软注
- 底座 selftest 软项 pathLengthened/edgeHintLive 历史 false 不挡本版（击退无关）
- 英雄是否直伤：以代码为准，有则 sources 加 hero
