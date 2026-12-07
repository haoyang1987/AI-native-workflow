# 创意库 v8.3.9 发布状态 · 2026-12-02

- 本地源：v8_3_9/K2_新包装与新孵化_参考原型库_v8.3.9_2026-12-02.html（同步副本 k2_ref_library_v8_3_9.html）
- 本地 sha256：e48ea8031b8a280a674c5a63d88f22da6dad685ac972455311a9026a5e5a92f2（1,248,350 bytes）
- 基底：已发布的本地干净源 v8.3.8（sha256 55a09c87aad3fd76dd470bd717ed9ed8cd2b2138a20de48e74281ea13db798a8，1,240,926 bytes）
- 去重后日报 79 条（今日 1 条全部为新源；历史 3 条 11-18/11-17 去重仍保留）
- 本地 U+FFFD=0，抽出脚本 node --check PASS，结构校验 STRUCTURE_OK。明细见 INGEST_LOG.md。
- 发布路径：对当前入口 96329208-b516-4445-82cb-d0f5285c2b0e（11-27 按浩洋 11-26 选定路径另建并已核验）执行更新。不重试对旧报告 7cb15bca-102d-4bb7-9bac-bd558eceaf01 的 update。不写旧报告 c7ff5ea9-1201-4c52-b8e1-de30127ee996 与 cd50d25e-71c8-4400-bb7f-1612c6af8b90。

## 官方更新已成功，但部署副本编码有损

- 机器：公司 PC BJQJPC-0853 / WIN-GBFB1H6D049（machineId d812de87-cbd5-4df2-999c-d02ba6616ca1），adclaw-cli 0.3.17。上传前 SHA 与 box 一致。
- 更新前官方 list：关键词「v8.3.9」当时尚无记录；当前入口仍为 version 3 / v8.3.8。
- 09:18:36–09:18:43 Asia/Shanghai 正式更新一次：adclaw-cli report update 96329208-b516-4445-82cb-d0f5285c2b0e --if-version 3。标题「K2 新包装与新孵化参考原型库（当前入口 · v8.3.9）」。回执见 update_library.json：

```
{"ok": true, "data": {"id": "96329208-b516-4445-82cb-d0f5285c2b0e", "html_url": "https://adclaw.funplus.com.cn/creativeplus/html_report/96329208-b516-4445-82cb-d0f5285c2b0e/v4.html", "version": 4, "content_bytes": 1248602, "updated_at": "2026-12-02T09:18:43.32+08:00"}}
```

  未重试，未另建报告。

## 官方 list 与回读（09:18 Asia/Shanghai）

- adclaw-cli report list --keyword v8.3.9 已可见该 id，version **4**，content_bytes 1248602，标题「K2 新包装与新孵化参考原型库（当前入口 · v8.3.9）」，html_url 即为上式，updated_at 2026-12-02 09:18:43.32 +08。
- 公司内网 GET /v4.html HTTP 200，Content-Type: text/html; charset=utf-8，Content-Length: 1248602，Last-Modified: 2026-12-02 09:18:43 +08。见 deployed_v4.headers.txt。
- 部署副本内容标记通过：当前库 v8.3.9、灵感日报（79）、日报卡 79、daily-2026-12-02/12-01、W6 84–93、changelog-v8-3-9、P1vO4661AKs。副本：deployed_v4.html。
- **部署副本与源文件 SHA 不一致**：源 e48ea8031b8a280a674c5a63d88f22da6dad685ac972455311a9026a5e5a92f2（1,248,350 字节），回读 60adff3227f0990bfb25743fbdb8b5f75907dc26edc6857ca49f49f116c86c7d（1,248,602 字节），U+FFFD **126** 处。故不能按字节一致宣称已干净入库。
- /v1.html 仍为干净的 v8.3.6（sha 6f93fce4004b3171a3121fedec639edc07071b6f81972d3ba68037c18fa8955d，1,201,728 bytes，FFFD=0），/v2.html 为有损 v8.3.7，/v3.html 为有损 v8.3.8（FFFD 126），只保留历史，不再作为当前入口。

## 部署副本点击核验（1280×713，对回读部署副本，非上传前本地源）

- 日报页签第一次点击命中「灵感日报（79）」：「能怎么用」/打开链接可见，课题/日期筛选在视口内。DOM 日报卡 79，可见计数 79。
- 课题筛选：K1 可见 24 条；回到全部课题可见 79 条。
- 日期：12-02 为 1 条且落入视口，12-01 为 4 条且落入视口。
- 往返新孵化（页签「新孵化项目（58 + 研究 4）」，研究卡 4）后再回日报 79 条；K2 新包装方向 5 张可见。
- 脚本错误 0。明细见 deployed_v4_hit_1280.json。

## 当前入口

- **当前库入口（官方 version 4，编码有损）**：https://adclaw.funplus.com.cn/creativeplus/html_report/96329208-b516-4445-82cb-d0f5285c2b0e/v4.html
- **同报告历史 /v3.html（有损 v8.3.8，不再作为入口）**：https://adclaw.funplus.com.cn/creativeplus/html_report/96329208-b516-4445-82cb-d0f5285c2b0e/v3.html
- **同报告历史 /v2.html（有损 v8.3.7，不再作为入口）**：https://adclaw.funplus.com.cn/creativeplus/html_report/96329208-b516-4445-82cb-d0f5285c2b0e/v2.html
- **同报告历史 /v1.html（干净 v8.3.6，不再作为入口）**：https://adclaw.funplus.com.cn/creativeplus/html_report/96329208-b516-4445-82cb-d0f5285c2b0e/v1.html
- **旧报告保留、未删未改**：https://adclaw.funplus.com.cn/creativeplus/html_report/7cb15bca-102d-4bb7-9bac-bd558eceaf01/v1.html ；https://adclaw.funplus.com.cn/creativeplus/html_report/c7ff5ea9-1201-4c52-b8e1-de30127ee996/v3.html ；https://adclaw.funplus.com.cn/creativeplus/html_report/cd50d25e-71c8-4400-bb7f-1612c6af8b90/v2.html
