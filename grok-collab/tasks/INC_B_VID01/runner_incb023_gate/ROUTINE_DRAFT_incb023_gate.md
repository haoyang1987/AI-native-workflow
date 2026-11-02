# UpdateRoutine create 草稿（子端不能 create routine；请父端 UpdateRoutine）

- action: create
- name: `Inc-B v0.2.3 硬门看守`
- schedule: `CRON_TZ=Asia/Shanghai */15 17-23 * * *`
- timing: flexible；early 2 late 5（若工具支持）

## 已启（本轮）
- machineId: `d812de87-cbd5-4df2-999c-d02ba6616ca1`（BJQJPC-0853）
- EXIT：`C:\Users\Administrator\inc_b_v0_2_3_gate\EXIT_incb023_gate.flag`
- wrapper PID：`C:\Users\Administrator\inc_b_v0_2_3_gate\codex_incb023_gate_wrapper.pid`（启时 **177192**）
- cmd PID：`C:\Users\Administrator\inc_b_v0_2_3_gate\codex_incb023_gate_cmd.pid`（启时 **145620**）
- runner 日志：`C:\Users\Administrator\inc_b_v0_2_3_gate\codex_incb023_gate.runner.log`
- 锁：`/workspace/tasks/INC_B_VID01/RUNNING.lock`（session=incb023_gate）
- BRIEF：`/workspace/tasks/INC_B_VID01/BRIEF_INC_B_v0.2.3.md`
- 锁死 dist `BBB39D9A…` + CONFIG `C8ACDEC0…`；档位 gpt-6.1-sol / max / default

## prompt（意图）
看守公司 PC 上 Inc-B v0.2.3 硬门 runner：
1. 无 EXIT：静默；可刷新 RUNNING.lock heartbeat；不发群、不交创意、不发卡、不扰浩洋。
2. wrapper 死且无 EXIT 超过 20 分钟：一对一报父端后删本 routine。
3. EXIT PASS：回拉 zip/STATUS/shots 到 box（`/workspace/playable/wos1/` 与 `shots_INC_B_v0.2.3/`）；回报父端交创意静音；清 RUNNING.lock；然后删本 routine。
4. EXIT FAIL / DONE：按项报父端；不擅自升档、不改 CONFIG。
5. 截止 2026-10-31 23:59 Asia/Shanghai；过截止仍无终态则报父端后删 routine。
6. 不发群、不宣称可交创意除非 EXIT PASS 且已回拉。
