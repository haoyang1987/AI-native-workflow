# SLG_INTEL 视频源采集规则 v1

依据：Jarvis 2026-11-13 核收 `video_sources_v1.md`（sha256 `90ca42796139e86b9f5056e9bb5a5a1ea468b62799794a8bbf3af6d1417f41b0`）后的决定。

- `config/sources.yaml` 已升到 v0.4（sha256 `a11456c217cf618da96340d31d043fa99b4cb5d9efc83b2a4f9239b058806b09`），只加顶层指针 `video_sources`，**不把 39 条频道写入正文**。UX 不改 `sources.yaml`、不改 `filter_rules.yaml`。
- 11-16 起日报主扫 `config/video_sources_v1.md`。

## 日常扫描

- 只把**近 90 天有更新**的源当日常扫描。
- 以下只保留防重复误核，**不指望供新片**：TouchArcade、Homa、Voodoo、Lilith 公司频道、Kwalee，以及 FunPlus 公司频道、Supersonic、Whiteout Survival 官方（近条已是 7 月）。
- Steam / IGN / GameTrailers / GameSpot / PC Gamer / Google Play **必须再按**放置、经营、策略、生存、试玩广告筛，并核单条链接能打开。
- Last War、Age of Apes、Puzzles & Survival 可收视频，但**不要写成官方**。
- Deconstructor of Fun 仍在 `creators_disabled`；PocketGamerbiz 只作背景。两者都**不拿来凑视频原型条数**。

## 缺口（维持，不要写成已能抓）

- 试玩广告合集频道缺口先接受，优先走 Google Ads Transparency。
- Meta / TikTok 广告库检索维持缺口。
- Steam Next Fest 当前只有 2027 年 2 月预告页，开展前不当日常源。

## 周报收件

- `inbox/jarvis_fyi_20261113.md` 可供周报引用。
- 商店开发者名称与转述主体不一致处保持「待验证」，**不改写飞书结论**。
- 「造个英雄」继续标「链接待补」。
