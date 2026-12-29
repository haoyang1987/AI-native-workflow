# 工作台 S3 规格增量（相对 S2）｜2026-11-05 11:35
> 以 TASK 10:08/11:21 + Jarvis 11:24 为准。

## 1. 数据源
TASK.md / STATUS* / BRIEF* / EXIT* / `RUNNING*.lock`。data.json **不得**含顶层 `taskboard`。

## 2. 锁
枚举 `RUNNING*.lock`（排除 .bak/.tmp/.stale）；兼容 state/status/phase/heartbeat/mtime；`runs[]` 全保留；主跑=running 且心跳最新；waiting_ask 非残留；age>90 且 running→异常。

## 3. pipeline_step
枚举：布局图待审|Codex制作|EXIT自测|创意审|等浩洋实拖/拍板|未知。推不出→未知。附 `dwell_min`、`next_actor`∈{浩洋,创意,Codex,Jarvis,Web,未知}。

## 4. schema=3 与 card_link
保留 S2 字段；追加 pipeline_* / runs[]；删 taskboard。
**card_link**：生成器写出 `tasks/<ID>/TASK.md`（正则 `tasks/[A-Za-z0-9_\-]+/TASK\.md`）。线上 `render_cards.py` 将其渲染为 `tasks/<ID>/TASK.html` 并改写链接。S3 验收：经该脚本处理后链接必须指向存在的 TASK.html。

## 5. 反例（判错即 FAIL）
1–8：缺 EXIT；锁>90min；waiting_ask；capacity_retry；STATUS↔EXIT 冲突；未知；多锁；无 taskboard 键。
9：card_link 非 `tasks/<ID>/TASK.md` 格式 → FAIL。
10：render_cards 后缺对应 TASK.html 或仍为 .md → FAIL。
