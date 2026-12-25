# SLG_INTEL 日报附录 · 2026-12-16

## 五维分数与分级

评分按 filter_rules.yaml v0.2：D1 有启发、D2 能拿来做、D3 有可看视频或试玩、D4 贴近课题、D5 海外语境，各 0–2。写得出「我们能怎么用」且 D3=2 才进正文。同对象去重：《Astral Throne 2》11-30 日报已按“没有核到明确的放置、经营、策略或生存证据”处理，今日 Wanderbots 新视频标题写 tactical roguelike，频道说明与 Steam 页（2560500，题材 Indie、RPG、Strategy）虽写 Roguelike Strategy RPG，但主体是回合制战棋肉鸽，且同对象已处理过，不重复进正文；quill18《Peasant Powered Portugal》Ep 30 延续此前系列续集处理；quill18《Blue Prince》Day 10 延续 12-07 起的解谜续集拒收；Retromation《Escape Simulator》延续 12-14 的合作密室逃脱解谜拒收。

| 对象 | 源 | D1–D5 与合计 | 级 | 是否进正文 | 是否视频原型 |
|---|---|---|---|---|---|
| Rise of Kingdoms：Julius Caesar Prime 统帅解读 | video_prototype / Rise of Kingdoms 频道 | 2+2+2+2+2=10 | S | 是（条1） | 是 |
| Citystate Metropolis | video_prototype / Nookrium | 1+2+2+1+2=8 | S | 是（条2） | 是 |
| Tiny Routes | video_prototype / GameTrailers | 1+2+2+1+2=8 | S | 是（条3） | 是 |
| V.O.L.T. Survivors | video_prototype / GameTrailers | 1+2+2+1+2=8 | S | 是（条4） | 是 |
| Slotline: Slot Car Incremental | video_prototype / Retromation | 1+2+2+0+2=7 | A | 是（条5） | 是 |
| Wei Qing | video_prototype / GameTrailers | 1+1+2+2+2=8 | S | 是（条6） | 是 |
| Vampire Survivors: Final Update | video_prototype / GameSpot | 1+1+2+1+2=7 | A | 否（Terraria 联动最终更新预告，说明以新角色、武器和生物群系为主，未写出新的可见循环，留作备选） | 是 |
| Astral Throne 2 | video_prototype / Wanderbots | — | C | 否（11-30 已按无明确策略证据处理的同对象；主体为回合制战棋肉鸽） | 是 |
| Sword Hero | video_prototype / Splattercatgaming | 0+1+2+0+2=5 | B | 否（开放世界 RPG，Steam 1739080 题材为 Action、Indie、RPG，写不出放置、经营或策略循环） | 是 |
| quill18 Peasant Powered Portugal Ep 30 | video_prototype / quill18 | — | C | 否（系列续集，说明为频道套话，未写出新机制） | 是 |
| quill18 Blue Prince Day 10 | video_prototype / quill18 | — | C | 否（12-07 起已拒收：解谜，无放置、经营、策略或生存证据） | 是 |
| Escape Simulator 生物博物馆合作密室 | video_prototype / Retromation | — | C | 否（合作密室逃脱解谜） | 是 |
| 监测清单纯商店变更 | store_public | — | C | 否（按规则攒入周一周报） | 否 |

## 抓取统计

阶段 A 在 box 上用既有管理脚本完成（EXIT_fetch PASS，session slg20261216_fetch，2026-12-16T07:05:21+08:00，路径 run_20261216/EXIT_fetch.json，sha256 064064dc05a6d6bfebc7e44cf8f1a2b467a72e01db5ca88480f41c44441e8e8d）。标准条目 57；视频主源保留 12 条窗口内新视频；抓取汇总写视频原型候选 12 条。GP 标记 changed 3 款。抓取按 codex-dispatch skill 既有口径「能用现成脚本完成的，不另开模型会话」走 box 脚本，与 11-20 至 12-15 回退路径相同，未交公司 PC Codex；成稿由 UX 在 box 按 FORMAT_v3 完成，不伪称 Codex EXIT_write。父端抽查：EXIT 中 7 项证据 SHA 与文件实算一致；12 条窗口内 YouTube 链接阶段 B 再核 oEmbed 均为 HTTP 200，标题与阶段 A 一致；正文涉及的 Steam appdetails（2828020、5645950）与 Rise of Kingdoms Google Play 页阶段 B 均为 HTTP 200；Tiny Routes、V.O.L.T. Survivors、Wei Qing 的 Steam 检索未返回条目。

视频窗口：published_at 严格晚于 2026-12-15T07:02:10+08:00（12-15 日报 reports/ 落盘时间）。视频原型候选 12、正文入选 6（均为可参考视频原型）。

| 源 | 采集数 | 入报数 | 拒收或未用 | 状态或失败原因 |
|---|---:|---:|---|---|
| video_prototype | 12 | 6 | 续集、解谜、非目标品类、同对象已处理与备选，见上表 | 部分成功；Deconstructor of Fun 停用不抓；Kingshot RSS 为空；25 个日常源完成 RSS 扫描，8 个频道仅防重复核时 |
| creator_play | 0 | 0 | — | 缺口或未采；停用源不抓；Bilibili SLG军师玖月接口风控 code=-799、SLG伯约 HTTP 412；Reddit r/iosgaming、r/AndroidGaming SSL 握手中断；Pocket Gamer、TouchArcade 等公开页未取得可靠时间与可验视频 |
| store_public | 45 | 0（纯变更进周报） | 见下节商店说明 | 部分成功；Total Battle、Puzzles & Survival GP 包名待补；Survival Refuge、Rush of Kings GP HTTP 404；Last Stronghold 商店视频 HTTP 429 |
| steam_public | 0 | 0 | 阶段 A 未核到可独立入库的窗口内新视频 | 阶段 B 另读正文及备选相关 Steam 公开 appdetails |
| sensortower_public | 0 | 0 | — | 公开博客未核到窗口内可观看的素材或试玩案例，标缺口（源状态原文写「周五不采周报榜单数字」，今日是周三，该字样为脚本残留） |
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
- creator_play 的公开页未取得含可靠发布时间与可验视频的帖子；Bilibili 两个账号风控或 HTTP 412；Reddit 两个版块 SSL 握手中断。
- x_public 账号清单待补；industry_news RSS 列表待补。
- 登录态源（Datalens、adclaw Sensor Tower、小红书、AGG、UX Insights、own_perf）未采。
- Steam Next Fest：开展前不当日常源（仅有 2027-02 预告页）。
- Tiny Routes、V.O.L.T. Survivors、Wei Qing：Steam 公开 storesearch 与商店搜索页按名称检索均未返回条目，正文只依据频道说明。
- TouchArcade、Homa、Voodoo、Lilith 公司频道、Kwalee、FunPlus 公司频道、Supersonic、Whiteout Survival 官方只防重复，不作日更供片。Last War、Age of Apes、Puzzles & Survival 的官方身份不作已证实表述。Rise of Kingdoms 条目来自名为「Rise of Kingdoms」的 YouTube 频道，正文只写频道名，不另作官方身份判断。Deconstructor of Fun 停用不抓；PocketGamerbiz 只作背景，今日窗口内无其条目。

商店说明：今日商店条目的 baseline_ref 均为 20261215。脚本汇总开头写「相对 12-07」、商店节写「匹配 12-09 的 27 个 GP 基线」，均为脚本残留文字，附录按 baseline_ref 以 12-15 基线表述。GP 同平台基线 changed 3 款（只供周一周报）：Last Z: Survival Shooter updated_on 由 2026-12-12 变为 2026-12-14（version 仍为 1.250.736）；Z Route: Redemption（三七）version 由 1.45.05 变为 1.46.01；Last Human: Final Stand（江娱）updated_on 由 2026-12-11 变为 2026-12-14（version 仍为 2.50.22）。App Store changed 2 款：Last Z: Survival Shooter version 由 1.250.735 变为 1.250.736、updated_on 由 2026-12-08 变为 2026-12-14；Dark War: Survival version 由 1.250.674 变为 1.250.675、updated_on 由 2026-12-08 变为 2026-12-14。以上均为商店记录原值对比，不进日报正文。

## 用到的 UX 理论清单条目

用到：(4) 用机制说明对应何种可见体验；(9) 条1、条2、条5 已用频道说明加已读的 Steam 公开 appdetails 或 Google Play 页作第二来源，条3、条4、条6 只有频道说明，未形成第二来源；(11) 事实、假设、待验证分开；(14) 统一用 12-15 07:02:10 之后至今日抓取时刻的窗口，商店基线为 12-15；(16) 每条正文都写出可交给谁的下一步，拍板栏均为「不需要」。

未用原因：本交件是灵感日报，不是单款深拆或销量估计。(1)(2)(3)(5) 需要实机和玩家任务深拆；(6)(7)(8) 未采用新的下载或评论估数；(10) 不把未跑通产品的预告当素材方案；(12) 未另列失败对照样本；(13) 未使用评论区样本；(15) 未实机前 30 分钟，正文已写「画面是否足够清楚，仍待看片确认」或「画面内容仍待看片确认」。

## 原文摘录

事实 / 假设 / 待验证分开。数字只抄来源原值。阶段 B 再核 YouTube oEmbed 均为 HTTP 200。原始文件在 run_20261216/work/raw/，RSS 说明在 work/raw/ 下各源的 20261216/ 日期目录。

- Julius Caesar Prime 统帅解读
  - 【事实】Rise of Kingdoms 频道，https://www.youtube.com/watch?v=PIXCb01r7DM ，发布时间 2026-12-15T19:00:34+08:00，RSS 播放数 3423。说明原文：“we break down his core kit, the usage scenarios, and the pairings that have the highest consensus.” “All analysis is based on creator insights and community feedback. Commander's true performance will only become clear after KVK combat begins.”
  - 【事实】Google Play 页 Updated on Nov 25, 2026。
  - 【假设】该片可能以讲解和对比画面为主。
  - 【待验证】画面是否展示实战演示。
- Citystate Metropolis
  - 【事实】Nookrium，https://www.youtube.com/watch?v=N5WnYGmZIfc ，发布时间 2026-12-15T23:02:20+08:00，RSS 播放数 3853。说明含 Steam 链接 https://store.steampowered.com/app/2828020/Citystate_Metropolis/ 。
  - 【事实】Steam 2828020：开发商和发行商 Andy Sztark，发售日期 Dec 10, 2026。短述：“With procedurally generated buildings, grid-less zoning and powerful editor tools, everything is customizable: the city is yours.”
  - 【待验证】实玩画面是否把规划与经济变化对应清楚。
- Tiny Routes
  - 【事实】GameTrailers，https://www.youtube.com/watch?v=IoTN8sLovVI ，发布时间 2026-12-16T04:46:04+08:00，RSS 播放数 530。说明原文：“an upcoming minimalist strategy puzzle game where you grow a little public transport network into a sprawling city operation. Trace routes, connect stops and keep everyone moving, or risk the wrath of angry commuters. Tiny Routes will be available on PC via Steam in 2027.”
  - 【待验证】Steam 页；预告画面内容。
- V.O.L.T. Survivors
  - 【事实】GameTrailers，https://www.youtube.com/watch?v=P9AkIx9S9k0 ，发布时间 2026-12-16T04:32:34+08:00，RSS 播放数 727。说明原文：“upcoming 1-4 player sci-fi bullet heaven roguelite game” “combine game-breaking attachments, and turn a basic pistol into a screen-clearing catastrophe” “will be available on PC in 2027”。
  - 【待验证】Steam 页；预告画面内容。
- Slotline
  - 【事实】Retromation，https://www.youtube.com/watch?v=qQoeE30F8SA ，发布时间 2026-12-16T00:08:52+08:00，RSS 播放数 8738。说明含 Steam 链接 https://store.steampowered.com/app/5645950/Slotline_Slot_Car_Incremental/ 。
  - 【事实】Steam 5645950：开发商和发行商 Booster Box Games，发售日期 Dec 13, 2026。短述：“race from your bedroom to the World Championship in an incremental racing career of garage upgrades, track rebuilds, auto-clickers and spectacular deslots.”
  - 【待验证】首玩画面是否把成长拍清楚。
- Wei Qing
  - 【事实】GameTrailers，https://www.youtube.com/watch?v=ubU02ILluv0 ，发布时间 2026-12-16T05:50:53+08:00，RSS 播放数 272。说明原文：“upcoming 3D historical action RPG that combines strategy, combat, and Imperial politics.” “combines strategic governance, real-time action combat, and political decision-making, with a particular focus on the relationship between an emperor and his trusted general.”
  - 【待验证】Steam 页；预告画面内容。
- 未入选
  - 【事实】Vampire Survivors: Final Update（GameSpot，https://www.youtube.com/watch?v=udC3I_57Y_4 ）：说明写与 Re-Logic 合作的 Terraria 联动 DLC，30+ new characters、80+ weapons and evolutions；Steam 5241360 发售日期 Coming soon，题材 Action、Casual、Indie、RPG。
  - 【事实】Astral Throne 2（Wanderbots，https://www.youtube.com/watch?v=s2kevN7YhiI ）：说明写 Roguelike Strategy RPG；Steam 链接指向 2560500 Astral Throne。
  - 【事实】Sword Hero（Splattercatgaming，https://www.youtube.com/watch?v=2kkt4X63gt4 ）：Steam 1739080 题材 Action、Indie、RPG。
  - 【事实】quill18 Portugal Ep 30 https://www.youtube.com/watch?v=0mG7ASdYZTo ；Blue Prince Day 10 https://www.youtube.com/watch?v=FElqw7xJYwY ；Escape Simulator https://www.youtube.com/watch?v=xbtTdiTCYJU 。

## 配置版本

- filter_rules.yaml version 0.2，SHA256 9280490b54f3200cddb0622ee3f7f224ed8ae03fadf66199a53e016f114fd4da
- sources.yaml version 0.4，SHA256 a11456c217cf618da96340d31d043fa99b4cb5d9efc83b2a4f9239b058806b09
- video_sources_v1.md SHA256 90ca42796139e86b9f5056e9bb5a5a1ea468b62799794a8bbf3af6d1417f41b0
- video_sources_scan_rules_v1.md SHA256 d27dc1f89cb6367827043f5158e038ccd2e0125974951c70aff476620252d58c
- FORMAT_v3.md SHA256 65d05f3329dc1f7658954b362a02b3b16328ff47b29e426ef292e1a6800c5731
