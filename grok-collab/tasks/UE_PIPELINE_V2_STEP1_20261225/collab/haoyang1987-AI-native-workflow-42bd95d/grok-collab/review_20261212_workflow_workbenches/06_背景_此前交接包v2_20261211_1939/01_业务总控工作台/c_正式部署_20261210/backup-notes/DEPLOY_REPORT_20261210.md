# 业务总控工作台正式部署记录 · 2026-12-10

- 地址: http://10.83.30.27:8789/
- 备份: /home/haoyang.zhao/total-workbench-backup-20261210_220658
  - 旧 index SHA256: f2f03f7f5e99be26f09fc51ad59b6ab44b4800f495dbee9beca8e215ab80665d
- 新 index SHA256: 9c91c58071a295b1c51d43cfc25a65369d1d5f129fe1e35c2d00aab4289c48ef
- server.py SHA256: 94ae01a94fbae71254cb07cde207adf53ddc38288fe773eaad3cecd5632d75dc
- DB: /home/haoyang.zhao/total-workbench/data/workbench.sqlite
- Linger: yes（loginctl enable-linger haoyang.zhao 成功；影响该用户全部 user service，含 8788）
- 未改 8788/8090 配置；验证 8788 仍 200
- 演示热度 trends 未入库；observation_count=0；页面空状态「还没有正式观测」
- 持续补数据入口: POST /api/ingest；页面「信源与诊断」手动补录表单
- 定时采集位: meta collector_placeholder=ready（未开爬）
