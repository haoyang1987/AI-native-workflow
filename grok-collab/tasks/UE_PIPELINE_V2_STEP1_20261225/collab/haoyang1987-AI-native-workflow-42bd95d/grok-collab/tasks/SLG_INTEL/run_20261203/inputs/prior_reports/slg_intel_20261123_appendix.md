## 五维分数与分级

评分按 filter_rules.yaml v0.2：D1 有启发、D2 能拿来做、D3 有可看视频或试玩、D4 贴近课题、D5 海外语境，各 0–2。写得出「我们能怎么用」且 D3=2 才进正文。同对象 7 天内合并：《The Factory Must Fall》的 Wanderbots 与 Splattercatgaming 两条计为一个对象，正文只保留说明更完整的一条。

| 对象 | 源 | D1–D5 与合计 | 级 | 是否进正文 | 是否视频原型 |
|---|---|---|---|---|---|
| The Factory Must Fall | video_prototype / Wanderbots（同对象另有 Splattercatgaming） | 2+2+2+2+2=10 | S | 是（条1） | 是 |
| Gateworlds | video_prototype / Splattercatgaming | 2+2+2+2+2=10 | S | 是（条2） | 是 |
| Worms: Galactic Tactics | video_prototype / IGN | 2+2+2+2+2=10 | S | 是（条3） | 是 |
| Minor Deity | video_prototype / IGN | 2+2+2+2+2=10 | S | 是（条4） | 是 |
| Heroes of Might and Magic 3 Remake | video_prototype / IGN | 1+2+2+2+2=9 | S | 是（条5） | 是 |
| Dwarven Digging Machine | video_prototype / Wanderbots | 2+2+2+2+2=10 | S | 是（条6） | 是 |
| Madness Survivors: A Case Gone Dark | video_prototype / GameTrailers | 1+2+2+1+2=8 | S | 是（条7） | 是 |
| Robo Fight | video_prototype / GameTrailers | 2+2+2+2+2=10 | S | 是（条8） | 是 |
| Age of Empires Mobile Dev Column #14 | video_prototype / Age of Empires Mobile | 1+1+2+2+2=8（D2=1，达不到 S 的 D2=2 条件） | A | 否（更适合作周报竞品功能预告，不进灵感正文） | 是 |
| Underkeep | video_prototype / Nookrium | 1+1+2+1+2=7 | A | 否（地下城爬塔偏传统 RPG，写不出更具体的课题用法） | 是 |
| Crusader Kings III: Silk and Silver Stream 2 | video_prototype / quill18 | — | C | 否（与 11-19 已用同一作品去重） | 是 |
| We Were Here Tomorrow / Cardaire: Eternal Aces | video_prototype / Retromation | — | C | 否（合作解谜、卡牌，不符合筛选口径） | 是 |
| Dead by Daylight / Signal Veil 等 | video_prototype / GameTrailers | — | C | 否（恐怖内容，无可迁移点） | 是 |
| PocketGamerbiz 播客 | video_prototype | — | C | 否（背景通稿，background_only，不算视频原型候选） | 否 |
| 监测清单纯商店变更 9 款 | store_public | — | C | 否（按规则攒入周报） | 否 |

## 抓取统计

阶段 A 在 box 上用与公司 PC 相同的管理脚本完成（EXIT_fetch PASS，session slg20261123_fetch，2026-11-23T06:05:48+08:00）。标准条目 75，视频原型候选 27，GP 相对 11-20 可比变化 9 款。公司 PC Codex gpt-6.2-sol 已于 06:04:54 HEADER_OK 并启动抓取，本交件不把尚未返回的 Codex EXIT 写成已完成；成稿由 UX 在 box 按 FORMAT_v3 完成，不伪称 EXIT_write。

| 源 | 采集数 | 入报数 | 拒收或未用 | 状态或失败原因 |
|---|---:|---:|---|---|
| video_prototype | 29 | 8（正文对象；Factory 两条合并为 1） | 其余窗口内条目未入正文，或为背景/去重/口径不符 | 部分成功；Deconstructor of Fun 停用不抓；Kingshot RSS 为空；25 个日常源完成扫描，8 个频道仅防重复 |
| creator_play | 0 | 0 | — | 缺口或未采（停用源 + 公开页未取得可靠时间与可验视频；Bilibili 412，Reddit 404/429） |
| store_public | 46 | 0（纯变更进周报） | 9 款 GP 可比变化全部留给周报 | 部分成功；Total Battle、Puzzles & Survival GP 包名待补；Rush of Kings GP 404 |
| steam_public | 0 | 0 | — | 未核到可独立入库的窗口内新视频；已有 YouTube 实玩不重复计数 |
| sensortower_public | 0 | 0 | — | 公开博客未核到窗口内可观看素材或可引用的新大盘结论，标缺口（脚本汇总里误留“周五”字样，实际按周一规则尝试，结果仍为 0 条） |
| ad_library_public | 0 | 0 | — | Google Ads Transparency 公开访问 429，检索未完成，标缺口；Meta / TikTok 维持缺口 |
| x_public | 0 | 0 | — | 账号清单待补 |
| industry_news | 0 | 0 | — | RSS 列表待补 |
| github | 0 | 0 | — | 停用不抓 |
| feishu_internal | 0 | 0 | — | 不重抓；飞书群未接入；inbox 仅供周报引用 |
| 登录态源（datalens_creative、sensortower、xiaohongshu、agg、ux_insights、own_perf） | 0 | 0 | — | 未采 |
| steam_next_fest | 0 | 0 | — | 开展前不当日常源（仅有 2027-02 预告页） |

视频原型候选 27 条，正文入选 8 条（均为已核 oEmbed HTTP 200 的 YouTube 实玩或预告）。

## 未采到的源

- 登录态源：Datalens、adclaw Sensor Tower、小红书、AGG、UX Insights、own_perf — 未采。
- 飞书内部群：未接入，本轮不拉群、不重抓。
- x_public：账号清单待补。
- industry_news：RSS 列表待补。
- github、Deconstructor of Fun、TapTap 安卓预约榜、Apk Gaming：停用不抓。
- Kingshot 官方 YouTube RSS：仍为空，标缺口。
- Google Ads Transparency：落地页检索未完成（429），标缺口。
- Meta Ad Library、TikTok 广告库：维持缺口，不写成已能抓。
- Steam Next Fest：开展前不当日常源。
- creator_play 的 X/Bilibili/部分站点公开页：未取得可验视频与可靠发布时间。
- Total Battle、Puzzles & Survival：清单 GP 包名/链接待补。
- Rush of Kings：今日 GP 页 404。

## 用到的 UX 理论清单条目

用到：(4) 用机制说明对应何种可见体验；(11) 事实、假设、待验证分开；(14) 统一用 11-20 07:37 之后至今日的窗口，并沿用各日已交商店基线；(16) 每条正文都写出可交给谁的下一步。

未用原因：本交件是公开视频与商店扫描，不是单款深拆或销量估计。(1)(2)(3)(5) 需要实机和玩家任务深拆；(6)(7)(8) 本轮没有采用新的下载或评论估数；(9) 多数条目目前只有频道说明/预告文案与可打开链接，未形成第二条独立来源；(10) 先不把未跑通产品的预当素材方案；(12) 已把解谜、卡牌、恐怖片排除，但未另列失败对照样本；(13) 未使用评论区样本；(15) 未实机前 30 分钟，机制细节以已抓说明为准，画面仍待创意策划看片。

## 原文摘录

【事实】正文 8 条链接均在阶段 A 用 YouTube oEmbed 返回 HTTP 200，并再次以本地 oEmbed 文件核对标题与作者。未下载视频，未观看完整画面。来源：`/workspace/tasks/SLG_INTEL/run_20261123/work/raw/video_prototype/20261123/*_oembed.json` 及对应频道 RSS。

【事实】Wanderbots 对《The Factory Must Fall》的说明原文含：Draft buildings from a randomized shop, optimize resource allocation and army composition, then watch your factory crush your enemies in this automation autobattler。Steam 应用页：https://store.steampowered.com/app/3970860/The_Factory_Must_Fall/ 。Splattercatgaming 同日说明为 build a factory to produce units to invade a planet，链接 https://www.youtube.com/watch?v=4EghjyIio18 ，与正文条 1 合并，不另占名额。

【事实】Splattercatgaming 对《Gateworlds》的说明原文含：send a team of adventurers out into the multiverse to stack resources, loot, and survive。Steam：https://store.steampowered.com/app/2544730/Gateworlds/ 。

【事实】IGN 对《Worms: Galactic Tactics》的说明原文含 3D turn-based tactical roguelike、fully destructible arenas、upgrade and reinvent classic Worms weapons，称 2027 年登陆 Steam 与主机。

【事实】IGN 对《Minor Deity》的说明原文含 gridless interactive sandbox，并写明预告展示 terraforming, rivers, trees, roads, buildings, animals, and a peek at colony management。

【事实】IGN 对《HoMM3 Remake》的说明原文含 rebuilt in full 3D and 4K，build spectacular towns, and lead mighty heroes in epic, tactical battles；Closed Playtest begins November 18, 2026。

【事实】Wanderbots 对《Dwarven Digging Machine》的说明原文含 incremental strategy：Command dwarves as they build a huge dwarven digging machine. Harvest resources, find powerful artifacts, defend against your foes and conquer the underground。Steam：https://store.steampowered.com/app/5083810/Dwarven_Digging_Machine/ 。

【事实】GameTrailers 对《Madness Survivors: A Case Gone Dark》的说明原文含 Lovecraftian co-op action roguelike，demo launching on Steam on December 3, 2026。

【事实】GameTrailers 对《Robo Fight》的说明原文含 strategy robot auto-battling simulation，parts to swap out, programs to initiate，demo available now on Steam。

【假设】正文里的用法是改编建议，不是已经在我方产品里验证过的效果；片中具体操作是否与说明一致，仍待创意策划看片确认。

【待验证】画面时序、可复刻程度、移动端适配和产品实际承接待后续核看；本轮没有成熟队列、留存或投放效果，不能写成应加量的方向。

【待验证】Survival Refuge 等商店日期字段不稳定，见周报，不以回退更新日期下结论。

## 配置版本

- filter_rules.yaml version 0.2，SHA256 9280490b54f3200cddb0622ee3f7f224ed8ae03fadf66199a53e016f114fd4da
- sources.yaml version 0.4，SHA256 a11456c217cf618da96340d31d043fa99b4cb5d9efc83b2a4f9239b058806b09
- video_sources_v1.md SHA256 90ca42796139e86b9f5056e9bb5a5a1ea468b62799794a8bbf3af6d1417f41b0
- video_sources_scan_rules_v1.md SHA256 d27dc1f89cb6367827043f5158e038ccd2e0125974951c70aff476620252d58c
- FORMAT_v3.md SHA256 65d05f3329dc1f7658954b362a02b3b16328ff47b29e426ef292e1a6800c5731
- POSITIONING_v1.1.md SHA256 f19317bae8253bb3a85a686ddca79e2af65334447a8d58e643155f37f6b63013
- RULES_AGENTS_S6.md SHA256 ac7c36606c686e387781e4172856a05ae994f8951ba5cc0839d444365c8a196b
- 交件时对任务卡目录下上述文件复算，与上列全长小写一致。
