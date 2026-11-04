# BRIEF AI_BOARD S2（2026-11-04 23:20 Jarvis）
浩洋 23:18 批「S2 开工」。
- 目标：只读工作台，三问：谁在跑 / 等浩洋拍板 / 哪里异常。无派活、编辑、写回入口。
- 规格（唯一依据）：/workspace/tasks/AI_APP_LANDSCAPE/workbench_S2_spec.md v2（四态 异常>等拍板>运行中>已完成 + 折叠暂停；分组映射；兼容 status/state；缺字段显示「—」不丢卡；7 条必 FAIL 反例）。
- taskboard 一路固定显示「未接入」，不读不导出（浩洋 23:15 定）；cloudflared 不碰。
- 本段先做数据层 + 页面骨架：扩 gen_board.py 出 data.json schema_version=2，跑过 7 条反例；页面风格沿用 S1r3 A/B 中性骨架，配色等浩洋选定后再套，不阻塞。
- 不部署、不 push、不改任何任务卡与规则。
- 档位：astra max（规则清楚，非复杂判断）；priority 不开；RUNNING.lock 用 state 键 + PID + 心跳；约 1.5h 收尾。
- 交付：out_S2/ 下 data.json、页面 HTML、反例自测日志、STATUS、EXIT（写证据路径 + SHA）。
