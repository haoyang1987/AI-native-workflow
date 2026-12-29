## 五维分数与分级
对象｜源｜D1 有启发｜D2 能拿来做｜D3 有可看视频或试玩｜D4 贴近课题｜D5 海外语境｜合计｜级｜是否进正文｜是否视频原型
Graveyard Orbit｜Wanderbots YouTube 实玩｜2｜2｜2｜2｜2｜10｜S｜是｜是
Adapt｜GameTrailers 试玩预告｜2｜2｜2｜2｜2｜10｜S｜是｜是
AlcheMice｜GameTrailers 试玩预告｜2｜2｜2｜2｜2｜10｜S｜是｜是
Burdenfall｜GameTrailers 揭示预告｜2｜2｜2｜2｜2｜10｜S｜是｜是
Dig! Dig! Dino!｜Wanderbots YouTube 实玩｜2｜2｜2｜2｜2｜10｜S｜是｜是
Crusader Kings III: Silk and Silver｜quill18 实玩｜2｜2｜2｜1｜2｜9｜S｜是｜是
Cardaire: Eternal Aces｜Retromation 实玩｜1｜0｜2｜1｜2｜6｜C（D2 写不出具体用法，降 C）｜否｜是
AI War 2: Forge of Titan DLC｜GameTrailers 预告｜1｜0｜2｜1｜2｜6｜C（主要是资料片日程，写不出可执行用法）｜否｜是
Ghost Transmission｜IGN / GameTrailers 预告（同作品合并）｜1｜0｜2｜1｜2｜6｜C（恐怖取证生存，难以写出对课题的具体用法）｜否｜是
A Short Quest｜Splattercatgaming 实玩｜1｜0｜2｜0｜2｜5｜C（说明几乎只有“第一人称短冒险”，机制不足）｜否｜是
Peasant Powered Portugal｜quill18 实玩｜0｜0｜2｜1｜2｜5｜C（说明只有频道套话，本集机制未写清）｜否｜是
Cash & Ammo: Card Battle CCG（新链 czxs4yKsGAU）｜SayGames｜1｜2｜2｜2｜2｜—｜去重不进｜否｜是（与 11-18 已推送条目为同一作品）
Rise of Kingdoms 联盟十月 Top10｜Rise of Kingdoms 官方｜0｜0｜2｜1｜2｜3｜C｜否｜否（赛事祝贺，不计原型候选）
How Much Should Small Game Studios Spend on UA?｜PocketGamerbiz｜0｜0｜1｜0｜2｜3｜C｜否｜否（background_only，不拿来凑视频原型）

评分依据为已抓频道/预告说明原文加 YouTube oEmbed HTTP 200，未逐帧观看画面。S 级按规则“≥8 且 D2=2 且 D3=2”给出，不把未观看当成已验证手感。

## 抓取统计
日期窗口：视频/博主只收 published_at 晚于 2026-11-18T07:38:00+08:00；近 90 天日常源判定线 published_at >= 2026-08-21。商店以 11-18 jsonl 为基线，变化留给周报。

| 源 | 采集数 | 入报数 | 拒收或未采数 | 状态或失败原因 |
|---|---:|---:|---:|---|
| video_prototype | 15（窗口内新视频；候选 14，另 1 条 PocketGamerbiz 背景） | 6 | 见上表未进正文项 | 25 个日常源完成 RSS；8 个频道只防重复；Deconstructor of Fun 停用不抓；Kingshot RSS 为空 |
| creator_play | 0 | 0 | 12 类失败/停用（见汇总） | P0 YouTube 已处理；X 公开页未取得可验视频；Bilibili 风控；Reddit 404/429 |
| store_public | 47 | 0 | 4 款 GP 有可比变化，不进日报 | 31 款覆盖；Total Battle、Puzzles & Survival 的 GP 包名待补，已用 iOS 链接补抓 |
| steam_public | 0 条独立新视频 | 0 | 已核 16 个由本轮视频提到的 Steam 页 | 未核到窗口内可独立新增的视频 |
| sensortower_public | 0 | 0 | 公开博客前六篇未核到窗口内可看案例 | 周四不采周报榜单 |
| ad_library_public | 0 | 0 | Google Ads Transparency 落地页可开、检索未完成；Meta/TikTok 维持缺口 | 不写成已能抓 |
| x_public | 0 | 0 | 账号清单待补 | 不拿文字通稿凑数 |
| industry_news | 0 | 0 | RSS 列表待补 | |
| github | 0 | 0 | 停用不抓 | |
| feishu_internal | 0 | 0 | 不重抓；inbox 无 11-16 之后新条目 | 未改写飞书结论 |
| datalens_creative / sensortower / xiaohongshu / agg / ux_insights / own_perf | 0 | 0 | 登录态源未采 | |
| steam_next_fest | 0 | 0 | 开展前不当日常源（仅有 2027-02 预告页） | |

视频原型候选 14 条，正文入选 6 条（全部为已核开的 YouTube 实玩或预告）。商店相对 11-18：GP 可比变化 4 款（Last War: Survival 的更新说明与日期，Age of Apes、Z Route: Redemption、Hope Under Fire 的更新日期），不进日报，留给周一周报。

阶段 A 执行说明：公司 PC Codex `gpt-6.2-sol max` 于 07:12:31 取得 HEADER_OK，但 code-mode 通道 BrokenPipe，未能落盘；随后用已按今日窗口改日期的管理脚本跑完 17 个源（07:14:48–07:16:14）。EXIT_fetch.json 记 result=FAIL，唯一校验失败项是冻结输入 SHA：`inputs/RULES_AGENTS_S6.md`（本轮已按 2026-11-18 更新后的 AGENTS §6 重摘，SHA b323a0eaa6bd663f1ce6e6059d3a682227384b03d7b10b2a0ed0e521f577a223，与脚本里仍按旧快照校验的预期值不一致）。抓取条数、链接核验和源级缺口仍以 `work/fetch_summary.md` 与 raw 为准，不把这次 SHA 告警写成“源没抓到”。阶段 B：Codex `gpt-6.2-astra max` 同样 HEADER_OK 后出现相同 BrokenPipe，未能写报告；正文与附录由 UX 在 box 按 FORMAT_v3 根据已抓说明和 oEmbed 成稿，不伪称 Codex EXIT_write。

## 未采到的源
- Kingshot 官方 YouTube：RSS 为空，标缺口，未编条目
- 试玩广告合集频道：仍缺，未扩造频道；Google Ads Transparency 落地页可开但检索未完成
- Meta Ad Library、TikTok 广告库：维持缺口，本轮未请求、未写成已能抓
- Steam Next Fest：开展前不当日常源
- x_public：账号清单待补
- industry_news：RSS 列表待补
- creator_play 中 X 公开页、Bilibili（风控 code=-799）、Reddit（404/429）未取得可验新视频
- 登录态源：Datalens、adclaw Sensor Tower、小红书、AGG、UX Insights、own_perf 未采
- 飞书群：未接入、本轮不重抓
- 停用且未请求：Deconstructor of Fun、TapTap 安卓预约榜、Apk Gaming、github
- 防重复、非日更（不指望供新片）：TouchArcade、Homa、Voodoo、Lilith 公司频道、Kwalee、FunPlus 公司频道、Supersonic、Whiteout Survival 官方

## 用到的 UX 理论清单条目
实际用到：1（先看玩家雇用这段视频完成什么任务，例如看清升级从何而来、选择如何改变生存结果）、4（按机制→动态→可观察体验写“能怎么用”，不停留在作品介绍）、11（正文只写已抓说明里的事实；假设与待验证放附录）、16（每条都写交给谁、怎么用）、9（链接存在与标题/说明来自 YouTube oEmbed 与频道或预告原文两处；不把这当作玩法已实机验证）。

未用条目及原因：
- 2、3、5：本报是日报灵感卡，不给完整玩家类型、12 项动机或三层循环拆解
- 6：未引用 Sensor Tower 或点点下载估算
- 7、8、10：无评论数销量估算，也不把今日视频写成自然爆款
- 12：本报不评估玩法成功率，不拿爆款反推必做
- 13：来源是公开 RSS/预告说明，已注明不是大盘用户样本
- 14：窗口已写明（交件后至今日抓取），未做跨周期对比结论
- 15：未亲自玩前 30 分钟，也未看完整片，机制用法只依据说明原文，画面待验证

## 原文摘录
事实：
- Wanderbots《Graveyard Orbit》说明原文：A relaxing space mining incremental. Build your own ship. Clean up the galaxy’s wreckage, piece by piece. Cash in your haul for parts and upgrades. 链接已 oEmbed HTTP 200。Steam 页在说明中给出：https://store.steampowered.com/app/4654120/Graveyard_Orbit/（本报未把商店页当作已核视频原型）。
- GameTrailers《Adapt》说明原文：To survive, you must guide your species through a constantly changing world... Compete with strange creatures for food and territory, and find your niche through careful evolutionary choices. 链接已 oEmbed HTTP 200。
- GameTrailers《AlcheMice》说明原文要点：Every card is a tarot card；movement cards that work like chess pieces: the knight’s jump clears traps；Each run lasts three complete days；players keep only their deck and whatever they locked in the chest. 链接已 oEmbed HTTP 200。
- GameTrailers《Burdenfall》说明原文：a story-rich roguelike deckbuilder；shapeshifting companion, whose transformations shape and evolve your deck. 链接已 oEmbed HTTP 200。
- Wanderbots《Dig! Dig! Dino!》标题写明 They Turned The Pokemon Mining Minigame Into A Full Game；说明：Dig Dig Dino! is a game about digging... For dinosaurs bones and other treasure! 链接已 oEmbed HTTP 200。
- quill18《CK3: Silk and Silver》说明原文：playing as an unlanded Merchant is VERY different, but was added in the new "Silk & Silver" expansion... Starting with a custom leader. 链接已 oEmbed HTTP 200。
- 抓取汇总：17 个源已按规则处理；视频主源窗口内 15 条，原型候选 14 条；GP 相对 11-18 变化 4 款。源文件：`/workspace/tasks/SLG_INTEL/evidence/run_20261119/work/fetch_summary.md`。
- 11-16、11-17、11-18 已入报视频（含 11-18 补入的 Topdeck Automat、Bannerlings、Clicky Islands）未再写入正文。SayGames 新链 Cash & Ammo（czxs4yKsGAU）与 11-18 已推送作品相同，已去重。

假设：
- 上述预告或实玩说明中的机制，在成片前几秒里也能被观众看懂，因而适合做分镜草案。
- CK3 的“无地商人开局”可以被转译成我方更轻的入口，而不必引入大战略全套系统。

待验证：
- 未逐帧观看上述 6 条视频，也未玩这些产品的前 30 分钟；分镜是否成立要等创意策划或产品策划看片后确认。
- Kingshot 空 feed、广告库检索、登录态源、飞书群仍是缺口。
- inbox 自 11-16 后再无 Jarvis 新转条目；11-16 飞书录屏仍不计为已核验可播放视频原型。
- EXIT_fetch 对 RULES_AGENTS_S6.md 的 SHA 告警，已解释为规则快照按新 §6 重摘，不等于抓取失败。

## 配置版本
- filter_rules.yaml version 0.2，SHA256 9280490b54f3200cddb0622ee3f7f224ed8ae03fadf66199a53e016f114fd4da
- sources.yaml version 0.4，SHA256 a11456c217cf618da96340d31d043fa99b4cb5d9efc83b2a4f9239b058806b09
- video_sources_v1.md SHA256 90ca42796139e86b9f5056e9bb5a5a1ea468b62799794a8bbf3af6d1417f41b0
- video_sources_scan_rules_v1.md SHA256 d27dc1f89cb6367827043f5158e038ccd2e0125974951c70aff476620252d58c
- FORMAT_v3.md SHA256 65d05f3329dc1f7658954b362a02b3b16328ff47b29e426ef292e1a6800c5731
- RULES_AGENTS_S6.md（本轮重摘）SHA256 b323a0eaa6bd663f1ce6e6059d3a682227384b03d7b10b2a0ed0e521f577a223
- POSITIONING_v1.1.md SHA256 f19317bae8253bb3a85a686ddca79e2af65334447a8d58e643155f37f6b63013
- 以上均在交件时对任务卡目录或 runner inputs 用 Python hashlib 实算，全长小写。
