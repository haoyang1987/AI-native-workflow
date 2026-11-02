# UpdateRoutine create 草稿（子端不能 create routine；请父端 UpdateRoutine）
> Inc-B v0.2.4 **仍排队**：K2 改包已于 2026-11-02 08:24:00 Asia/Shanghai 残留接管重启中；等 K2 EXIT 后再启。

- action: create（或 update 同名）
- name: `Inc-B v0.2.4 排队等 K2 EXIT`
- schedule: `CRON_TZ=Asia/Shanghai */15 8-23 * * *`
- timing: flexible；early 2 late 5（若工具支持）
- 草稿写于：2026-11-02 08:24:00 Asia/Shanghai

## prompt（意图）

看守 Inc-B v0.2.4 **排队态**（未启 Codex）：

- BRIEF：`/workspace/tasks/INC_B_VID01/BRIEF_INC_B_v0.2.4.md`
- 挡机：K2_002P01 `k2002_v37_build` 已重启（wrapper **180480**）；锁 `/workspace/tasks/K2_002P01/RUNNING.lock`
- INC 锁：应**不存在** `/workspace/tasks/INC_B_VID01/RUNNING.lock`（排队期间勿自建）
- 公司 PC BJQJPC-0853：勿抢 K2；K2 无 EXIT PASS 前不启 Inc-B

行为：
1. 若 K2 RUNNING.lock 仍在或 PC 上 k2002 wrapper 仍活：静默；**不发群、不交创意、不发卡、不启第二份 Codex、不抢/清 K2 锁**。
2. 若 K2 EXIT PASS 且锁已删且 PC 无 k2002 活 wrapper：一对一报父端/Web「可启 incb024_build」；附 BRIEF；**不要**自行上 INC 锁或启 runner（由派活岗按 BRIEF §8 启）。
3. 若 K2 再次 EXIT FAIL：一对一报「Inc-B 继续等 / 或请父端定是否释机开 Inc-B」；默认仍等。
4. 若已有 INC RUNNING.lock=incb024_build 或 EXIT_incb024_build：一对一报后删本 routine。
5. 截止 2026-11-02 23:59 Asia/Shanghai；过截止仍排队则一对一报后删 routine。
6. 不发群、不 SendToAgent 打扰浩洋。

结果有终态/可启信号才一对一发给父端。无新进展则不发任何人。
