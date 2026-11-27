# v8.2 发布校验 · 2026-11-19 14:29:01 Asia/Shanghai

报告 id：`cd50d25e-71c8-4400-bb7f-1612c6af8b90`
执行机：公司 PC 主机名 `WIN-GBFB1H6D049`（注册名 BJQJPC-0853），`adclaw-cli` 0.3.17
上传文件：`C:\Users\Administrator\k2_ref_library_v8_2\k2_ref_library_v8_2.html`
上传前 sha256：`6c1ea4ce352f96e909a5baf7f6bf343da036bf16eb475d1a5343196e41d129df`（与 box 一致，938,928 bytes）
未使用 `report upload`，未新建报告 id，未改 006/007 相关进程或目录。

## 第一次 update（14:25:14–14:25:46 Asia/Shanghai）
命令：`adclaw-cli report update cd50d25e-71c8-4400-bb7f-1612c6af8b90 --if-version v2 --file ... --json`
CLI 退出码 1，回执：
```
{"ok":false,"error":{"code":"REQUEST_TIMEOUT","message":"request to https://funpub-http-server.funplus-inc.com failed"}}
```

## 随后只读核到的页面
- 14:26:01 起 `.../v3.html` 已 HTTP 200，标题「K2 新包装与新孵化参考原型库 · v8.2 · 2026-11-19」，版本条 v8.2，正文含「灵感日报（26）」且 daily-card 26 张。
- 同一时刻 `.../v2.html` 仍 HTTP 200，标题仍为 v8 / 版本条 v8.1。
- 用户可打开的新内容链接：https://adclaw.funplus.com.cn/creativeplus/html_report/cd50d25e-71c8-4400-bb7f-1612c6af8b90/v3.html

## 官方 list 与第二次 update
- 14:26 与 14:28 两次 `adclaw-cli report list` 该 id 仍为 version **2**，`html_url` 仍是 `/v2.html`，`updated_at` 仍是 2026-11-13 18:02:54 +08，`content_bytes` 仍 867757，摘要仍写当前 v8.1。
- 14:28:03 以同一文件再跑 `update --if-version v2`（只再试一次）：约 5.5 秒返回 `REPORT_API_409`，`report version changed; list reports and retry`。未再重试，也未改用 `upload`。
- 因此：**页面 v3 已能打开新版，但官方当前版本指针/列表尚未核成为 v3。不能把发布流程写成完整成功。**

## 回读 SHA（不能单独当本次损坏证据）
公司 PC 用 `curl.exe` 回读：
- v3 字节 939,096，sha256 `3b57ae771bd43255cc64a0a9bf9795605b41fc29faaa7c97b947a96eede697e6`，含 84 处 U+FFFD，与本地 v8.2 不完全一致。
- 对照：同一方式回读仍在线的 v2，字节 867,757，sha256 `0544054d633dc2912d30d484bb7fd7160c51d2ccb9bc3a5b8cbec15b2d9d525e`，含 78 处 U+FFFD，也与本地 v8.1（867,601，`dcdb11a0…`）不完全一致。
- 说明该域名回读与本地源文件不对齐是既有现象，不能只凭 v3 回读 SHA 断言这次把文件传坏。正文关键标记（v8.2 标题、26 条日报）在 v3 页面上已核到。

## 固定内网链接
见同目录 `LINK_INVESTIGATION.md`。AdClaw 无 latest/无版本入口（公司内网 404），CLI 无短链命令。本次未改 ACL、未做外网短链、未新开基础设施。


# v8.2.1 发布尝试 · 2026-11-19 14:54:24 Asia/Shanghai

本地修复文件：`K2_新包装与新孵化_参考原型库_v8.2.1_2026-11-19.html`
sha256：`9979437ad640d8f5c01615d68b42e4c90c64a00a7d345976180a742525956a8f`（941,882 bytes）
执行机：公司 PC BJQJPC-0853 / `WIN-GBFB1H6D049`，`adclaw-cli` 0.3.17
上传前在该机复核 SHA，与 box 一致。未使用 `report upload`，未新建报告 id，未改 006/007。

## 发布前只读核（14:52:55 Asia/Shanghai）

- `report list` 该 id 仍为 version **2**，`html_url` 仍是 `/v2.html`，`updated_at` 仍是 2026-11-13 18:02:54 +08，`content_bytes` 仍 867757，摘要仍写当前 v8.1。摘录：`evidence_v8_2_1/report_list_v821_target.txt`
- GET：`/v2.html` 200（867757，Last-Modified 2026-11-13 18:02:54 +08）；`/v3.html` 200（939096，Last-Modified 2026-11-19 14:26:01 +08）；`/v4.html`、`/v5.html`、`/latest`、`/index.html` 均为 404。

因前次 `--if-version v2` 已 409，且 `/v3.html` 已存在、`/v4.html` 不存在，本次按实际对象存储把期望当前版本定为 **v3**，只试一次。

## 本次 update（14:54:21–14:54:24 Asia/Shanghai）

命令：`adclaw-cli report update cd50d25e-71c8-4400-bb7f-1612c6af8b90 --if-version v3 --file k2_ref_library_v8_2_1.html --json`
CLI 退出码 1，约 3 秒返回：
```
{"ok":false,"error":{"code":"REPORT_API_409","message":": report version changed; list reports and retry","details":{"service_code":409}}}
```
回执：`evidence_v8_2_1/report_update_v821_receipt.txt`
随后再核 `/v4.html` 仍为 404（14:54:42 Asia/Shanghai）。未再改用其他 `--if-version`，未新建报告。

## 结论

**v8.2.1 本地已修好并完成点击断言，但未能写入线上。** 官方 list 仍指 v2，对象存储已有 v3（内容为故障中的 v8.2），`--if-version v2` 与 `v3` 均 409，版本指针与乐观锁对不上，按规则停止，不绕过权限。

线上仍可打开、但页签仍会点不开的地址：
https://adclaw.funplus.com.cn/creativeplus/html_report/cd50d25e-71c8-4400-bb7f-1612c6af8b90/v3.html

要发布 v8.2.1，需 AdClaw / 有权限方先给出该报告当前真实 `--if-version`，或修好 list 与 PATCH 的版本一致性后再只读复核一次、用那个版本更新。


# v8.2.1 新报告发布核验 · 2026-11-19 17:34:46 Asia/Shanghai

浩洋 t1142u（17:29 Asia/Shanghai）授权：不再等旧 id 版本冲突恢复，用已修好的完整 v8.2.1 新建一份报告；旧报告保留不删不改。

源文件 SHA（box 与公司 PC 上传前均核过）：`9979437ad640d8f5c01615d68b42e4c90c64a00a7d345976180a742525956a8f`（941,882 bytes）
执行机：BJQJPC-0853 / `WIN-GBFB1H6D049`，`adclaw-cli` 0.3.17 同一套官方 report upload API 与登录态。未改 ACL/域名，未新建公网服务，未碰旧报告 `cd50d25e-71c8-4400-bb7f-1612c6af8b90`，未碰 006/007。

## 上传

- 17:30:45 起只读列出当时 39 份报告 id，作对照。
- 17:31:09–17:31:40 第一次 `adclaw-cli report upload --file ... --title ... --summary ... --json`：客户端默认 30 秒超时，回执 `REQUEST_TIMEOUT`（`funpub-http-server.funplus-inc.com`）。随后 17:31 与 17:33:02 两次 `report list`（含关键词「v8.2.1」「当前入口」）均无新 id，避免重复上传。
- 17:33:45–17:34:29 用同一 CLI 模块、同一 `/api/v1/ext/html-reports/upload` 接口再传一次，客户端等待改为 180 秒（官方命令写死 30 秒，本次实际耗时约 45 秒才返回）。成功回执：
```
{"ok": true, "data": {"id": "c7ff5ea9-1201-4c52-b8e1-de30127ee996", "url": "https://adclaw.funplus.com.cn/creativeplus/html_report/c7ff5ea9-1201-4c52-b8e1-de30127ee996/v1.html", "version": 1}}
```
  文件：`evidence_v8_2_1/report_upload_v821_longwait_receipt.json`

## 官方 list 与回读（17:34:46 Asia/Shanghai）

- `report list --keyword v8.2.1` 已可见该 id，version **1**，`content_bytes` 941882，标题「K2 新包装与新孵化参考原型库（当前入口 · v8.2.1）」，`html_url` 即为上式。
- GET `/v1.html` HTTP 200，`Content-Length: 941882`，`Last-Modified: 2026-11-19 17:34:25 +08`（响应头 Date 为 09:34:46 GMT）。
- 部署副本 sha256 **与源文件完全一致**：`9979437ad640d8f5c01615d68b42e4c90c64a00a7d345976180a742525956a8f`，U+FFFD **0** 处。日报卡 26、方向卡 54（K2 5 + 孵化 49）、研究卡 4，中文键已加引号。`node --check` 通过。副本：`evidence_v8_2_1/deployed_new_v1.html`。

## 部署副本点击断言（与本地同一套 DOM 探针，0 JS 错误）

对象是公司内网回读的 `deployed_new_v1.html`，不是只测本地源。详见 `evidence_v8_2_1/deployed_v1_hit_1280.json` 与 `deployed_v1_hit_390.json`（本环境 390×844 实际视口仍为 500×757）。

- 桌面 1280×713 与移动 500×757：第一次点「灵感日报」命中按钮，active 正确，26 条卡/「能怎么用」/打开链接可见，课题和日期筛选在视口内。
- K1 筛出 8 条且结果卡在视口内；全部 26；日期 11-19 为 6 条、11-16 为 8 条。
- 往返新孵化 49 张方向卡 + 4 张研究卡可见，再回日报 26 条，K2 5 张可见。

## 当前入口

- **当前库入口（已验证）**：https://adclaw.funplus.com.cn/creativeplus/html_report/c7ff5ea9-1201-4c52-b8e1-de30127ee996/v1.html
- **旧报告保留、未删未改**：https://adclaw.funplus.com.cn/creativeplus/html_report/cd50d25e-71c8-4400-bb7f-1612c6af8b90/v2.html （list 仍指 v2；此前写入的 `/v3.html` 仍是故障中的 v8.2，不再作为入口）。


# v8.2.2 发布核验 · 2026-11-20 09:27 Asia/Shanghai

执行机：公司 PC BJQJPC-0853 / WIN-GBFB1H6D049，adclaw-cli 0.3.17 同一套登录态。未改 ACL/域名，未新建报告，未碰旧报告 cd50d25e-71c8-4400-bb7f-1612c6af8b90。

- 上传前源 SHA：50ae9393870ac6f000ee3923b75fbec7c08975f1461128d23259c4889dbfaa0b（957206 bytes），公司 PC 核验一致。
- 更新：同一 CLI 模块 PATCH /api/v1/ext/html-reports/c7ff5ea9-1201-4c52-b8e1-de30127ee996 ，if_version=1，客户端等待 180 秒。回执见 push_v822/update 记录。耗时约 4.7 秒。
- 官方 list：version 2，html_url /v2.html，content_bytes 957428，updated_at 2026-11-20 09:21:46 +08，标题已改为当前入口 · v8.2.2。
- 内网 GET /v2.html：200，charset=utf-8，957428 bytes，sha256 063487af02cbeb9c56451373671b4d924f41a6cedeea0a7a30236fa17ce0237a。与源不一致。U+FFFD 111（37 字）。node --check 通过。点击断言通过。
- GET /v1.html 仍为昨日干净源 9979437a… / 941882 bytes。
