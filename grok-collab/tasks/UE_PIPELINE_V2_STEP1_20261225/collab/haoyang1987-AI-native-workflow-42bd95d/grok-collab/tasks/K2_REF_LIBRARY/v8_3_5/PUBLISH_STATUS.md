# 创意库 v8.3.5 发布状态 · 2026-11-26

- 本地源：v8_3_5/K2_新包装与新孵化_参考原型库_v8.3.5_2026-11-26.html（同步副本 k2_ref_library_v8_3_5.html）
- 本地 sha256：`126cb1a8864a03c986e1217aff9759b3b732071eda6102fab249975b546a77ee`（1,169,697 bytes）
- 基底：已发布核验的 v8.3.4（sha256 `3ac45655496a2172c3fbaf886f222e2aa4c2527319f80c9c4c1b13da8ebdae2f`，1,145,635 bytes）
- 去重后日报 61 条（今日 7 条全部为新 YouTube 源，未与既有条目重复；历史 3 条 11-18/11-17 去重仍保留）
- 本地 U+FFFD=0，node --check PASS，结构校验 STRUCTURE_OK。明细见 INGEST_LOG.md。
- 目标报告：`7cb15bca-102d-4bb7-9bac-bd558eceaf01`（2026-11-25 另建并核验的当前入口）。不写旧报告 `c7ff5ea9-1201-4c52-b8e1-de30127ee996` 与 `cd50d25e-71c8-4400-bb7f-1612c6af8b90`。

## 发布受阻

- 机器：公司 PC BJQJPC-0853 / WIN-GBFB1H6D049（machineId d812de87-cbd5-4df2-999c-d02ba6616ca1），adclaw-cli 0.3.17。上传前 SHA 与 box 一致。
- 更新前官方 list（关键词「v8.3.4」）：
  - id `7cb15bca-102d-4bb7-9bac-bd558eceaf01`
  - title：K2 新包装与新孵化参考原型库（当前入口 · v8.3.4）
  - version **1**，html_url /v1.html
  - content_bytes 1145635
  - updated_at 2026-11-25T11:09:43.111+08:00
  - 关键词「v8.3.5」无记录
- 命令：adclaw-cli report update 7cb15bca-102d-4bb7-9bac-bd558eceaf01 --if-version 1 --file k2_ref_library_v8_3_5.html --title ... --summary ... --json
- 回执：REQUEST_TIMEOUT（request to https://funpub-http-server.funplus-inc.com failed），约 09:21:48 Asia/Shanghai 起。
- 超时后只读复核（09:22:36 与再等 20 秒后的第二次 list）官方指针仍为 version 1 / v8.3.4 / /v1.html / content_bytes 1145635 / updated_at 仍 2026-11-25 11:09:43.111 +08。v1 回读 sha256 与源 v8.3.4 完全一致：`3ac45655496a2172c3fbaf886f222e2aa4c2527319f80c9c4c1b13da8ebdae2f`，U+FFFD=0。
- 同时 OSS 上已出现 /v2.html：HTTP 200，charset=utf-8，Content-Length 1,169,931，Last-Modified 2026-11-26 09:22:22 +08，sha256 `f4c7f9530c866d981fd1b2f21f22ff6d7e510cee227d9803d5b06650db4003a3`。内容标记可见（当前库 v8.3.5、灵感日报 61 条、今日 7 条 id、changelog-v8-3-5），但与本地源 SHA 不一致：39 处汉字被替换成各 3 个 U+FFFD（共 117 个，字节差 +234）。形态与 11-20 / 11-23 平台侧编码损坏相同。副本：probe_after_timeout_v2.html。
- 未再试、未改用其他 --if-version、未改走 longwait、未新建报告、未写旧报告。因官方版本指针未更新，且 v2 编码已损坏，**不得称已入库。**
- 当前入口仍为 https://adclaw.funplus.com.cn/creativeplus/html_report/7cb15bca-102d-4bb7-9bac-bd558eceaf01/v1.html（v8.3.4 / version 1）。
