# SELFCHECK

- time: 2026-12-10 Asia/Shanghai

- PASS: no U+FFFD in index/admin/data
- PASS: items 110; pending_watch 34; dont_add 42; to_planner 85
- PASS: default view nav label 今日值得跟; PassB labeled 演示试算/未校准
- PASS: event1 independent_channels=2; event2=1 (fixes sample contradiction)
- PASS: SelectBench UI shows 未校准; models 未接入; localStorage 不写回源文件
- PASS: all links come from source data (YouTube/Steam/官网/GP 等，未编造)
- PASS: local server 127.0.0.1:8765 served index/admin/data with HTTP 200
- PASS: node --check on extracted page scripts

## 样稿纠正
- 「仍待看片确认」样稿约 37 → 本页 34
- 建城布防：独立频道 2、作品线索 4（非「4 个独立源」）
- 塔防构筑：独立频道 1、作品线索 2（消除样稿自相矛盾）
- PassB 全程标明演示/未校准

## 未做
- 线上 AdClaw / 8788 / 飞书 / 例程 / Docker / 付费模型 / SelectBench 标注样本
