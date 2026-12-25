# SLG_INTEL 首期周报附录 · 2026-11-16

## 明细

覆盖首期指定可引用材料，不把自然周或跨日快照当作独立新增样本。本轮从已有输入引用结论，未重抓历史网页或飞书。

| 日期 | 本地输入 | 使用边界 |
|---|---|---|
| 11-11 | `inputs/prior_reports/slg_intel_20261111.md` | 首日基线；含正文、统计、原文与边界，未另提供独立附录。 |
| 11-12 | `inputs/prior_reports/slg_intel_20261112.md` | 正文未展开；不将其空白重点结论带入本轮新口径。 |
| 11-12 | `inputs/prior_reports/slg_intel_20261112_appendix.md` | 以相对 11-11 的变化记录为依据。 |
| 11-13 | `inputs/prior_reports/slg_intel_20261113.md` | 正文未展开；可用候选与差分取附录。 |
| 11-13 | `inputs/prior_reports/slg_intel_20261113_appendix.md` | 两项具体功能候选及字段差分；旧评分不与 v0.2 分数混算。 |
| 11-16 | `work/fetch_summary.md` | 本轮已抓快照与状态；仅轻访已存在的视频链接。 |
| 11-13 收件 | `inputs/jarvis_fyi_20261113.md` | Jarvis 飞书梳理转述，UX 未核实原文与评级；包含较早 11/5–11/10 参考。 |

### 今日商店相对 11-13 的差分原值

全部来自 `work/raw/store_public/20261116.jsonl` 的 `metrics.baseline_values` 与当前字段；地区 US、平台 Google Play。29 条的 baseline_missing 均为 false；本阶段未另读昨日目录，比较证据限于 raw 留存的基线值。版本字段为 null 时保留 null，不把更新说明中的版本字符串补进缺失字段。

| 产品 | 商店开发者原值 | 发生变化的字段原值 | 当前更新说明原文 | 证据 |
|---|---|---|---|---|
| [War Day: Survival](https://play.google.com/store/apps/details?id=com.ss.warday.gp&hl=en&gl=US) | Spark Studios Limited | `whats_new`："new version 1900 (1.0.10)" → "New version 1.0.11 1906"；`updated_on`："2026-11-10" → "2026-11-13" | “New version 1.0.11 1906” | JSONL:7 |
| [Last Asylum: Plague](https://play.google.com/store/apps/details?id=com.phs.global&hl=en&gl=US) | 37GAMES GLOBAL | `version`："1.0.115" → "1.0.116"；`updated_on`："2026-11-11" → "2026-11-12" | “New Update.” | JSONL:9 |
| [Evony: The King's Return](https://play.google.com/store/apps/details?id=com.topgamesinc.evony&hl=en&gl=US) | TG Inc. | `updated_on`："2026-11-02" → "2026-11-14" | “- Bug fixes and improvements” | JSONL:10 |
| [Dark War Survival](https://play.google.com/store/apps/details?id=com.readygo.dark.gp&hl=en&gl=US) | Omnilojo Pte Ltd | `updated_on`："2026-11-09" → "2026-11-13" | “Optimization:；We will fix some known issues and optimize some feature experiences.” | JSONL:11 |
| [Z Route: Redemption](https://play.google.com/store/apps/details?id=com.zroute.global&hl=en&gl=US) | 37GAMES GLOBAL | `updated_on`："2026-11-10" → "2026-11-13" | “New Version.” | JSONL:15 |
| [Hope Under Fire](https://play.google.com/store/apps/details?id=com.global.hopslg&hl=en&gl=US) | xh&puzzle | `updated_on`："2026-11-05" → "2026-11-12" | “Welcome to Hope Under Fire!；Thank you for playing. We hope you enjoy the game!” | JSONL:20 |
| [Last Stronghold: Idle Survival](https://play.google.com/store/apps/details?id=com.cww.laststronghold&hl=en&gl=US) | SayGames Ltd | `updated_on`："2026-10-31" → "2026-11-14" | 空串 | JSONL:27 |

其余 Google Play 条目相对 11-13 未变（逐条来源仍为上述 JSONL）：

| 产品 | 版本原值 | 更新日原值 | 证据 |
|---|---|---|---|
| [Whiteout Survival](https://play.google.com/store/apps/details?id=com.gof.global&hl=en&gl=US) | null | 2026-10-28 | JSONL:1 |
| [Kingshot](https://play.google.com/store/apps/details?id=com.run.tower.defense&hl=en&gl=US) | null | 2026-10-30 | JSONL:2 |
| [Last War:Survival Game](https://play.google.com/store/apps/details?id=com.fun.lastwar.gp&hl=en&gl=US) | null | 2026-11-10 | JSONL:3 |
| [Rise of Kingdoms: Lost Crusade](https://play.google.com/store/apps/details?id=com.lilithgame.roc.gp&hl=en&gl=US) | null | 2026-10-22 | JSONL:4 |
| [Call of Dragons](https://play.google.com/store/apps/details?id=com.farlightgames.samo.gp&hl=en&gl=US) | null | 2026-11-04 | JSONL:5 |
| [Age of Apes](https://play.google.com/store/apps/details?id=com.tap4fun.ape.gplay&hl=en&gl=US) | null | 2026-10-23 | JSONL:6 |
| [Last Z: Survival Shooter](https://play.google.com/store/apps/details?id=com.readygo.barrel.gp&hl=en&gl=US) | "1.250.732" | 2026-11-09 | JSONL:8 |
| [Lordrush](https://play.google.com/store/apps/details?id=com.s01.global&hl=en&gl=US) | null | 2026-10-15 | JSONL:12 |
| [Top Lords](https://play.google.com/store/apps/details?id=com.gamespark.topking.gp&hl=en&gl=US) | "1.0.45" | 2026-11-11 | JSONL:13 |
| [Top Force](https://play.google.com/store/apps/details?id=com.project.idle.cd&hl=en&gl=US) | "3.5.3" | 2026-11-12 | JSONL:14 |
| [Wild Water World](https://play.google.com/store/apps/details?id=com.iyagames.flotshelter&hl=en&gl=US) | "1.4.4" | 2026-11-05 | JSONL:16 |
| [Frontier War](https://play.google.com/store/apps/details?id=com.fynx.frontier.gp&hl=en&gl=US) | null | 2026-11-13 | JSONL:17 |
| [Top Survivors](https://play.google.com/store/apps/details?id=com.pixelunit.topsurvivor.gp&hl=en&gl=US) | null | 2026-11-05 | JSONL:18 |
| [Last Human: Final Stand](https://play.google.com/store/apps/details?id=com.avenue.zombie.gp&hl=en&gl=US) | "2.50.16" | 2026-11-06 | JSONL:19 |
| [Rush of Kings](https://play.google.com/store/apps/details?id=com.rok.global&hl=en&gl=US) | null | 2026-08-07 | JSONL:22 |
| [Sheriff Wars](https://play.google.com/store/apps/details?id=com.larks.pb1.gp&hl=en&gl=US) | null | 2026-11-07 | JSONL:23 |
| [Tiny War:Survival Express](https://play.google.com/store/apps/details?id=com.tinywarsurvivalexpress.android&hl=en&gl=US) | null | 2026-10-27 | JSONL:24 |
| [Quarantine: Sporefall](https://play.google.com/store/apps/details?id=com.quarantinesporefall.android&hl=en&gl=US) | null | 2026-11-10 | JSONL:25 |
| [Empire: Titans & Dragons](https://play.google.com/store/apps/details?id=com.goodgamestudios.empiretitansdragons&hl=en&gl=US) | null | 2026-11-11 | JSONL:26 |
| [Fight For America: Country War](https://play.google.com/store/apps/details?id=com.Hitica.FightForAmerica&hl=en&gl=US) | "3.45.3" | 2026-11-06 | JSONL:28 |
| [Tiles Survive!](https://play.google.com/store/apps/details?id=com.funplus.ts.global&hl=en&gl=US) | "2.6.400" | 2026-11-03 | JSONL:29 |

既有原型 **#69** 的本轮商店记录同样未变，仅保留编号与已剔除状态，不再展开。

### 11-12 / 11-13 已交附录中的变化

下表摘自 `inputs/prior_reports/slg_intel_20261113_appendix.md` 的“字段原值与变化证据”，保留原值；表内旧 raw 路径是当日报告的引用，不表示本 RD 另存了这些历史 raw，核对载体是本包 prior_reports 文件。

| 对象与平台 | 字段原值：昨日 → 本轮 | 评分使用的内容边界 | raw 行号 |
|---|---|---|---|
| [Last Z: Survival Shooter／Google Play](https://play.google.com/store/apps/details?id=com.readygo.barrel.gp&hl=en&gl=US) | `version`：`null` → `1.250.732` | 仅补版本字段；更新说明、更新日期未变，不复用旧机制 | `work/raw/store_public/20261113.jsonl:12` |
| [Last Asylum: Plague／Google Play](https://play.google.com/store/apps/details?id=com.phs.global&hl=en&gl=US) | `version`：`null` → `1.0.115`；`updated_on`：`2026-11-06` → `2026-11-11` | “New Update.” 未变；没有机制说明 | `work/raw/store_public/20261113.jsonl:15` |
| [Evony／Google Play](https://play.google.com/store/apps/details?id=com.topgamesinc.evony&hl=en&gl=US) | `version`：`null` → `5.38.0` | 仅补版本字段；更新说明、更新日期未变，不复用旧机制 | `work/raw/store_public/20261113.jsonl:17` |
| [Dark War: Survival／Google Play](https://play.google.com/store/apps/details?id=com.readygo.dark.gp&hl=en&gl=US) | `version`：`null` → `1.250.671` | 仅补版本字段；更新说明、更新日期未变，不复用旧机制 | `work/raw/store_public/20261113.jsonl:20` |
| [Top Lords（江娱）／Google Play](https://play.google.com/store/apps/details?id=com.gamespark.topking.gp&hl=en&gl=US) | `version`：`null` → `1.0.45`；`whats_new`：已变化，本轮全文见上方原文块，旧值保留在 baseline_values；`updated_on`：`2026-11-04` → `2026-11-11` | 只据商店自述评价文案新增；机制效果未验证 | `work/raw/store_public/20261113.jsonl:24` |
| [Top Lords（江娱）／App Store](https://apps.apple.com/us/app/id6767834940) | `version`：`1.0.44` → `1.0.45`；`whats_new`：已变化，本轮全文见上方原文块，旧值保留在 baseline_values；`updated_on`：`2026-11-05` → `2026-11-12` | 只据商店自述评价文案新增；机制效果未验证 | `work/raw/store_public/20261113.jsonl:25` |
| [Top Force: Commander（点点）／Google Play](https://play.google.com/store/apps/details?id=com.project.idle.cd&hl=en&gl=US) | `version`：`null` → `3.5.3`；`whats_new`：已变化，本轮全文见上方原文块，旧值保留在 baseline_values；`updated_on`：`2026-11-04` → `2026-11-12` | 只据商店自述评价文案新增；机制效果未验证 | `work/raw/store_public/20261113.jsonl:26` |
| [Z Route: Redemption（三七）／Google Play](https://play.google.com/store/apps/details?id=com.zroute.global&hl=en&gl=US) | `version`：`null` → `1.42.01`；`whats_new`：（空串）→ “New Version.” | 本轮文案 “New Version.”；未说明具体机制 | `work/raw/store_public/20261113.jsonl:28` |
| [Z Route: Redemption（三七）／App Store](https://apps.apple.com/us/app/id6762268182) | `version`：`1.41.01` → `1.42.01`；`updated_on`：`2026-11-04` → `2026-11-12` | 本轮文案 “New Version.”；未说明具体机制 | `work/raw/store_public/20261113.jsonl:29` |
| [Wild Water World / 疯狂水世界（益世界）／Google Play](https://play.google.com/store/apps/details?id=com.iyagames.flotshelter&hl=en&gl=US) | `version`：`null` → `1.4.4` | GP 文案为空；App Store 文案 “System optimization and bug fixes.” 未变 | `work/raw/store_public/20261113.jsonl:30` |
| [Wild Water World / 疯狂水世界（益世界）／App Store](https://apps.apple.com/us/app/id6780387121) | `version`：`1.2.4` → `1.2.5`；`updated_on`：`2026-11-02` → `2026-11-12` | GP 文案为空；App Store 文案 “System optimization and bug fixes.” 未变 | `work/raw/store_public/20261113.jsonl:31` |
| [Frontier War（江娱）／Google Play](https://play.google.com/store/apps/details?id=com.fynx.frontier.gp&hl=en&gl=US) | `updated_on`：`2026-11-06` → `2026-11-13` | 更新说明为空；仅记录日期变化 | `work/raw/store_public/20261113.jsonl:32` |
| [Last Human: Final Stand（江娱）／Google Play](https://play.google.com/store/apps/details?id=com.avenue.zombie.gp&hl=en&gl=US) | `version`：`null` → `2.50.16` | 仅补版本字段；更新说明、更新日期未变，不复用旧机制 | `work/raw/store_public/20261113.jsonl:34` |
| [Empire: Titans & Dragons（Goodgame）／Google Play](https://play.google.com/store/apps/details?id=com.goodgamestudios.empiretitansdragons&hl=en&gl=US) | `updated_on`：`2026-11-04` → `2026-11-11` | 更新说明为空；仅记录日期变化 | `work/raw/store_public/20261113.jsonl:41` |
| [Last Stronghold: Idle Survival／Google Play](https://play.google.com/store/apps/details?id=com.cww.laststronghold&hl=en&gl=US) | `version`：`null` → `1.11.0` | 仅补版本字段；更新说明、更新日期未变，不复用旧机制 | `work/raw/store_public/20261113.jsonl:42` |
| [Fight For America: Country War／Google Play](https://play.google.com/store/apps/details?id=com.Hitica.FightForAmerica&hl=en&gl=US) | `version`：`null` → `3.45.3` | 仅补版本字段；更新说明、更新日期未变，不复用旧机制 | `work/raw/store_public/20261113.jsonl:44` |
| [Tiles Survive!／Google Play](https://play.google.com/store/apps/details?id=com.funplus.ts.global&hl=en&gl=US) | `version`：`null` → `2.6.400` | 仅补版本字段；更新说明、更新日期未变，不复用旧机制 | `work/raw/store_public/20261113.jsonl:45` |

11-12 相对 11-11 的变化来自 `inputs/prior_reports/slg_intel_20261112_appendix.md`：

| 公司 / 产品 | 附录记录的变化 | 来源 |
|---|---|---|
| FUNFLY / [Last War](https://apps.apple.com/us/app/id6448786147) | GP 与 iOS 均 changed=true；修复联盟明星派对异常消失；iOS 1.0.369、更新时间原值 12h ago。 | 11-12 附录“事实” |
| 江娱清单归组 / [War Day](https://play.google.com/store/apps/details?id=com.ss.warday.gp&hl=en&gl=US) | GP changed=true；new version 1900 (1.0.10)；更新日原值 Nov 10, 2026。 | 11-12 附录“事实” |
| Omnilojo / [Last Z](https://apps.apple.com/us/app/id6503272652) | iOS changed=true；fixed bugs；1.250.732；更新时间原值 20h ago，GP 未变。 | 11-12 附录“事实” |
| Omnilojo / [Dark War](https://apps.apple.com/us/app/id6670441558) | iOS changed=true；修复与优化说明；1.250.671；更新时间原值 20h ago，GP 未变。 | 11-12 附录“事实” |
| 三七 / [Z Route](https://play.google.com/store/apps/details?id=com.zroute.global&hl=en&gl=US) | GP changed=true；更新日原值 Nov 10, 2026；更新说明为空。 | 11-12 附录“事实” |
| IGG 清单归组 / [Quarantine](https://play.google.com/store/apps/details?id=com.quarantinesporefall.android&hl=en&gl=US) | GP changed=true；更新日原值 Nov 10, 2026；更新说明为空。 | 11-12 附录“事实” |

相对时间原样保留，不转算发布时间。11-13 仅补字段的 Last Z、Evony、Dark War、Last Human、Last Stronghold、Fight For America 与 Tiles Survive! 没有被改写为真实升级。11-11 是基线，无“相对昨日变化”可据；所用具体功能原文见下一节。

### 原型候选与去重

产品策划待判“保留 / 待定 / 舍弃”，本轮未替其给出最终评级。日报 8 个视频对象只在周报中回指研究问题，不重复算新品。视频筛选与行动门槛见日报附录；Steam 7 个对象的商店元数据如下，发行日不替代预告发布时间。

| 对象 | 开发者 / 发行商原值 | 商店发行日原值 | Demo 元数据 | 待判问题 |
|---|---|---|---|---|
| [Mage of Corruption](https://store.steampowered.com/app/4823460/) | BD Interactive；BD Interactive | Nov 15, 2026 | 未列 Demo | 产品策划画放置战斗与升级选择的反馈流程，腐化规则另核。 |
| [Cycle of the First Dawn](https://store.steampowered.com/app/5408030/) | DoorWatchers；DoorWatchersStudios | Nov 14, 2026 | 未列 Demo | 产品策划列出轮回前后保留与重置项，再用纸面任务验证解释是否清楚。 |
| [Crossroad Chaos](https://store.steampowered.com/app/4947690/) | Blue Orca；Blue Orca | Nov 15, 2026 | 5256810 | 产品策划画交通灯调度与车辆等待的交互草图，检查错误反馈是否可读。 |
| [Sepulcra](https://store.steampowered.com/app/4144630/) | Quiddity Digital；Quiddity Digital | Nov 15, 2026 | 未列 Demo | 产品策划核对连招与盟友组合，筛出可压缩到单次决策的搭配。 |
| [MischkaSpace](https://store.steampowered.com/app/5523540/) | Clanwirtschaft.de / ElMichaJ；Clanwirtschaft.de | Nov 15, 2026 | 未列 Demo | 产品策划画回合经营与即时太空战斗之间的状态切换图。 |
| [The Kings Last Hand](https://store.steampowered.com/app/4684960/) | Skeleton Arm Studios；Skeleton Arm Studios | Nov 15, 2026 | 5154500 | 产品策划画卡牌选项与守城结果的对应表，先验证选择可读性。 |
| [BLOWHOLE](https://store.steampowered.com/app/5468610/) | ISEKAI Games；ISEKAI Games | Nov 15, 2026 | 未列 Demo | 创意策划画喷水清理前后对照，检查海豚题材与操作反馈是否一致。 |

上述 Demo 只表示 API 元数据存在条目，本轮没有安装或运行；所有 Steam 预告发布时间仍待验证。高下载方向只回指 #74–#80，Steam 既有候选只回指 #81–#83，其余既有 #54–#73 不展开；#67 不重复展开，#69 维持已剔除。去重依据：`inputs/already_listed_prototypes.txt` 与 `inputs/weekly_candidates_20261030.md`、`weekly_candidates_20261106.md`、`weekly_candidates_20261113.md`。既有编号可在[原型表](https://funplus.feishu.cn/sheets/ASXqstRTIh6YK2t2uuxcETLLnCE)定位；本轮未重新打开该登录态表。

## 引用原文

### 【事实】

本节“事实”指本包确有对应原文；商店说明与创作者说明均为来源自述。Jarvis 部分仅确认收到转述，产品事实、评级与数字仍待验证。所有外部数字保留来源原值，不换算、不重新估计。

| 对象 | 原文摘录 | 证据 |
|---|---|---|
| [Top Lords · 11-11 基线](https://play.google.com/store/apps/details?id=com.gamespark.topking.gp&hl=en&gl=US) | “Claiming Wagon rewards now collects rewards from all arrived Wagons at once.” | `inputs/prior_reports/slg_intel_20261111.md` |
| [Call of Dragons · 11-11 基线](https://play.google.com/store/apps/details?id=com.farlightgames.samo.gp&hl=en&gl=US) | “Wandering Souls: Collect Spirit Candles and exchange them for rewards!” | `inputs/prior_reports/slg_intel_20261111.md` |
| [Call of Dragons · 11-11 基线](https://play.google.com/store/apps/details?id=com.farlightgames.samo.gp&hl=en&gl=US) | “Guiding Light: Decorate the forest and enjoy limited-time Bundles!” | `inputs/prior_reports/slg_intel_20261111.md` |
| [Top Force · 11-11 基线](https://play.google.com/store/apps/details?id=com.project.idle.cd&hl=en&gl=US) | “Added automatic approval for "President Item" authorization requests.” | `inputs/prior_reports/slg_intel_20261111.md` |
| [Top Force · 11-11 基线](https://play.google.com/store/apps/details?id=com.project.idle.cd&hl=en&gl=US) | “added the option to share loot in chat channels.” | `inputs/prior_reports/slg_intel_20261111.md` |
| [Tiles Survive! · 自家基线](https://apps.apple.com/us/app/id6738109752) | “Although Utility Pets cannot join battle formations, their unique bonuses can help you raise and train your Pets more effectively!” | `inputs/prior_reports/slg_intel_20261111.md` |
| [GameRefinery MCP · 11-11 引用](https://www.youtube.com/watch?v=bQ0xLcxy5_8) | “Access GameRefinery insights through natural-language prompts” | `inputs/prior_reports/slg_intel_20261111.md` |
| [Top Lords · 11-13 新说明](https://play.google.com/store/apps/details?id=com.gamespark.topking.gp&hl=en&gl=US) | “Added Auto-Translate. You can turn it on or off in chat.” | `inputs/prior_reports/slg_intel_20261113_appendix.md` |
| [Top Force · 11-13 新说明](https://play.google.com/store/apps/details?id=com.project.idle.cd&hl=en&gl=US) | “Added local/server time switching for some events; scheduling automatically shows local time based on the selected server time.” | `inputs/prior_reports/slg_intel_20261113_appendix.md` |

11-13 的 Top Lords 还列出 `Retainer`、`Praise King`、`Merchant Ship`；Top Force 还列出 Joint Exercise 额外确认、同服 Covert Mission 掠夺提醒、Presidential Mail 字数上限增加，均见同日附录原文，不由名称外推收益。

今日入选视频逐条证据（时间、标题、关键句见日报附录）：

| 日报条目 | 链接 | 机器核验时间 | 核验结果 |
|---|---|---|---|
| 1 | [BALL x PIT](https://www.youtube.com/watch?v=qXcf1Mc2lsk) | 2026-11-16T06:23:01+08:00 | HTTP 200；playabilityStatus=OK；videoId、标题与 raw 一致；未登录 |
| 2 | [9 Kings](https://www.youtube.com/watch?v=NPoFTGtf7uo) | 2026-11-16T06:23:16+08:00 | HTTP 200；playabilityStatus=OK；videoId、标题与 raw 一致；未登录 |
| 3 | [King in the Mountain](https://www.youtube.com/watch?v=TKgmj13OwO4) | 2026-11-16T06:23:17+08:00 | HTTP 200；playabilityStatus=OK；videoId、标题与 raw 一致；未登录 |
| 4 | [All Army Attack](https://www.youtube.com/watch?v=f_f0r6O-_jg) | 2026-11-16T06:23:18+08:00 | HTTP 200；playabilityStatus=OK；videoId、标题与 raw 一致；未登录 |
| 5 | [Metalmercs](https://www.youtube.com/watch?v=5iLjGiOdTcA) | 2026-11-16T06:23:19+08:00 | HTTP 200；playabilityStatus=OK；videoId、标题与 raw 一致；未登录 |
| 6 | [Ironholm: Reign of the Isles](https://www.youtube.com/watch?v=V1u-EatWLCI) | 2026-11-16T06:23:20+08:00 | HTTP 200；playabilityStatus=OK；videoId、标题与 raw 一致；未登录 |
| 7 | [Crownfront](https://www.youtube.com/watch?v=_u7XLj7jxuA) | 2026-11-16T06:23:21+08:00 | HTTP 200；playabilityStatus=OK；videoId、标题与 raw 一致；未登录 |
| 8 | [Leaf Blower Co.](https://www.youtube.com/watch?v=cRdvxy4rDNo) | 2026-11-16T06:23:23+08:00 | HTTP 200；playabilityStatus=OK；videoId、标题与 raw 一致；未登录 |

今日 Steam 商店原文：

| 对象 | 原文简介 | raw 证据 |
|---|---|---|
| [Mage of Corruption](https://store.steampowered.com/app/4823460/) | “Fight. Upgrade. Corrupt. Become overwhelmingly powerful. Will you bend under the assault... or become the ultimate force of evil? No Microtransactions, No P2W, just pure idle fun.” | `work/raw/steam_public/20261116/app_4823460.json` |
| [Cycle of the First Dawn](https://store.steampowered.com/app/5408030/) | “A slow, story-rich xianxia idle RPG about cultivation, discovery, and reincarnation. Work, train, explore, and uncover new systems across repeated lives. Progress carries forward, the world changes, and each journey reveals more than the last.” | `work/raw/steam_public/20261116/app_5408030.json` |
| [Crossroad Chaos](https://store.steampowered.com/app/4947690/) | “Take control of this chaotic intersection in this fast-paced traffic management game. Manage traffic lights, impatient drivers, and increasingly chaotic intersections to get everyone through safely.” | `work/raw/steam_public/20261116/app_4947690.json` |
| [Sepulcra](https://store.steampowered.com/app/4144630/) | “Sepulcra is a unique combo-based dungeon crawler roguelike. Befriend unlikely allies and discover powerful combos to escape the Spiral. With a gorgeous, hand-drawn 2D look, explore this world of lost souls.” | `work/raw/steam_public/20261116/app_4144630.json` |
| [MischkaSpace](https://store.steampowered.com/app/5523540/) | “Lead your species from the Atomic Age to Transcendence: explore a random galaxy, colonize worlds, design ships, forge alliances and command real-time space battles – a turn-based 4X space strategy game.” | `work/raw/steam_public/20261116/app_5523540.json` |
| [The Kings Last Hand](https://store.steampowered.com/app/4684960/) | “The Kingdom is under siege. Gather powerful cards, and build unique defensive strategies to withstand increasingly deadly enemy assaults. Each defeat teaches a lesson. Each victory unlocks new possibilities.” | `work/raw/steam_public/20261116/app_4684960.json` |
| [BLOWHOLE](https://store.steampowered.com/app/5468610/) | “You're a dolphin. Your job: make everything sparkle by spitting high-pressure water. 1–6 players, seagulls with a grudge, crazy modifiers and absolutely zero professionalism.” | `work/raw/steam_public/20261116/app_5468610.json` |

**Jarvis 飞书梳理转述，UX 未核实原文与评级。** 来源统一为 `inputs/jarvis_fyi_20261113.md`；下表保留转述原句，公开产品链接沿用收件的 11-13 核对结果，本阶段未再次联网核验。这些链接不代替飞书原文，主体名称不一致不能用商店信息回写或修正飞书结论。

| 转述主体 → 产品 | 转述原文（未核实） | 收件记录的商店开发者 | 边界 |
|---|---|---|---|
| Youkia / 游卡 → [Lands of Cartel](https://play.google.com/store/apps/details?id=com.game.landsofcartel) | 卡特尔题材 DW-like；放置「种植→加工→出售」循环接城建和 SLG；5v5 放置 RPG 战斗；约 25 分钟解锁大地图、无自由行军；该群 UX 评级中。 | QI KAI GAMES LIMITED | 本周收件；主体关系待验证 |
| 成都乐梦星游 → [Barren Survival: Oasis Ark](https://play.google.com/store/apps/details?id=com.dreamstar.bs.gp) | 沙漠废土；入口为武装车包装的摇杆 RPG，接 WOS-like 城建和绕城关卡，暂未接 SLG 大地图；评级低。 | Dreamstar Interactive Entertainment | 本周收件；主体关系待验证；不与 Oasis Survival 混用 |
| 途游 → [The War for Survival](https://play.google.com/store/apps/details?id=com.thewar.global) | 写实末日 LZ-like，已 SL；周下载约 8 万、周流水约 $4 万（Jarvis 转述，**未核**）；买量用旋转门、打柱子跑酷；评级中。 | Cosmos game Limited | 本周收件；主体关系与下载/流水数字待验证 |
| 111% → [Pentaforge](https://play.google.com/store/apps/details?id=com.supermagic.aos.fivepdefense) | 111% 新测；奇幻五人合作塔防，近 Lucky Defense；随机召唤武器环绕攻击。对应孵化射击塔防。 | Supermagic | 11/5–11/10 历史收件；主体关系待验证，预告链接待补 |
| 三七 → [Farm Rise: Survival](https://play.google.com/store/apps/details?id=com.frsslg.global) | 三七；丧尸 + 农场摇杆经营入口 → 地块探索卡牌 RPG → LW-like 大地图。 | xh&puzzle | 11/5–11/10 历史收件；主体关系待验证 |
| 三七 → [Ant Survival: Merge Empire](https://play.google.com/store/apps/details?id=com.antsurvival.us.and) | 三七；订单二合包装成蚁后升级，约 50 分钟引入大地图。 | HarmoPlay | 11/5–11/10 历史收件；主体关系待验证，预告链接待补 |
| 壳木 → [Castaway Clash](https://play.google.com/store/apps/details?id=com.game.island) | 壳木；海面捡资源 + Township 订单；框架画风照搬《疯狂水世界》；首测。 | Era Evolutions Co Limited | 11/5–11/10 历史收件；主体关系待验证，预告链接待补 |

测试期素材的历史收件原句（11/5–11/10，不当本周新上线）：

- [Ugga Bugga](https://play.google.com/store/apps/details?id=com.tribe.and)：转述原文“神蛋三选一孵化。”
- [Survival War](https://play.google.com/store/apps/details?id=com.TXStudio.global)：转述原文“搜刮 + 守庇护所。”
- [Last Throne](https://play.google.com/store/apps/details?id=com.wargame.lastking.gp)：转述原文“复国叙事、多画幅铺量。”

上述 Survival War 的商店开发者 Qika Games，是否就是飞书所报测试期素材产品仍待验证；Last Throne 的商店开发者 Tuyoo Games (HK) Limited，不能与 The War for Survival 或 Survival War 混淆。Ugga Bugga 的商店开发者 Zikoapps；这几项预告链接均待补。既有 **#67** 仅回指编号，商店主体与原记主体关系保持待验证，不重复展开。

内部参考“造个英雄”：转述原文“杨刚在「无限进步」群发了抖音「造个英雄」40 秒视频，认为这种表达更好理解。” **链接待补**；不编公开地址，不计原型数量。

[Sensor Tower 韩国市场报告](https://sensortower.com/blog/state-of-gaming-in-korea-2026-report) 的原句：“This divergence signals a shift away from acquisition-led growth toward retention, re-engagement, LiveOps, and more effective monetization.” 证据：`work/raw/sensortower_public/20261116/article_0.html`；发布时间原值 `2026-11-12T09:00:00+08:00`。发布方注明下载与内购收入为模型估算；本报告不转抄其中数值为真实业绩。其余公开文章只留 raw：非游戏 IAP 榜单、月度游戏榜单、跨平台附加消费指标，没有据此生成 AI 工具或高下载新原型。

### 【假设】

- 趋势一是基于视频说明和经营链条的研究判断：轻操作收益若能回到建设，可能让成长目的更易解释；由产品策划先核规则，再走查纸面流程。
- 趋势二由 Top Lords、Top Force 的具体说明提出：翻译开关、操作确认与时间切换可能降低理解或误操作成本；由 UX 对照当前方案完成相同任务走查，不先报改善数字。
- 趋势三只概括本批 Jarvis 样本中的包装差异：经营、载具动作、跑酷买量可形成不同入口；评级与后端效果未核，先做包体和主体对单，再体验承接。
- 四课题建议均为候选路由；K1 攻防布局、K2 战斗收益接建设、NEO 任务报酬接整备、孵化经营入口需与当前产品能力核对。没有新实验或放量结论。

### 【待验证】

- Jarvis 飞书原文、评级、下载/流水、分钟数、买量手法以及所有主体关系；“约 25 分钟”“约 50 分钟”“周下载约 8 万”“周流水约 $4 万”等只保留收件原值，不视作实测。
- 已提供实玩链接的 Jarvis 产品仅沿用 11-13 核对记录，本阶段没有计入新视频；无链接的预告仍待补。
- 商店新增文案在实际客户端的入口、解锁条件和行为是否一致；版本字段补齐是否只是可见性变化，不能倒推产品发布。
- 新原型的实际机制、前期与长期承接、留存、付费和可对齐的成熟收入队列；缺少失败对照与独立交叉验证，不能称为胜出方向。
- GameRefinery MCP 未连接、未查询，权限、费用、回链粒度、覆盖面和输出准确性待验证；本周只保留这一条 AI 工具。
- 本轮飞书群未接入；飞书周报/双周报/新品监控原文链接待补，不用公开商店链接冒充飞书原文链接。

## 抓取统计

历史统计直接引自已交报告；不将跨日重复商店快照累加为新增产品或市场样本。

| 日期 | 商店采集原值 | 创作者采集原值 | 引用载体 |
|---|---|---|---|
| 11-11 | 47 | 34 | `inputs/prior_reports/slg_intel_20261111.md`，基线 |
| 11-12 | 45 | 0 | `inputs/prior_reports/slg_intel_20261112_appendix.md` |
| 11-13 | 46 | 8 | `inputs/prior_reports/slg_intel_20261113_appendix.md` |

今日逐源统计如下；“入报/拒收”指日报筛选，以便与日报附录逐条对账。周报另外采用商店差分、Steam 候选和韩国市场背景，不改变其日报去向；Jarvis 收件为只读输入，不计今日新抓。

采集数直接取本轮 `work/fetch_summary.md` 及各源 `20261116.status.json` 的 count，并与 JSONL 非空行数核对；入报数按日报主引用原始记录计，拒收数为未过硬筛/行动门槛或仅宜周报的记录，附录储备与同对象并入另列。评分、记录计数、入选数为本地编辑判断或计算，不是外部业务指标。

| 源 | 采集数 | 入报数 | 拒收数 | 状态或去向 |
|---|---|---|---|---|
| video_prototype | 30 | 8 | 7 | 附录储备 8；同对象并入 7；采集状态部分成功，RSS 覆盖缺口见下一节 |
| creator_play | 0 | 0 | 0 | 未形成新结构化记录；公开 X、Bilibili、Reddit 的具体缺口见下一节 |
| store_public | 29 | 0 | 29 | 日报拒收；其中相对 11-13 变化 7 款转周报，其余作比较基线；iOS 未采成功 |
| steam_public | 7 | 0 | 0 | 留周报候选 7；页面及播放器元数据已抓，预告时间未核实 |
| sensortower_public | 4 | 0 | 4 | 日报拒收；韩国市场文章作周报背景，其余不作灵感或新原型 |
| ad_library_public | 0 | 0 | 0 | Google 落地页可开、检索未完成；Meta / TikTok 检索缺口 |
| x_public | 0 | 0 | 0 | 未采：账号清单待补 |
| industry_news | 0 | 0 | 0 | 未采：RSS 列表待补 |
| feishu_internal | 0 | 0 | 0 | 未采：飞书群未接入；只引已有 Jarvis 收件 |
| datalens_creative | 0 | 0 | 0 | 未采：登录态源 |
| sensortower_adclaw | 0 | 0 | 0 | 未采：登录态源 |
| xiaohongshu | 0 | 0 | 0 | 未采：登录态源 |
| agg | 0 | 0 | 0 | 未采：登录态源 |
| ux_insights | 0 | 0 | 0 | 未采：登录态源 |
| own_perf | 0 | 0 | 0 | 未采：登录态源 |
| steam_next_fest | 0 | 0 | 0 | 未采：仅活动预告页，开展前不作 Demo 日常源 |
| meta_ad_library | 0 | 0 | 0 | 未采：维持检索缺口 |
| tiktok_ad_library | 0 | 0 | 0 | 未采：维持检索缺口 |

本地合计：采集 70、日报主引 8、拒收日报 40、附录/周报储备 15、同对象并入 7，合计关系为 `70 = 8 + 40 + 15 + 7`。拒收日报不等于删除来源或否定周报价值。

阶段 A 视频原型候选数 29（`work/fetch_summary.md` 原值），另有行业背景会谈 1 条不计；按对象聚簇后为媒体候选 22 个（尚未扣除本轮 reject 与行动门槛淘汰），日报入选视频原型 8 个，均有本阶段公开观看页核验。Steam 与商店旧预告未计入新视频数量；没有用 X 文字、行业背景或赛事补足数量。

视频新内容窗口沿用 raw：严格晚于 `2026-11-13T07:24:00+08:00`，不晚于阶段 A 抓取时间；日常源近 90 天阈值为 `2026-08-18`。窗口与数量是抓取口径，不证明市场完整覆盖。

## 未采到的源与缺口

依据 `work/raw/*/20261116.status.json`、对应 `.error`、`inputs/video_sources_v1.md` 与 `inputs/jarvis_fyi_20261113.md`；下表只记录访问与覆盖状态，不评价未采内容。

| 源或对象 | 状态与原因 |
|---|---|
| github | 停用，未采；历史抓取内容也不纳入本轮条目。 |
| TapTap 安卓预约榜 | creators_disabled，停用，未采。 |
| Apk Gaming | creators_disabled，停用，未采。 |
| Deconstructor of Fun | creators_disabled，停用，未采；不计视频原型。 |
| Kingshot 视频频道 | RSS feed 为空；未取得视频条目，维持缺口。 |
| IGN | RSS 仅最近 15 条，最早条仍晚于窗口起点；周末较早内容覆盖不完整。 |
| GameTrailers | RSS 仅最近 15 条，最早条仍晚于窗口起点；周末较早内容覆盖不完整。 |
| 试玩广告 / SLG 买量素材合集频道 | 尚未核到可用主体；不编频道或链接。 |
| Century Games 公司频道 | 清单未核到可用公司主体；不采用同名占用频道。 |
| First Fun / 37GAMES / IGG / Evony / Last Z / War Day / Lordrush / Goodgame Studios 视频频道 | 清单未核到可用官方主体，维持缺口。 |
| CrazyLabs / Habby / Lion Studios 视频频道 | 未核到可用官方主体，维持缺口。 |
| Pocket Gamer 实玩频道 | 清单仍缺可用实玩向主体；行业会谈频道不能替代。 |
| TouchArcade / Homa / Voodoo / Lilith 公司 / Kwalee / FunPlus 公司 / Supersonic / Whiteout Survival 视频频道 | 已核 RSS 最近时间，但属于防重复、非日更来源；没有当作当日新视频供给。 |
| Age of Apes / Puzzles & Survival / Miniclip 视频频道 | 本轮最近更新早于近 90 天阈值，未作日常新片源；前两者不标已证实官方。 |
| creator_play · Reddit r/iosgaming | 未采：清单公开接口需 OAuth/换出口；本轮未登录。 |
| creator_play · Reddit r/AndroidGaming | 未采：清单公开接口需 OAuth/换出口；本轮未登录。 |
| creator_play · Pocket Gamer / X | 公开页未取得可核实发布时间和视频的帖子，未采成条目。 |
| creator_play · TouchArcade / X | 公开页未取得可核实发布时间和视频的帖子，未采成条目。 |
| creator_play · mobilegamer.biz / X | 公开页未取得可核实发布时间和视频的帖子，未采成条目。 |
| creator_play · Sensor Tower / X | 公开页未取得可核实发布时间和视频的帖子，未采成条目。 |
| creator_play · GameRefinery / X | 公开页未取得可核实发布时间和视频的帖子，未采成条目。 |
| Bilibili · SLG军师玖月 | 未采：公开接口 HTTP 412，未使用 Cookie。 |
| Bilibili · SLG伯约 | 未采：公开接口 code=-799，请求过于频繁，未使用 Cookie。 |
| store_public · App Store | 未采成功：首个公开请求 HTTP 429 后停止该域；未将历史 iOS 数据当今日抓取。 |
| store_public · Total Battle / Google Play | 未采：输入 GP 链接与包名待补。 |
| store_public · Puzzles & Survival / Google Play | 未采：输入 GP 链接与包名待补。 |
| steam_public 视频时间 | 页面与播放器元数据已抓；视频发布时间未公开，不能确认是窗口内新片。 |
| Steam Next Fest | 未采：目前只有 2027-02 预告页，开展前不当日常 Demo 列表。 |
| Google Ads Transparency | 落地页可开，检索未完成；未采到可引用广告条目。 |
| Meta Ad Library | 未采：检索缺口持续；没有写成已能抓。 |
| TikTok 广告库 | 未采：检索结果未读到；没有写成已能抓。 |
| x_public | 未采：独立账号清单待补。 |
| industry_news | 未采：RSS 列表待补。 |
| feishu_internal | 未采；飞书群未接入。周报只引用已提供的 Jarvis 转述。 |
| Datalens / datalens_creative | 未采：登录态源。 |
| adclaw Sensor Tower / sensortower_adclaw | 未采：登录态源。 |
| 小红书 / xiaohongshu | 未采：登录态源。 |
| AGG / agg | 未采：登录态源。 |
| UX Insights / ux_insights | 未采：登录态源；Jarvis 收件也说明 UX 站新内容未读，不能判断有无更新。 |
| own_perf | 未采：登录态源。 |
| 飞书周报 / KOA 双周报 / 新品监控 / 回本周报原文 | 原文链接未随包提供，链接待补；不重抓、不伪造直达链接。 |
| 造个英雄 | 链接待补；只保留收件中的内部参考状态，不算视频原型。 |

## 用到的 UX 理论清单条目

实际用到编号：1、4、8、9、11、13、14、15、16；6、10、12 已检查适用性与证据边界，其余未用原因如下。

| 编号 | 条目 | 使用情况与原因 |
|---|---|---|
| 1 | 用户任务理论 | 已用作设计假设：优先核对玩家首轮动作和得到的结果；尚未做玩家访谈。 |
| 2 | 玩家类型 | 未用；没有玩家行为样本，不推定 Bartle 类型。 |
| 3 | 动机模型 | 未用；没有问卷或行为证据，不给动机赋权。 |
| 4 | MDA | 已用作拆解假设：将招募、采集、加工等机制与拟议可见反馈分开，未证明体验效果。 |
| 5 | 核心循环拆解 | 未完整使用；只画候选因果链，缺少实际时长、日循环与付费点，不编完整循环。 |
| 6 | 下载估算有偏差 | 已检查；Jarvis 下载、流水按转述原值引用并标未核，Sensor Tower 只作估算报告背景，不改写成真实业绩。 |
| 7 | 评论数代理 | 未用；没有用评论量换算销量。 |
| 8 | 买量与自然量区分 | 已用作边界；没有同期投放证据，不认定自然爆款或素材胜出。 |
| 9 | 三角验证 | 已用作限制；9 Kings 有不同创作者材料，仍不足以证明机制收益；同预告转发和同商店自述不当独立效果验证。 |
| 10 | 先产品后素材 | 已检查；按本轮 v1.1 先收灵感，未验证产品留存或量级，因此只提出草图研究，不宣布可放量。 |
| 11 | 事实 / 假设 / 待验证 | 已用；原文事实、改编假设、核验缺口分栏；转述与 UX 已验证事实分开。 |
| 12 | 幸存者偏差 | 已检查；没有同类失败对照，不由创作者推荐、下载标题或单条预告推断成功率。 |
| 13 | 样本偏差 | 已用；公开频道、商店自述及转述非完整市场样本；Crownfront 明示赞助。 |
| 14 | 时间窗口 | 已用；新视频窗口与近 90 天源条件独立，商店按同平台、同地区基线比较，旧收件和补齐字段不冒充新增。 |
| 15 | 实机体验优先 | 已用作边界；未亲玩或逐帧审片，观看页可打开不等于玩法、时长或效果已证实。 |
| 16 | 可执行结论 | 已用；入选项给负责人和具体草图/走查任务，写不出用法的候选降 C。 |

## 配置版本

对 `inputs` 下原始字节用 Python `hashlib.sha256` 实算；以下全长小写 SHA256 均与 `BRIEF.md` 对应值一致。生效配置为 filter_rules.yaml version 0.2、sources.yaml version 0.4；版式中的旧配置引用不替代本轮 BRIEF。

| 文件 | 实际版本 | SHA256 |
|---|---|---|
| `inputs/filter_rules.yaml` | 0.2 | `9280490b54f3200cddb0622ee3f7f224ed8ae03fadf66199a53e016f114fd4da` |
| `inputs/sources.yaml` | 0.4 | `a11456c217cf618da96340d31d043fa99b4cb5d9efc83b2a4f9239b058806b09` |
| `inputs/video_sources_v1.md` | v1 | `90ca42796139e86b9f5056e9bb5a5a1ea468b62799794a8bbf3af6d1417f41b0` |
| `inputs/video_sources_scan_rules_v1.md` | v1 | `d27dc1f89cb6367827043f5158e038ccd2e0125974951c70aff476620252d58c` |
| `inputs/FORMAT_v3.md` | v3 | `65d05f3329dc1f7658954b362a02b3b16328ff47b29e426ef292e1a6800c5731` |
| `inputs/POSITIONING_v1.1.md` | v1.1 | `f19317bae8253bb3a85a686ddca79e2af65334447a8d58e643155f37f6b63013` |
| `inputs/jarvis_fyi_20261113.md` | 2026-11-13 收件 | `d1fe124126938d166a66b5fbf657ff0528ddcc6fb6a59d2c572e0eba263bd101` |
| `inputs/UX_theory_checklist.md` | v1 | `8111783d967ea742c1b66360eed760356e4394ec735c0f56bb100141acd58866` |
| `inputs/RULES_AGENTS_S6.md` | 本包 §6 快照（无独立版本号） | `dff825e548f7700cca7e81538afc3ee38fd7f2ed8645bcefd5d0fabd249e955b` |

本阶段生成时间：`2026-11-16T06:39:49+08:00`（执行机器时间）；hop=1，未转派。仅按指定输入与已抓 raw 成稿；外部轻量访问仅核验已存在的入选视频链接，未登录、未抓新候选、未下载视频、未发消息或上传。

