# 换版前基线备份（未覆盖 s2.bak_pre_s3_20261105_142435）
# 备份时刻: 2026-11-27 14:32:20 Asia/Shanghai

## 现行 s2 源（备份后 SHA 与现文件一致）
- s2/gen_board.py sha256=4d6b84f3635210b861547fcfda11203a119fe8d65baef6d0c2e6e9a345d28e81  (expected baseline 4d6b84f3635210b861547fcfda11203a119fe8d65baef6d0c2e6e9a345d28e81)
- s2/index.html sha256=8545f199e9d309cebfd9b31c3d0144e73a39d56f5a64670606cf34e02b926031  (expected baseline 8545f199e9d309cebfd9b31c3d0144e73a39d56f5a64670606cf34e02b926031)
- s2/render_cards.py 未改、未复制，当前 sha256=b0ef1c0ec0973d4ee014ebcead0e2cb229fbc3531c59d34d6dc4a8b141bb022e  (expected b0ef1c0ec0973d4ee014ebcead0e2cb229fbc3531c59d34d6dc4a8b141bb022e)

## public 快照
- public/index.html sha256=8545f199e9d309cebfd9b31c3d0144e73a39d56f5a64670606cf34e02b926031
- public/data.json sha256=6b6c1e428d15d184242da63efd2d83ec3338f66553ea369d3cabb0d3f950d429
- schema_version=3
- generated_at=2026-11-27T14:30:10+08:00
- tasks=22
- .last_deployed_hash=9085bbd79f1d286d6eabfb61b97699c32d2365f26d3e258929f4126922b79df3

## 换版前最近一次已部署（refresh.log）
- 2026-11-27 14:30:21 UTC+8 Version ID: 6f56610c-45f9-4b56-b8da-149ca50484e5 (hash 9085bbd79f1d)
- 父端转述的 14:20:11 / 273520d5-2f67-4fff-8088-0840804c4aa2 是更早一轮；其后 cron 又刷了 14:30，源 SHA 仍为旧 S2/S3 页。

本目录仅备份，未改 wrangler.jsonc / crontab / Access。
