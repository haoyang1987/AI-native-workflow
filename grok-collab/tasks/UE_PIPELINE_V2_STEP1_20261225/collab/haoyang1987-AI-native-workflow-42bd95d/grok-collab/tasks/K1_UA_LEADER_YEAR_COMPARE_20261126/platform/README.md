# 平台设置与变更记录

观察到 Facebook 原生活动、Google 近 30 天变更和军团自动规则执行记录。操作事件为 AdClaw 平台单源。两端 SQL 使用同一 K1 安装队列视图，对照出 990 行包体、渠道、账户、计划、正花费日期和净花费映射。DataLens 登记视图缺少逐笔操作时间及旧值、新值，未提供同口径事件流。设置快照取于 2026-11-26，全年活动窗口按上海时间 2025-11-25 至 2026-11-24。[交叉日志](crosscheck.csv) · [原始拉取索引](pull_receipts.csv)

## 可归属的 Facebook 活动

观察到 84,477 条与包内正花费计划关联的预算、出价和状态记录，最早 2025-11-25、最晚 2026-11-24。注册的 11 个 Facebook 账户中，有 10 个至少返回一段完整分页，9 个覆盖全年查询。其余 2 个账户合计 369 个账户日缺少完整活动记录。对象包括计划、广告组与广告。状态类同时含子对象回执，人工操作次数尚不能判断。主切采用 UA 默认 3 月 1 日。[逐条旧值和新值](facebook_operations.csv) · [账户与日期覆盖](facebook_coverage.csv)

| 包 | 主切段 | 预算金额 | 出价或策略 | 投放状态（所有层级） | 其中计划层状态 | 审核后预期状态 | 预算设置 |
|---|---|---:|---:|---:|---:|---:|---:|
| Global | 前 | 179 | 277 | 14,184 | 741 | 1,405 | 232 |
| Global | 后 | 136 | 97 | 12,964 | 247 | 2,374 | 38 |
| 现行军团 | 前 | 158 | 124 | 6,244 | 255 | 642 | 54 |
| 现行军团 | 后 | 579 | 681 | 36,998 | 1,360 | 6,490 | 390 |
| 军团命名测试路由 | 前 | 1 | 26 | 166 | 11 | 13 | 25 |
| 军团命名测试路由 | 后 | 0 | 0 | 0 | 0 | 0 | 0 |

逐对象回查另观察到 1,281 个可回连到包内父计划的历史对象。部分活动载荷中的超长父 ID 已舍入。仅使用对象详情中的完整字符串 ID 归属。[历史对象回连表](facebook_archived_links.csv)

表中零表示完整返回且能关联到该包的事件数为零。少数账户、部分日期、已删除或无父 ID 可回连的对象尚不能判断。未在源内找到数值的活动保留原始 extra_data。Facebook 预算字段保留平台原值，活动的复合字段保留 currency 和 old_value/new_value。年度活动取窗内有正花费计划曾关联的对象，事件时间可处于该计划正花费日之外。[按自然月、三时段和主切归集](window_operation_counts.csv)

## 规则

观察到当前规则库中 16 条规则的对象过滤条件可全部关联到本包。按规则 ID 回查，现行军团在 2026-11-07 至 2026-11-23 有 34 个规则 ID 与执行时刻组合，返回 72 条可关联动作，PAUSED 36、UNPAUSED 36。记录保留源动作与旧新值。账户级 hide_no_changes=true 接口返回空，取回逐规则数据后分别登记。账户级含无变化评价的两次查询触及分页上限，未计入数量。已删除和不可见规则的全年执行史尚不能判断。[可关联的规则设置](facebook_rule_settings.csv) · [规则逐笔动作](facebook_rule_actions.csv)

## Google

观察到 Global 年度正花费的 59 个 Google 计划 ID 均匹配，涉及 6 个客户。现行军团 40 个 Google 计划 ID 未命中可读 K1 客户。授权目录列出 16 个客户，其中 10 个成功读取，5 个因未启用或停用返回错误，1 个因客户权限返回错误。当前 Global 策略为 TARGET_ROAS 55 个、TARGET_CPA 2 个、MAXIMIZE_CONVERSION_VALUE 2 个。策略、目标 ROAS、预算分别来自原生字段。设置快照不回填到历史消耗或 ROI。[ID 对应关系](entity_links.csv) · [平台当前设置](campaign_settings.csv)

观察到 Global 6 个匹配客户在各自本地 10 月 28 日起、上海时间 11 月 24 日结束的可归属原生事件共 54 笔。其中按旧新字段观察到 4 行预算金额或绑定、1 行出价或策略、14 行状态更新，其余事件保留在明细。11 月 18 日，计划 24478322766 的 target_roas 从 0.0675 调至 0.0575。11 月 24 日，计划 24410405192 的预算金额从 976.80 调至 1,200.80 美元。Google 金额换算为 amount_micros ÷ 1,000,000。早于接口起点的操作史及现行军团 Google 操作史尚不能判断。[Google 逐笔事件](google_operations.csv) · [各客户覆盖](google_coverage.csv)

## 计划设置的可读范围

观察到 Facebook 匹配 664 个计划的当前设置，其中 Global 334、现行军团 318、军团命名测试路由 12。观察到这批计划下 1160 个当前可见广告组的状态、优化目标、计费事件及源内出现的预算。另从包与名称功能组合各取一个示例，按原始计划名维度年度花费选取，优先选有效状态 ACTIVE 的广告组、再按 ID 排序。17 行示例可查兴趣、地域、语言及出价字段，覆盖 16 个不同广告组。两条 CreativeTest 广告组的原生推广对象分别指向 Android 包 com.lof.global.gp（现行军团）和 com.tod.game（军团命名测试路由）。操作交接关系尚不能判断。现行军团 20261019_minROAS 示例在当前计划详情观察到 LOWEST_COST_WITH_MIN_ROAS。Global 兴趣与多语言示例分别返回兴趣定向结构和 locales。其他计划、历史有效日期和源内缺少的 AEM 配置尚不能判断。平台快照和示例不用于历史组合 ROI 加权。[广告组设置](facebook_adset_settings.csv) · [实际定向示例](facebook_targeting_examples.csv)

在同一批带日期的 Facebook 活动中，观察到 3,162 条定向、优化目标、价值规则或排期记录，其中定向 1,586 条、优化目标 1,127 条。价值调整规则与账户自动化规则各有独立字段和事件。平台仅返回事件类型时，旧新设置尚不能判断。[带时间的设置变更](facebook_feature_edits.csv)

观察到 Test 组中另有现行军团 6 个有计划 ID、缺账户 ID 的计划。使用这 6 个 ID 分别查询 4 个授权 TikTok advertiser，均未命中。Test 是仓内渠道分组，已映射到 Facebook 账户和对象 ID 的计划参与上述活动关联。另有 Global 的 1 行 Test 正花费仓记录缺计划 ID，尚不能判断平台归属。

另查其他渠道的 223 行年度正花费实体键。Incent CPI 的 Global 4 个、现行军团 5 个计划按完整账户与计划 ID 回连到 Facebook，其活动仍标为 Incent CPI。TikTok 原渠道 49 个计划中有 8 个取得当前设置。AppLovin 的 12 个仓内哈希 ID 在项目可读账号中均未命中。TikTok 和 AppLovin 的工具目录未列逐条变更史。Incent CPE、Other、PWDAU 和 Accident 均有正花费记录，已读 K1 网关与 ROI 视图未提供其独立的出价、预算或状态事件流。[平台工具契约](../raw/platform/tools.json)

## 复算

在任务根目录依次运行下列命令，读取已封存的原始响应重建表格和本页。所有 DataLens SQL 均显式传入 `--max-rows 10000`。三个主渠道的实体表按 APP_ID 分开查询，其他渠道的补充表按 APP_ID 分组。逐字段规范化后检查唯一键、返回总行数、截断和数据集合。完整 CLI 入参、时间、错误与 SHA 位于拉取索引。

```sh
python3 raw/platform/build.py
python3 raw/platform/windows.py
python3 raw/platform/receipt.py
python3 raw/platform/report.py
python3 raw/platform/verify.py
```
