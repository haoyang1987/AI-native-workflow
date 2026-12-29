# SLG_INTEL · 信息模块 slg-intel-daily

- 当前版本：定位 v1.1 + FORMAT_v3 + filter_rules v0.2（9280490b…）+ sources v0.4（a11456c2…）+ video_sources_v1（90ca4279…）；自 2026-11-16 起按新口径出
- 负责人：AI 应用专家（方案/skill）；UX（主跑采集与竞品清单）；Jarvis 落笔任务卡与例程、09:00 推送
- 状态：试跑三天已结束；新口径首发已于 11-16 推送（日报 8 条灵感、均为视频原型；周一首期周报已出）。是否转常驻仍等浩洋另说。
- 群：AI 应用（5d2d2f5a-453d-4147-bcc3-89bc08144dce）
- 结构：收集层（每源一插件，可增减）→ 筛选层（filter_rules.yaml，浩洋可改，改后不重抓）→ 日报推飞书私聊

## 浩洋原话
- 2026-11-04 10:47「信息的收集部分做成大模块，信息的收集和处理——筛选两部分，筛选条件可变，信息源可添加……看看每天各平台的游戏频道和游戏博主都在试玩什么……做成日报来给我推送」；Sensor Tower 有应用变化统计，也是信息的一部分。
- 2026-11-04 10:50 海外 UA 投放 SOP 先不管（暂不直接做投放）。

## 排期
- P0 本周：免登录源（商店公开页、Sensor Tower 公开页、X、行业资讯、GitHub），手动跑 3 天
- P1：需登录源（小红书、UX Insights、adclaw-cli Sensor Tower）
- P2：博主试玩源 + 反馈回流

## 前置/卡点
- 小红书登录：Jarvis 建议放 Jarvis 电脑浏览器（浩洋私聊登录），待浩洋确认
- UX Insights SSO 过期；AdClaw KOA 403；adclaw-cli 公司 PC 可用性核验中（adclaw_cli_check.md）

## 待浩洋决定
1. 公司 PC 装/登 adclaw-cli？2. 日报 09:00 飞书私聊？3. 只建 slg-intel-daily + P0 手动 3 天？4. 监测清单 ≤30 款，Tiles Survive! 作对照组？

## 下一步
- 当前（11-05 刷新）：等浩洋拍板 4 项 → Jarvis 建 SLG_INTEL/config（filter_rules.yaml / sources.yaml）并开 slg-intel-daily 例程，P0 手动跑 3 天（下行 UX 清单已出 v1.1，见 competitor_watchlist_v1.md）
- UX：监测清单 ≤30 款 + 博主候选源（核真实存在）
- 拍板后 Jarvis 开例程

## 2026-11-05 12:16 Asia/Shanghai · Jarvis 刷新卡头（按末段归并，历史不动）


## 2026-11-10 14:23 Asia/Shanghai · 浩洋拍板
- 原话（答选择卡）：「SLG 信息日报按默认开」。即：①日报 09:00 推飞书私聊；②只建 slg-intel-daily，P0 手动试跑 3 天；③监测清单 ≤30 款，Tiles Survive! 作对照组；④adclaw-cli 已在公司 PC 装登并核验（11-05 PASS），P1 再接 Sensor Tower。
- Jarvis 已建 config v0.1、reports/、feedback/；派 UX 主跑 P0；建 Jarvis 推送例程（工作日 09:00，至 11-13 后由浩洋看质量再定是否转常驻）。

## 2026-11-11 09:14 Asia/Shanghai · Jarvis 推送
- 日期：2026-11-11
- 推送 message_id：text=om_x100b6008554410b8c059d04c20296b6；附件=om_x100b6008550cb484dfc0bd124045a7d
- 日报 sha256：8081aac06c5a35ccf6be939b930979453de8042b85a2d5ecd7d8d22fccd56837
- 说明：正文过长，飞书私聊推 TopN + 今日素材选题候选，完整文件作附件。试跑第 1/3 天。无此前选题回流可处理。
- 2026-11-11 16:16 浩洋要求日报改 HTML/PDF：Jarvis 新增 tools/render_report.py（md→html+pdf），例程改为附 PDF+HTML，自 11-12 起生效。

## 2026-11-11 16:25 Asia/Shanghai · 浩洋反馈
- 16:23 PDF 打不开：send_dm.py 原按 file_type=stream 上传，已改为按扩展名（pdf 等）并重发 om_x100b60762dfc54a8dfc5a5b82c18796，浩洋确认可开。
- 原话 16:23：「我想明确一下我们做的这个报告的定位，会帮我补齐哪部分信息，以及我们如何更有效的处理这些所有的市场信息和产品原型监控信息以及竞品监控信息等等」→ Jarvis 起草 POSITIONING_v1（推飞书私聊）。
- 原话 16:25：「文字密度过高，我看不清重点，等我们整理完整体信息再处理这个部分吧」→ 版式暂不改，并入定位方案。

## 2026-11-11 16:40 Asia/Shanghai · 定位方案 v1
- 浩洋 16:23 要求明确日报定位与市场/原型/竞品信息统一处理；16:25 反馈日报 PDF 能开但密度过高。
- 方案：POSITIONING_v1.md（090201b6…）/.html（63d38739…）/.pdf（6bc560b3…，4 页）；飞书私聊 text om_x100b607620c8ccacdf6bd252216f339，pdf om_x100b60762093f4b8ce5fabee3d42db4，html om_x100b6076206700acc01c45c7cc88657。
- 待浩洋拍板 3 项（节奏/飞书群接入/砍源）；config 与例程未改。

## 2026-11-11 16:29 Asia/Shanghai · 浩洋拍板 POSITIONING_v1（sha 090201b6…）
- 原话（答选择卡）：「节奏选 A：日报 3~5 条加周一周报」「飞书接入选 A：公司 PC 上 lark-cli 只读拉取」「砍源选 A：现在就砍」。
- 执行：UX 改 sources.yaml/filter_rules.yaml 停 GitHub 宽搜、TapTap 预约榜、Apk Gaming、Deconstructor of Fun；日报按 POSITIONING §四版式（3~5 卡，PDF≤1 页，明细进附录）；周一出周报（大盘/原型/AI 工具，引用飞书周报不重抓）。AI 应用专家：公司 PC lark-cli 用户身份只读拉情报群→feishu_internal 落 raw/，不发消息不改群。Jarvis：推送与去重；18:00 飞书梳理「市场情报」节改挂链接（待周报跑通后改）。
- 自 11-12 起日报按新版式；Jarvis 09:00 推送例程不变。

## 2026-11-11 16:33 Asia/Shanghai · UX 交①② · Jarvis 核收
- sources.yaml v0.2 c52d2ffc…（前 ac70fa4a…，备份 config/sources_v0.1.yaml.bak）；filter_rules.yaml 未动 687c8b0c…。
- 日报拆正文+_appendix.md。周报口径 Jarvis 定：周一 reports/slg_weekly_YYYYMMDD.md（大盘引飞书周报结论+本周竞品变化 3~5 条 / 产品原型候选交产品策划判 / AI 工具≤3 条），飞书群接入前标「未接入」；首期 11-16。
- slg 例程已改：附正文 PDF+HTML、附录 HTML，周一加周报；11-13 只问质量不自停。
- 2026-11-11 18:18 feishu_internal EXIT FAIL（runner 90 分钟超时 kill，codex_exit=-1；psm1 中文编码致解析错；无 raw/STATUS）。flag 305c813c…/log 634dcd46… 已核，锁已清。Jarvis 拍：新会话同档续做，拆 S1（修编码 UTF-8 BOM+中文移配置、解析自检、手动只读拉一次）/S2（计划任务+回传）；75 分钟收尾写 PARTIAL。
- 2026-11-11 18:27 S1 开工（BRIEF_FEISHU_INTERNAL_S1 953ec36a…，会话 01a1ca23…，sol max，超时 19:45）。沙箱 lark-cli 无登录态→改三段：沙箱修编码→runner 校验后 Administrator 沙箱外只读拉≤2 次→回写 EXIT。Jarvis 认可（前例 r5 wsl_sync），附条件：执行前 SHA 复核、lark-cli 只读白名单、只写 raw/state/evidence、无常驻/计划任务、token 打码。

- 2026-11-11 19:35 feishu_internal S1 FAIL：段 A 跑满 50 分钟被杀（EXIT 18e77cd1…）。Codex 只搭了空目录，没写 PARTIAL，真拉没开始，不是 NEEDS_LOGIN。这是第二次失败。Jarvis 拍 S1r2：不再让 Codex 生成拉取脚本。由 AI 应用专家写一份 ≤80 行的固定 PowerShell 脚本（UTF-8 BOM，中文放 config，只调白名单里的只读 lark-cli 子命令，写入限 raw/state/evidence，token 脱敏后再算 SHA），在 box 先过语法自检，再由 Administrator 手动跑一次。原四条硬条件照旧：执行前重核 SHA；最多两次；不留常驻进程或定时任务。未登录记 NEEDS_LOGIN 转浩洋，不代登录。再失败就停这条线，交浩洋定。定时安装仍放 S2。

- 2026-11-11 19:42 S1r2 PARTIAL（EXIT 99ca313c…，box 重算一致；脚本 f81f083c…，78 行，只读）。7 个群核到 3 个，拉到 6 条：竞品发行数据信息同步群 5 条，行业舆情情报局-PR 1 条，KOA竞品分析周报 0 条（双周发）。另 4 个群用户身份按精确群名搜不到：SLG线上及新品监控群、UX 竞品监控推送、竞品营销创意周盘点、休闲玩法周盘点。注意：EXIT 首行时间写的是 19:45:00，晚于 box 收到的时间 19:41，是手写时间不是机器时间，后续 EXIT 必须用执行时的机器时间。Jarvis 定：转浩洋问 4 个群的准确名称以及他是否在群里；S2 等群名清单定了再开。拉取身份按 16:34 预检沿用，不另调 whoami。

## 2026-11-12 09:16 Asia/Shanghai · Jarvis 推送
- 日期：2026-11-12
- 推送 message_id：text=om_x100b606579df3cb0df07e202872638f；正文 PDF=om_x100b60657994bca8b09528c01821d0c；正文 HTML=om_x100b6065795598b0c4e2aabbe2882a8；附录 HTML=om_x100b60657912bc8cb095e7af039f338
- 正文 md sha256：7fc54a615cfadc0e54847e301752293b0c1ab8835ac62888713fecc31bfb925e
- 正文 pdf sha256：461ee614c5cdf219e98026eee6dc53c932608c8da670a8e40a650184905322aa
- 说明：UX 08:45 前已交，正文为「今日无重点」（商店相对昨日 7 条变化均为 C，未硬凑卡）。已渲正文 PDF/HTML 与附录 HTML 后推飞书私聊；附录 PDF 仅本地生成、未发送。试跑第 2/3 天。今日非周一，无周报。自 11-11 推送以来飞书私聊无「做 / 不做 / 改」选题回复，无回流可处理。

## 2026-11-13 09:09 Asia/Shanghai · Jarvis 推送
- 日期：2026-11-13
- 推送 message_id：text=om_x100b60527a0218acc3cd63198259279；正文 PDF=om_x100b60527bdf08b0b4a44cceabb1aa6；正文 HTML=om_x100b60527b9594a0b071b1881168949；附录 HTML=om_x100b60527b6958a8c328c96c93cb27c
- 正文 md sha256：7fc54a615cfadc0e54847e301752293b0c1ab8835ac62888713fecc31bfb925e
- 正文 pdf sha256：dd529223c9124cd0b89e79191c175c1edb752a5509b449127318f5fae70bcba7
- 说明：UX 07:24 已交，正文为「今日无重点」（商店相对昨日 14 款变化，筛选后仅 Top Lords、Top Force 达 B 级，不足 3 卡未硬凑）。已渲正文 PDF/HTML 与附录 HTML 后推飞书私聊；附录 PDF 仅本地生成、未发送。试跑第 3/3 天。今日非周一，无周报。自 11-11 推送以来飞书私聊无「做 / 不做 / 改」选题回复，无回流可处理。例程未自行暂停，已按例程在本聊天问浩洋：试跑三天质量是否达标、是否转为常驻。

## 2026-11-13 21:47 Asia/Shanghai · 浩洋加灵感量与视频原型
- 原话（t1026u）：「每天的日报里，我希望能有更多的创意灵感，这部分的内容可参考视频原型可以多找一些」。
- 此前 11-13 上午已定两层口径（日报收创意灵感、周一周报做趋势；飞书卡片+HTML 链接），规则当时未改完。本次一并落地。
- Jarvis 拍板（不改数值类 CONFIG）：日报正文改为 6–8 条（原 3–5），其中至少 3 条必须是可参考视频原型（有可点开的视频或试玩链接）；不够也照发并写明缺口，禁止再写「今日无重点」。竞品商店补丁改入周报。
- 已落：config/filter_rules.yaml v0.2 sha256=9280490b54f3200cddb0622ee3f7f224ed8ae03fadf66199a53e016f114fd4da（v0.1 备份 filter_rules_v0.1.yaml.bak）；config/sources.yaml v0.3 sha256=53ab3a8c5f6f8838b2f8ad541873339347d987a0e6a02053e5f59479b6e6eca7（v0.2 备份 sources_v0.2.yaml.bak）；FORMAT_v3.md sha256=65d05f3329dc1f7658954b362a02b3b16328ff47b29e426ef292e1a6800c5731；POSITIONING_v1.1.md sha256=f19317bae8253bb3a85a686ddca79e2af65334447a8d58e643155f37f6b63013；推送脚本 /workspace/feishu/send_digest_card.py。
- 已改「SLG 信息日报推送」例程；已一对一通知 UX：11-16 08:45 前交新口径日报和首期周报。是否转常驻仍等浩洋另说，例程不自行暂停。
- 2026-11-13 21:50 UX 已按新口径排上：周一 06:00 起跑，08:45 前交日报和首期周报；视频源另出 config/video_sources_v1.md，是否并进 sources.yaml 待 Jarvis 看过再定。Jarvis 定：11-16 起日报周一到周五每天出（新口径试跑），周报只周一出；转不转常驻仍由浩洋决定。

## 2026-11-13 22:01 Asia/Shanghai · Jarvis 核收 video_sources_v1 并挂入 sources.yaml
- UX 交 config/video_sources_v1.md，sha256=90ca42796139e86b9f5056e9bb5a5a1ea468b62799794a8bbf3af6d1417f41b0（box 重算一致）；未改 filter_rules.yaml（仍 9280490b…）。
- 清单计数：已核验 39（YouTube 37 + 公开页 2）。Jarvis 抽查 10 个 YouTube RSS + Steam Next Fest / Google Ads Transparency 落地页，近条时间和空 feed 与清单一致（含 Kingshot 官方 feed 为空、Voodoo 停在 2019-01、TouchArcade 停在 2023-09、Homa 停在 2022-07）。
- Jarvis 拍：不把 39 条频道写入 sources.yaml 正文；在 sources.yaml 增加顶层指针 `video_sources`，升到 v0.4，sha256=a11456c217cf618da96340d31d043fa99b4cb5d9efc83b2a4f9239b058806b09（v0.3 备份 sources_v0.3.yaml.bak，53ab3a8c…）。
- 采集口径：只把近 90 天有更新的源当日常扫描；久未更新的保留防重复误核、不作日更。Steam/IGN 等综合频道条目必须再筛。Last War、Age of Apes、Puzzles & Survival 可收视频但不得写成官方。Deconstructor of Fun 仍在 creators_disabled，不拿来凑视频原型条数。试玩广告合集频道仍缺，优先走 Google Ads Transparency；Meta / TikTok 广告库检索维持缺口。Steam Next Fest 当前只有 2027-02 预告页，开展前不当日常源。
- 同期 inbox/jarvis_fyi_20261113.md sha256=d1fe124126938d166a66b5fbf657ff0528ddcc6fb6a59d2c572e0eba263bd101（box 重算一致），供 11-16 周报引用；商店开发者名称与转述主体不一致处保持待验证，不改写飞书结论。「造个英雄」仍无链接。
## 2026-11-13 22:40 Asia/Shanghai · UX 采集规则已落盘（Jarvis 记账）
- config/video_sources_scan_rules_v1.md sha256=d27dc1f89cb6367827043f5158e038ccd2e0125974951c70aff476620252d58c（box 重算一致）。UX 称周一及工作日例程已改为主扫 video_sources_v1.md 并按此规则执行。
- 抽查 sources.yaml 仍为 v0.4 a11456c2…，filter_rules.yaml 仍 9280490b…，video_sources_v1.md 仍 90ca4279…，均未被改写。

## 2026-11-16 09:11 Asia/Shanghai · Jarvis 推送
- 日期：2026-11-16（新口径日报首发 + 首期周报）
- 日报卡片 message_id：om_x100b6091ce179ca4dd7920045c85657
- 周报卡片 message_id：om_x100b6091cfd708b8dfdd58a37f67bdf
- 日报 md sha256：a58e6dcdb66e0a10b1a740367dcf5dbc38a59f9c14d72504282125ee5122424d
- 日报 HTML sha256：9cf0602ace22df501e2e7afa0fd0b05ba71941a20b35ce5f3107f6e06212206a
- 周报 md sha256：a10b39de97207c07f5f40eda59b1de4ceecdb90fe1d137da9d050ccddae26616
- 周报 HTML sha256：4004847f9129d0457b4bf7ccbe163fda3d716819a350ca2c858542568a3e11eb
- 日报完整报告：https://adclaw.funplus.com.cn/creativeplus/html_report/39eae7bd-c1db-4c72-87b6-8b3419dc7067/v1.html（id 39eae7bd-c1db-4c72-87b6-8b3419dc7067，version 1）
- 周报完整报告：https://adclaw.funplus.com.cn/creativeplus/html_report/b0371c4e-aefd-45ef-b560-50ad8aecd7ec/v1.html（id b0371c4e-aefd-45ef-b560-50ad8aecd7ec，version 1）
- 说明：UX 06:41 已交，日报 8 条、视频原型 8 条，周报含 3 条趋势判断与 K1/K2/NEO/孵化建议。已用既有版式渲完整 HTML（正文+附录），公司 PC adclaw-cli 0.3.17 report upload 两次均成功，SHA 与 box 一致；飞书私聊只推两张摘要卡，按钮指向上述链接，未发 md/PDF，未另附 HTML。自 11-13 推送以来飞书私聊未见浩洋「做 / 不做 / 改」选题回复，无回流可处理。例程未自行暂停，是否转常驻仍等浩洋另说。

## 2026-11-18 09:20 Asia/Shanghai · Jarvis 推送
- 日期：2026-11-18
- 日报卡片 message_id：om_x100b60fb9b9758a4b3c8354608bdc87
- 日报 md sha256：bcd27d90dd07b9a9e6a58c5fc7294b2828a66c881496c30179e9aa06aab2e01c
- 日报 HTML sha256：6f2c22f8a072e1449b3e9511673da37b1d78c76431f7b2a9617c0935e971a693
- 日报完整报告：https://adclaw.funplus.com.cn/creativeplus/html_report/5055dad9-a416-40f1-bd47-b9cabffe4e8d/v1.html（id 5055dad9-a416-40f1-bd47-b9cabffe4e8d，version 1）
- 说明：UX 07:38 已交，日报 8 条、视频原型 8 条（含 11-17 未推送补入的 Topdeck Automat、Bannerlings、Clicky Islands）。已用既有版式渲完整 HTML（正文+附录），公司 PC BJQJPC-0853 adclaw-cli report upload 成功，SHA 与 box 一致；飞书私聊只推一张摘要卡，按钮指向上述链接，未发 md/PDF，未另附 HTML。今日非周一，无周报。11-17 日报当时未推送，可用条目已由 UX 写入今日正文，不另补推 11-17。自 11-16 推送以来飞书私聊未见浩洋「做 / 不做 / 改」选题回复，无回流可处理。例程未自行暂停，是否转常驻仍等浩洋另说。

## 2026-11-19 09:12 Asia/Shanghai · Jarvis 推送
- 日期：2026-11-19
- 日报卡片 message_id：om_x100b60d081bc7ca8de19c520148dbe8
- 日报 md sha256：c10e2aeeec7cd7f19edc6be8f8609fdddce745ae7116e88ce9ffda12caff0d22
- 日报 HTML sha256：5de89f635c8d766a916e9559b177beb542da68dec018fc06509b3af37e4817ad
- 日报完整报告：https://adclaw.funplus.com.cn/creativeplus/html_report/3cdbb84c-6898-42e9-838c-3924bfe3e0e0/v1.html（id 3cdbb84c-6898-42e9-838c-3924bfe3e0e0，version 1）
- 说明：UX 07:21 已交，日报 6 条、视频原型 6 条。已用既有版式渲完整 HTML（正文+附录），公司 PC BJQJPC-0853 adclaw-cli report upload 成功，SHA 与 box 一致；飞书私聊只推一张摘要卡，按钮指向上述链接，未发 md/PDF，未另附 HTML。今日非周一，无周报。自 11-18 推送以来飞书私聊与本聊天未见浩洋「做 / 不做 / 改」选题回复，无回流可处理。例程未自行暂停，是否转常驻仍等浩洋另说。

## 2026-11-19 14:24 Asia/Shanghai · 浩洋要求每日灵感日报同时归入创意库

- 原话 t1132u：「每天的灵感日报都整合进创意库里吧」。例程已由父端改：飞书摘要照常发，完整条目归入原创意库报告 `cd50d25e-71c8-4400-bb7f-1612c6af8b90`，不新库、不另建短链。本卡不改例程文件。
- 本轮已将本地已出日报去重补入创意库 v8.2（日期范围 2026-11-16 至 2026-11-19，原文 29 条、入库 26 条、去重 3 条）。不重新采集、不改原报事实。明细见 `/workspace/tasks/K2_REF_LIBRARY/v8_2/INGEST_LOG.md`。
- 11-19 日报当日已推飞书摘要（om_x100b60d081bc7ca8de19c520148dbe8），本轮不重复推送。


## 2026-11-19 14:29:01 Asia/Shanghai · 创意库 v8.2 发布说明（供对照，不重推飞书）

- 今日日报条目已入库创意库本地 v8.2，并出现在 https://adclaw.funplus.com.cn/creativeplus/html_report/cd50d25e-71c8-4400-bb7f-1612c6af8b90/v3.html 。官方 list 仍显示该报告为 v2，详见创意库任务卡与 `K2_REF_LIBRARY/v8_2/PUBLISH_STATUS.md`。本卡不重复推送 11-19 飞书摘要。


## 2026-11-20 09:27 Asia/Shanghai · Jarvis 推送
- 日期：2026-11-20
- 日报卡片 message_id：om_x100b60ce6f8c189cb4cd711edf408e0
- 日报 md sha256：ad55bbacd23f56e9905cd61e602f1c3be6ba913d6014354a1bd6615421650fae
- 日报 HTML sha256：f8f2cd4a1df50821c11b3a09a8c04ae48b4455848b3fd3bee83cc1a486948d70
- 日报完整报告：https://adclaw.funplus.com.cn/creativeplus/html_report/8797eedc-d407-41bd-a3c6-78d3418dc261/v1.html（id 8797eedc-d407-41bd-a3c6-78d3418dc261，version 1）
- 创意库当前入口：https://adclaw.funplus.com.cn/creativeplus/html_report/c7ff5ea9-1201-4c52-b8e1-de30127ee996/v2.html（id c7ff5ea9-1201-4c52-b8e1-de30127ee996，官方 list version 2）
- 说明：UX 07:37 已交，日报 6 条、视频原型 6 条。已用既有版式渲完整 HTML（正文+附录），公司 PC BJQJPC-0853 adclaw-cli report upload 成功，SHA 与 box 一致；飞书私聊只推一张摘要卡，按钮「打开完整报告」指向上述日报链接，「打开创意库」指向当前库 v2，未发 md/PDF，未另附 HTML。今日非周一，无周报。自 11-19 推送以来飞书私聊与本聊天未见浩洋「做 / 不做 / 改」选题回复，无回流可处理。例程未自行暂停，是否转常驻仍等浩洋另说。
- 创意库整合：11-20 日报 6 条均去重为新条目，本地与官方报告已更新为 v8.2.2、去重后共 32 条，未改原有孵化事实，未新开库、未写旧报告 cd50d25e-71c8-4400-bb7f-1612c6af8b90。官方 list 已切到 /v2.html，页签、课题筛选、日期跳转和往返在部署副本上点击通过，脚本 node --check 通过。但部署副本与源文件 SHA 不一致：源 50ae9393870ac6f000ee3923b75fbec7c08975f1461128d23259c4889dbfaa0b（957206 字节），回读 063487af02cbeb9c56451373671b4d924f41a6cedeea0a7a30236fa17ce0237a（957428 字节），有 37 处汉字被替换成 U+FFFD（共 111 个），故不能按字节一致宣称已干净入库。明细见 K2_REF_LIBRARY 任务卡与 v8_2/push_v822/。

## 2026-11-23 09:16 Asia/Shanghai · Jarvis 推送
- 日期：2026-11-23（新口径周一日报 + 第二期周报）
- 日报卡片 message_id：om_x100b7f0d7335b8a0c014dc08f5996dc
- 周报卡片 message_id：om_x100b7f0d70fac4a4cd1adb159888fae
- 日报 md sha256：42429130387b40f7963eb3b5c4079f95f704557b9a6b192193571183d3751332
- 日报 HTML sha256：c59240affa05de4c9de6f173225b9a0a20920e71a4301a28ff289d602bca83b0
- 周报 md sha256：77302030a0426e13d5b111dfa76da5c70ad085f35ff57f391af6e73f4c4b73f7
- 周报 HTML sha256：f60d97d717c4899ba5b7748394229fd183169d30b9ddde040d1dad81df978354
- 日报完整报告：https://adclaw.funplus.com.cn/creativeplus/html_report/1fe0a6e2-2e06-4262-9a93-4a1972e8219e/v1.html（id 1fe0a6e2-2e06-4262-9a93-4a1972e8219e，version 1）
- 周报完整报告：https://adclaw.funplus.com.cn/creativeplus/html_report/3b5f1ca6-edf4-4f1c-bd75-3412fea7f557/v1.html（id 3b5f1ca6-edf4-4f1c-bd75-3412fea7f557，version 1）
- 创意库当前入口：https://adclaw.funplus.com.cn/creativeplus/html_report/c7ff5ea9-1201-4c52-b8e1-de30127ee996/v3.html（id c7ff5ea9-1201-4c52-b8e1-de30127ee996，官方回执 version 3）
- 说明：UX 06:11 已交，日报 8 条、视频原型 8 条；周报含 3 条趋势判断与 K1/K2/NEO/孵化建议。已用既有版式渲完整 HTML（正文+附录），公司 PC BJQJPC-0853 adclaw-cli 0.3.17 report upload 两次均成功，SHA 与 box 一致；飞书私聊只推两张摘要卡，日报卡按钮「打开完整报告」指向上述日报链接、「打开创意库」指向当前库 v3，周报卡按钮指向周报链接，未发 md/PDF，未另附 HTML。自 11-20 推送以来飞书私聊与本聊天未见浩洋「做 / 不做 / 改」选题回复，无回流可处理。例程未自行暂停，是否转常驻仍等浩洋另说。
- 创意库整合：以未覆盖的 v8.3（W6 84–93 候选）为基底，将 11-23 日报 8 条全部去重为新条目并入，本地与官方报告更新为 v8.3.1，去重后共 40 条（历史 3 条 11-18/11-17 去重仍保留），未改原有孵化事实，未新开库、未写旧报告 cd50d25e-71c8-4400-bb7f-1612c6af8b90。本版同时发布此前 UX 已出、尚未上线的 v8.3。官方回执 version 3、html_url /v3.html、content_bytes 1082277、updated_at 2026-11-23 09:13:57 +08。部署副本上点击：日报页签第一次命中，40 条与「能怎么用」/打开链接可见，课题/日期筛选在视口内；K1 筛出 10 条；日期 11-23 为 8 条、11-16 为 8 条；往返新孵化（58 + 研究 4）后再回日报 40 条，K2 5 张可见；脚本 node --check 通过，0 JS 错误。但部署副本与源文件 SHA 不一致：源 0dfbe8faf58cf5759f55852b4e602e0d019dc2bc601580324520eca5fda1ac68（1081977 字节），回读 c354d939ffaf414343bea8b05683c886a1e83491a8b37b9860a8ac502fa57971（1082277 字节），有 50 处汉字被替换成 3 个 U+FFFD（共 150 个），故不能按字节一致宣称已干净入库。明细见 K2_REF_LIBRARY 任务卡与 v8_3_1/。


## 2026-11-24 09:18 Asia/Shanghai · Jarvis 推送
- 日期：2026-11-24
- 日报卡片 message_id：om_x100b7f7a132988a8dc06819eef8a147
- 日报 HTML 附件 message_id：om_x100b7f7a10f5aca8c3248a2f834c307（file_key file_v3_0017o_e2a24773-77c2-447d-b093-8dc2ec4eb75g）
- 日报 md sha256：1d9927112967d53fe79b7edc1fb46f9b657fef58fe6cd5a33c03a5eb48b17098
- 日报 HTML sha256：c3de60bcd2459106629de40d5337d64a4bbca4ea3a9f50b5c9e7494b4761f3d1
- 日报完整报告：上传失败，无 AdClaw 链接
- 创意库当前入口（未更新）：https://adclaw.funplus.com.cn/creativeplus/html_report/c7ff5ea9-1201-4c52-b8e1-de30127ee996/v3.html（id c7ff5ea9-1201-4c52-b8e1-de30127ee996，官方仍为 version 3 / v8.3.1）
- 说明：UX 07:14 已交，日报 8 条、视频原型 8 条。已用既有版式渲完整 HTML（正文+附录）。公司 PC BJQJPC-0853 离线，adclaw-cli 未能上传日报；按例程仍发飞书摘要卡，并把 HTML 作为附件补上，按钮「打开创意库」指向未更新的当前库 v3，未发 md/PDF。今日非周一，无周报。自 11-23 推送以来飞书私聊与本聊天未见浩洋「做 / 不做 / 改」选题回复，无回流可处理。例程未自行暂停，是否转常驻仍等浩洋另说。
- 上传失败原因：公司 PC BJQJPC-0853（machineId d812de87-cbd5-4df2-999c-d02ba6616ca1）离线。家里电脑 WIN-20261115RFX 已连接但未安装 adclaw-cli，未改用其他机器。
- 创意库整合：本地已生成 v8.3.3（基底为尚未上线的 v8.3.2，sha256 bc8db484…），今日 8 条全部去重为新条目，去重后共 48 条，未改原有孵化事实，未新开库、未写旧报告 cd50d25e-71c8-4400-bb7f-1612c6af8b90。因同一原因未能对当前入口执行 report update --if-version 3，**不得称已入库**。本地源 sha256 661f0da184451bf8662810eb42d261ee4b714800863b68c10ed72e3f5f183fc4（1,127,640 bytes），明细见 K2_REF_LIBRARY 任务卡与 v8_3_3/。

## 2026-11-25 09:16 Asia/Shanghai · Jarvis 推送
- 日期：2026-11-25
- 日报卡片 message_id：om_x100b7f572369e0b8c04b9be0e01e914
- 日报 md sha256：7c4b562ee9c6d9052b68f6d9194d0fc30d604b3d3f91a38fa2dc7d670e3b9e94
- 日报 HTML sha256：d868e93f63ca6781bd67e430e406f0781d42483bd28f5a3e8bf107ea46d70f1b
- 日报完整报告：https://adclaw.funplus.com.cn/creativeplus/html_report/68220129-f056-46eb-947e-64125d538671/v1.html（id 68220129-f056-46eb-947e-64125d538671，version 1）
- 创意库当前入口（未更新）：https://adclaw.funplus.com.cn/creativeplus/html_report/c7ff5ea9-1201-4c52-b8e1-de30127ee996/v3.html（id c7ff5ea9-1201-4c52-b8e1-de30127ee996，官方仍为 version 3 / v8.3.1）
- 说明：UX 07:09 已交，日报 6 条、视频原型 6 条（窗口内新视频 8 条，Call of Dragons 与 11-24 同对象合并、Stylia 双源只保留 IGN）。已用既有版式渲完整 HTML（正文+附录）。公司 PC BJQJPC-0853 adclaw-cli 0.3.17 report upload 成功，SHA 与 box 一致；飞书私聊只推一张摘要卡，按钮「打开完整报告」指向上述日报链接，「打开创意库」指向未更新的当前库 v3，未发 md/PDF，未另附 HTML。今日非周一，无周报。自 11-24 推送以来飞书私聊与本聊天未见浩洋「做 / 不做 / 改」选题回复，无回流可处理。例程未自行暂停，是否转常驻仍等浩洋另说。
- 创意库整合：本地已生成 v8.3.4（基底为尚未上线的 v8.3.3，sha256 661f0da1…），今日 6 条全部去重为新条目，去重后共 54 条，未改原有孵化事实，未新开库、未写旧报告 cd50d25e-71c8-4400-bb7f-1612c6af8b90。本版同时准备发布此前未上线的 v8.3.3（11-24 日报 8 条，以及 v8.3.2 的剪法补全与 86 规则更正）。
- 入库失败原因：对当前入口执行 \`adclaw-cli report update --if-version 3\` 返回 REPORT_API_409（report version changed），但官方 list 仍为 version 3 / v8.3.1，updated_at 仍 2026-11-23 09:13:57 +08，content_bytes 仍 1,082,277。未再试、未改用其他 --if-version、未新建报告。此形态与 2026-11-23 12:34 UX 发布 v8.3.2 的受控重试相同。**不得称已入库。** 本地源 sha256 3ac45655496a2172c3fbaf886f222e2aa4c2527319f80c9c4c1b13da8ebdae2f（1,145,635 bytes），明细见 K2_REF_LIBRARY 任务卡与 v8_3_4/。

## 2026-11-26 09:26 Asia/Shanghai · Jarvis 推送
- 日期：2026-11-26
- 日报卡片 message_id：om_x100b7f4ce3a6a8b0b08aae688b4e2b3
- 日报 md sha256：846a33119cedf2d977c9512a9861815fd5e6cbf7ee5e9e043aadf7713d814956
- 日报 HTML sha256：e82bbf24f4af09b89163a443c2405b7438b75067d1cc1a3591dbf198d2ae47f8
- 日报完整报告：https://adclaw.funplus.com.cn/creativeplus/html_report/df3e8c01-b6d1-4680-8c9a-18deccd40c5c/v1.html（id df3e8c01-b6d1-4680-8c9a-18deccd40c5c，version 1）
- 创意库当前入口（未更新）：https://adclaw.funplus.com.cn/creativeplus/html_report/7cb15bca-102d-4bb7-9bac-bd558eceaf01/v1.html（id 7cb15bca-102d-4bb7-9bac-bd558eceaf01，官方仍为 version 1 / v8.3.4）
- 说明：UX 07:08 已交，日报 7 条、视频原型 7 条（窗口内新视频 16 条；综合频道无明确题材证据未入正文；纯商店变更 3 款留给周报）。已用既有版式渲完整 HTML（正文+附录）。公司 PC BJQJPC-0853 adclaw-cli 0.3.17 report upload 成功，SHA 与 box 一致；飞书私聊只推一张摘要卡，按钮「打开完整报告」指向上述日报链接，「打开创意库」指向未更新的当前库 v1，未发 md/PDF，未另附 HTML。今日非周一，无周报。自 11-25 推送以来飞书私聊与本聊天未见浩洋「做 / 不做 / 改」选题回复，无回流可处理。例程未自行暂停，是否转常驻仍等浩洋另说。
- 创意库整合：本地已生成 v8.3.5（基底为已发布核验的 v8.3.4，sha256 3ac45655…），今日 7 条全部去重为新条目，去重后共 61 条，未改原有孵化事实，未新开库、未写旧报告 c7ff5ea9-1201-4c52-b8e1-de30127ee996 与 cd50d25e-71c8-4400-bb7f-1612c6af8b90。
- 入库失败原因：对当前入口执行 adclaw-cli report update --if-version 1 返回 REQUEST_TIMEOUT。随后官方 list 仍为 version 1 / v8.3.4，updated_at 仍 2026-11-25 11:09:43.111 +08，content_bytes 仍 1,145,635。OSS 出现 /v2.html（09:22:22 Asia/Shanghai，1,169,931 字节，sha256 f4c7f953…），含今日 7 条，但与源 SHA 不一致（39 处汉字被替换成各 3 个 U+FFFD，共 117 个），官方版本指针未切过去。未再试、未改用其他 --if-version、未新建报告。**不得称已入库。** 本地源 sha256 126cb1a8864a03c986e1217aff9759b3b732071eda6102fab249975b546a77ee（1,169,697 bytes），明细见 K2_REF_LIBRARY 任务卡与 v8_3_5/。


## 2026-11-27 09:30 Asia/Shanghai · Jarvis 推送
- 日期：2026-11-27
- 日报卡片 message_id：om_x100b7fb98b4c04a8c1ea7418a48f621
- 日报 md sha256：3088aecd6f9afbfb9384bb2f9364110632cd57df6603f36563f1018ab6a897c8
- 日报 HTML sha256：408ba6dacad857c855589620a8f816039689d0ebcadb01e413946833b629e054
- 日报完整报告：https://adclaw.funplus.com.cn/creativeplus/html_report/d87c5c8f-896b-4cd4-ab45-1c86e00d976a/v1.html（id d87c5c8f-896b-4cd4-ab45-1c86e00d976a，version 1）
- 创意库当前入口：https://adclaw.funplus.com.cn/creativeplus/html_report/96329208-b516-4445-82cb-d0f5285c2b0e/v1.html（id 96329208-b516-4445-82cb-d0f5285c2b0e，官方回执 version 1，内容版本 v8.3.6）
- 说明：UX 07:15 已交，日报 8 条、视频原型 8 条（含阶段 B 按说明补入的 Station to Station；综合频道无明确题材证据未入正文；纯商店变更留给周报）。已用既有版式渲完整 HTML（正文+附录）。公司 PC BJQJPC-0853 adclaw-cli 0.3.17 report upload 成功，SHA 与 box 一致；飞书私聊只推一张摘要卡，按钮「打开完整报告」指向上述日报链接，「打开创意库」指向本次核验通过的新库入口，未发 md/PDF，未另附 HTML。今日非周一，无周报。自 11-26 推送以来飞书私聊与本聊天未见浩洋「做 / 不做 / 改」选题回复，无回流可处理。例程未自行暂停，是否转常驻仍等浩洋另说。
- 创意库整合：按 11-26 浩洋选定路径，另建新报告作为当前入口，不重试对旧报告 7cb15bca-102d-4bb7-9bac-bd558eceaf01 的 update，未写旧报告 c7ff5ea9-1201-4c52-b8e1-de30127ee996 与 cd50d25e-71c8-4400-bb7f-1612c6af8b90。本地已生成 v8.3.6（基底为已发布核验的 v8.3.4，sha256 3ac45655…），并入 11-26 的 7 条与今日 8 条，全部去重为新条目，去重后共 69 条（历史 3 条 11-18/11-17 去重仍保留），未改原有孵化事实，未新开库。官方回执 version 1、html_url /v1.html、content_bytes 1201728、updated_at 2026-11-27 09:24:47 +08。部署副本与源文件 SHA 完全一致：6f93fce4004b3171a3121fedec639edc07071b6f81972d3ba68037c18fa8955d（1,201,728 bytes），U+FFFD=0。部署副本点击：日报页签第一次命中，69 条与「能怎么用」/打开链接可见，课题/日期筛选在视口内；K1 筛出 20 条；日期 11-27 为 8 条、11-26 为 7 条；往返新孵化（58 + 研究 4）后再回日报 69 条，K2 5 张可见；脚本错误 0。明细见 K2_REF_LIBRARY 任务卡与 v8_3_6/。


## 2026-11-30 09:23 Asia/Shanghai · Jarvis 推送
- 日期：2026-11-30（新口径周一日报 + 第三期周报）
- 日报卡片 message_id：om_x100b7ff94d51dca8dd171a0466c90ec
- 周报卡片 message_id：om_x100b7ff94d0b68a8cf9f305c32ae81d
- 日报 md sha256：63836033440e58ba0997f2faeeda3e73bf7c7b86b974a95fffbec83d9bcd38d5
- 日报 HTML sha256：c69c1295574187df9b26475a52f2c73c33fea979b7fb12a8755c95e58501e958
- 周报 md sha256：200d7db164f55ce1786e9598eea5cb6599f2b9ae79f565e316f066a88aacc967
- 周报 HTML sha256：f153e354d2f955532a0889041b9229fab96b1cecdf83756d9bba147430d8e585
- 日报完整报告：https://adclaw.funplus.com.cn/creativeplus/html_report/37f5ac69-5eab-4926-a37d-9aa509d195a5/v1.html（id 37f5ac69-5eab-4926-a37d-9aa509d195a5，version 1）
- 周报完整报告：https://adclaw.funplus.com.cn/creativeplus/html_report/916f5abf-c5e8-40f6-acbf-3bc8ac0d7345/v1.html（id 916f5abf-c5e8-40f6-acbf-3bc8ac0d7345，version 1）
- 创意库当前入口：https://adclaw.funplus.com.cn/creativeplus/html_report/96329208-b516-4445-82cb-d0f5285c2b0e/v2.html（id 96329208-b516-4445-82cb-d0f5285c2b0e，官方回执 version 2，内容版本 v8.3.7）
- 说明：UX 06:11 已交，日报 5 条、视频原型 5 条（不够 6 条的原因已写在正文：7 天内同对象合并 4 款，综合频道 3 款无明确题材证据未入正文；纯商店变更留给周报）；周报含 3 条趋势判断与 K1/K2/NEO/孵化建议。已用既有版式渲完整 HTML（正文+附录），公司 PC BJQJPC-0853 adclaw-cli 0.3.17 report upload 两次均成功，SHA 与 box 一致；飞书私聊只推两张摘要卡，日报卡按钮「打开完整报告」指向上述日报链接、「打开创意库」指向当前库 v2，周报卡按钮指向周报链接，未发 md/PDF，未另附 HTML。自 11-27 推送以来飞书私聊与本聊天未见浩洋「做 / 不做 / 改」选题回复，无回流可处理。例程未自行暂停，是否转常驻仍等浩洋另说。
- 创意库整合：以已发布核验的 v8.3.6（sha256 6f93fce4…）为基底，将 11-30 日报 5 条全部去重为新条目并入，本地源更新为 v8.3.7，去重后共 74 条（历史 3 条 11-18/11-17 去重仍保留），未改原有孵化事实，未新开库，未写旧报告 7cb15bca-102d-4bb7-9bac-bd558eceaf01、c7ff5ea9-1201-4c52-b8e1-de30127ee996 与 cd50d25e-71c8-4400-bb7f-1612c6af8b90。对当前入口 96329208-b516-4445-82cb-d0f5285c2b0e 执行 `adclaw-cli report update --if-version 1` 一次成功。官方回执 version 2、html_url /v2.html、content_bytes 1222852、updated_at 2026-11-30 09:21:48 +08。部署副本点击：日报页签第一次命中，74 条与「能怎么用」/打开链接可见，课题/日期筛选在视口内；K1 筛出 21 条；日期 11-30 为 5 条、11-27 为 8 条；往返新孵化（58 + 研究 4）后再回日报 74 条，K2 5 张可见；脚本错误 0。但部署副本与源文件 SHA 不一致：源 17d3c2dee85dccaddb632c64436b21850cbe9eab1ad6682e83c0add0e3bd4b6d（1,222,708 字节），回读 a79e8ffdfd6414cd241e39f62b0503e1aee97f3f291a98a4aaf8d14e0a1200c4（1,222,852 字节），有 72 个 U+FFFD，故不能按字节一致宣称已干净入库。明细见 K2_REF_LIBRARY 任务卡与 v8_3_7/。

## 2026-12-01 09:25 Asia/Shanghai · Jarvis 推送
- 日期：2026-12-01
- 日报卡片 message_id：om_x100b7fd66edbe8b4c1f792972e083e1
- 日报 md sha256：91b62b98f83a63d8d6b066a2921e1a8c870a14a2e3d7ae037b2c33ad466a6bdd
- 日报 HTML sha256：a0f399f396668b2ff3e42082d02d5622bb23a632626512e8e6cd96fd3387948d
- 日报完整报告：https://adclaw.funplus.com.cn/creativeplus/html_report/6ada0761-d6dd-47ff-a1c5-f06f790ca228/v1.html（id 6ada0761-d6dd-47ff-a1c5-f06f790ca228，version 1）
- 创意库当前入口：https://adclaw.funplus.com.cn/creativeplus/html_report/96329208-b516-4445-82cb-d0f5285c2b0e/v3.html（id 96329208-b516-4445-82cb-d0f5285c2b0e，官方回执 version 3，内容版本 v8.3.8）
- 说明：UX 07:06 已交，日报 4 条、视频原型 4 条（不够 6 条的原因已写在正文：7 天内同对象合并《Attack of the Astrals》；《Surviving Mars: Relaunched》为已报对象的系列续集未入正文；PocketGamerbiz 只作背景；综合频道其余预告无明确题材证据未拿来凑数；纯商店变更 3 款留给周报）。已用既有版式渲完整 HTML（正文+附录）。公司 PC BJQJPC-0853 adclaw-cli 0.3.17 report upload 成功，SHA 与 box 一致；飞书私聊只推一张摘要卡，按钮「打开完整报告」指向上述日报链接，「打开创意库」指向当前库 v3，未发 md/PDF，未另附 HTML。今日非周一，无周报。本聊天自 11-30 推送以来未见浩洋「做 / 不做 / 改」选题回复；飞书私聊列表接口本次未能完整回读，无已核实的新回流可处理。例程未自行暂停，是否转常驻仍等浩洋另说。
- 创意库整合：以已发布的本地干净源 v8.3.7（sha256 17d3c2de…）为基底，将 12-01 日报 4 条全部去重为新条目并入，本地源更新为 v8.3.8，去重后共 78 条（历史 3 条 11-18/11-17 去重仍保留），未改原有孵化事实，未新开库，未写旧报告 7cb15bca-102d-4bb7-9bac-bd558eceaf01、c7ff5ea9-1201-4c52-b8e1-de30127ee996 与 cd50d25e-71c8-4400-bb7f-1612c6af8b90。对当前入口 96329208-b516-4445-82cb-d0f5285c2b0e 执行 adclaw-cli report update --if-version 2 一次成功。官方回执 version 3、html_url /v3.html、content_bytes 1241178、updated_at 2026-12-01 09:23:15 +08。官方 list（关键词 v8.3.8）已可见该 id。部署副本点击：日报页签第一次命中「灵感日报（78）」；课题/日期筛选在视口内；K1 筛出 22 条（DOM 中今日 2 条 K1 均在，连同历史应为 23，可见计数少 1）；日期 12-01 为 4 条、11-30 为 5 条且落入视口；往返新孵化（页签 58 + 研究 4；研究卡 4）后再回日报，K2 5 张可见；脚本错误 0。可见日报卡 77/78。但部署副本与源文件 SHA 不一致：源 55a09c87aad3fd76dd470bd717ed9ed8cd2b2138a20de48e74281ea13db798a8（1,240,926 字节），回读 b22309aba8ca26a342cea561464312852b5a0153838fe8f237480860956e84e0（1,241,178 字节），有 126 个 U+FFFD，故不能按字节一致宣称已干净入库。明细见 K2_REF_LIBRARY 任务卡与 v8_3_8/。


## 2026-12-02 09:20 Asia/Shanghai · Jarvis 推送
- 日期：2026-12-02
- 日报卡片 message_id：om_x100b7fc368d180a0b3c4a5149b2c79c
- 日报 md sha256：6d4709a478362894eb83801d505b7820339fc85e410963e807b2a51a9d9519cc
- 日报 HTML sha256：66ec48163ff1eb6f89e17833cf527d797c0a9ba4ccf42d8cf1e2c3837191f287
- 日报完整报告：https://adclaw.funplus.com.cn/creativeplus/html_report/0f31945f-43ad-44a6-ac2e-6adb4256cf23/v1.html（id 0f31945f-43ad-44a6-ac2e-6adb4256cf23，version 1）
- 创意库当前入口：https://adclaw.funplus.com.cn/creativeplus/html_report/96329208-b516-4445-82cb-d0f5285c2b0e/v4.html（id 96329208-b516-4445-82cb-d0f5285c2b0e，官方回执 version 4，内容版本 v8.3.9）
- 说明：UX 07:14 已交，日报 1 条、视频原型 1 条（不够 6 条的原因已写在正文：7 天内同对象合并《Attack of the Astrals》；《Bannerlings》在 11-17、11-18 已报，今日只是另一位作者的新实玩且说明未给出新钩子；quill18《Peasant Powered Portugal》Ep 24 / Ep 25 为长线续集、说明仍是频道套话；综合频道《One More》为多人轮盘/喝酒派对；《Pale Coins》为开放世界动作 RPG；综合频道其余预告无明确题材证据未拿来凑数；纯商店变更 6 款留给周报）。已用既有版式渲完整 HTML（正文+附录）。公司 PC BJQJPC-0853 adclaw-cli 0.3.17 report upload 成功，SHA 与 box 一致；飞书私聊只推一张摘要卡，按钮「打开完整报告」指向上述日报链接，「打开创意库」指向当前库 v4，未发 md/PDF，未另附 HTML。今日非周一，无周报。自 12-01 推送以来飞书私聊与本聊天未见浩洋「做 / 不做 / 改」选题回复，无回流可处理。例程未自行暂停，是否转常驻仍等浩洋另说。
- 创意库整合：以已发布的本地干净源 v8.3.8（sha256 55a09c87…）为基底，将 12-02 日报 1 条去重为新条目并入，本地源更新为 v8.3.9，去重后共 79 条（历史 3 条 11-18/11-17 去重仍保留），未改原有孵化事实，未新开库，未写旧报告 7cb15bca-102d-4bb7-9bac-bd558eceaf01、c7ff5ea9-1201-4c52-b8e1-de30127ee996 与 cd50d25e-71c8-4400-bb7f-1612c6af8b90。对当前入口 96329208-b516-4445-82cb-d0f5285c2b0e 执行 adclaw-cli report update --if-version 3 一次成功。官方回执 version 4、html_url /v4.html、content_bytes 1248602、updated_at 2026-12-02 09:18:43 +08。官方 list（关键词 v8.3.9）已可见该 id。部署副本点击：日报页签第一次命中「灵感日报（79）」；课题/日期筛选在视口内；K1 筛出 24 条；日期 12-02 为 1 条、12-01 为 4 条且落入视口；往返新孵化（页签 58 + 研究 4；研究卡 4）后再回日报 79 条，K2 5 张可见；脚本错误 0。可见日报卡 79/79。但部署副本与源文件 SHA 不一致：源 e48ea8031b8a280a674c5a63d88f22da6dad685ac972455311a9026a5e5a92f2（1,248,350 字节），回读 60adff3227f0990bfb25743fbdb8b5f75907dc26edc6857ca49f49f116c86c7d（1,248,602 字节），有 126 个 U+FFFD，故不能按字节一致宣称已干净入库。明细见 K2_REF_LIBRARY 任务卡与 v8_3_9/。
## 2026-12-03 09:16 Asia/Shanghai · Jarvis 推送
- 日期：2026-12-03
- 日报卡片 message_id：om_x100b7e3863b924accea4c347f9ea83b
- 日报 md sha256：8164c8449950ae7f8870a49409678fd892a7836aae8bd8f4d65fb088b9fe274b
- 日报 HTML sha256：e5fcc6c7f2b878a93ce4b4660c49ec3cfea7798d7ae4251de8c2bfe6374b1453
- 日报完整报告：https://adclaw.funplus.com.cn/creativeplus/html_report/812ebcea-6aba-4e9b-9115-cd5f4f159705/v1.html（id 812ebcea-6aba-4e9b-9115-cd5f4f159705，version 1）
- 创意库当前入口：https://adclaw.funplus.com.cn/creativeplus/html_report/96329208-b516-4445-82cb-d0f5285c2b0e/v5.html（id 96329208-b516-4445-82cb-d0f5285c2b0e，官方回执 version 5，内容版本 v8.3.10）
- 说明：UX 07:10 已交，日报 6 条、视频原型 6 条（窗口内新视频 15 条、原型候选 15 条；7 天内同对象合并了《Attack of the Astrals》；《Kingdom Two Crowns: Pharaoh Lands》在 12-02 已报，今日只是另一位作者的新实玩；《Probably Stolen》在 11-26 已报店主经营，今日为 Stream 3；综合频道其余条目未拿来凑数；纯商店变更 4 款留给周报）。已用既有版式渲完整 HTML（正文+附录）。公司 PC BJQJPC-0853 adclaw-cli 0.3.17 report upload 成功，SHA 与 box 一致；飞书私聊只推一张摘要卡，按钮「打开完整报告」指向上述日报链接，「打开创意库」指向当前库 v5，未发 md/PDF，未另附 HTML。今日非周一，无周报。自 12-02 推送以来飞书私聊与本聊天未见浩洋「做 / 不做 / 改」选题回复，无回流可处理。例程未自行暂停，是否转常驻仍等浩洋另说。
- 创意库整合：以已发布的本地干净源 v8.3.9（sha256 e48ea803…）为基底，将 12-03 日报 6 条全部去重为新条目并入，本地源更新为 v8.3.10，去重后共 85 条（历史 3 条 11-18/11-17 去重仍保留），未改原有孵化事实，未新开库，未写旧报告 7cb15bca-102d-4bb7-9bac-bd558eceaf01、c7ff5ea9-1201-4c52-b8e1-de30127ee996 与 cd50d25e-71c8-4400-bb7f-1612c6af8b90。对当前入口 96329208-b516-4445-82cb-d0f5285c2b0e 执行 adclaw-cli report update --if-version 4 一次成功。官方回执 version 5、html_url /v5.html、content_bytes 1275572、updated_at 2026-12-03 09:14:56 +08。官方 list（关键词 v8.3.10）已可见该 id。部署副本点击：日报页签第一次命中「灵感日报（85）」；课题/日期筛选在视口内；K1 筛出 25 条；日期 12-03 为 6 条、12-02 为 1 条且落入视口；往返新孵化（页签 58 + 研究 4；研究卡 4）后再回日报 85 条，K2 5 张可见；脚本错误 0。可见日报卡 85/85。但部署副本与源文件 SHA 不一致：源 7d8b85a4ce5812093fd206fc616e882ad8ce6e63768eedb97abf73a76504078c（1,275,248 字节），回读 ca2ed0983f0506a6147d219d5b7bcdd8ea8b8c542d491adf63f77e220689b0a6（1,275,572 字节），有 162 个 U+FFFD，故不能按字节一致宣称已干净入库。明细见 K2_REF_LIBRARY 任务卡与 v8_3_10/。

## 2026-12-04 09:13 Asia/Shanghai · Jarvis 推送
- 日期：2026-12-04
- 日报卡片 message_id：om_x100b7e15721530b8ceab04c28bbf498
- 日报 md sha256：45433bf932a74c515e99e7a4aee49b3bf7166d79465ddfd69c1985eb454d56f0
- 日报 HTML sha256：53805100d3864fda64206e108300d9f64ce3110afc11e225b36d924b3ab55c10
- 日报完整报告：https://adclaw.funplus.com.cn/creativeplus/html_report/1515b2c4-eae8-44fe-ba61-fc538dd3d66c/v1.html（id 1515b2c4-eae8-44fe-ba61-fc538dd3d66c，version 1）
- 创意库当前入口：https://adclaw.funplus.com.cn/creativeplus/html_report/96329208-b516-4445-82cb-d0f5285c2b0e/v6.html（id 96329208-b516-4445-82cb-d0f5285c2b0e，官方回执 version 6，内容版本 v8.3.11）
- 说明：UX 07:07 已交，日报 6 条、视频原型 6 条（窗口内新视频 16 条、原型候选 16 条；7 天内同对象合并了《Attack of the Astrals》；《Cronos: Lazarus》在 12-03 已拒收同一对象；综合频道其余条目未拿来凑数；GameTrailers 同期《Thief: Reign of Ash》与 IGN 为同一官方预告，正文只用 IGN；纯商店变更 8 款留给周报）。已用既有版式渲完整 HTML（正文+附录）。公司 PC BJQJPC-0853 adclaw-cli 0.3.17 report upload 成功，SHA 与 box 一致；飞书私聊只推一张摘要卡，按钮「打开完整报告」指向上述日报链接，「打开创意库」指向当前库 v6，未发 md/PDF，未另附 HTML。今日非周一，无周报。自 12-03 推送以来飞书私聊与本聊天未见浩洋「做 / 不做 / 改」选题回复，无回流可处理。例程未自行暂停，是否转常驻仍等浩洋另说。
- 创意库整合：以已发布的本地干净源 v8.3.10（sha256 7d8b85a4…）为基底，将 12-04 日报 6 条全部去重为新条目并入，本地源更新为 v8.3.11，去重后共 91 条（历史 3 条 11-18/11-17 去重仍保留），未改原有孵化事实，未新开库，未写旧报告 7cb15bca-102d-4bb7-9bac-bd558eceaf01、c7ff5ea9-1201-4c52-b8e1-de30127ee996 与 cd50d25e-71c8-4400-bb7f-1612c6af8b90。对当前入口 96329208-b516-4445-82cb-d0f5285c2b0e 执行 adclaw-cli report update --if-version 5 一次成功。官方回执 version 6、html_url /v6.html、content_bytes 1302393、updated_at 2026-12-04 09:12:38 +08。官方 list（关键词 v8.3.11）已可见该 id。部署副本点击：日报页签第一次命中「灵感日报（91）」；课题/日期筛选在视口内；K1 筛出 26 条；日期 12-04 为 6 条、12-03 为 6 条且落入视口；往返新孵化（页签 58 + 研究 4；研究卡 4）后再回日报 91 条，K2 5 张可见；脚本错误 0。可见日报卡 91/91。但部署副本与源文件 SHA 不一致：源 dc3721e3941bbd72f216d924b4c99d7d2da5add5db338ab54eb801d3dc88698c（1,302,189 字节），回读 dc373d54595a0a62d2c11785e4debf288e759718999ddf7b0369d2186e83fe97（1,302,393 字节），有 102 个 U+FFFD，故不能按字节一致宣称已干净入库。明细见 K2_REF_LIBRARY 任务卡与 v8_3_11/。


## 2026-12-07 09:15 Asia/Shanghai · Jarvis 推送
- 日期：2026-12-07
- 日报卡片 message_id：om_x100b7e54c70c94b4de31576ee08be26
- 周报卡片 message_id：om_x100b7e54c72430a0b4f35596c821bfd
- 日报 md sha256：6b9e785c777f1ee03462b47777552d93a90ac0f402c10ff5ec6f3fc6c3dc2c70
- 日报 HTML sha256：58f135b09f9fca12de0b863d76a62456c0921c87a61ab7153ae7cf701a330a6d
- 周报 md sha256：d59738a1e7ad424bf06342ae6afc91bc2dd14df16f31416f437a26750af3c148
- 周报 HTML sha256：0afd136d7fcc2881c9de92747115be7c659c41900615792ba5b0509a9d355605
- 日报完整报告：https://adclaw.funplus.com.cn/creativeplus/html_report/95e9470b-f33b-4db4-a51d-91fea609906f/v1.html（id 95e9470b-f33b-4db4-a51d-91fea609906f，version 1）
- 周报完整报告：https://adclaw.funplus.com.cn/creativeplus/html_report/c5981f76-1902-41ac-94fc-71c5f08a15b8/v1.html（id c5981f76-1902-41ac-94fc-71c5f08a15b8，version 1）
- 创意库当前入口：https://adclaw.funplus.com.cn/creativeplus/html_report/96329208-b516-4445-82cb-d0f5285c2b0e/v8.html（id 96329208-b516-4445-82cb-d0f5285c2b0e，官方回执 version 8，内容版本 v8.3.13）
- 说明：UX 已交，日报 8 条、视频原型 8 条（窗口内新视频 25 条、原型候选 25 条；7 天内同对象合并了《Attack of the Astrals》《Probably Stolen》《Dungeonbound》；quill18《Peasant Powered Portugal》Ep 26 为长线续集、说明仍是频道套话；综合频道其余条目未拿来凑数；纯商店变更 4 款留给周报）；周报含 3 条趋势判断与 K1/K2/NEO/孵化建议。已用既有版式渲完整 HTML（正文+附录）。公司 PC BJQJPC-0853 adclaw-cli 0.3.17 report upload 两次均成功，SHA 与 box 一致；飞书私聊只推两张摘要卡，日报卡按钮「打开完整报告」指向上述日报链接，「打开创意库」指向当前库 v8，周报卡按钮指向周报链接，未发 md/PDF，未另附 HTML。自 12-04 推送以来飞书私聊与本聊天未见浩洋「做 / 不做 / 改」选题回复，无回流可处理。例程未自行暂停，是否转常驻仍等浩洋另说。
- 创意库整合：以已发布的本地干净源 v8.3.12（sha256 73871b17…）为基底，将 12-07 日报 8 条全部去重为新条目并入，本地源更新为 v8.3.13，去重后共 99 条（历史 3 条 11-18/11-17 去重仍保留），未改原有孵化事实（含 v8.3.12 已并入的 W8 104–113 候选；W7 仍未入库），未新开库，未写旧报告 7cb15bca-102d-4bb7-9bac-bd558eceaf01、c7ff5ea9-1201-4c52-b8e1-de30127ee996 与 cd50d25e-71c8-4400-bb7f-1612c6af8b90。对当前入口 96329208-b516-4445-82cb-d0f5285c2b0e 执行 adclaw-cli report update --if-version 7 一次成功。官方回执 version 8、html_url /v8.html、content_bytes 1444010、updated_at 2026-12-07 09:13:01 +08。官方 list（关键词 v8.3.13）已可见该 id。部署副本点击：日报页签第一次命中「灵感日报（99）」；课题/日期筛选在视口内；K1 筛出 29 条；日期 12-07 为 8 条、12-04 为 6 条且落入视口；往返新孵化（页签 58 + 研究 4 已更新为 68 + 研究 4；研究卡 4）后再回日报 99 条，K2 5 张可见；脚本错误 0。可见日报卡 99/99。但部署副本与源文件 SHA 不一致：源 99502ada18d6478d2300f263f144f49f28d306eaf69509b5eb7b6dc703dc4bec（1,443,884 字节），回读 ce3d340e371f40496a18f10263c951307aa0773a1d46905666cb9fdde279168e（1,444,010 字节），有 63 个 U+FFFD，故不能按字节一致宣称已干净入库。明细见 K2_REF_LIBRARY 任务卡与 v8_3_13/。

## 2026-12-08 09:29 Asia/Shanghai · Jarvis 推送
- 日期：2026-12-08
- 日报卡片 message_id：om_x100b7e4196f8ad0ccebbc6e9d108d75
- 日报 md sha256：e478a59f1439afca3ddbf747abfe9b30ea34642de4b0b03a34171ecc36a0ee18
- 日报 HTML sha256：6628059bc7f489e58e14a35791903e02ec70296cf722c87659d0910aa98e2eef
- 日报完整报告：https://adclaw.funplus.com.cn/creativeplus/html_report/efccbbd3-083d-4ee8-b0ef-4aa0b0ec0cd5/v1.html（id efccbbd3-083d-4ee8-b0ef-4aa0b0ec0cd5，version 1）
- 创意库当前入口：https://adclaw.funplus.com.cn/creativeplus/html_report/96329208-b516-4445-82cb-d0f5285c2b0e/v9.html（id 96329208-b516-4445-82cb-d0f5285c2b0e，官方回执 version 9，内容版本 v8.3.14）
- 说明：UX 07:09 已交，日报 4 条、视频原型 4 条（达到至少 3 条的要求，但不够 6 条；窗口只有 12-07 06:04 之后约一天；窗口内新视频里，Retromation《CitaDrill》在 12-01 已报，quill18《Probably Stolen》Stream 5 是系列续集，DasTactic《Dawn of War IV》在 12-01 已报；综合频道其余条目未拿来凑数；试玩广告库仍是缺口；纯商店变更 2 款留给周报）。已用既有版式渲完整 HTML（正文+附录）。公司 PC BJQJPC-0853 adclaw-cli 0.3.17 report upload 成功，SHA 与 box 一致；飞书私聊只推一张摘要卡，按钮「打开完整报告」指向上述日报链接，「打开创意库」指向当前库 v9，未发 md/PDF，未另附 HTML。今日非周一，无周报。自 12-07 推送以来飞书私聊与本聊天未见浩洋「做 / 不做 / 改」选题回复，无回流可处理。例程未自行暂停，是否转常驻仍等浩洋另说。
- 创意库整合：以已发布的本地干净源 v8.3.13（sha256 99502ada…）为基底，将 12-08 日报 4 条全部去重为新条目并入，本地源更新为 v8.3.14，去重后共 103 条（历史 3 条 11-18/11-17 去重仍保留），未改原有孵化事实（含 W8 104–113 候选；W7 仍未入库），未新开库，未写旧报告 7cb15bca-102d-4bb7-9bac-bd558eceaf01、c7ff5ea9-1201-4c52-b8e1-de30127ee996 与 cd50d25e-71c8-4400-bb7f-1612c6af8b90。对当前入口 96329208-b516-4445-82cb-d0f5285c2b0e 执行 adclaw-cli report update --if-version 8 一次成功。官方回执 version 9、html_url /v9.html、content_bytes 1465781、updated_at 2026-12-08 09:24:55 +08。官方 list（关键词 v8.3.14）已可见该 id。部署副本点击：日报页签第一次命中「灵感日报（103）」；课题/日期筛选在视口内；K1 筛出 26 条；日期 12-08 为 4 条、12-07 为 8 条且落入视口；往返新孵化（页签 68 + 研究 4；研究卡 4）后再回日报，K2 5 张可见；脚本错误 0。可见日报卡 94/103。但部署副本与源文件 SHA 不一致：源 3e62fe9e4358739fae995e87812d6b8f9825883b62aa7964e6fa52fefb860798（1,465,595 字节），回读 9e0ade4422813f14cf8dc59a2d3197453034b084ddafcb5c2e3b055da4ac619c（1,465,781 字节），有 93 个 U+FFFD，故不能按字节一致宣称已干净入库。明细见 K2_REF_LIBRARY 任务卡与 v8_3_14/。


## 2026-12-09 09:15 Asia/Shanghai · Jarvis 推送
- 日期：2026-12-09
- 日报卡片 message_id：om_x100b7ebef4099cb8df27ebf7a2589cb
- 日报 md sha256：8ae6faaf89c3412544a000fe9f49aa763b23a27a7f7015417893e6a80f018e5b
- 日报 HTML sha256：fca5fc11b055b7ac97db7c3bde5164b0a7b8994c7984c30e4937d1929473def0
- 日报完整报告：https://adclaw.funplus.com.cn/creativeplus/html_report/5c718ad6-599c-4f4c-afb6-23cee25f7fc9/v1.html（id 5c718ad6-599c-4f4c-afb6-23cee25f7fc9，version 1）
- 创意库当前入口：https://adclaw.funplus.com.cn/creativeplus/html_report/96329208-b516-4445-82cb-d0f5285c2b0e/v10.html（id 96329208-b516-4445-82cb-d0f5285c2b0e，官方回执 version 10，内容版本 v8.3.15）
- 说明：UX 07:09 已交，日报 3 条、视频原型 3 条（达到至少 3 条的要求，但不够 6 条；窗口只有 12-08 07:09 之后约一天；窗口内新视频里，quill18《Peasant Powered Portugal》Ep 27 是长线续集，说明仍是频道套话；quill18《Blue Prince》Day 3、Day 4 在 12-07 已按解谜、无放置/经营/策略/生存证据拒收；Rise of Kingdoms 是指挥官时装预览；Warpath 补丁预览以圣诞活动、基地皮肤和兑换码为主，另一条军官教程短片说明为空；GameTrailers、IGN、GameSpot、PC Gamer 其余窗口内条目多为恐怖、竞速、军事模拟、撤离射击、电影、GTA 或动作角色扮演；PocketGamerbiz 只作背景；试玩广告库仍是缺口；纯商店变更留给周报）。已用既有版式渲完整 HTML（正文+附录）。公司 PC BJQJPC-0853 adclaw-cli 0.3.17 report upload 成功，上传前 SHA 与 box 一致；飞书私聊只推一张摘要卡，按钮「打开完整报告」指向上述日报链接，「打开创意库」指向当前库 v10，未发 md/PDF，未另附 HTML。今日非周一，无周报。自 12-08 推送以来飞书私聊未见浩洋「做 / 不做 / 改」选题回复，无回流可处理。例程未自行暂停，是否转常驻仍等浩洋另说。
- 创意库整合：以已发布的本地干净源 v8.3.14（sha256 3e62fe9e…）为基底，将 12-09 日报 3 条全部去重为新条目并入，本地源更新为 v8.3.15，去重后共 106 条（历史 3 条 11-18/11-17 去重仍保留），未改原有孵化事实（含 W8 104–113 候选；W7 仍未入库），未新开库。例程正文仍写当前入口为 7cb15bca-102d-4bb7-9bac-bd558eceaf01；按创意库任务卡，浩洋 2026-11-26 选定另建、2026-11-27 起当前入口为 96329208，本次沿用该入口，未写旧报告 7cb15bca / c7ff5ea9 / cd50d25e。对当前入口 96329208-b516-4445-82cb-d0f5285c2b0e 执行 adclaw-cli report update --if-version 9 一次成功。官方回执 version 10、html_url /v10.html、content_bytes 1483038、updated_at 2026-12-09 09:14:11 +08。官方 list（关键词 v8.3.15）已可见该 id。部署副本点击：日报页签第一次命中「灵感日报（106）」；课题/日期筛选在视口内；K1 筛出 30 条；日期 12-09 为 3 条、12-08 为 4 条且落入视口；往返新孵化（页签 68 + 研究 4；研究卡 4）后再回日报，可见 106 条，K2 5 张可见；脚本错误 0。可见日报卡 106/106。但部署副本与源文件 SHA 不一致：源 54c16048b317c79577b873d5e51400666059389dcac4223c41a9085f556b4e6b（1,482,908 字节），回读 10b4f2e939523aef6504c4f72d4a86f1ac4c408d5d059e530209ae4e849265ce（1,483,038 字节），有 65 个 U+FFFD，故不能按字节一致宣称已干净入库。明细见 K2_REF_LIBRARY 任务卡与 v8_3_15/。


## 2026-12-10 09:14 Asia/Shanghai · Jarvis 推送
- 日期：2026-12-10
- 日报卡片 message_id：om_x100b7eab80b5c8a4c310f9c2c3a689c
- 日报 md sha256：0b19bc30343eec469fb915a812e44a3477d753bf7ade4e1151a614d5647e4e5a
- 日报 HTML sha256：8095b7a9552242b8aeed683c31d91a44489076c1244c5a59c5effac39f4cf459（27,710 bytes，push_20261210/ 与 reports/ 两份一致）
- 日报完整报告：https://adclaw.funplus.com.cn/creativeplus/html_report/0c4fe25b-a0b2-4f5f-81e3-a12aaed6429a/v1.html（id 0c4fe25b-a0b2-4f5f-81e3-a12aaed6429a，version 1）
- 创意库当前入口：https://adclaw.funplus.com.cn/creativeplus/html_report/96329208-b516-4445-82cb-d0f5285c2b0e/v11.html（id 96329208-b516-4445-82cb-d0f5285c2b0e，官方回执 version 11，内容版本 v8.3.16）
- 说明：日报 4 条、视频原型 4 条（达到至少 3 条的要求，但不够 6 条；窗口只有 12-09 07:09 之后约一天；Nookrium 的《Colonials》在 12-04 已报同一对象；quill18《Blue Prince》Day 5 是 12-07、12-09 已拒收的解谜续集；quill18《Surviving Mars!》Machine Utopia 扩展 Stream 1 是 11-17、11-24、12-01 已按系列续集处理的同一对象，说明仍是频道套话；GameTrailers 的《Wartales》Fardensa 扩展和《Star Trek Voyager》Year of Hell 扩展说明以剧情、阵营选择为主，写不出可见玩法循环；综合频道其余条目多为电影、GTA、动作或格斗；creator_play 唯一一条是 AI 语音客服测评；试玩广告库仍是缺口；纯商店变更留给周报）。已用既有版式渲完整 HTML（正文+附录）。公司 PC BJQJPC-0853 adclaw-cli 0.3.17 report upload 成功，上传前 SHA 与 box 一致；飞书私聊只推一张摘要卡，按钮「打开完整报告」指向上述日报链接，「打开创意库」指向当前库 v11，未发 md/PDF，未另附 HTML。今日非周一，无周报。自 12-09 09:15 推送以来飞书私聊未见浩洋「做 / 不做 / 改」选题回复（窗口内 6 条均为应用消息），无回流可处理。例程未自行暂停。
- 创意库整合：以已发布的本地干净源 v8.3.15（sha256 54c16048…）为基底，将 12-10 日报 4 条全部去重为新条目并入，本地源更新为 v8.3.16，去重后共 110 条（历史 3 条 11-18/11-17 去重仍保留），未改原有孵化事实（含 W8 104–113 候选；W7 仍未入库），未新开库。本次沿用当前入口 96329208，未写旧报告 7cb15bca / c7ff5ea9 / cd50d25e。对当前入口 96329208-b516-4445-82cb-d0f5285c2b0e 执行 adclaw-cli report update --if-version 10 一次成功。官方回执 version 11、html_url /v11.html、content_bytes 1504978、updated_at 2026-12-10 09:12:53 +08。官方 list（关键词 v8.3.16）已可见该 id。部署副本点击：日报页签第一次命中「灵感日报（110）」；课题/日期筛选在视口内；K1 筛出 31 条；日期 12-10 为 4 条、12-09 为 3 条且落入视口；往返新孵化（页签 68 + 研究 4；研究卡 4）后再回日报，可见 110 条，K2 5 张可见；脚本错误 0。可见日报卡 110/110。但部署副本与源文件 SHA 不一致：源 08fa80215d07012fe7afe2249c8af8c057b53ec2431f59f476e189316459a848（1,504,678 字节），回读 dd8b6ddcba3f65761a9801b83297c41a95d01a08532ef473613a683e5eb71697（1,504,978 字节），有 150 个 U+FFFD（12-09 为 65 个），其中 1 个新孵化视频卡（video-v-d06-3-inc-d06，D06 Donut County）的 data-project 被损坏，故不能按字节一致宣称已干净入库。明细见 K2_REF_LIBRARY 任务卡与 v8_3_16/。


## 2026-12-11 09:12 Asia/Shanghai · Jarvis 推送
- 日期：2026-12-11
- 日报卡片 message_id：om_x100b7e8090e338a0cf62b7e5a001b4b
- 日报 md sha256：45d3404a270151db831d690c35e5a78a3a5a38016f693a7daceb046b44af9d46
- 日报 HTML sha256：18b32d652e5eb348142f8c8137a9b91f022f639f53726094cf031090ece8af09（27,703 bytes，push_20261211/ 与 reports/ 两份一致；公司 PC 回读部署副本 SHA 相同）
- 日报完整报告：https://adclaw.funplus.com.cn/creativeplus/html_report/f92386d0-65f8-4dd1-9d6e-bdb4aa34e3fe/v1.html（id f92386d0-65f8-4dd1-9d6e-bdb4aa34e3fe，version 1）
- 创意库当前入口：https://adclaw.funplus.com.cn/creativeplus/html_report/96329208-b516-4445-82cb-d0f5285c2b0e/v12.html（id 96329208-b516-4445-82cb-d0f5285c2b0e，官方回执 version 12，内容版本 v8.3.17）
- 说明：UX 07:05 已交，日报 4 条、视频原型 4 条（达到至少 3 条的要求，但不够 6 条；窗口只有 12-10 07:04 之后约一天；GameTrailers 的《CitaDrill》发售预告在 12-01 已报同一对象；quill18《Blue Prince》Day 6 是已拒收的解谜续集；quill18《Peasant Powered Portugal》Ep 28 是长线续集；其余多为皮肤联动、物理小游戏、动作战斗或行业讲座；试玩广告库仍是缺口；纯商店变更留给周报）。已用既有版式渲完整 HTML（正文+附录）。公司 PC BJQJPC-0853 adclaw-cli 0.3.17 report upload 成功，上传前 SHA 与 box 一致；飞书私聊只推一张摘要卡，按钮「打开完整报告」指向上述日报链接，「打开创意库」指向当前库 v12，未发 md/PDF，未另附 HTML。今日非周一，无周报。自 12-10 09:14 推送以来飞书私聊未见浩洋「做 / 不做 / 改」选题回复（窗口内 6 条均为应用消息），无回流可处理。例程未自行暂停。
- 创意库整合：以已发布的本地干净源 v8.3.16（sha256 08fa8021…）为基底，将 12-11 日报 4 条全部去重为新条目并入，本地源更新为 v8.3.17，去重后共 114 条（历史 3 条 11-18/11-17 去重仍保留），未改原有孵化事实（含 W8 104–113 候选；W7 仍未入库），未新开库。本次沿用当前入口 96329208，未写旧报告 7cb15bca / c7ff5ea9 / cd50d25e。对当前入口 96329208-b516-4445-82cb-d0f5285c2b0e 执行 adclaw-cli report update --if-version 11 一次成功。官方回执 version 12、html_url /v12.html、content_bytes 1526719、updated_at 2026-12-11 09:10:34 +08。官方 list（关键词 v8.3.17）已可见该 id。部署副本点击：日报页签第一次命中「灵感日报（114）」；课题/日期筛选在视口内；K1 筛出 33 条；日期 12-11 为 4 条、12-10 为 4 条且落入视口；往返新孵化（页签 68 + 研究 4；研究卡 4）后再回日报，可见 114 条，K2 5 张可见；脚本错误 0。可见日报卡 114/114。部署副本脚本 node --check 通过。但部署副本与源文件 SHA 不一致：源 4ded94cf3cbe9abc27529c78046cb9d8fa4d4c42d4f5d41db012078778d40a05（1,526,493 字节），回读 0588ab6935bd0b8735e66f6fa113bb2e930e4f085f4784561f0461c458145b36（1,526,719 字节），有 113 个 U+FFFD（12-10 为 150 个），损坏落在部分 data-search 文本；data-project 未见损坏。故不能按字节一致宣称已干净入库。明细见 K2_REF_LIBRARY 任务卡与 v8_3_17/。

## 2026-12-14 09:35 Asia/Shanghai · Jarvis 推送
- 日期：2026-12-14（周一）
- 日报卡片 message_id：om_x100b7ec0307b98a4b0e17b5dfae6171
- 周报卡片 message_id：om_x100b7ec0301174a4cfcf2cf0d738f6c
- 日报 md sha256：c9ed702bc76f9100f9fbc184e90d83532ae857b04cb3d851487b98633964fe76
- 日报 HTML sha256：3b683f253e15f1971adf750326a6f2ba6134016315e4dd0b285cf01c2c138718（32,231 bytes，push_20261214/ 与 reports/ 一致；公司 PC 回读部署副本 SHA 相同，HTTP 200）
- 周报 md sha256：6d885fbcecec1da780a7757e9297f04c206495c53d5a1b136e535c87ddc7a3af
- 周报 HTML sha256：ca792b6a74a643df7dcc3afaa3a1014d5df41f818d6e5088fb1c1fde24fce907（19,564 bytes；公司 PC 回读部署副本 SHA 相同，HTTP 200）
- 日报完整报告：https://adclaw.funplus.com.cn/creativeplus/html_report/a58ae480-bde7-491b-91a0-80ed23bf2e47/v1.html（id a58ae480-bde7-491b-91a0-80ed23bf2e47，version 1）
- 周报完整报告：https://adclaw.funplus.com.cn/creativeplus/html_report/c50540c6-f49a-4e55-800e-32610e5b397b/v1.html（id c50540c6-f49a-4e55-800e-32610e5b397b，version 1）
- 创意库当前入口：https://adclaw.funplus.com.cn/creativeplus/html_report/96329208-b516-4445-82cb-d0f5285c2b0e/v14.html（id 96329208-b516-4445-82cb-d0f5285c2b0e，官方回执 version 14，内容版本 v8.3.19）
- 说明：UX 06:05 已交日报和周报（run_20261214/reports/ 副本 SHA 一致）。日报 6 条、视频原型 6 条，达到 6 条和至少 3 条视频原型的要求；窗口为 12-11 07:05 之后的周末三天。周报含 3 条趋势判断与 K1/K2/NEO/孵化建议。已用既有版式渲完整 HTML（正文+附录）。公司 PC adclaw-cli 0.3.17 report upload 两次均成功，SHA 与 box 一致；飞书私聊沿用 12-07 周一做法推两张摘要卡：日报卡按钮「打开完整报告」指向日报链接、「打开创意库」指向当前库 v14，周报卡按钮指向周报链接；未发 md/PDF，未另附 HTML。自 12-11 09:12 推送以来飞书私聊 9 条均为应用消息，未见浩洋「做 / 不做 / 改」选题回复，无回流可处理。例程未自行暂停。
- 创意库整合：以已发布的本地干净源 v8.3.18（sha256 0d4a6777…，含 12-11 W9 114–123 候选，线上 version 13）为基底，将 12-14 日报 6 条全部去重为新条目并入，本地源更新为 v8.3.19，去重后共 120 条（历史 3 条 11-18/11-17 去重仍保留），未改原有孵化事实（W6 84–93、W8 104–113、W9 114–123 候选保留；W7 仍未入库），未新开库。本次沿用当前入口 96329208，未写旧报告 7cb15bca / c7ff5ea9 / cd50d25e。对当前入口 96329208-b516-4445-82cb-d0f5285c2b0e 执行 adclaw-cli report update --if-version 13 一次成功。官方回执 version 14、html_url /v14.html、content_bytes 1660020、updated_at 2026-12-14 09:34:14 +08。官方 list 已可见该 id 标题 v8.3.19。部署副本点击：日报页签第一次命中「灵感日报（120）」，可见 120/120；课题/日期筛选在视口内；K1 筛出 35 条；日期 12-14 为 6 条、12-11 为 4 条、12-10 为 4 条、12-09 为 3 条且落入视口；往返新孵化（78 + 研究 4，W9 10 张可见）后再回日报 120 条，K2 5 张可见；脚本错误 0。部署副本脚本 node --check 通过。但部署副本与源文件 SHA 不一致：源 a67f440066ad314932962b911038c0677def83e4ebfbd387f770416e8bf8397c（1,659,696 字节），回读 42181dbec450b0290c9b56c4611379770258ab051285b181975036e3f279d866（1,660,020 字节），有 162 个 U+FFFD（12-11 发布 v8.3.18 时为 156 个），损坏落在部分 data-search 与正文文本；data-project 三种取值与源一致。故不能按字节一致宣称已干净入库。明细见 K2_REF_LIBRARY 任务卡与 v8_3_19/。

## 2026-12-15 09:21 Asia/Shanghai · Jarvis 推送
- 日期：2026-12-15
- 日报卡片 message_id：om_x100b7d3d2ff3d0a4b314f234f680066
- 日报 md sha256：a6313d70d967263fd6f35327934c44b5261eb6cd58052c7db784445afebc21b4
- 日报 HTML sha256：1a80ab96e5ea9621d30131cf442f5ef3f48a0571033e1217024152db87166618（30,754 bytes，push_20261215/ 与 reports/ 一致；公司 PC 回读部署副本 SHA 相同，HTTP 200，U+FFFD=0）
- 日报完整报告：https://adclaw.funplus.com.cn/creativeplus/html_report/7bb96ed2-c5ce-4fc5-beec-22de882e5d79/v1.html（id 7bb96ed2-c5ce-4fc5-beec-22de882e5d79，version 1）
- 创意库当前入口：https://adclaw.funplus.com.cn/creativeplus/html_report/96329208-b516-4445-82cb-d0f5285c2b0e/v15.html（id 96329208-b516-4445-82cb-d0f5285c2b0e，官方回执 version 15，内容版本 v8.3.20）
- 说明：UX 07:02 已交日报（run_20261215/reports/ 副本 SHA 一致）。日报 6 条、视频原型 6 条，达到 6 条和至少 3 条视频原型的要求；窗口为 12-14 06:05 之后。已用既有版式渲完整 HTML（正文+附录；先用同一脚本重渲 12-14，SHA 与已发布文件一致）。公司 PC adclaw-cli 0.3.17 report upload 成功，上传前 SHA 与 box 一致；飞书私聊只推一张摘要卡，按钮「打开完整报告」指向上述日报链接、「打开创意库」指向当前库 v15；未发 md/PDF，未另附 HTML。今日非周一，无周报。自 12-14 09:35 推送以来飞书私聊 9 条均为应用消息，未见浩洋「做 / 不做 / 改」选题回复，无回流可处理。例程未自行暂停。
- 创意库整合：以已发布的本地干净源 v8.3.19（sha256 a67f4400…，线上 version 14）为基底，将 12-15 日报 6 条全部去重为新条目并入，本地源更新为 v8.3.20，去重后共 126 条（历史 3 条 11-18/11-17 去重仍保留），未改原有孵化事实（W6 84–93、W8 104–113、W9 114–123 候选保留；W7 仍未入库），未新开库。入口核对：浩洋 11-26 选定另建新报告，11-27 建为 96329208 作为当前入口；例程原文写的 7cb15bca 是 11-25 旧入口，已退役只作历史。本次沿用当前入口 96329208，未写旧报告 7cb15bca / c7ff5ea9 / cd50d25e。对当前入口 96329208-b516-4445-82cb-d0f5285c2b0e 执行 adclaw-cli report update --if-version 14 一次成功。官方回执 version 15、html_url /v15.html、content_bytes 1686994、updated_at 2026-12-15 09:17:28 +08。官方 list 已可见该 id 标题 v8.3.20。部署副本点击：日报页签第一次命中「灵感日报（126）」，可见 126/126；课题/日期筛选在视口内；K1 筛出 37 条；日期 12-15 为 6 条、12-14 为 6 条、12-11 为 4 条且落入视口；往返新孵化（78 + 研究 4，W9 10 张可见）后再回日报 126 条，K2 5 张可见；脚本错误 0。部署副本脚本 node --check 通过。但部署副本与源文件 SHA 不一致：源 f69a4410744eef25e27d1496f0c6e31e837e98bbb2815d6daef0e5dc7467a130（1,686,652 字节），回读 906aa6cdb3a2c13d9afabface09ae08979f7bda5db95fb70784f9346628e43a5（1,686,994 字节），有 171 个 U+FFFD（12-14 发布 v8.3.19 时为 162 个）；57 个字符各被换成 3 个 U+FFFD，落在正文文本 40、data-search 13、脚本字符串 3、data-project 1（一个「新孵化项目」被损坏）；12-15 新卡第 3 张含 3 个 U+FFFD。故不能按字节一致宣称已干净入库。明细见 K2_REF_LIBRARY 任务卡与 v8_3_20/。

## 2026-12-16 09:34 Asia/Shanghai · Jarvis 推送
- 日期：2026-12-16
- 日报卡片 message_id：om_x100b7d2ae52ad4b4ddef4b3361b9000
- 日报 md sha256：3c1719cbf0b86ef1ee819a075f19d878937dfb80ced6dda54a8697c0eafa915d
- 日报 HTML sha256：12004eaaa4f1c34b2c6458ced25336fa24fd95c0c4bbb9b32d3e54fb708c2843（26,825 bytes，push_20261216/ 与 reports/ 一致；公司 PC 回读部署副本 SHA 相同，HTTP 200，U+FFFD=0）
- 日报完整报告：https://adclaw.funplus.com.cn/creativeplus/html_report/12bf6ade-4208-46c0-8a3c-369b307bdbf8/v1.html（id 12bf6ade-4208-46c0-8a3c-369b307bdbf8，version 1）
- 创意库当前入口：https://adclaw.funplus.com.cn/creativeplus/html_report/96329208-b516-4445-82cb-d0f5285c2b0e/v16.html（id 96329208-b516-4445-82cb-d0f5285c2b0e，官方回执 version 16，内容版本 v8.3.21）
- 说明：UX 07:08 已交日报（run_20261216/reports/ 副本 SHA 一致）。日报 6 条、视频原型 6 条，达到 6 条和至少 3 条视频原型的要求；窗口为 12-15 07:02 之后。已用既有版式渲完整 HTML（正文+附录；先用同一脚本重渲 12-15，SHA 与已发布文件一致）。公司 PC adclaw-cli 0.3.17 report upload 成功，上传前 SHA 与 box 一致；飞书私聊只推一张摘要卡，按钮「打开完整报告」指向上述日报链接、「打开创意库」指向当前库 v16；未发 md/PDF，未另附 HTML。今日非周一，无周报。自 12-15 09:21 推送以来飞书私聊 6 条均为应用消息，未见浩洋「做 / 不做 / 改」选题回复，无回流可处理。例程未自行暂停。
- 创意库整合：以已发布的本地干净源 v8.3.20（sha256 f69a4410…，线上 version 15）为基底，将 12-16 日报 6 条全部去重为新条目并入，本地源更新为 v8.3.21，去重后共 132 条（历史 3 条 11-18/11-17 去重仍保留），未改原有孵化事实（W6 84–93、W8 104–113、W9 114–123 候选保留；W7 仍未入库），未新开库。沿用当前入口 96329208，未写旧报告 7cb15bca / c7ff5ea9 / cd50d25e。对当前入口 96329208-b516-4445-82cb-d0f5285c2b0e 执行 adclaw-cli report update --if-version 15 一次成功。官方回执 version 16、html_url /v16.html、content_bytes 1712511、updated_at 2026-12-16 09:33:13 +08。官方 list 已可见该 id 标题 v8.3.21。部署副本点击：日报页签第一次命中「灵感日报（132）」，可见 132/132，「能怎么用」与链接 132/132；课题/日期筛选在视口内；K1 筛出 39 条，全部课题回到 132；日期 12-16 为 6 条、12-15 为 6 条、12-14 为 6 条、12-11 为 4 条且落入视口；往返新孵化（78 + 研究 4，W9 10 张可见且为候选）后再回日报 132 条，K2 5 张可见；脚本错误 0。部署副本脚本 node --check 通过。但部署副本与源文件 SHA 不一致：源 d5ed6cf1d0ea322d0bad9ff4ee382ca2611888b18185852a4f71389ec0a9b41f（1,712,195 字节），回读 0a6667ab3383effcaee1a5317254fbb5c59a8f0ffd9df7d78573dec9d94740e5（1,712,511 字节），有 158 个 U+FFFD（12-15 发布 v8.3.20 时为 171 个）；53 个字符被换成 U+FFFD（52 个各换成 3 个，1 个「·」换成 2 个）。12-16 新卡 6 张 U+FFFD 均为 0。故不能按字节一致宣称已干净入库。明细见 K2_REF_LIBRARY 任务卡与 v8_3_21/。

## 2026-12-17 09:22 Asia/Shanghai · Jarvis 推送
- 日期：2026-12-17
- 日报卡片 message_id：om_x100b7d07da896ca0b2c47040ab7d9f8
- 日报 md sha256：f7e0470cbaf39ba8fc1b0bbfd94d6d921309f5c943143a333c0167b982565ddd
- 日报 HTML sha256：40ffcd4e726c20b33cf7485dc5351576aa82d0beabfe4ae8ac9f1553aef325da（30,611 bytes，push_20261217/ 与 reports/ 一致；公司 PC 回读部署副本 SHA 相同，HTTP 200，U+FFFD=0）
- 日报完整报告：https://adclaw.funplus.com.cn/creativeplus/html_report/6a819207-57a9-4e7d-be46-816fd4b0a83d/v1.html（id 6a819207-57a9-4e7d-be46-816fd4b0a83d，version 1）
- 创意库当前入口：https://adclaw.funplus.com.cn/creativeplus/html_report/96329208-b516-4445-82cb-d0f5285c2b0e/v17.html（id 96329208-b516-4445-82cb-d0f5285c2b0e，官方回执 version 17，内容版本 v8.3.22）
- 说明：UX 07:01 已交日报（run_20261217/reports/ 副本 SHA 一致）。日报 7 条、视频原型 7 条，达到 6 条和至少 3 条视频原型的要求；窗口为 12-16 07:08 之后。已用既有版式渲完整 HTML（正文+附录；先用同一脚本重渲 12-16，SHA 与已发布文件一致）。公司 PC adclaw-cli 0.3.17 report upload 成功，上传前 SHA 与 box 一致；飞书私聊只推一张摘要卡，按钮「打开完整报告」指向上述日报链接、「打开创意库」指向当前库 v17；未发 md/PDF，未另附 HTML。今日非周一，无周报。自 12-16 09:34 推送以来飞书私聊 6 条均为应用消息，未见浩洋「做 / 不做 / 改」选题回复，无回流可处理。例程未自行暂停。
- 创意库整合：以已发布的本地干净源 v8.3.21（sha256 d5ed6cf1…，线上 version 16）为基底，将 12-17 日报 7 条全部去重为新条目并入，本地源更新为 v8.3.22，去重后共 139 条（历史 3 条 11-18/11-17 去重仍保留），未改原有孵化事实（W6 84–93、W8 104–113、W9 114–123 候选保留；W7 仍未入库），未新开库。入口核对：创意库任务卡最新记录（12-16）仍为当前入口 96329208，无更新决定；沿用当前入口 96329208，未写旧报告 7cb15bca / c7ff5ea9 / cd50d25e。对当前入口 96329208-b516-4445-82cb-d0f5285c2b0e 执行 adclaw-cli report update --if-version 16 一次成功。官方回执 version 17、html_url /v17.html、content_bytes 1742141、updated_at 2026-12-17 09:15:38 +08。官方 list 已可见该 id 标题 v8.3.22。部署副本点击：日报页签第一次命中「灵感日报（139）」，可见 139/139，「能怎么用」与链接 139/139；课题/日期筛选在视口内；K1 筛出 40 条，全部课题回到 139；日期 12-17 为 7 条、12-16 为 6 条、12-15 为 6 条、12-14 为 6 条、12-11 为 4 条且落入视口；往返新孵化（78 + 研究 4，W9 10 张可见且为候选）后再回日报 139 条，K2 5 张可见；脚本错误 0。部署副本脚本 node --check 通过。但部署副本与源文件 SHA 不一致：源 88a09616edb56d098121ded0bd964062f7bd64c35803d42998a62e9356a59b48（1,741,727 字节），回读 c94e1a66dc47f2577f89d83106280c1e64db2b46391246672b53701d87f3b265（1,742,141 字节），有 207 个 U+FFFD（12-16 发布 v8.3.21 时为 158 个）；69 个字符各被换成 3 个 U+FFFD，落在正文文本 41、data-search 14、脚本字符串 11、placeholder 2、data-mark 1。12-17 新卡 7 张中 2 张受影响：第 1 张 data-search 中「高」（不可见搜索字段）3 个，第 7 张展开详情「想法」的「法」3 个（展开后可见）。故不能按字节一致宣称已干净入库。明细见 K2_REF_LIBRARY 任务卡与 v8_3_22/。

## 2026-12-18 09:34 Asia/Shanghai · Jarvis 推送
- 日报正文 reports/slg_intel_20261218.md sha256 408fe67cf8e44d007f5620705aad2dd8fd01def8a15604b47644ba739e2ad9f6（7 条，均为可参考视频原型）；HTML reports/slg_intel_20261218.html sha256 b598cfe614c78898b538e363009d86ed1a6385d08db55a205c24528f5f523623（32,263 字节，用 tools/render_full_html.py 生成，先重渲 12-17 核对与已发布文件一致）。
- 公司 PC adclaw-cli 0.3.17 report upload 成功，报告链接 https://adclaw.funplus.com.cn/creativeplus/html_report/81beb39c-2d10-4553-b26a-d6242f34e98a/v1.html ；部署副本回读 SHA 与本地一致，U+FFFD 0。
- 飞书私聊摘要卡 message_id om_x100b7d7c950598a0de771a9557c8cb9 ，标题「SLG 灵感日报 12-18」，按钮「打开完整报告」指向上述日报链接、「打开创意库」指向当前库 v18；未发 md/PDF，未另附 HTML。今日周五，无周报。
- 自 12-17 09:22 推送以来飞书私聊 6 条均为应用消息，未见浩洋「做 / 不做 / 改」选题回复，无回流可处理。例程未自行暂停。
- 创意库整合：以本地干净源 v8.3.22（sha256 88a09616…，线上 version 17）为基底，将 12-18 日报 7 条全部作为新条目并入，本地源更新为 v8.3.23，去重后共 146 条（历史 3 条去重仍保留），未改原有孵化事实（W6、W8、W9 候选保留；W7 仍未入库），未新开库。沿用当前入口 96329208-b516-4445-82cb-d0f5285c2b0e，未写旧报告 7cb15bca / c7ff5ea9 / cd50d25e。执行 report update --if-version 17 一次成功，官方回执 version 18、/v18.html、content_bytes 1774170、updated_at 2026-12-18 09:33:25 +08。
- 部署副本回读 SHA a18d8e691e34cb7588a13ef722e62c7bf70801df9932c6d74db8fffa7a00a4fa 与本地源一致（1,774,170 字节），U+FFFD 0（前几日为 158、207）；脚本 node --check 通过。点击验证：日报页签「灵感日报（146）」，可见 146/146，「能怎么用」与链接 146/146；K1 筛出 43 条，全部课题回到 146；日期 12-18 为 7 条、12-17 为 7 条、12-16 为 6 条且落入视口；往返新孵化（78 + 研究 4，W9 10 张可见且为候选）后再回日报 146 条，K2 5 张可见；脚本错误 0。本次部署副本无编码损坏。明细见 K2_REF_LIBRARY 任务卡与 v8_3_23/。

## 2026-12-21 09:14 Asia/Shanghai · Jarvis 推送
- 日报正文 reports/slg_intel_20261221.md sha256 e0ff26bea403e82292f65f28776ad60bd5656a20eb58b11b99c3c082985f2fd3（7 条，均为可参考视频原型）；HTML reports/slg_intel_20261221.html sha256 2b29d826c729200c4974c8df533b924aa9167e66f1e46bc2ca2e7c3e7570cf50（28,806 字节，用 tools/render_full_html.py 生成，先重渲 12-18 核对与已发布文件一致）。
- 周报正文 reports/slg_weekly_20261221.md sha256 3a6e34ddce18f20f8acc6e6eff56765363245f627bf93c2934a20d19a8ca582e；HTML reports/slg_weekly_20261221.html sha256 2f4007319b6e7f5585f5ecd81741c4378d15a7e0a4aa78600c4086e8427cc1ce（19,786 字节，先重渲 12-14 周报核对一致）。
- 公司 PC adclaw-cli 0.3.17 report upload 两次均成功：日报 https://adclaw.funplus.com.cn/creativeplus/html_report/755b24da-ec2c-4bd6-acca-669952a69382/v1.html ；周报 https://adclaw.funplus.com.cn/creativeplus/html_report/f50d56d3-495c-44a9-982f-5657aa2f5bd7/v1.html 。两份部署副本回读 SHA 与本地一致，U+FFFD 0。
- 飞书私聊沿用 12-14 周一做法推两张摘要卡：日报卡「SLG 灵感日报 12-21」message_id om_x100b7db3966bb0a4dfa6c4bb63d19e2 ，按钮「打开完整报告」指向日报链接、「打开创意库」指向当前库 v20；周报卡「SLG 市场周报 12-21」message_id om_x100b7db3960e20a0c29f0dbcffe3176 ，按钮指向周报链接。未发 md/PDF，未另附 HTML。
- 自 12-18 09:34 推送以来飞书私聊 12 条均为应用消息，未见浩洋「做 / 不做 / 改」选题回复，无回流可处理。例程未自行暂停。
- 创意库整合：以本地干净源 v8.3.24（sha256 5f0af810…，含 12-18 W10 124–133 候选，线上 version 19）为基底，将 12-21 日报 7 条全部作为新条目并入，本地源更新为 v8.3.25，去重后共 153 条（历史 3 条去重仍保留），未改原有孵化事实（W6、W8、W9 产品初筛状态、W10 候选保留；W7 仍未入库），未新开库。沿用当前入口 96329208-b516-4445-82cb-d0f5285c2b0e，未写旧报告 7cb15bca / c7ff5ea9 / cd50d25e。执行 report update --if-version 19 一次成功，官方回执 version 20、/v20.html、content_bytes 1902788、updated_at 2026-12-21 09:12:28 +08。
- 部署副本回读 SHA be1f2a15d7a504f57f067620beff46035dd71d9a3d10e25af4d5bb001e9ab863（1,902,788 字节）与本地源 efa8538a…（1,902,776 字节）不一致，U+FFFD 6（2 个字各被换成 3 个）：v8.3.25 变更日志「当前入口」的「口」字，以及 12-11 第 3 张日报卡展开详情末尾句号；今日 7 张新卡无乱码。脚本 node --check 通过。点击验证：日报页签「灵感日报（153）」，可见 153/153，「能怎么用」与链接 153/153；K1 筛出 47 条，全部课题回到 153；日期 12-21 为 7 条、12-18 为 7 条、12-17 为 7 条、12-16 为 6 条且落入视口；往返新孵化（88 + 研究 4）后再回日报 153 条，K2 5 张可见；脚本错误 0。因部署副本有 2 处编码损坏，不按字节一致宣称干净入库。明细见 K2_REF_LIBRARY 任务卡与 v8_3_25/。

## 2026-12-22 09:54 Asia/Shanghai · Jarvis 推送
- 日报正文 reports/slg_intel_20261222.md sha256 23a1c8d34010728884433fbc9aa3ba2ced6ef5b3a0fd62519148d00839758c0e（8 条，均为可参考视频原型）；HTML reports/slg_intel_20261222.html sha256 913b2762f197d899d15fd56b91e2a61014f4eded22e14fd62e60b2c435931bad（34,922 字节，用 tools/render_full_html.py 生成，先重渲 12-21 核对与已发布文件一致）。
- 今日非周一，无周报。
- 公司 PC adclaw-cli 0.3.17 report upload 成功：日报 https://adclaw.funplus.com.cn/creativeplus/html_report/5ed8cb11-f150-49c8-9699-4ba3f471dcd2/v1.html 。部署副本回读 HTTP 200，SHA 与本地一致，U+FFFD 0。
- 飞书私聊推一张摘要卡「SLG 灵感日报 12-22」message_id om_x100b7da9caa66488dc3d037390478f0 ，按钮「打开完整报告」指向日报链接、「打开创意库」指向仍未更新的当前库 v20。未发 md/PDF，未另附 HTML。
- 自 12-21 09:14 推送以来飞书私聊 7 条均为应用消息，未见浩洋「做 / 不做 / 改」选题回复，无回流可处理。例程未自行暂停。
- 创意库整合未完成发布：以本地干净源 v8.3.25（sha256 efa8538a1d78feb10f8c914557809bb89aa9070d3422aa7537d024986d94714a）为基底，将 12-22 日报 8 条全部作为新条目并入，本地源 v8.3.26 sha256 0f7765b9145f605b1163c78cda9a0e7218d30812eff0d339e0e9c2483f36f18e（1,938,766 字节，U+FFFD 0），去重后共 161 条，原有 153 张日报卡逐字未变。当前入口仍按任务卡使用 96329208-b516-4445-82cb-d0f5285c2b0e，未写已退役的 7cb15bca / c7ff5ea9 / cd50d25e。发布前线上仍为 version 20。
- 对 96329208 执行 report update --if-version 20 被自动审核拦截，理由是该报告与例程原文所写当前入口 7cb15bca 不是同一份；随后审批卡在无人应答后过期，更新没有执行。复查无线上回执，线上仍为 version 20、v8.3.25。因此不能称今日已入库。本地源在 v8_3_26/。

## 2026-12-23 09:15 Asia/Shanghai · Jarvis 推送
- 日报正文 reports/slg_intel_20261223.md sha256 801cd279928ab2de46d37e60198901134b71d0f103b23237f48cd514562953ee（5 条，均为可参考视频原型；正文写明总数不够 6 条、缺 1 条，视频原型已达至少 3 条）；HTML reports/slg_intel_20261223.html sha256 ca3147c4002b7a94d2bca9d3a7a10494b210d21aee1d5dfd92eec84d7d072de2（25,156 字节，用 tools/render_full_html.py 生成，先重渲 12-22 核对与已发布文件一致）。
- 今日周三，无周报。
- 公司 PC adclaw-cli 0.3.17 report upload 成功：日报 https://adclaw.funplus.com.cn/creativeplus/html_report/ca9a09ee-9540-4795-9351-52c2a49d42ab/v1.html 。部署副本回读 HTTP 200，SHA 与本地一致，U+FFFD 0。
- 飞书私聊推一张摘要卡「SLG 灵感日报 12-23」message_id om_x100b7d86454038b8b16ddb85499b0d1 ，按钮「打开完整报告」指向日报链接、「打开创意库」指向更新后的当前库 v21。未发 md/PDF，未另附 HTML。
- 自 12-22 09:54 推送以来飞书私聊 6 条均为应用消息，未见浩洋「做 / 不做 / 改」选题回复，无回流可处理。例程未自行暂停。
- 创意库整合：以本地干净源 v8.3.26（sha256 0f7765b9145f605b1163c78cda9a0e7218d30812eff0d339e0e9c2483f36f18e，含 12-22 已本地并入但当日未发布的 8 条）为基底，将 12-23 日报 5 条全部作为新条目并入，本地源更新为 v8.3.27（sha256 3706591bdcf30616ea573e0e9d126aea52e6a9e3eb1d29e66a049a6f2784216d，1,962,814 字节，U+FFFD 0），去重后共 166 条（12-22 为 8 条、12-23 为 5 条；历史 3 条去重仍保留），原有 161 张日报卡逐字未变，未改原有孵化事实，未新开库。沿用当前入口 96329208-b516-4445-82cb-d0f5285c2b0e（11-26 浩洋选定另建），未写旧报告 7cb15bca / c7ff5ea9 / cd50d25e。执行 report update --if-version 20 一次成功，官方回执 version 21、/v21.html、content_bytes 1962820、updated_at 2026-12-23 09:13:16 +08。
- 部署副本回读 sha256 3ae9d48b606b0adc9f28f7e2c91a6a8200547e1d1d6a4931b69fc7bab1a3fd59（1,962,820 字节）与本地源不一致，U+FFFD 3：v8.3.27 变更日志里「W10 124–133 候选」的「候」字被换成 3 个替换符；日报卡 U+FFFD 0。脚本 node --check 通过。点击验证：日报页签「灵感日报（166）」，可见 166/166，「能怎么用」与链接 166/166；K1 筛出 49 条，全部课题回到 166；日期 12-23 为 5 条、12-22 为 8 条、12-21 为 7 条且落入视口；往返新孵化（88 + 研究 4）后再回日报 166 条，K2 5 张可见；脚本错误 0。因部署副本有 1 处编码损坏（仅在变更日志），不按字节一致宣称干净入库。明细见 K2_REF_LIBRARY 任务卡与 v8_3_27/。

## 2026-12-24 09:16 Asia/Shanghai · Jarvis 推送
- 日期：2026-12-24
- 日报卡片 message_id：om_x100b7df36847b48cb4f2097f63df9da
- 日报 md sha256：c78ed57f9933662efb9134d132b4fdeb37cc090c06b9eda4b8aa34a259042e5a
- 日报 HTML sha256：50dc8e4fd3bc6aefc8b9374a277e5a27cc29233ad2f454184bbc9c93f27675f9（26,941 字节，用 tools/render_full_html.py 生成，先重渲 12-23 核对与已发布文件一致）
- 日报完整报告：https://adclaw.funplus.com.cn/creativeplus/html_report/3682cdcf-1a95-46b1-aa6e-8748376c3dcb/v1.html（id 3682cdcf-1a95-46b1-aa6e-8748376c3dcb，version 1）
- 说明：UX 07:04 已交，日报 6 条、全部是可参考视频原型，达到 6 条和至少 3 条视频原型的要求。今日周四，无周报。公司 PC adclaw-cli 0.3.17 report upload 成功。部署副本回读 HTTP 200，SHA 与本地一致，U+FFFD 0。飞书私聊只推一张摘要卡「SLG 灵感日报 12-24」，按钮「打开完整报告」指向日报链接，「打开创意库」指向更新后的当前库 v22。未发 md/PDF，未另附 HTML。自 12-23 09:15 推送以来飞书私聊 6 条均为应用消息，未见浩洋「做 / 不做 / 改」选题回复，无回流可处理。例程未自行暂停。
- 创意库整合：以本地干净源 v8.3.27（sha256 3706591bdcf30616ea573e0e9d126aea52e6a9e3eb1d29e66a049a6f2784216d）为基底，将 12-24 日报 6 条全部作为新条目并入，本地源更新为 v8.3.28（sha256 6567366dcc149fc1a2f9faab60a7a8cc6a6fb6bae6468fbea96a2aaa799aabcf，1,991,913 字节，U+FFFD 0），去重后共 172 条（12-24 为 6 条；历史 3 条去重仍保留），原有 166 张日报卡逐字未变，未改原有孵化事实，未新开库。沿用当前入口 96329208-b516-4445-82cb-d0f5285c2b0e（11-26 浩洋选定另建），未写旧报告 7cb15bca / c7ff5ea9 / cd50d25e。执行 report update --if-version 21 一次成功，官方回执 version 22、/v22.html、content_bytes 1991923、updated_at 2026-12-24 09:12:13 +08。
- 部署副本回读 sha256 d210cbdb76800825fba1723b53d2717c8fd5c65015e11fd93e91b34031ccf5ac（1,991,923 字节）与本地源不一致，U+FFFD 5：12-22 第 3 条 kicker 的间隔号「·」变成 2 个替换符，12-18 第 6 条日期后的全角空格变成 3 个替换符；今天 12-24 的 6 条 U+FFFD 0。脚本 node --check 通过。点击验证：日报页签「灵感日报（172）」，可见 172/172，「能怎么用」与链接 172/172；K1 筛出 50 条，全部课题回到 172；日期 12-24 为 6 条、12-23 为 5 条、12-22 为 8 条且落入视口；往返新孵化（88 + 研究 4）后再回日报 172 条，K2 5 张可见；脚本错误 0。因部署副本有 2 处旧日报卡编码损坏，不按字节一致宣称干净入库。明细见 K2_REF_LIBRARY 任务卡与 v8_3_28/。

## 2026-12-25 09:12 Asia/Shanghai · Jarvis 推送
- 日期：2026-12-25
- 日报卡片 message_id：om_x100b7de87ff94ca4df3c3395fe1829a
- 日报 md sha256：a9d43404b307abcf5d78dcbc548265f1328be8abb3d36eb2d9c516b0d5702c18
- 日报 HTML sha256：296dd3f12df70642099568523905d1dddb2906f55066d3e727a1ac243b5dc36d（20,807 字节，用 tools/render_full_html.py 生成，先重渲 12-24 核对与已发布文件一致）
- 日报完整报告：https://adclaw.funplus.com.cn/creativeplus/html_report/bb5f9e08-b515-4e35-837a-09c489d857ee/v1.html（id bb5f9e08-b515-4e35-837a-09c489d857ee，version 1）
- 说明：UX 已交，日报 4 条、全部是可参考视频原型，视频原型达到至少 3 条，但总数不够 6 条，缺 2 条。今日周五，无周报。公司 PC adclaw-cli 0.3.17 report upload 成功。部署副本回读 HTTP 200，SHA 与本地一致，U+FFFD 0。飞书私聊只推一张摘要卡「SLG 灵感日报 12-25」，按钮「打开完整报告」指向日报链接，「打开创意库」指向更新后的当前库 v23。未发 md/PDF，未另附 HTML。自 12-24 09:16 推送以来飞书私聊 6 条均为应用消息，未见浩洋「做 / 不做 / 改」选题回复，无回流可处理。例程未自行暂停。
- 创意库整合：以本地干净源 v8.3.28（sha256 6567366dcc149fc1a2f9faab60a7a8cc6a6fb6bae6468fbea96a2aaa799aabcf）为基底，将 12-25 日报 4 条全部作为新条目并入，本地源更新为 v8.3.29（sha256 679fd0b3391b1d9cb8a407277bee4d7b051d9126193a5414e7710217f7e1da0e，2,011,951 字节，U+FFFD 0），去重后共 176 条（12-25 为 4 条；历史 3 条去重仍保留），原有 172 张日报卡逐字未变，未改原有孵化事实，未新开库。沿用当前入口 96329208-b516-4445-82cb-d0f5285c2b0e（11-26 浩洋选定另建），未写旧报告 7cb15bca / c7ff5ea9 / cd50d25e。执行 report update --if-version 22 一次成功，官方回执 version 23、/v23.html、content_bytes 2011957、updated_at 2026-12-25 09:11:00 +08。
- 部署副本回读 sha256 38ac678f638538abc8c44a429ed13838a3b531d8cb69b940156d753cfa380a7f（2,011,957 字节）与本地源不一致，U+FFFD 3：旧资料 evidence_note「源清单证据等级：B」中的「据」字变成 3 个替换符；今天 12-25 的 4 条 U+FFFD 0，日报卡整体 U+FFFD 0。脚本 node --check 通过。点击验证：日报页签「灵感日报（176）」，可见 176/176，「能怎么用」与链接 176/176；K1 筛出 50 条，全部课题回到 176；日期 12-25 为 4 条、12-24 为 6 条、12-23 为 5 条且落入视口；往返新孵化（88 + 研究 4）后再回日报 176 条，K2 5 张可见；脚本错误 0。因部署副本有 1 处旧资料编码损坏，不按字节一致宣称干净入库。明细见 K2_REF_LIBRARY 任务卡与 v8_3_29/。


## 2026-12-28 09:16 Asia/Shanghai · Jarvis 推送
- 日期：2026-12-28（周一，日报和周报都有；周末 12-26、12-27 没有日报文件）
- 日报卡片 message_id：om_x100b7c2fc6cdec84dea98b5f5a6d5e2
- 周报卡片 message_id：om_x100b7c2fc6ea68acdc28eb198c0082a
- 日报 md sha256：cce8d1f246746ab64579b0a00f371bb56db230b7b788ee362f873efaa9ac30d6
- 日报 HTML sha256：f574c134cdd6321314f03ae4284027291592624ab05c7152ee67f888bf5aa8fc（27,143 字节，用 tools/render_full_html.py 生成，先重渲 12-25 核对与已发布文件一致）
- 周报 md sha256：3986f5fca0b06624b6257855d063f6cbd9250018637f7268de4aeb80fbbc5578
- 周报 HTML sha256：08ec959de54788c13e2326b0e6dd531efeccdb9e685f1c44aadacaaf84abb05b（18,900 字节，先重渲 12-21 周报核对与已发布文件一致）
- 日报完整报告：https://adclaw.funplus.com.cn/creativeplus/html_report/dc1f69ab-4e93-41af-bf25-a709fb8e4286/v1.html（id dc1f69ab-4e93-41af-bf25-a709fb8e4286，version 1）
- 周报完整报告：https://adclaw.funplus.com.cn/creativeplus/html_report/48fba999-3a30-4911-8a5f-b0bbc66083f4/v1.html（id 48fba999-3a30-4911-8a5f-b0bbc66083f4，version 1）
- 说明：日报 7 条、全部是可参考视频原型，达到 6 条和至少 3 条视频原型的要求。周报含 3 条趋势判断与 K1/K2/NEO/孵化建议。公司 PC adclaw-cli 0.3.17 report upload 两次均成功，上传前公司 PC 文件 SHA 与 box 一致。两份部署副本回读 HTTP 200，SHA 与本地一致，U+FFFD 0。飞书私聊沿用 12-21 周一做法推两张摘要卡：「SLG 灵感日报 12-28」按钮「打开完整报告」指向日报链接、「打开创意库」指向更新后的当前库 v24；「SLG 市场周报 12-28」按钮指向周报链接。未发 md/PDF，未另附 HTML。自 12-25 09:12 推送以来飞书私聊 1 条，为 12-25 日报卡本身，未见浩洋「做 / 不做 / 改」选题回复，无回流可处理。例程未自行暂停。
- 创意库整合：发布前线上当前入口 96329208 仍为官方 version 23、标题 v8.3.29，v8.3.30（W11 134–143）未发布。因此以本地干净源 v8.3.30（sha256 a28fdb2716dc087a25bc2affda239f50ff1b7244b47b010b0f620297c6fa3511）为基底，不用 v8.3.29 覆盖 W11。将 12-28 日报 7 条全部作为新条目并入，本地源更新为 v8.3.31（sha256 ff41baae5b663e7397bbdd40633cc10dc852d3e63527b13a4a6e35834e464203，2,145,975 字节，U+FFFD 0），去重后共 183 条（12-28 为 7 条；历史 3 条去重仍保留），原有 176 张日报卡逐字未变，W11 方向卡 10 张保留，未改原有孵化事实，未新开库。沿用当前入口 96329208-b516-4445-82cb-d0f5285c2b0e，未写旧报告 7cb15bca / c7ff5ea9 / cd50d25e。执行 report update --if-version 23 一次成功，官方回执 version 24、/v24.html、content_bytes 2145975、updated_at 2026-12-28 09:15:26 +08。
- 部署副本回读 sha256 ff41baae5b663e7397bbdd40633cc10dc852d3e63527b13a4a6e35834e464203（2,145,975 字节），与本地源字节一致，U+FFFD 0。脚本 node --check 通过。点击验证：日报页签「灵感日报（183）」，可见 183/183，「能怎么用」与链接 183/183；K1 筛出 52 条，全部课题回到 183；日期 12-28 为 7 条、12-25 为 4 条、12-24 为 6 条且落入视口；往返新孵化（98 + 研究 4，W11 方向卡 10 张可见且均为候选）后再回日报 183 条，K2 5 张可见；脚本错误 0。明细见 K2_REF_LIBRARY 任务卡与 v8_3_31/。


## 2026-12-29 09:25 Asia/Shanghai · Jarvis 推送
- 日期：2026-12-29（周二，无周报）
- 日报卡片 message_id：om_x100b7c048ecf7ca4ddd99e14b8cc483
- 日报 md sha256：37814fef8cf67eaaf1dfbcdfec36acb556a2bed7dbd86bfad33e85bf3b82d410
- 日报 HTML sha256：c0e31c3d31b2d496577df1a5487d5731fd2ed4882dff7a0a44161e501b669954（50,228 字节，用 tools/render_full_html.py 生成，先重渲 12-28 核对与已发布文件一致）
- 日报完整报告：https://adclaw.funplus.com.cn/creativeplus/html_report/251cf7b1-5835-4b49-b6cd-e15f41b7868c/v1.html（id 251cf7b1-5835-4b49-b6cd-e15f41b7868c，version 1）
- 说明：公司 PC 于 07:57 成稿自查 PASS，正文 8 条、全部是可参考视频原型。09:15 例程启动时 box 的 reports/slg_intel_20261229.md 尚不存在，正文仍在公司 PC C:\Users\Administrator\slg_intel\run_20261229\reports\。已按原字节归档到 box reports/，SHA 与成稿回执一致，未重新采集、未改内容。公司 PC adclaw-cli 0.3.17 report upload 成功。部署副本回读 HTTP 200，SHA 与本地一致，U+FFFD 0。飞书私聊只推一张摘要卡「SLG 灵感日报 12-29」，按钮「打开完整报告」指向日报链接，「打开创意库」指向更新后的当前库 v25。未发 md/PDF，未另附 HTML。自 12-28 09:16 推送以来飞书私聊均为应用消息，未见浩洋「做 / 不做 / 改」选题回复，无回流可处理。例程未自行暂停。
- 创意库整合：以本地干净源 v8.3.31（sha256 ff41baae5b663e7397bbdd40633cc10dc852d3e63527b13a4a6e35834e464203）为基底，将 12-29 日报 8 条全部作为新条目并入，本地源更新为 v8.3.32（sha256 57502181d01141ebc8c93387862192463c0b871a119c808006e69baed48a2aa0，2,166,494 字节，U+FFFD 0），去重后共 191 条（12-29 为 8 条；历史 3 条去重仍保留），原有 183 张日报卡逐字未变，未改原有孵化事实，未新开库。沿用当前入口 96329208-b516-4445-82cb-d0f5285c2b0e，未写旧报告 7cb15bca / c7ff5ea9 / cd50d25e。执行 report update --if-version 24 一次成功，官方回执 version 25、/v25.html、content_bytes 2166500、updated_at 2026-12-29 09:22:22 +08。
- 部署副本回读 sha256 74426f26ca48c8b04eab4da8a27a691a6dbd7a580bba2f501f7edcf6cd56aa9d（2,166,500 字节），与本地源不一致，U+FFFD 3：旧条目 daily-20261116-01 的 data-search 中「轻操作战斗」的「斗」变成 3 个替换符。今天 12-29 的 8 条与本地逐字一致，U+FFFD 0。脚本 node --check 通过。点击验证：日报页签「灵感日报（191）」，可见 191/191，「能怎么用」与链接 191/191；K1 筛出 55 条，全部课题回到 191；日期 12-29 为 8 条、12-28 为 7 条且落入视口；往返新孵化（98 + 研究 4）后再回日报 191 条，K2 5 张可见；脚本错误 0。因部署副本有 1 处旧资料编码损坏，不按字节一致宣称干净入库。明细见 K2_REF_LIBRARY 任务卡与 v8_3_32/。
