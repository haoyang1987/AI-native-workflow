# 相对时间口径补丁（不上线）

- 时间：2026-11-27 Asia/Shanghai
- 依据：浩洋已定，上线前先改相对时间，按数据快照 `generated_at` 计算，不用打开页面的钟。
- 只改下一版页面副本，未改 `/workspace/side-tools/ai-board/` 现网，未改封存的 `company_pc/` 原件，未部署。
- 原件 `company_pc/index.html` sha256 `0471ef6e5ded78b59945a6d0c5415fbdadf44242f1d6ecb542977cbab00844b2`（EXIT 证据，保持不动）
- 补丁页 `clock_fix_20261127/index.html` sha256 `b0799390c27b77390a824c4e2d4a8c8678906db0168b16f204ef6702ab4837a3`
- `data.json` 为指向 `company_pc/data.json` 的符号链接，sha256 `f6f87ba01d7e6ebe63fbdebd318fb20096e3c72f02ddab92707714b8292d9f6f`
- 改动：新增 `snapshotNow()`，`timeSince` 与截止倒计时两处原 `Date.now()` 改为快照时刻。缺 `generated_at` 时显示「时间未写」，不回退墙钟。`setInterval(updateClocks, 60000)` 保留，但不再随墙钟走动。
- 预期（17:00 夹具）：Mac `started_at=16:36:00`、`heartbeat_at=16:57:40` → 已跑 24 分钟，心跳 2 分钟前。
