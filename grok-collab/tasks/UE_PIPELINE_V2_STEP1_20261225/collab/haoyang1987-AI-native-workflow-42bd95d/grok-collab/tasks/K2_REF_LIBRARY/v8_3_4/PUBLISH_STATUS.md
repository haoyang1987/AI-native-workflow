# 创意库 v8.3.4 发布状态 · 2026-11-25

- 本地源：`v8_3_4/K2_新包装与新孵化_参考原型库_v8.3.4_2026-11-25.html`（同步副本 `k2_ref_library_v8_3_4.html`）
- 本地 sha256：`3ac45655496a2172c3fbaf886f222e2aa4c2527319f80c9c4c1b13da8ebdae2f`（1,145,635 bytes）
- 基底：尚未上线的 v8.3.3（sha256 `661f0da184451bf8662810eb42d261ee4b714800863b68c10ed72e3f5f183fc4`）
- 去重后日报 54 条（今日 6 条全部为新 YouTube 源；另含尚未上线的 11-24 共 8 条，以及 v8.3.2 的剪法补全与 86 规则更正）
- 本地 U+FFFD=0，`node --check` PASS，结构校验 STRUCTURE_OK。明细见 `INGEST_LOG.md`。

## 发布受阻

- 机器：公司 PC BJQJPC-0853（machineId d812de87-cbd5-4df2-999c-d02ba6616ca1），adclaw-cli 0.3.17。上传前 SHA 与 box 一致。
- 官方 list（关键词「当前入口」）在更新前后均为：
  - id `c7ff5ea9-1201-4c52-b8e1-de30127ee996`
  - title：K2 新包装与新孵化参考原型库（当前入口 · v8.3.1）
  - version **3**，html_url `/v3.html`
  - content_bytes 1082277
  - updated_at 2026-11-23T09:13:57.915+08:00
- 命令：`adclaw-cli report update c7ff5ea9-1201-4c52-b8e1-de30127ee996 --if-version 3 --file k2_ref_library_v8_3_4.html --title ... --summary ... --json`
- 回执：`{"ok":false,"error":{"code":"REPORT_API_409","message":": report version changed; list reports and retry","details":{"service_code":409}}}`
- 未再试、未改用其他 `--if-version`、未新建报告、未写旧报告 `cd50d25e-71c8-4400-bb7f-1612c6af8b90`。
- 此形态与 2026-11-23 12:34 UX 发布 v8.3.2 的受控重试相同：409 声称版本已变化，但 list 与现网入口仍为 version 3 / v8.3.1。
- **不得称已入库。** 当前入口仍为 https://adclaw.funplus.com.cn/creativeplus/html_report/c7ff5ea9-1201-4c52-b8e1-de30127ee996/v3.html


## 2026-11-25 11:10 Asia/Shanghai · 另建新报告发布核验通过

浩洋 t1329s6103（11:03 Asia/Shanghai）授权：另建新报告作为当前入口，像 11-19 那样。不再对旧 id `c7ff5ea9-1201-4c52-b8e1-de30127ee996` 重试 PATCH 409；旧报告保留不删不改。UX 明确未上传、不并发。

- 机器：公司 PC BJQJPC-0853 / `WIN-GBFB1H6D049`（machineId d812de87-cbd5-4df2-999c-d02ba6616ca1），adclaw-cli 0.3.17 同一套官方 report upload API 与登录态。上传前 SHA 与 box 一致：`3ac45655496a2172c3fbaf886f222e2aa4c2527319f80c9c4c1b13da8ebdae2f`（1,145,635 bytes）。未改文件内容，未改 ACL/域名，未写旧报告。
- 11:08:49 只读 list：`--keyword v8.3.4` 无记录；`--keyword v8.3.1` 仍为旧入口 `c7ff5ea9-1201-4c52-b8e1-de30127ee996` / version 3 / `/v3.html` / content_bytes 1082277 / updated_at 2026-11-23 09:13:57.915 +08。
- 11:08:52–11:09:43 正式发布一次：同一 CLI `reportRequest` 模块 `POST /api/v1/ext/html-reports/upload`，`timeoutMs=180000`（官方 `adclaw-cli report upload` 写死短超时；本文件约 51 秒才返回，与 11-19 同类）。标题「K2 新包装与新孵化参考原型库（当前入口 · v8.3.4）」。回执见 `report_upload_v834_longwait.json`：
```
{"ok": true, "data": {"id": "7cb15bca-102d-4bb7-9bac-bd558eceaf01", "url": "https://adclaw.funplus.com.cn/creativeplus/html_report/7cb15bca-102d-4bb7-9bac-bd558eceaf01/v1.html", "version": 1}}
```
  未重试。

## 官方 list 与回读（11:10:34 Asia/Shanghai）

- `adclaw-cli report list --keyword v8.3.4` 已可见该 id，version **1**，`content_bytes` 1145635，标题「K2 新包装与新孵化参考原型库（当前入口 · v8.3.4）」，`html_url` 即为上式，`created_at`/`updated_at` 2026-11-25 11:09:43.111 +08。见 `report_list_after_v834.json`。
- 公司内网 GET `/v1.html` HTTP 200，`Content-Type: text/html; charset=utf-8`，`Content-Length: 1145635`，`Last-Modified: 2026-11-25 11:09:43 +08`。见 `deployed_new_v1.headers.txt`。
- 部署副本 sha256 **与源文件完全一致**：`3ac45655496a2172c3fbaf886f222e2aa4c2527319f80c9c4c1b13da8ebdae2f`，U+FFFD **0** 处。内容标记通过：当前库 v8.3.4、灵感日报（54）、日报卡 54、`daily-2026-11-25`/`11-24`/`11-23`、W6 84–93。副本：`deployed_new_v1.html`。未把对原始 HTML 的 `node --check` 当作证据（Node 会按 JS 模块解析整页 HTML）。
- 旧报告 list 未改，见 `report_list_after_v831.json`。

## 当前入口

- **当前库入口（已验证）**：https://adclaw.funplus.com.cn/creativeplus/html_report/7cb15bca-102d-4bb7-9bac-bd558eceaf01/v1.html
- **旧报告保留、未删未改**：https://adclaw.funplus.com.cn/creativeplus/html_report/c7ff5ea9-1201-4c52-b8e1-de30127ee996/v3.html（仍为 v8.3.1 / version 3）；https://adclaw.funplus.com.cn/creativeplus/html_report/cd50d25e-71c8-4400-bb7f-1612c6af8b90/v2.html 亦保留。
