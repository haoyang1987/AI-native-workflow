# 创意库 v8.3.16 发布状态 · 2026-12-10

- 本地源：v8_3_16/K2_新包装与新孵化_参考原型库_v8.3.16_2026-12-10.html（同步副本 k2_ref_library_v8_3_16.html）
- 本地源 sha256：08fa80215d07012fe7afe2249c8af8c057b53ec2431f59f476e189316459a848（1,504,678 bytes），U+FFFD=0
- 基底：已发布的本地干净源 v8.3.15（sha256 54c16048b317c79577b873d5e51400666059389dcac4223c41a9085f556b4e6b，1,482,908 bytes）
- 增量：并入 2026-12-10 灵感日报 4 条，全部去重为新条目（视频 ID 6HV6TXt_RlI / 39bvuVhRf4g / jyKb8q4VGbE / NJEstUwjG7Q）。去重后共 110 条（历史 3 条 11-18/11-17 去重仍保留）。未改原有孵化事实（含 W6 84–93、W8 104–113 候选）。W7（94–103）仍未入库。

## 发布

- 公司 PC BJQJPC-0853 adclaw-cli 0.3.17；对当前入口 96329208-b516-4445-82cb-d0f5285c2b0e 执行 report update --if-version 10 一次成功，未重试、未另建报告、未写旧报告 7cb15bca / c7ff5ea9 / cd50d25e。
- 官方回执（update_library.json）：id 96329208-b516-4445-82cb-d0f5285c2b0e，html_url /v11.html，version 11，content_bytes 1504978，updated_at 2026-12-10 09:12:53.604 +08。

## 官方 list 与回读（09:13 Asia/Shanghai）

- 更新前 list --keyword v8.3.15 仍为 version 10 / /v10.html；更新前 list --keyword v8.3.16 为空。
- 更新后 adclaw-cli report list --keyword v8.3.16 已可见该 id，version **11**，content_bytes 1504978，标题「K2 新包装与新孵化参考原型库（当前入口 · v8.3.16）」，html_url 即为上式。
- 公司内网 GET /v11.html HTTP 200，Content-Type: text/html; charset=utf-8，Content-Length: 1504978，Last-Modified: Thu, 10 Dec 2026 01:12:53 GMT（2026-12-10 09:12:53 Asia/Shanghai）。
- 部署副本内容标记通过：title「K2 新包装与新孵化参考原型库 · v8.3.16 · 2026-12-10」、灵感日报（110）、日报卡 DOM 110、daily-2026-12-10、今日 4 条视频 ID 6HV6TXt_RlI / 39bvuVhRf4g / jyKb8q4VGbE / NJEstUwjG7Q。部署副本抽出脚本 node --check 通过。
- **部署副本与源文件 SHA 不一致**：源 08fa80215d07012fe7afe2249c8af8c057b53ec2431f59f476e189316459a848（1,504,678 字节），回读 dd8b6ddcba3f65761a9801b83297c41a95d01a08532ef473613a683e5eb71697（1,504,978 字节），U+FFFD **150** 处（50 组，均为 3 个一组；12-09 回读为 65 处）。故不能按字节一致宣称已干净入库。
- 本次部署副本有 1 个视频卡的 data-project 被损坏：`video-v-d06-3-inc-d06`（D06 Donut County）的 data-project 由「新孵化项目」变成「���孵化项目」（部署副本「新孵化项目」297 处 vs 源 298 处）。日报区 data-project 未见损坏，页签筛选下可见日报卡 110/110。

## 部署副本点击核验（1280×713，对回读部署副本，非上传前本地源）

- 日报页签第一次点击命中「灵感日报（110）」；课题/日期筛选在视口内。DOM 日报卡 110。
- 可见日报卡 110 / 110，「能怎么用」/打开链接 110。脚本错误 0。
- 课题筛选：K1 可见 31 条。回到全部课题可见 110 条。
- 日期：12-10 为 4 条且落入视口；12-09 为 3 条且落入视口；12-08 为 4 条且落入视口；12-07 为 8 条且落入视口（点 12-09 / 12-08 / 12-07 后日期导航滚出视口，与以往回读相同）。
- 往返新孵化（页签「新孵化项目（68 + 研究 4）」，研究卡 4；脚本 inc 计数 69，与上次同一口径）后再回日报，页签仍为 110、可见 110 条；K2 新包装方向 5 张可见。W8 首卡在页签落地后未进首屏（与上次相同），不视为失败。
- 明细见 deployed_v11_hit_1280.json。

## 当前入口

- **当前库入口（官方 version 11，编码有损）**：https://adclaw.funplus.com.cn/creativeplus/html_report/96329208-b516-4445-82cb-d0f5285c2b0e/v11.html
- 例程保存文本仍写旧报告 7cb15bca-102d-4bb7-9bac-bd558eceaf01 为当前入口；按创意库任务卡，浩洋 2026-11-26 选定另建，2026-11-27 起当前入口为 96329208。本次未写 7cb15bca。
