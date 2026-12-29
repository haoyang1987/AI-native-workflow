# SLG_INTEL 周报附录 · 2026-12-21

## 明细与引用原文

趋势判断所引视频与商店字段，均来自 12-15 至 12-18 已交日报/附录，以及今日 run_20261221 的抓取汇总与 jsonl。商店数字只抄各日基线比对原值。inbox 引用见正文表格（jarvis_fyi_20261113.md、jarvis_fyi_20261203.md、jarvis_fyi_20261204_to_1209.md），inbox 无 12-11 之后新增；UX 未打开文档、录屏或 DataAI 原片与完整新游信息页。

今日日报正文 7 条的事实/假设/待验证见日报附录，此处不重复抄录。

今日相对 12-18 基线的商店 changed 记录（14 条，原值对比）：
- Age of Apes App Store：版本 0.94.0→0.95.0，updated_on 2026-11-19→2026-12-18，whats_new 改为新射手英雄 Scarlett 等。
- War Day: Survival GP：updated_on 2026-12-17→2026-12-19。
- Total Battle: War Strategy App Store：版本 351.0.7156→351.1.7389，updated_on 2026-12-10→2026-12-17。
- Last Asylum: Plague GP：版本 1.0.131→1.0.134；App Store：版本 1.0.80→1.0.91。
- Dark War Survival GP：updated_on 2026-12-11→2026-12-18，版本仍为 1.250.675。
- Top Lords GP：版本 1.0.50→1.0.51；App Store：版本 1.0.50→1.0.52。
- Z Route: Redemption GP：版本 1.47.01→1.47.06；App Store：版本 1.46.01→1.47.01。
- Frontier War GP：updated_on 2026-12-17→2026-12-18。
- Top Survivors GP：updated_on 2026-12-11→2026-12-17。
- Last Human: Final Stand GP：版本 2.50.23→2.50.24。
- Last Stronghold: Idle Survival GP：updated_on 2026-12-08→2026-12-19，版本仍为 1.11.3。

【事实】Age of Apes 更新说明原文节选：“-New Fighter Scarlett (The Highway Queen): A powerful new Shooter arrives! When launching a rally, she greatly boosts Shooter Attack and Defense as well as all troop damage.”
【待验证】商店开发者名称与清单归组的主体关系。

## 抓取 / 未采源与缺口

- 今日阶段 A：EXIT_fetch PASS（2026-12-21T05:58:33+08:00），session slg20261221_fetch，路径 run_20261221/EXIT_fetch.json，sha256 603540c18d4afebbae13eddff0b516eb08803cd16ce3286b8434707a9833a1b6；17 源、75 条、视频原型候选 29、GP 相对 12-18 基线变化 9 款。抓取在 box 用既有管理脚本完成，未交公司 PC Codex。
- 登录态源未采；飞书群未接入；Kingshot RSS 仍空；广告库检索维持缺口；Steam Next Fest 不当日常源。
- 脚本汇总残留字样不以之为结论：「相对 12-07」（baseline_ref 实为 20261218）；「周五不采周报榜单数字」（今日是周一）。

## 用到的 UX 理论清单条目

用到：(4) 趋势判断写机制如何变成可见体验；(11) 转述与商店原文保持待验证，不改写飞书结论；(14) 周报覆盖 12-14 周报之后至今日，商店用各日当时基线；(16) 各课题都写出交给谁的下一步。

未用原因：本交件是一周归并，不是单款深拆或销量估计。(1)(2)(3)(5) 需要实机和玩家任务深拆；(6)(7)(8) 未采用新的下载或评论估数，inbox 中的下载或流水转述未改写成实测；(9) 公开视频加商店页仍不是完整三角验证；(10) 不把未跑通产品的预告当素材方案；(12) 未另列失败对照样本；(13) 未使用评论区样本；(15) 未实机前 30 分钟。

## 配置版本

- filter_rules.yaml version 0.2，SHA256 9280490b54f3200cddb0622ee3f7f224ed8ae03fadf66199a53e016f114fd4da
- sources.yaml version 0.4，SHA256 a11456c217cf618da96340d31d043fa99b4cb5d9efc83b2a4f9239b058806b09
- video_sources_v1.md SHA256 90ca42796139e86b9f5056e9bb5a5a1ea468b62799794a8bbf3af6d1417f41b0
- video_sources_scan_rules_v1.md SHA256 d27dc1f89cb6367827043f5158e038ccd2e0125974951c70aff476620252d58c
- FORMAT_v3.md SHA256 65d05f3329dc1f7658954b362a02b3b16328ff47b29e426ef292e1a6800c5731
- 交件时上述 SHA 均对任务卡目录实算，与 inputs 副本一致。
