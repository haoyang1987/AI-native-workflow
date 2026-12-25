# 业务总控工作台拆分改版部署 · 2026-12-11

- 授权：t1796u 确认拆分；t1797u 要求改完后 Orca + Gemini Neon 最高档评审（只出意见、不按评审再改线上）
- 部署路径：沿用既有 Mac SSH（密钥 `~/.ssh/haoyang.zhao_sd-creative-13_ed25519`，用户 haoyang.zhao@10.83.30.27）
- 线上：http://10.83.30.27:8789/
- 备份：/home/haoyang.zhao/total-workbench-backup-split-20261211_103622
  - 改前 index SHA256: 9c91c58071a295b1c51d43cfc25a65369d1d5f129fe1e35c2d00aab4289c48ef
  - 改前 server SHA256: 94ae01a94fbae71254cb07cde207adf53ddc38288fe773eaad3cecd5632d75dc
  - 改前 sqlite SHA256: 150dbdc3ab20030739124c34032e21e35d1c53376a286b7653e63b4d980867fd
- 改后 index SHA256: aa0a074b2eb7037716aaf21ed05a23d775e58e81e6c314cb628f6c9c0bb92b0e
- 改后 server SHA256: 3c1f5f16d33725cbe9b5e62f91e8b0b65b2f1b08f11d89984e515ed1f453d98a
- 本地工作副本：/workspace/tasks/total-workbench-split-20261211/
- 未改 8788/8090；验证 8788 /preview/ 仍 200
- DB 未替换（仍用线上原库）；服务重启后 schema 自动补 metric_points 表
- Orca 评审包：D:\\orca\\total-workbench-review-20261211\\（公司 PC office-pc）；Mac 镜像 /Users/zhaohaoyang/orca-reviews/total-workbench-review-20261211/
- Gemini Neon：未跑成，见 GEMINI_NEON_REVIEW_STATUS.md
