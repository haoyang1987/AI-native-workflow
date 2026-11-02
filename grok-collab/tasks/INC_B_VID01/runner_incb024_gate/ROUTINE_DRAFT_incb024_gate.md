# UpdateRoutine create 草稿（子端不能 create routine；请父端 UpdateRoutine）

- action: create
- name: `Inc-B v0.2.4 硬门看守`
- schedule: `CRON_TZ=Asia/Shanghai */15 8-23 * * *`
- timing: flexible；early 2 late 5（若工具支持）

## 已启（本轮）
- machineId: `d812de87-cbd5-4df2-999c-d02ba6616ca1`（BJQJPC-0853）
- EXIT：`C:\Users\Administrator\inc_b_v0_2_4_gate\EXIT_incb024_gate.flag`
- wrapper PID：`C:\Users\Administrator\inc_b_v0_2_4_gate\codex_incb024_gate_wrapper.pid`（启时 **133152**）
- cmd PID：`C:\Users\Administrator\inc_b_v0_2_4_gate\codex_incb024_gate_cmd.pid`（启时 **26416**）
- Codex session id：`01a199e7-af1d-7523-9344-2b093249a432`
- HEADER：`2026-11-02T09:37:54.9536917+08:00` model=`gpt-6.1-sol` reasoning_effort=`max` tier=default（禁 priority）
- runner 日志：`C:\Users\Administrator\inc_b_v0_2_4_gate\codex_incb024_gate.runner.log`
- 锁：`/workspace/tasks/INC_B_VID01/RUNNING.lock`（session=incb024_gate）
- BRIEF：`/workspace/tasks/INC_B_VID01/BRIEF_INC_B_v0.2.4.md`
- 锁死 dist `3DB69019…`（912043B）+ CONFIG `C8ACDEC0…`；档位 gpt-6.1-sol / max / default
- 禁双开；不启 K2 硬门

## prompt（意图）
看守公司 PC 上 Inc-B v0.2.4 硬门 runner：
1. 无 EXIT：静默刷心跳（刷新 RUNNING.lock heartbeat）；不发群、不交创意、不发卡、不扰浩洋。
2. wrapper 死且无 EXIT 超过 20 分钟：一对一报父端后删本 routine。
3. EXIT PASS：回拉 zip/STATUS/shots 到 box（包→`/workspace/playable/wos1/INC_B_P01_v0.2.4.html`；STATUS→`/workspace/tasks/INC_B_VID01/STATUS_INC_B_P01_v0.2.4.md`；图/json→`/workspace/playable/wos1/shots_INC_B_v0.2.4/`）；回报父端交创意静音（**父端交，本看守不交创意/不发卡/不发群**）；清 RUNNING.lock；然后删本 routine。
4. EXIT FAIL / DONE：按项报父端；不擅自升档、不改 CONFIG、不启 K2。
5. 截止 2026-11-02 23:59 Asia/Shanghai；过截止仍无终态则报父端后删 routine。
6. 不发群、不宣称可交创意除非 EXIT PASS 且已回拉并由父端交。

**请父端 UpdateRoutine create**
