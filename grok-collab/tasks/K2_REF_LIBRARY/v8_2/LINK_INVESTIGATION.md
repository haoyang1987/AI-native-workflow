# 固定内网链接调查 · 2026-11-19 14:24:20 Asia/Shanghai

依据：浩洋 2026-11-19 14:16「能做一个固定内网链接不」。只查现成能力，不新开基础设施，不把内网内容改为公开，不改 DNS / 访问控制。

## 已有结论（任务卡，2026-11-13 18:03）
- 创意库固定在原报告 `cd50d25e-71c8-4400-bb7f-1612c6af8b90` 上做 `report update`，不再新建报告。
- 当时在可打开该报告的环境下实测：不带版本号的地址 404。
- AdClaw 无不带版本号的稳定地址；固定短链当时待浩洋定。
- 2026-11-14 日报曾记录：「你已定先不做固定短链」。本次 14:16 重新提出，故再核一遍现成能力。

## 现用地址形态
- 当前线上版本：https://adclaw.funplus.com.cn/creativeplus/html_report/cd50d25e-71c8-4400-bb7f-1612c6af8b90/v2.html （version 2，对应本地 v8.1）
- 域名 `adclaw.funplus.com.cn` 是公司 AdClaw 域名，不是外网私有短链服务。
- 每次 `report update` 会增加版本路径（/v3.html 等），报告 id 不变，但完整 URL 会变。

## 本次从 box 只读探活（非公司内网出口）
对同一 report id 请求 `/v2.html`、无版本路径、`/`、`/latest`、`/latest.html`、`/current.html`、`/index.html`：
- 多数返回 HTTP 403，Server=`AliyunOSS`，错误码 `0003-00000001`，正文：`AccessDenied` / `You have no right to access this object because of bucket acl.`
- `/latest` 与 `/current.html` 出现 TLS `unexpected eof`，不能据此写成「该路径存在且可打开」或「一定 404」。
- 这说明：**从 box 外网出口看不到报告正文，存储桶 ACL 不是公开读。** 不能为了固定链接把桶改成公共读。
- 在这一出口上也**无法复测** 11-13 那次「无版本号 404」（当时应是在可访问该桶的公司环境里测的）。要确认 latest/无版本入口是否存在，必须在公司 PC / 内网再测。

## 现成能力优先项（尚未在公司 PC 上核完 CLI 子命令前）
1. **继续用原报告 id 做 update（已在用）**：访问控制与现网一致，但 URL 仍带 `/vN.html`，不是固定入口。
2. **若 adclaw-cli / AdClaw 产品已有 latest、alias、内部短链**：应沿用同一主机与同一 ACL，不另建域名。待公司 PC 只读查看 `adclaw-cli report --help` / `report update --help` 后才能确认有或没有。
3. **不采用**：把 HTML 放到公网对象存储、GitHub Pages、外网短链，或改 OSS 为 public-read；也不擅自改 DNS、新开反向代理或内网网关。

## 唯一需浩洋拍板的事项
在确认 AdClaw 现成命令没有「固定 latest 入口」的前提下：是否请 AdClaw 在同一 `adclaw.funplus.com.cn` 报告上增加一个**不随版本号变化、且保持现有访问控制**的入口（例如 `/latest.html` 或官方内部短链）。这是产品/权限项，岗位不能擅自改存储桶 ACL 或上新的基础设施。

若浩洋只需要「同一报告、每次给你新版本链接」，则维持现有 update 流程即可，不必另做短链。


## 公司 PC 只读复核（2026-11-19 14:24 Asia/Shanghai）

执行机主机名 `WIN-GBFB1H6D049`（注册名 BJQJPC-0853），`adclaw-cli` 0.3.17。只跑了 help 与 GET 探活，未改报告、未改 ACL。

### CLI 现成命令
`adclaw-cli report` 只有三个子命令：`upload`（新建）、`list`、`update <报告UUID>`。帮助里**没有** latest、alias、短链或固定入口命令。
`report update` 必须带 `--if-version`；提供 `--file` 时会「创建新的不可变内容版本」，即仍会生成新的 `/vN.html`。

### 内网下同一报告的实际 HTTP 结果
- `/v2.html`：HTTP 200，能打开，标题为「K2 新包装与新孵化参考原型库 · v8 · 2026-11-13」（即当前线上仍是 v8.1）。
- 无版本路径、`/`、`/latest`、`/latest.html`、`/current.html`、`/index.html`：均为 **HTTP 404**。与 11-13 任务卡「不带版本号 404」一致，且现成 latest 入口不存在。

### 结论
AdClaw 现成能力不能提供「不随版本变化」的固定链接；公司内网可以打开带版本号的报告，该存储也不是公网可读（box 外网 403 / 内网无版本 404）。岗位不能也不应把桶改为公开或另做外网短链。

唯一需浩洋拍板：是否请 AdClaw 在同一 `adclaw.funplus.com.cn`、保持现有访问控制的前提下，为该报告增加固定入口（如 `/latest.html` 或官方内部短链）。若只需要继续看同一报告的最新版，维持 `report update`、每次给新的 `/vN.html` 即可。
