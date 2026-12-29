# UpdateRoutine create 草稿（执行端无 UpdateRoutine 工具，请父端创建）

- action: create
- name: `Inc-B v0.2.2 硬门看守`
- schedule: `CRON_TZ=Asia/Shanghai */15 10-23 * * *`
- timing: flexible；early 2 late 5（若工具支持）
- 若旧 routine `inc-b-v0-2-2`（改包看守）仍在：先 delete

## prompt（意图）

看守公司 PC BJQJPC-0853（machineId d812de87-cbd5-4df2-999c-d02ba6616ca1）上 Inc-B v0.2.2 硬门 runner：

- EXIT：`C:\Users\Administrator\inc_b_v0_2_2_gate\EXIT_incb022_gate.flag`
- wrapper PID 文件：`C:\Users\Administrator\inc_b_v0_2_2_gate\codex_incb022_gate_wrapper.pid`（启时 174424；以文件为准）
- 进度：`/workspace/playable/wos1/STATUS_INC_B_v0.2.2_progress.md`
- 锁：`/workspace/tasks/INC_B_VID01/RUNNING.lock`
- BRIEF：`/workspace/tasks/INC_B_VID01/BRIEF.md`

行为：
1. 无 EXIT：静默；可刷新 RUNNING.lock heartbeat；不要发群、不要打扰浩洋。
2. wrapper 死且无 EXIT 超过 20 分钟：一对一报 Jarvis（id 5e70bd5f-a81f-454e-ae5d-468c4aafcecc）后删本 routine。
3. EXIT PASS：回拉 zip/包/截图到 box（`/workspace/playable/wos1/` 与 `shots_INC_B_v0.2.2/`）；一对一交创意策划做创意静音；再一对一报 Jarvis（仍不擅自发卡）；然后删本 routine。
4. EXIT FAIL / DONE：按项开修或一对一报 Jarvis；结果有终态才报 Jarvis。
5. 截止 2026-10-31 23:00 Asia/Shanghai；过截止仍无终态则一对一报 Jarvis 后删 routine。
6. 不发群、不 SendToAgent 打扰浩洋、不宣称可交创意除非 EXIT PASS 且已回拉。

结果有终态才一对一发给 Jarvis（Grok Bot id 5e70bd5f-a81f-454e-ae5d-468c4aafcecc）。无新进展则不发任何人。
