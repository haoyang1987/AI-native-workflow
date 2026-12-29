# v8.3.32 发布记录 · 2026-12-29

- 基底：v8.3.31 本地干净源 sha256 ff41baae5b663e7397bbdd40633cc10dc852d3e63527b13a4a6e35834e464203
- 发布前线上：96329208 官方 version 24，标题 v8.3.31
- 本地源：v8.3.32 sha256 57502181d01141ebc8c93387862192463c0b871a119c808006e69baed48a2aa0，2166494 字节，U+FFFD 0
- 灵感日报：去重后 191 条，今日 12-29 新入库 8 条
- 官方回执：report update --if-version 24 成功，version 25，https://adclaw.funplus.com.cn/creativeplus/html_report/96329208-b516-4445-82cb-d0f5285c2b0e/v25.html ，content_bytes 2166500，updated_at 2026-12-29T09:22:22.182+08:00
- 部署回读：HTTP 200，sha256 74426f26ca48c8b04eab4da8a27a691a6dbd7a580bba2f501f7edcf6cd56aa9d，2166500 字节，与本地源不一致，U+FFFD 3
- 损坏位置：daily-20261116-01 的 data-search，「轻操作战斗」的「斗」变成 3 个替换符。12-29 的 8 条与本地一致
- 脚本：部署副本 node --check 通过
- 点击验证：见 deployed_v25_hit_1280.json 与 hit_run.txt。日报页签 191，日期 12-29 为 8 条，页签往返正常，脚本错误 0
- 结论：已发布到当前入口，但因部署副本编码损坏，不按字节一致宣称干净入库
