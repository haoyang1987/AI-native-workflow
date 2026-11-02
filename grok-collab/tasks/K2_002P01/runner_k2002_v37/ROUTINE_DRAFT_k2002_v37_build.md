# UpdateRoutine create/更新草稿（子端不能 create routine；请父端 UpdateRoutine）

- action: create（若已有同名则 update）
- name: `K2_002P01 v3.7 改包看守`
- schedule: `CRON_TZ=Asia/Shanghai */15 8-23 * * *`
- timing: flexible；early 2 late 5（若工具支持）
- 草稿写于：2026-11-02 08:24:00 Asia/Shanghai（残留接管重启后）

## prompt（意图）

看守公司 PC BJQJPC-0853（machineId d812de87-cbd5-4df2-999c-d02ba6616ca1）上 K2_002P01 v3.7 **改包** runner：

- EXIT：`C:\Users\Administrator\k2_002_v3_7\EXIT_k2002_v37_build.flag`
- wrapper PID：`C:\Users\Administrator\k2_002_v3_7\codex_k2002_v37_wrapper.pid`（本轮 **180480**；以文件为准）
- cmd PID：`C:\Users\Administrator\k2_002_v3_7\codex_k2002_v37_cmd.pid`（本轮 r1 **139992**）
- runner 日志：`C:\Users\Administrator\k2_002_v3_7\codex_k2002_v37.runner.log`
- 锁：`/workspace/tasks/K2_002P01/RUNNING.lock`（session=k2002_v37_build）
- BRIEF：`/workspace/tasks/K2_002P01/BRIEF_K2_002P01_v3.7.md`
- HEADER 已过：`gpt-6.1-sol` / `max` / default（禁 priority/fast）@ 2026-11-02T08:23:47+08:00
- 上轮终态：EXIT FAIL BLOCKED all capacity 36 rounds @ 03:49:30；证据 `/workspace/playable/k2_v3_7/EXIT_k2002_v37_build.FAIL_20261102_034930.flag`

行为：
1. 无 EXIT：静默；可刷新 RUNNING.lock heartbeat；**不发群、不交创意、不发卡、不扰浩洋**。
2. wrapper 死且无 EXIT 超过 20 分钟：一对一报父端/Jarvis 后删本 routine。
3. EXIT PASS：读 flag + STATUS；回报父端（dist 路径/SHA/体积、新 CONFIG SHA、STATUS、wrapper/cmd PID、BRIEF）；清 RUNNING.lock；**不要**自行开硬门/交创意——由父端或 Web 下一会话启 gate（acc+bot）；PASS 后可提醒父端启 Inc-B v0.2.4。
4. EXIT FAIL / DONE：按项开修或一对一报父端；结果有终态才报；不擅自降级/升档；不叠美术。
5. 截止当日 23:59 Asia/Shanghai；过截止仍无终态则一对一报后删 routine。
6. 不发群、不 SendToAgent 打扰浩洋、不宣称可交创意/可发卡。

结果有终态才一对一发给父端/Jarvis。无新进展则不发任何人。
