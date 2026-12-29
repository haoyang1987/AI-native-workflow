# SLG_INTEL 周报附录 · 2026-12-28

## 明细与引用原文

趋势判断所引视频与商店字段，均来自 12-22 至 12-25 已交日报/附录，以及今日 run_20261228 的抓取汇总与 jsonl。商店数字只抄各日基线比对原值。inbox 引用见正文表格（jarvis_fyi_20261223_to_1224.md，并沿用更早归档）；UX 未打开文档、录屏或 DataAI 原片与完整新游信息页。

今日日报正文 7 条的事实/假设/待验证见日报附录，此处不重复抄录。

今日相对 12-25 基线的商店 changed 记录（7 条，原值对比）：
- Kingshot App Store：版本 1.15.22→1.15.26，updated_on 2026-12-21→2026-12-25；whats_new 仍为 Hall of Glory、Popularity 等。
- War Day: Survival GP：updated_on 2026-12-22→2026-12-25，说明仍为 NewVersion 1.0.15。
- Last Asylum: Plague GP：版本 1.0.136→1.0.137，说明仍为 New Update.
- Evony: The King's Return GP：updated_on 2026-12-16→2026-12-25，版本仍为 5.41.0。
- Z Route: Redemption GP：updated_on 2026-12-21→2026-12-25，版本仍为 1.48.01，说明仍为 New Version.
- Quarantine: Sporefall GP：updated_on 2026-12-18→2026-12-24。
- Fight For America: Country War GP：版本 3.46.3→3.46.2，updated_on 仍为 2026-12-22。

【事实】Kingshot 更新说明原文节选：“New Feature: [Hall of Glory]. Once your Town Center reaches Lv. 15, you can view all the permanent Skins you own in the Hall of Glory”
【事实】Top Lords 12-25 说明原文：“Added animated art for UR Retainers.”
【待验证】商店开发者名称与清单归组的主体关系；Fight For America 版本号回退的原因；部分 updated_on 相对上一期回跳的原因。

## 抓取 / 未采源与缺口

- 今日阶段 A：EXIT_fetch PASS（2026-12-28T06:00:25+08:00），session slg20261228_fetch，路径 run_20261228/EXIT_fetch.json，sha256 1ed00f52ef398d947a592341b60f0e6a1387d6547a406c8c12ce2943af89c062；17 源、77 条、视频原型候选 32、GP 相对 12-25 基线变化 6 款。抓取在 box 用既有管理脚本完成，未交公司 PC Codex。
- 登录态源未采；飞书群未接入；Kingshot RSS 仍空；广告库检索维持缺口；Steam Next Fest 不当日常源。
- 脚本汇总残留字样不以之为结论：「相对 12-07」（baseline_ref 实为 20261225）；「周五不采周报榜单数字」（今日是周一）。

## 用到的 UX 理论清单条目

用到：(4) 趋势判断写机制如何变成可见体验；(11) 转述与商店原文保持待验证，不改写飞书结论；(14) 周报覆盖 12-21 周报之后至今日，商店用各日当时基线；(16) 各课题都写出交给谁的下一步，NEO 写本周无。

未用原因：本交件是一周归并，不是单款深拆或销量估计。(1)(2)(3)(5) 需要实机和玩家任务深拆；(6)(7)(8) 未采用新的下载或评论估数，inbox 中的下载降幅转述未改写成实测；(9) 公开视频加商店页仍不是完整三角验证；(10) 不把未跑通产品的预告当素材方案；(12) 未另列失败对照样本；(13) 未使用评论区样本；(15) 未实机前 30 分钟。

## 配置版本

- filter_rules.yaml version 0.2，SHA256 9280490b54f3200cddb0622ee3f7f224ed8ae03fadf66199a53e016f114fd4da
- sources.yaml version 0.4，SHA256 a11456c217cf618da96340d31d043fa99b4cb5d9efc83b2a4f9239b058806b09
- video_sources_v1.md SHA256 90ca42796139e86b9f5056e9bb5a5a1ea468b62799794a8bbf3af6d1417f41b0
- video_sources_scan_rules_v1.md SHA256 d27dc1f89cb6367827043f5158e038ccd2e0125974951c70aff476620252d58c
- FORMAT_v3.md SHA256 65d05f3329dc1f7658954b362a02b3b16328ff47b29e426ef292e1a6800c5731
- 交件时上述 SHA 均对任务卡目录实算，与 inputs 副本一致。
