# SLG_INTEL P0 阶段 A 抓取汇总 · 2026-11-13

- 结果：PASS；开始时间：2026-11-13T06:59:24+08:00；核验时间：2026-11-13T07:11:54+08:00；总用时约 12.5 分钟。
- 总条数：54，其中商店 46 条、创作者 8 条。
- 商店成功覆盖 31 / 31 款；Google Play 29 条，App Store 17 条。
- 商店相对昨日基线变化 14 款（按游戏去重，含自家对照组）；缺基线回退命中 0 款。
- 其中 7 款仅为 GP 版本字段从昨日 null 变为本轮可见值，属于快照字段变化，不能单独认定实际升级；metrics.newly_observed_fields 已标记。

| 源名 | 条数 | 状态 | 失败或未采原因 |
|---|---:|---|---|
| store_public | 46 | 成功，存在局部缺口 | 1 个可选 iOS 请求 SSL 失败；2 款输入未给 GP 链接，均已有 iOS 成功条目 |
| creator_play | 8 | 成功 | 3 个 YouTube RSS、5 个 X 公开页读取成功；3 个博主停用；4 个其他平台 P0 账号不在本轮范围 |
| x_public | 0 | 未采 | 账号清单待补 |
| industry_news | 0 | 未采 | RSS 列表待补 |
| github | 0 | 未采 | 停用不抓 |
| sensortower_public | 0 | 未采 | 非周一不跑 |
| ad_library_public | 0 | 未采 | 见飞书周报，本轮不抓 |
| feishu_internal | 0 | 未采 | P0 不接登录态源 |
| datalens_creative | 0 | 未采 | P0 不接登录态源 |
| adclaw_sensortower | 0 | 未采 | P0 不接登录态源 |
| xiaohongshu | 0 | 未采 | P0 不接登录态源 |
| agg | 0 | 未采 | P0 不接登录态源 |
| ux_insights | 0 | 未采 | P0 不接登录态源 |
| own_perf | 0 | 未采 | P0 不接登录态源 |

## 商店缺口

- Age of Apes / App Store：URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)>
- Total Battle: War Strategy / Google Play：输入清单缺少链接，不补编
- Puzzles & Survival / Google Play：输入清单缺少链接，不补编

## 昨日基线与变化

仅使用 run_20261112/work/raw/store_public/20261112.jsonl 比对版本号、完整 What's new、更新日期；metrics.baseline_ref 均为 20261112。每个平台分别比对，全部成功条目均保留，未在抓取层筛除未变化条目。

| 游戏 | 发生变化的平台与字段 |
|---|---|
| Dark War: Survival | Google Play：version |
| Empire: Titans & Dragons（Goodgame） | Google Play：updated_on |
| Evony | Google Play：version |
| Fight For America: Country War | Google Play：version |
| Frontier War（江娱） | Google Play：updated_on |
| Last Asylum: Plague | Google Play：version, updated_on |
| Last Human: Final Stand（江娱） | Google Play：version |
| Last Stronghold: Idle Survival | Google Play：version |
| Last Z: Survival Shooter | Google Play：version |
| Tiles Survive! | Google Play：version |
| Top Force: Commander（点点） | Google Play：version, whats_new, updated_on |
| Top Lords（江娱） | Google Play：version, whats_new, updated_on；App Store：version, whats_new, updated_on |
| Wild Water World / 疯狂水世界（益世界） | Google Play：version；App Store：version, updated_on |
| Z Route: Redemption（三七） | Google Play：version, whats_new；App Store：version, updated_on |

本轮有 2 个平台条目缺少昨日对应基线，已标 baseline_missing=true，仅判断更新日期是否为 2026-11-12 或 2026-11-13；未使用近七天窗口。
- Total Battle: War Strategy / App Store：更新日期 2026-11-09，changed=false。
- Puzzles & Survival / App Store：更新日期 2026-11-11，changed=false。

## 创作者读取范围

仅保留发布时间严格晚于 2026-11-12T07:30:16+08:00 且不晚于抓取时刻的条目；按昨日 creator_play JSONL 和本轮 URL 去重。X 仅采本次公开单页可见内容，每账号读取 5 条，未分页或使用登录态。

| 平台 | 账号 | 状态 | 读取条数 | 新增条数或原因 |
|---|---|---|---:|---|
| YouTube | TouchArcade | 成功 | 15 | 0 |
| YouTube | DroidCrunch | 成功 | 15 | 0 |
| YouTube | Apk Gaming | 停用不抓 | 0 | 停用不抓 |
| YouTube | Deconstructor of Fun | 停用不抓 | 0 | 停用不抓 |
| YouTube | Liftoff Mobile | 成功 | 15 | 0 |
| Reddit | r/iosgaming | 范围外未采 | 0 | 本轮范围仅 YouTube RSS / X 公开页；该平台未采，不接 Cookie 或 OAuth |
| Reddit | r/AndroidGaming | 范围外未采 | 0 | 本轮范围仅 YouTube RSS / X 公开页；该平台未采，不接 Cookie 或 OAuth |
| X | Pocket Gamer | 成功 | 5 | 5 |
| X | TouchArcade | 成功 | 5 | 0 |
| X | mobilegamer.biz | 成功 | 5 | 3 |
| X | Sensor Tower | 成功 | 5 | 0 |
| X | GameRefinery, a Liftoff Company | 成功 | 5 | 0 |
| Bilibili | SLG军师玖月 | 范围外未采 | 0 | 本轮范围仅 YouTube RSS / X 公开页；该平台未采，不接 Cookie 或 OAuth |
| Bilibili | SLG伯约 | 范围外未采 | 0 | 本轮范围仅 YouTube RSS / X 公开页；该平台未采，不接 Cookie 或 OAuth |
| TapTap | TapTap 安卓预约榜 | 停用不抓 | 0 | 停用不抓 |

其余 27 行非 P0 账号未请求。三个停用账号各自的 .error 均只写“停用不抓”；未请求其 URL。

## 文件与核验

- 公开 HTML 快照：work/snap/store/；创作者 RSS 与 HTML：work/raw/creator_play/20261113/。
- 每源插件：work/sources/<源名>/fetch.py、source.yaml、README.md；仅使用 Python 标准库。
- 请求按主机串行；单请求超时 20 秒；无自动重试、无 sleep；遇限频停止该域后续请求。
- 核验覆盖统一字段、摘要长度、来源身份、原页日期和 GP 更新说明、昨日比较、时间窗口、去重、停用原因、输入与昨日基线哈希、插件语法和 README 行数。
- 核验结果：34 / 34 项通过；详见 work/fetch_validation.json。
- 指定输入与昨日两份基线校验值记录在 work/input_integrity.json，核验时保持一致。
- 本阶段仅交付抓取产物；不打分、不成稿、不登录、不下载视频、不上传或发送消息。
