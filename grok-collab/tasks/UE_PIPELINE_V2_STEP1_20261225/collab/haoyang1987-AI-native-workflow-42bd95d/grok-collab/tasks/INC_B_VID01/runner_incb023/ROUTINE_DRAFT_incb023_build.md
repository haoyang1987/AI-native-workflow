# UpdateRoutine create 草稿（子端不能 create routine；请父端 UpdateRoutine）

- action: create
- name: `Inc-B v0.2.3 改包看守`
- schedule: `CRON_TZ=Asia/Shanghai */15 13-23 * * *`
- timing: flexible；early 2 late 5（若工具支持）
- 若旧 routine `Inc-B v0.2.2 硬门看守` 仍在且已终态：可先 delete；勿与本改包并行开第二份 Codex

## prompt（意图）

看守公司 PC BJQJPC-0853（machineId d812de87-cbd5-4df2-999c-d02ba6616ca1）上 Inc-B v0.2.3 **改包** runner：

- EXIT：`C:\Users\Administrator\inc_b_v0_2_3\EXIT_incb023_build.flag`
- wrapper PID：`C:\Users\Administrator\inc_b_v0_2_3\codex_incb023_wrapper.pid`（启时 **172104**；以文件为准）
- cmd PID：`C:\Users\Administrator\inc_b_v0_2_3\codex_incb023_cmd.pid`（启时 **158636**）
- runner 日志：`C:\Users\Administrator\inc_b_v0_2_3\codex_incb023.runner.log`
- 锁：`/workspace/tasks/INC_B_VID01/RUNNING.lock`（session=incb023_build）
- BRIEF：`/workspace/tasks/INC_B_VID01/BRIEF_INC_B_v0.2.3.md`

行为：
1. 无 EXIT：静默；可刷新 RUNNING.lock heartbeat；**不发群、不交创意、不发卡、不扰浩洋**。
2. wrapper 死且无 EXIT 超过 20 分钟：一对一报父端/Jarvis 后删本 routine。
3. EXIT PASS：读 flag + STATUS 草稿路径；回报父端（dist SHA/体积、CONFIG 须仍 C8ACDEC0…、STATUS、wrapper/cmd PID、BRIEF）；清 RUNNING.lock；**不要**自行开硬门/交创意——由父端或 Web 下一会话启 gate。
4. EXIT FAIL / DONE：按项开修或一对一报父端；结果有终态才报；不擅自升档、不改 CONFIG。
5. 截止 2026-10-31 23:00 Asia/Shanghai；过截止仍无终态则一对一报后删 routine。
6. 不发群、不 SendToAgent 打扰浩洋、不宣称可交创意。

结果有终态才一对一发给父端/Jarvis。无新进展则不发任何人。
