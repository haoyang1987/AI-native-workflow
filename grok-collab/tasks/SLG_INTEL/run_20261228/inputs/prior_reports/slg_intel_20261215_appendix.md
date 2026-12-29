# SLG_INTEL 日报附录 · 2026-12-15

## 五维分数与分级

评分按 filter_rules.yaml v0.2：D1 有启发、D2 能拿来做、D3 有可看视频或试玩、D4 贴近课题、D5 海外语境，各 0–2。写得出「我们能怎么用」且 D3=2 才进正文。同对象去重：《Frostpunk 2: The Surge》在 12-11 日报已报同一对象（当时为扩展概览预告），今日 IGN 与 GameTrailers 发布的是同一支发售预告，7 天内同对象合并，不重复进正文；quill18《Surviving Mars!》Machine Utopia 扩展 Stream 2 延续 11-17、11-24、12-01、12-10 的系列续集处理；quill18《Blue Prince》Day 9 延续 12-07 起的解谜续集拒收。

| 对象 | 源 | D1–D5 与合计 | 级 | 是否进正文 | 是否视频原型 |
|---|---|---|---|---|---|
| Rise of Kingdoms: Roman Conquest | video_prototype / Rise of Kingdoms 频道 | 2+2+2+2+2=10 | S | 是（条1） | 是 |
| State of Survival x Dead By Daylight | video_prototype / GameSpot | 1+2+2+2+2=9 | S | 是（条2） | 是 |
| Dome Keeper（主机版） | video_prototype / GameTrailers | 1+2+2+1+2=8 | S | 是（条3） | 是 |
| Fold Valley（Foldvalley） | video_prototype / Nookrium | 2+2+2+1+2=9 | S | 是（条4） | 是 |
| Drapline | video_prototype / Retromation | 1+2+2+1+2=8 | S | 是（条5） | 是 |
| Pro Football Dynasty | video_prototype / GameTrailers | 1+2+2+1+2=8 | S | 是（条6） | 是 |
| Frostpunk 2: The Surge 发售预告（IGN、GameTrailers 两支） | video_prototype / IGN、GameTrailers | — | C | 否（12-11 日报已报同一对象，7 天内同对象合并） | 是 |
| Discovery Of Magic | video_prototype / GameTrailers | 1+1+2+1+2=7 | A | 否（免费多人策略 RPG，巫师学校与决斗；说明以施法手势和决斗为主，写不出放置、经营或策略建造循环，留作备选） | 是 |
| Mirthwood Seafarers DLC | video_prototype / GameTrailers | 1+1+2+1+2=7 | A | 否（开放世界生存 crafting 的 DLC 发售日预告，说明只写扬帆探索、寻找家人，未写出新的可见循环） | 是 |
| End of End | video_prototype / Wanderbots | 1+1+2+0+2=6 | B | 否（肉鸽地牢探索，说明写村庄随远征成长，但主体是战斗与拾取构筑） | 是 |
| CROSSFIRE Xenobot Affliction | video_prototype / GameSpot | — | C | 否（Steam appdetails 题材为 Action、Adventure 的电影化战术动作冒险，阶段 A 因说明含 survive 保留，复核后不属于目标品类） | 是 |
| quill18 Surviving Mars! Machine Utopia Stream 2 | video_prototype / quill18 | — | C | 否（系列续集，说明未写出新机制） | 是 |
| quill18 Blue Prince Day 9 | video_prototype / quill18 | — | C | 否（12-07 起已拒收：解谜，无放置、经营、策略或生存证据） | 是 |
| DasTactic Warhammer 40k: GLADIUS | video_prototype / DasTactic | — | C | 否（阶段 A 判「未见素材/试玩主题，仅保留原始 RSS」；说明为频道套话，未写出玩法） | 否 |
| Liftoff Mobile Dayparting Spotlight Shorts | creator_play / Liftoff Mobile | — | C | 否（投放时段预算讲解，不是素材或试玩原型） | 否 |
| PocketGamerbiz 会谈一条 | video_prototype / PocketGamerbiz | — | C | 否（只作行业背景，不拿来凑视频原型条数） | 否 |
| GameSpot / PC Gamer / IGN / GameTrailers 其余窗口内条目 | video_prototype / 综合频道 | — | C | 否（与放置、经营、策略、生存、试玩广告未建立明确关联，阶段 A 已跳过） | 否 |
| 监测清单纯商店变更 | store_public | — | C | 否（按规则攒入周一周报） | 否 |

## 抓取统计

阶段 A 在 box 上用既有管理脚本完成（EXIT_fetch PASS，session slg20261215_fetch，2026-12-15T06:59:18+08:00，路径 run_20261215/EXIT_fetch.json，sha256 3b72f5e780ad5fcacc070893654c1d6f1fe45997b06f20daa72d6e13da9b1e01）。标准条目 61；视频主源保留 15 条窗口内新视频；抓取汇总写视频原型候选 15 条（含 PocketGamerbiz 背景 1 条）。GP 标记 changed 5 款。抓取按 codex-dispatch skill「能用现成脚本完成的，不另开模型会话」走 box 脚本，与 11-20 至 12-14 回退路径相同，未交公司 PC Codex；成稿由 UX 在 box 按 FORMAT_v3 完成，不伪称 Codex EXIT_write。父端抽查：EXIT 中 7 项证据 SHA 与文件实算一致；正文 6 条 YouTube 链接阶段 B 再核 oEmbed 均为 HTTP 200，标题与阶段 A 一致；正文涉及的 Steam appdetails（2485460、1637320、5374020、3103780、4769350）与 Rise of Kingdoms Google Play 页阶段 B 均为 HTTP 200。

视频窗口：published_at 严格晚于 2026-12-14T06:05:41+08:00（12-14 日报 reports/ 落盘时间）。视频原型候选 15（video_prototype 保留 15 条，含背景 1 条）、正文入选 6（均为可参考视频原型）。

| 源 | 采集数 | 入报数 | 拒收或未用 | 状态或失败原因 |
|---|---:|---:|---|---|
| video_prototype | 15 | 6 | 已报对象、续集、背景、非目标品类与备选，见上表 | 部分成功；Deconstructor of Fun 停用不抓；Kingshot RSS 为空；25 个日常源完成 RSS 扫描 |
| creator_play | 1 | 0 | Liftoff 投放讲解，不是素材或试玩原型 | 部分成功；停用源不抓；Bilibili SLG军师玖月、SLG伯约 HTTP 412；Reddit r/iosgaming、r/AndroidGaming SSL 握手中断；Pocket Gamer、TouchArcade 等公开页未取得可靠时间与可验视频 |
| store_public | 45 | 0（纯变更进周报） | 见下节商店说明 | 部分成功；Total Battle、Puzzles & Survival GP 包名待补；Survival Refuge、Rush of Kings GP HTTP 404 |
| steam_public | 0 | 0 | 阶段 A 未核到可独立入库的窗口内新视频 | 阶段 B 另读正文及备选 9 款的公开 appdetails |
| sensortower_public | 0 | 0 | — | 公开博客未核到窗口内可观看的素材或试玩案例，标缺口（源状态原文写「周五不采周报榜单数字」，今日是周二，该字样为脚本残留） |
| ad_library_public | 0 | 0 | — | Google Ads Transparency 落地页可开、检索未完成，标缺口；Meta / TikTok 维持缺口 |
| x_public | 0 | 0 | — | 账号清单待补 |
| industry_news | 0 | 0 | — | RSS 列表待补 |
| github | 0 | 0 | — | 停用不抓 |
| feishu_internal | 0 | 0 | — | 不重抓；飞书群未接入；inbox 无 12-11 之后新增 |
| 登录态源（datalens_creative、sensortower、xiaohongshu、agg、ux_insights、own_perf） | 0 | 0 | — | 未采 |
| steam_next_fest | 0 | 0 | — | 开展前不当日常源（仅有 2027-02 预告页） |

## 未采到的源

- Kingshot：RSS feed 为空，最近视频未核到。
- 试玩广告合集频道仍缺；Google Ads Transparency 落地页可开、检索未完成，标缺口。
- Meta Ad Library、TikTok 广告库：维持缺口，不写成已能抓。
- creator_play 的公开页未取得含可靠发布时间与可验视频的帖子；Bilibili 两个账号 HTTP 412；Reddit 两个版块 SSL 握手中断。
- x_public 账号清单待补；industry_news RSS 列表待补。
- 登录态源（Datalens、adclaw Sensor Tower、小红书、AGG、UX Insights、own_perf）未采。
- Steam Next Fest：开展前不当日常源（仅有 2027-02 预告页）。
- TouchArcade、Homa、Voodoo、Lilith 公司频道、Kwalee、FunPlus 公司频道、Supersonic、Whiteout Survival 官方只防重复，不作日更供片。Last War、Age of Apes、Puzzles & Survival 的官方身份不作已证实表述。Rise of Kingdoms 条目来自名为「Rise of Kingdoms」的 YouTube 频道，正文只写频道名，不另作官方身份判断。

商店说明：今日商店条目的 baseline_ref 均为 20261214。脚本汇总开头写「相对 12-07」，为脚本残留文字，附录按 baseline_ref 以 12-14 基线表述。GP 同平台基线 changed 5 款（只供周一周报）：War Day: Survival（即 LW2）updated_on 由 2026-12-12 变为 2026-12-14；Last Z: Survival Shooter version 由 1.250.735 变为 1.250.736，updated_on 由 2026-12-05 变为 2026-12-12；Evony updated_on 由 2026-12-12 变为 2026-12-14；Last Human: Final Stand（江娱）version 由 2.50.21 变为 2.50.22，updated_on 由 2026-12-07 变为 2026-12-11；Fight For America: Country War updated_on 由 2026-12-04 变为 2026-12-14。App Store 18 条相对 12-14 基线均无变化。脚本汇总 iOS 节仍写「无 12-10 同平台基线者」「回退口径 2026-12-11 至 2026-12-14」，为脚本残留文字；本轮 iOS 条目实际均为与 12-14 基线对比。

## 用到的 UX 理论清单条目

用到：(4) 用机制说明对应何种可见体验；(9) 正文各条已用频道说明加已读的 Steam 公开 appdetails 或 Google Play 页作第二来源，仍不是完整三角验证；(11) 事实、假设、待验证分开；(14) 统一用 12-14 06:05:41 之后至今日抓取时刻的窗口，商店基线为 12-14；(16) 每条正文都写出可交给谁的下一步，拍板栏均为「不需要」。

未用原因：本交件是灵感日报，不是单款深拆或销量估计。(1)(2)(3)(5) 需要实机和玩家任务深拆；(6)(7)(8) 未采用新的下载或评论估数；(10) 不把未跑通产品的预告当素材方案；(12) 未另列失败对照样本；(13) 未使用评论区样本；(15) 未实机前 30 分钟，正文已写「画面是否足够清楚，仍待看片确认」。

## 原文摘录

事实 / 假设 / 待验证分开。数字只抄来源原值。阶段 B 再核 YouTube oEmbed 均为 HTTP 200。原始文件在 run_20261215/work/raw/。

- Rise of Kingdoms: Roman Conquest
  - 【事实】频道「Rise of Kingdoms」标题为 Rise of Kingdoms: Roman Conquest；RSS 说明写 A brand-new Season of Conquest scenario, Roman Conquest, is coming to Rise of Kingdoms! 以及 Lead your army through the gates, or be the first to scale the walls. The path to conquest is yours to choose. 链接 https://www.youtube.com/watch?v=9F7Hs6bE-Lk ，oEmbed HTTP 200（阶段 B 再核，sha256 20716897eb40ff14d08d80f50b99f3423578ea4ff0e909ab2df27dd11fccf73f），RSS 显示观看次数 4640，发布时间 2026-12-14T19:00:18+08:00。阶段 B 读取 Google Play 页 com.lilithgame.roc.gp（HTTP 200，sha256 0a34d052b085fcc0ed4931ec4c2d71496fb88a00d6f8cd9ebf9461a153ceee49997e42411b）：What's new 写 A new Season of Conquest story, March of the Legions, is coming soon! 并列出 Ladders 等特色；介绍写 fuses MOBA and RTS mechanics。
  - 【假设】视频里的 Roman Conquest 与商店页的 March of the Legions 可能是同一赛季故事的不同名称。
  - 【待验证】两者是否同一剧本；预告是否展示实际攻城玩法。

- State of Survival x Dead By Daylight
  - 【事实】GameSpot 标题为 State of Survival x Dead By Daylight Crossover Reveal Trailer；说明写 Dwight Fairfield, Meg Thomas, and Feng Min are all coming to the popular strategy game. 链接 https://www.youtube.com/watch?v=Mq3eVVTOVnE ，oEmbed HTTP 200（阶段 B 再核，sha256 1ab82c727e85658790a39bb5ecf19f41cd6ff25f801d2c304e628d9f90858618），RSS 显示观看次数 35255，发布时间 2026-12-14T23:00:36+08:00。阶段 B 读取 Steam 公开 appdetails 2485460（sha256 9f42f33c8d974be614f1da5bc6eadfbf79fe3fe85e8aafd0ee4fe197ce9d9474）：developers、publishers 均为 FunPlus International AG；short_description 为 Survive the Zombies War in this RPG game of Apocalypse and Survival。
  - 【假设】联动预告可能以角色展示为主。
  - 【待验证】预告是否露出玩法画面；联动是否带来玩法变化。

- Dome Keeper
  - 【事实】GameTrailers 标题为 Dome Keeper - Official Nintendo Switch and PlayStation 5 (PS5) Launch Trailer；说明写 Get another look at gameplay from Dome Keeper 以及 Dig for resources, collect useful gadgets, and upgrade equipment to increase odds of survival – just hurry back before your dome is destroyed! 链接 https://www.youtube.com/watch?v=NXVMvkUe8V4 ，oEmbed HTTP 200（阶段 B 再核，sha256 6d6d62cdd2db9c1693deaf5eb65d9137da574725dc9f0c65f3cc4cec0d0c3959），RSS 显示观看次数 3631，发布时间 2026-12-14T23:24:30+08:00。阶段 B 读取 Steam 公开 appdetails 1637320（sha256 d61d55da4b195a38b815c7eb6e249505e505eea49dfeb3e4c2f64bbd19095d60）：developers 为 Bippinbits，publishers 为 Raw Fury，release_date 为 Sep 27, 2022；介绍写 do you risk delving deeper into the mine? Or return to base and prepare for imminent attack?
  - 【假设】预告能看清下矿与回防的取舍。
  - 【待验证】画面是否足够清楚。

- Fold Valley
  - 【事实】Nookrium 标题为 Tabletop Village & Story Builder - Fold Valley；说明写 A cozy pop-up storybook village builder. Lay paper tiles that pop up off the page, welcome villagers home and make their wishes come true. 链接 https://www.youtube.com/watch?v=iDrxI1i2XRc ，oEmbed HTTP 200（阶段 B 再核，sha256 f029242e6fee0e5540d5dc48e12996a6fb25810be38f110cf5218833015771c3），RSS 显示观看次数 2624，发布时间 2026-12-14T23:02:38+08:00。阶段 B 读取 Steam 公开 appdetails 5374020（sha256 cc1a17488b0e86fa51030c0e6578be21d0ffebc3b1c5a805d89dc1fd7ecc6f0c）：name 为 Foldvalley，developers、publishers 均为 CodeLikeMe，release_date 为 Q1 2027，coming_soon 为 true；介绍写 Lay a paper tile and it folds up into trees, cottages and windmills.
  - 【假设】实玩能看清纸片立起成建筑的瞬间。
  - 【待验证】画面是否足够清楚。

- Drapline
  - 【事实】Retromation 标题为 Shockingly Good Dragon Girl Raising Roguelike | Drapline；说明为频道套话，未写玩法。链接 https://www.youtube.com/watch?v=XMh-QjDoyMY ，oEmbed HTTP 200（阶段 B 再核，sha256 30434275ee4a3e3316a6e7537a3be0dfe8a9275ab24b774605546cbb87d5261a），RSS 显示观看次数 11424，发布时间 2026-12-15T00:15:24+08:00。阶段 B 读取 Steam 公开 appdetails 3103780（sha256 b24008c6d1890cd38775795f83a62b4a140634a9fb5e8a2dcf74e5fe25625950）：developers 为 KANAWO，publishers 为 Vaka Game Magazine，release_date 为 Sep 23, 2026；short_description 写 a roguelite training game where you raise a dragon girl who eats anything and train her to become the strongest in one year.
  - 【假设】首玩能看清喂食与能力提升的关系。
  - 【待验证】画面是否足够清楚。

- Pro Football Dynasty
  - 【事实】GameTrailers 标题为 Pro Football Dynasty - Official Early Access Release Date Trailer；说明写 an upcoming American football management sim. Call plays, sign free agents, scout prospects, draft superstars 以及 Take control as a coach or GM。链接 https://www.youtube.com/watch?v=enJWcnKgIgk ，oEmbed HTTP 200（阶段 B 再核，sha256 8a0b4b1aafde640551a7a2648f5e81663714c124214c03cfe813d6e8c6a83687），RSS 显示观看次数 335，发布时间 2026-12-15T04:59:25+08:00。阶段 B 读取 Steam 公开 appdetails 4769350（sha256 e5e1d7242a637122764e40826635017fa2e83392c6de2753339839d515799905）：developers、publishers 均为 SidelineSim Studios，release_date 为 Feb 9, 2027，coming_soon 为 true。
  - 【假设】预告可能以比赛画面为主，经营部分不一定清楚。
  - 【待验证】预告是否展示经营循环。

- 未入选备选
  - 【事实】Discovery Of Magic（GameTrailers，https://www.youtube.com/watch?v=S8FsZI-t3Kk ，oEmbed HTTP 200）：说明写 free-to-play multiplayer strategy RPG；Steam 4022080 题材为 Action、Casual、Indie、RPG、Strategy。
  - 【事实】Mirthwood Seafarers DLC（GameTrailers，https://www.youtube.com/watch?v=qcvnp3cZ-VA ，oEmbed HTTP 200）：说明写 open-world survival crafting game，DLC 于 January 26 上线 Steam。
  - 【事实】End of End（Wanderbots，https://www.youtube.com/watch?v=uma1-_NA4gY ，oEmbed HTTP 200）：说明写 roguelite dungeon crawler。
  - 【事实】CROSSFIRE（GameSpot，https://www.youtube.com/watch?v=QFG_j2TTX_0 ，oEmbed HTTP 200）：说明写 cinematic tactical action-adventure；Steam 4687500 题材为 Action、Adventure。

## 配置版本

- filter_rules.yaml version 0.2，SHA256 9280490b54f3200cddb0622ee3f7f224ed8ae03fadf66199a53e016f114fd4da
- sources.yaml version 0.4，SHA256 a11456c217cf618da96340d31d043fa99b4cb5d9efc83b2a4f9239b058806b09
- video_sources_v1.md SHA256 90ca42796139e86b9f5056e9bb5a5a1ea468b62799794a8bbf3af6d1417f41b0
- video_sources_scan_rules_v1.md SHA256 d27dc1f89cb6367827043f5158e038ccd2e0125974951c70aff476620252d58c
- FORMAT_v3.md SHA256 65d05f3329dc1f7658954b362a02b3b16328ff47b29e426ef292e1a6800c5731
