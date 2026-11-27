# 创意库 v8.3.6 发布状态 · 2026-11-27

- 本地源：v8_3_6/K2_新包装与新孵化_参考原型库_v8.3.6_2026-11-27.html（同步副本 k2_ref_library_v8_3_6.html）
- 本地 sha256：`6f93fce4004b3171a3121fedec639edc07071b6f81972d3ba68037c18fa8955d`（1,201,728 bytes）
- 基底：已发布核验的 v8.3.4（sha256 `3ac45655496a2172c3fbaf886f222e2aa4c2527319f80c9c4c1b13da8ebdae2f`，1,145,635 bytes）
- 去重后日报 69 条（今日 8 条全部为新 YouTube 源；同时并入此前未获可核验发布的 11-26 共 7 条；历史 3 条 11-18/11-17 去重仍保留）
- 本地 U+FFFD=0，抽出脚本 node --check PASS，结构校验 STRUCTURE_OK。明细见 INGEST_LOG.md。
- 发布路径：按浩洋 2026-11-26 选定，另建新报告作为当前入口；不重试对旧报告 7cb15bca-102d-4bb7-9bac-bd558eceaf01 的 update。不写旧报告 c7ff5ea9-1201-4c52-b8e1-de30127ee996 与 cd50d25e-71c8-4400-bb7f-1612c6af8b90。

## 发布核验通过

- 机器：公司 PC BJQJPC-0853 / WIN-GBFB1H6D049（machineId d812de87-cbd5-4df2-999c-d02ba6616ca1），adclaw-cli 0.3.17。上传前 SHA 与 box 一致。
- 更新前官方 list：关键词「v8.3.6」无记录；关键词「v8.3.4」仍为旧入口 7cb15bca-102d-4bb7-9bac-bd558eceaf01 / version 1 / /v1.html / content_bytes 1145635 / updated_at 仍 2026-11-25 11:09:43.111 +08。
- 09:24:20–09:24:47 Asia/Shanghai 正式发布一次：同一 CLI reportRequest 模块 POST /api/v1/ext/html-reports/upload，timeoutMs=180000。标题「K2 新包装与新孵化参考原型库（当前入口 · v8.3.6）」。回执见 report_upload_v836_longwait.json：
```
{"ok": true, "data": {"id": "96329208-b516-4445-82cb-d0f5285c2b0e", "url": "https://adclaw.funplus.com.cn/creativeplus/html_report/96329208-b516-4445-82cb-d0f5285c2b0e/v1.html", "version": 1}}
```
  未重试，未对旧报告做 update。

## 官方 list 与回读（09:25 Asia/Shanghai）

- adclaw-cli report list --keyword v8.3.6 已可见该 id，version **1**，content_bytes 1201728，标题「K2 新包装与新孵化参考原型库（当前入口 · v8.3.6）」，html_url 即为上式，created_at/updated_at 2026-11-27 09:24:47.394 +08。见 report_list_after_v836.json。
- 公司内网 GET /v1.html HTTP 200，Content-Type: text/html; charset=utf-8，Content-Length: 1201728，Last-Modified: 2026-11-27 09:24:47 +08。见 deployed_new_v1.headers.txt。
- 部署副本 sha256 **与源文件完全一致**：`6f93fce4004b3171a3121fedec639edc07071b6f81972d3ba68037c18fa8955d`，U+FFFD **0** 处。内容标记通过：当前库 v8.3.6、灵感日报（69）、日报卡 69、daily-2026-11-27/11-26/11-25、W6 84–93、changelog-v8-3-6。副本：deployed_new_v1.html。
- 旧报告 list 未改，见 report_list_after_v834.json。

## 部署副本点击核验（1280×713，对回读部署副本，非上传前本地源）

- 日报页签第一次点击命中「灵感日报（69）」：69 条与「能怎么用」/打开链接均可见，课题/日期筛选在视口内。
- 课题筛选：K1 筛出 20 条；回到全部课题为 69 条。
- 日期：11-27 为 8 条且落入视口，11-26 为 7 条且落入视口。
- 往返新孵化（页签「新孵化项目（58 + 研究 4）」，研究卡 4）后再回日报 69 条；K2 新包装方向 5 张可见。
- 脚本错误 0。明细见 deployed_new_v1_hit_1280.json。

## 当前入口

- **当前库入口（已验证）**：https://adclaw.funplus.com.cn/creativeplus/html_report/96329208-b516-4445-82cb-d0f5285c2b0e/v1.html
- **旧报告保留、未删未改**：https://adclaw.funplus.com.cn/creativeplus/html_report/7cb15bca-102d-4bb7-9bac-bd558eceaf01/v1.html（仍为 v8.3.4 / version 1，含损坏的历史 /v2.html 不作为入口）；https://adclaw.funplus.com.cn/creativeplus/html_report/c7ff5ea9-1201-4c52-b8e1-de30127ee996/v3.html 与 https://adclaw.funplus.com.cn/creativeplus/html_report/cd50d25e-71c8-4400-bb7f-1612c6af8b90/v2.html 亦保留。
