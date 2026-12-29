# SLG_INTEL 日报附录 · 2026-12-09

## 五维分数与分级

评分按 filter_rules.yaml v0.2：D1 有启发、D2 能拿来做、D3 有可看视频或试玩、D4 贴近课题、D5 海外语境，各 0–2。写得出「我们能怎么用」且 D3=2 才进正文。同对象 7 天内合并：quill18《Blue Prince》Day 3、Day 4 在 12-07 已按解谜、说明只写和同伴一起玩、没有核到放置、经营、策略或生存证据拒收；quill18《Peasant Powered Portugal》Ep 27 为长线续集，说明仍是频道套话。

| 对象 | 源 | D1–D5 与合计 | 级 | 是否进正文 | 是否视频原型 |
|---|---|---|---|---|---|
| The King is Watching: Crowns of Legends | video_prototype / Wanderbots | 2+2+2+2+2=10 | S | 是（条1） | 是 |
| Ant Colony: Wild Forest（Nookrium 2027 策略盘点 7:41） | video_prototype / Nookrium | 2+2+2+2+2=10 | S | 是（条2） | 是（合集中的一段；Steam 商店页另有预告） |
| HARMA | video_prototype / Retromation | 1+2+2+1+2=8 | A | 是（条3） | 是 |
| Warpath Patch 15.0 Preview | video_prototype / Warpath | — | C | 否（说明以圣诞活动、基地皮肤、兑换码为主；新军官与新战术只列名称，写不出可复用的可见循环） | 是 |
| Warpath RED CROCODILE 军官教程短片 | video_prototype / Warpath | — | C | 否（RSS 说明为空；12-07 已拒收同类军官教程短片） | 是 |
| Rise of Kingdoms 时装预览 | video_prototype / Rise of Kingdoms | — | C | 否（指挥官时装与回归活动，不是玩法原型） | 是 |
| quill18 Peasant Powered Portugal Ep 27 | video_prototype / quill18 | — | C | 否（系列续集，说明仍是频道套话） | 是 |
| quill18 Blue Prince Day 3、Day 4 | video_prototype / quill18 | — | C | 否（12-07 已拒收：解谜，无放置、经营、策略或生存证据） | 是 |
| GameTrailers VR 展示会等其余条目 | video_prototype / GameTrailers | — | C | 否（恐怖、竞速、军事模拟、撤离射击、动作角色扮演，没有放置、经营、策略或生存的可写循环） | 否 |
| IGN / GameSpot / PC Gamer 窗口内条目 | video_prototype / 综合频道 | — | C | 否（电影、GTA、动作角色扮演或新闻短片，不拿来凑数） | 否 |
| PocketGamerbiz 主题演讲 | video_prototype / PocketGamerbiz | — | C | 否（只作背景，不拿来凑视频原型条数） | 否 |
| 监测清单纯商店变更 | store_public | — | C | 否（按规则攒入周报） | 否 |

## 抓取统计

阶段 A 在 box 上用既有管理脚本完成（EXIT_fetch PASS，session slg20261209_fetch，2026-12-09T07:06:17+08:00）。标准条目 60，视频主源保留 16 条窗口内新视频，视频原型候选 15 条（PocketGamerbiz 1 条只作背景），GP 相对 12-08 同平台基线标记 changed 15 款。抓取按 codex-dispatch skill「能用现成脚本完成的，不另开模型会话」走 box 脚本，与 11-20 至 12-08 回退路径相同；成稿由 UX 在 box 按 FORMAT_v3 完成，不伪称 Codex EXIT_write。父端抽查：EXIT 中 7 项证据 SHA 与文件实算一致；正文 3 条 YouTube 链接阶段 B 再核 oEmbed 均为 HTTP 200，标题与阶段 A 一致。

视频原型候选 15、正文入选 3（均为可参考视频原型）。

| 源 | 采集数 | 入报数 | 拒收或未用 | 状态或失败原因 |
|---|---:|---:|---|---|
| video_prototype | 16 | 3 | 系列续集、解谜续集、时装、补丁预览、VR 展示会、综合频道无独立循环、PocketGamerbiz 背景，见上表 | 部分成功；Deconstructor of Fun 停用不抓；Kingshot RSS 为空；25 个日常源完成扫描，8 个频道仅防重复 |
| creator_play | 0 | 0 | — | 缺口或未采（停用源 + 公开页未取得可靠时间与可验视频；Bilibili HTTP 412；Reddit 404/429） |
| store_public | 44 | 0（纯变更进周报） | 见下节商店说明 | 部分成功；Total Battle、Puzzles & Survival GP 包名待补；Age of Apes iOS 连接中断；Top Force GP 超时；Rush of Kings GP HTTP 404 |
| steam_public | 0 | 0 | 阶段 A 未核到可独立入库的窗口内新视频 | 阶段 A 对 2483700、2753900、3529930、3519480、4043740 的 Steam 公开页返回 502/500。阶段 B 另读 Crowns of Legends（5603320）、The King is Watching（2753900）、Ant Colony（1238190）、HARMA（2483700）的公开 appdetails，均 HTTP 200 |
| sensortower_public | 0 | 0 | — | 公开博客未核到窗口内可观看的素材或试玩案例，标缺口。源状态原文写「周五不采周报榜单数字」，今日是周三，该句是脚本残留，不以它作结论 |
| ad_library_public | 0 | 0 | — | Google Ads Transparency 公开访问失败（HTTP 429），检索未完成，标缺口；Meta / TikTok 维持缺口 |
| x_public | 0 | 0 | — | 账号清单待补 |
| industry_news | 0 | 0 | — | RSS 列表待补 |
| github | 0 | 0 | — | 停用不抓 |
| feishu_internal | 0 | 0 | — | 不重抓；飞书群未接入；inbox 最新为 jarvis_fyi_20261203.md，其后无新转条目 |
| 登录态源（datalens_creative、sensortower、xiaohongshu、agg、ux_insights、own_perf） | 0 | 0 | — | 未采 |
| steam_next_fest | 0 | 0 | — | 开展前不当日常源（仅有 2027-02 预告页） |

## 未采到的源

- Kingshot：RSS feed 为空，最近视频未核到。
- 试玩广告合集频道仍缺；Google Ads Transparency 本轮 HTTP 429，检索未完成，标缺口。
- Meta Ad Library、TikTok 广告库：维持缺口，不写成已能抓。
- creator_play 的公开页未取得含可靠发布时间与可验视频的帖子；Bilibili HTTP 412；Reddit r/iosgaming HTTP 404、r/AndroidGaming HTTP 429。
- x_public 账号清单待补；industry_news RSS 列表待补。
- 登录态源（Datalens、adclaw Sensor Tower、小红书、AGG、UX Insights、own_perf）未采。
- Steam Next Fest：开展前不当日常源（仅有 2027-02 预告页）。
- 脚本汇总仍写 Age of Apes、Puzzles & Survival、Miniclip「最近一条早于 2026-08-26」；本轮日常扫描判定线已改为 2026-09-10T00:00:00+08:00，不以该旧日期作结论。Last War、Age of Apes、Puzzles & Survival 的官方身份不作已证实表述。

商店相对 12-08 同平台 GP 基线标记 changed 15 款（只供周报，不进日报正文）。脚本汇总开头写「相对 12-07」，商店表头写「12-07」；基线文件是 run_20261208 的 store jsonl，附录按 12-08 基线表述。其中 10 款只有 updated_on 比基线早一天、版本号未变或缺失，待验证是否为日期展示差异，不写成已证实更新：Whiteout Survival、Call of Dragons、Evony、Lordrush（点点）、Wild Water World / 疯狂水世界（益世界）、Sheriff Wars（Tap4fun）、Quarantine: Sporefall（IGG）、Empire: Titans & Dragons（Goodgame）、Fight For America: Country War、Tiles Survive!。版本号有前进的 5 款：Last Z: Survival Shooter 的 version 由 1.250.734 变为 1.250.735；Dark War: Survival 的 version 由 1.250.673 变为 1.250.674，但其 updated_on 由 2026-12-05 变为 2026-12-04；Z Route: Redemption（三七）的 version 由 1.45.01 变为 1.45.05，其 updated_on 由 2026-12-03 变为 2026-12-02；Last Human: Final Stand（江娱）的 version 由 2.50.20 变为 2.50.21，updated_on 由 2026-12-03 变为 2026-12-07；Last Stronghold: Idle Survival 的 version 由 1.11.0 变为 1.11.3，updated_on 由 2026-11-25 变为 2026-12-08。iOS 日期回退命中 0 款。

## 用到的 UX 理论清单条目

用到：(4) 用机制说明对应何种可见体验；(9) 正文各条已用频道说明加已读的 Steam 公开 appdetails 作第二来源，仍不是完整三角验证；(11) 事实、假设、待验证分开；(14) 统一用 12-08 07:09 之后至今日的窗口，并沿用 12-08 商店基线；(16) 每条正文都写出可交给谁的下一步。

未用原因：本交件是灵感日报，不是单款深拆或销量估计。(1)(2)(3)(5) 需要实机和玩家任务深拆；(6)(7)(8) 未采用新的下载或评论估数；(10) 不把未跑通产品的预告当素材方案；(12) 未另列失败对照样本；(13) 未使用评论区样本；(15) 未实机前 30 分钟，正文已写「画面是否足够清楚，仍待看片确认」。

## 原文摘录

事实 / 假设 / 待验证分开。数字只抄来源原值。阶段 B 再核 YouTube oEmbed 均为 HTTP 200。

- The King is Watching: Crowns of Legends
  - 【事实】Wanderbots 标题为 Building An Unbreakable Kingdom Out Of... MUSHROOMS?! - The King Is Watching: Legends；RSS 说明给出 Steam 页 https://store.steampowered.com/app/2753900/The_King_is_Watching/ ，并写 The King is Watching is a roguelite kingdom builder. Rule by the power of your royal gaze! 链接 https://www.youtube.com/watch?v=tQuOUxE0UiA ，oEmbed HTTP 200（阶段 B 再核，sha256 145437b010a215c3c58a650f6cbc5c996df6d4eb76e3c0de5ae2a8f3c57cfbc5），RSS 显示观看次数 4497，发布时间 2026-12-09T02:23:59+08:00。阶段 B 检索 Steam 公开 storesearch 命中 5603320 The King is Watching: Crowns of Legends，读取 appdetails（sha256 d81f1a3e46529dbd8bd50c368c13dc77262a86e08a9fa860c0eab2865f11e81b）：type 为 dlc，fullgame 为 2753900 The King is Watching，developers 为 Hypnohead，release_date 为 Dec 9, 2026，coming_soon 为 true；short_description 为 Play as Qin Shi Huang, the Dark Lord, and Mycelius the Mushroom King, three legendary rulers with radically different playstyles. Forge elite armies through alchemy, conquer through fear and corruption, or overwhelm your enemies with mushroom towers and reborn warriors.；蘑菇王一段写 Summon eight types of mushroom towers and turn your kingdom into a fungal fortress! 以及 Protect your troops within mycelium zones, where fallen soldiers rise again as mushroom warriors.；genres 为 Indie、Strategy。
  - 【假设】实玩能看清蘑菇塔出现和倒下士兵变成蘑菇战士。
  - 【待验证】频道标题只写 Legends，DLC 商店名为 Crowns of Legends，二者按名称检索对应，片中是否以蘑菇王为主仍待看片；画面是否足够清楚；DLC 发售时间以 Steam 当时状态为准。

- Ant Colony: Wild Forest
  - 【事实】Nookrium 标题为 From Ancient Tribes to Galactic Empires - New Strategy Games of 2027；RSS 说明时间轴写 7:41 Ant Colony https://store.steampowered.com/app/1238190/Ant_Colony_Wild_Forest/ 。链接 https://www.youtube.com/watch?v=djhb3ePclmk ，oEmbed HTTP 200（阶段 B 再核，sha256 a0a499358fe782d47dd566cac70e21f2ab6d1ba3d21c61d2fa46176a433293dd），RSS 显示观看次数 9408，发布时间 2026-12-08T22:02:27+08:00。阶段 B 读取 Steam 公开 appdetails（sha256 f69e98cc43076943798116e5ba2c50984a9a2f7aa8e6bd3fbfc0b05b8fec93c7）及商店页（HTTP 200，sha256 1e596249af53f2a8c4e1e311cd500bbd3ce431a482fe64b0ed73f21fb053d424）：name 为 Ant Colony: Wild Forest，developers 为 Pixel Cells，publishers 为 Polden Publishing，release_date 为 Jan 22, 2027，coming_soon 为 true；short_description 为 Build and automate your own ant colony – a nest that runs itself!；介绍写 set priorities, build the infrastructure and pick your castes, then watch hundreds of autonomous workers carry out your plan. 以及 Seekers fan out across the forest to find food, and loaders haul it home along steady supply lines.；genres 为 Action、Casual、Indie、Simulation、Strategy。商店预告名为 Trailer_Demo_1920x1080_EN，托管在 Steam 视频地址，未下载。
  - 【假设】盘点片 7:41 一段和商店预告能看清蚁群自动运转和补给线。
  - 【待验证】合集里这一段的时长和画面是否足够清楚；发售时间以 Steam 当时状态为准。

- HARMA
  - 【事实】Retromation 标题为 Fresh New Roguelike Deckbuilder | HARMA；RSS 说明给出 Steam 页 https://store.steampowered.com/app/2483700/HARMA/ ，并写 The Let's Try series is a way to preview / review games in order to get my first impressions through the first moments of gameplay. 链接 https://www.youtube.com/watch?v=KKR1XqLKASc ，oEmbed HTTP 200（阶段 B 再核，sha256 d277625eb533098ed1b995be0e2bcb0d77407a60e002a1a99c8a6ab8a2274eec），RSS 显示观看次数 12697，发布时间 2026-12-09T00:00:33+08:00。阶段 B 读取 Steam 公开 appdetails（sha256 4e1eeea5621edd335ae0d6b25eaa66f44ae693d569840d5ee676d1090f3f3ee2）：developers 为 IndirectShine，publishers 为 Astrolabe Games，release_date 为 Nov 16, 2026，coming_soon 为 false；short_description 为 HARMA is a retro dark fantasy roguelike deckbuilding game featuring a story-driven campaign.；介绍写 In Harma’s battles, the power of your cards is determined randomly based on the activation of three artifacts. However, you can spend Focus to forcefully activate artifacts and take control of fate.；genres 为 Indie、Strategy、Early Access。
  - 【假设】实玩能看清神器随机激活和花费专注强行激活。
  - 【待验证】Let's Try 前段是否展示这套神器选择；画面是否足够清楚。

## 配置版本

- filter_rules.yaml version 0.2，SHA256 9280490b54f3200cddb0622ee3f7f224ed8ae03fadf66199a53e016f114fd4da（交件时实算，与冻结值一致，本轮未改）
- sources.yaml version 0.4，SHA256 a11456c217cf618da96340d31d043fa99b4cb5d9efc83b2a4f9239b058806b09（交件时实算，与冻结值一致，本轮未改；FORMAT_v3 仍写 version 0.3，此处以文件头版本为准）
- video_sources_v1.md SHA256 90ca42796139e86b9f5056e9bb5a5a1ea468b62799794a8bbf3af6d1417f41b0
- video_sources_scan_rules_v1.md SHA256 d27dc1f89cb6367827043f5158e038ccd2e0125974951c70aff476620252d58c
- FORMAT_v3.md SHA256 65d05f3329dc1f7658954b362a02b3b16328ff47b29e426ef292e1a6800c5731
