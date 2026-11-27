# STATUS · AI_BOARD S3

- 结论：`S3 PASS`。
- 已完成：`out_S3/gen_board.py` 扩展 S2 数据模型，输出 `schema_version=3`；枚举任务目录下全部可用 `RUNNING*.lock`，兼容 `state/status/phase/heartbeat/mtime`，保留 `runs[]` 并选择最新 running 心跳为主跑。
- 已完成：每卡补 `pipeline_step`、`dwell_min`、`next_actor`；步骤值限定为 brief/spec 规定的六项，操作者限定为 `浩洋`、`创意`、`Codex`、`Jarvis`、`Web`、`未知`。
- 已完成：顶层已删除 `taskboard`；每卡 `decision.card_link` 均为 `tasks/<ID>/TASK.md`，供只读 `in/render_cards.py` 渲染为 `TASK.html`。
- 反例自测：10/10 PASS，覆盖缺 EXIT、90 分钟残留锁、`waiting_ask`、满载重试、STATUS↔EXIT 冲突、未知、多 RUNNING 锁、无顶层 `taskboard`、非法 `card_link`、缺 `TASK.html`。
- render gate：使用 `in/render_cards.py` 等价临时根目录检查，输出 `1 cards rendered`；处理后 `tasks/AI_BOARD/TASK.html` 存在且链接已改为 `.html`。
- 页面：`out_S3/index.html` 只读 `data.json`，呈现当前步、停留、下一位操作者和异常；未包含外链或写回/派活控件。
- 输入完整性：规则、brief、spec、S2 生成器、refresh 参考脚本、render 参考脚本 SHA 与 brief 给定值一致。
- 范围：未改 `in/`、线上 refresh/render 参考脚本；未部署、未 push、未写 runner EXIT/锁/zip。

