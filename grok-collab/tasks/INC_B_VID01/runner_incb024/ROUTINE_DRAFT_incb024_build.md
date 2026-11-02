# UpdateRoutine create 草稿（子端不能 create routine；请父端 UpdateRoutine）

- action: create（或 update 同名；若旧 routine `Inc-B v0.2.4 排队等 K2 EXIT` 仍在：先 delete）
- name: `Inc-B v0.2.4 改包看守`
- schedule: `CRON_TZ=Asia/Shanghai */15 8-23 * * *`
- timing: flexible；early 2 late 5（若工具支持）
- 草稿写于：2026-11-02 08:58 Asia/Shanghai

## prompt（意图）

看守公司 PC BJQJPC-0853（machineId d812de87-cbd5-4df2-999c-d02ba6616ca1）上 Inc-B v0.2.4 **改包** runner：

- EXIT：`C:\Users\Administrator\inc_b_v0_2_4\EXIT_incb024_build.flag`
- wrapper PID：`C:\Users\Administrator\inc_b_v0_2_4\codex_incb024_wrapper.pid`（启时 **176424**；以文件为准）
- cmd PID：`C:\Users\Administrator\inc_b_v0_2_4\codex_incb024_cmd.pid`（启时 **173144**）
- runner 日志：`C:\Users\Administrator\inc_b_v0_2_4\codex_incb024.runner.log`
- 锁：`/workspace/tasks/INC_B_VID01/RUNNING.lock`（session=incb024_build）
- BRIEF：`/workspace/tasks/INC_B_VID01/BRIEF_INC_B_v0.2.4.md`
- HEADER 已核：gpt-6.1-sol / reasoning max / default；CONFIG 须仍 `C8ACDEC0…`

行为：
1. 无 EXIT：静默；可刷新 RUNNING.lock heartbeat；**不发群、不交创意、不发卡、不扰浩洋、不开第二份 Codex**。
2. wrapper 死且无 EXIT 超过 20 分钟：一对一报父端/Jarvis 后删本 routine。
3. EXIT PASS：读 flag + STATUS 草稿路径；回报父端（dist SHA/体积、CONFIG 须仍 C8ACDEC0…、STATUS、wrapper/cmd PID、BRIEF）；清 RUNNING.lock；**不要**自行开硬门/交创意——由父端或 Web 下一会话启 gate。
4. EXIT FAIL / DONE：按项开修或一对一报父端；结果有终态才报；不擅自升档、不改 CONFIG、不降级。
5. 截止 2026-11-02 23:59 Asia/Shanghai；过截止仍无终态则一对一报后删 routine。
6. 不发群、不 SendToAgent 打扰浩洋、不宣称可交创意。

结果有终态才一对一发给父端/Jarvis。无新进展则不发任何人。
