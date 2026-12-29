# v8.3.1 发布核验 · 2026-11-23 09:16 Asia/Shanghai

执行机：公司 PC BJQJPC-0853，adclaw-cli 0.3.17 同一套登录态。未改 ACL/域名，未新建报告，未碰旧报告 cd50d25e-71c8-4400-bb7f-1612c6af8b90。

- 上传前源 SHA：0dfbe8faf58cf5759f55852b4e602e0d019dc2bc601580324520eca5fda1ac68（1081977 bytes），公司 PC 核验一致。
- 更新：`adclaw-cli report update c7ff5ea9-1201-4c52-b8e1-de30127ee996 --if-version 2`。回执见 update_library.json。官方回执 version 3，html_url /v3.html，content_bytes 1082277，updated_at 2026-11-23 09:13:57 +08，标题已改为当前入口 · v8.3.1。
- 内网 GET /v3.html：200，charset=utf-8，1082277 bytes，sha256 c354d939ffaf414343bea8b05683c886a1e83491a8b37b9860a8ac502fa57971。与源不一致。U+FFFD 150（50 字，每字 3 个替换符，字节差 +300）。node --check 通过。点击断言通过（deployed_v3_hit_1280.json）。
- 基底 v8.3 未覆盖（sha256 6d780f5a…）。本版日报 40 条、方向卡 64、视频卡 207，含 W6 84–93。
- 不能按源文件 SHA 一致宣称干净入库。未再对同一 id 重试 update。
