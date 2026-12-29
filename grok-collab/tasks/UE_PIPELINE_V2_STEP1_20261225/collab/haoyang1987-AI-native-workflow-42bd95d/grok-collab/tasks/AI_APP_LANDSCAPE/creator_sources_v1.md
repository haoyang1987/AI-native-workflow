# 创作者/频道试玩类信息源候选 v1

生成：2026-11-04（Asia/Shanghai）｜共 42 个候选｜P0 15 个

## 方法
- YouTube：curl 频道页，读取 externalId（channel_id）与订阅数；RSS 用 channel_id。
- Twitch：读取 twitch.tv 网页公开数据确认 user_id 与粉丝数；正式采集建议 Helix API。
- X：X 工具 user lookup 确认 handle、id、粉丝数。
- Bilibili：card API 确认 mid、名称、粉丝数。
- Reddit：本机访问 reddit 全部 403，仅凭搜索结果确认 subreddit 存在；人数来自第三方统计（已注明）。
- TikTok / 抖音 / 小红书：直连被拦，仅收录搜索结果中出现确切 handle/ID 的账号，标"未直连核验"。小红书需浩洋通过 Jarvis 登录。
- TapTap：curl 榜单页 200 且标题匹配。
- 粉丝数只记录实际读到的数值，未读到留空。未编造任何频道。

## 各平台数量
- YouTube：11
- Twitch：4
- TikTok：3
- Reddit：5
- X：7
- Bilibili：4
- 抖音：2
- 小红书：2
- TapTap：4

## 缺口
- 海外缺"专门做 SLG 买量广告合集"的频道（如广告素材盘点），本轮未找到可核验的，建议用 Sensor Tower / GameRefinery / Liftoff 的报告补位，或后续单独搜。
- TikTok 只有 3 个，均未直连；粉丝数缺。
- Reddit 未能直连（403），RSS 需换出口或走 OAuth API。
- 抖音仅 2 个且无抖音号；小红书 2 个，其中鱼哥游戏测评缺 profile URL。
- TapTap 只收录了榜单，未找到可核验的"编辑"账号/编辑推荐页。
- B站 搜索/视频接口有风控，像"库洛""惘然如梦1996""导游老潘""进击的阿策"等新游试玩 UP 主未能取到 mid，未收录。

## 明细
| 平台 | 频道/账号名 | URL | channel_id/handle | 覆盖内容 | 语言 | 粉丝数(日期/来源) | 更新频率 | 采集方式 | 核验状态 | 优先级 | 证据链接 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| YouTube | TouchArcade | https://www.youtube.com/@toucharcade | UCNjmA24vcpwOGd44IG9PLWA / @toucharcade | iOS/Android 新手游评测、上手试玩 | 英语 | 32.8K（2026-11-04，频道页） |  | YouTube RSS: https://www.youtube.com/feeds/videos.xml?channel_id=UCNjmA24vcpwOGd44IG9PLWA | 已直连核验（curl 频道页） | P0 | https://www.youtube.com/@toucharcade |
| YouTube | DroidCrunch | https://www.youtube.com/@Droidcrunch | UCKyurM7NHhHYEECf2EdqjEg / @Droidcrunch | Android 新手游盘点/Top 榜单 | 英语 | 38.4K（2026-11-04，频道页） |  | YouTube RSS: https://www.youtube.com/feeds/videos.xml?channel_id=UCKyurM7NHhHYEECf2EdqjEg | 已直连核验（curl 频道页） | P0 | https://www.youtube.com/@Droidcrunch |
| YouTube | Apk Gaming | https://www.youtube.com/@ApkGaming | UCkeDo2NpXfi-PW3Kw2O745w / @ApkGaming | 新手游上线/测试版试玩合集 | 英语 | 185K（2026-11-04，频道页） |  | YouTube RSS: https://www.youtube.com/feeds/videos.xml?channel_id=UCkeDo2NpXfi-PW3Kw2O745w | 已直连核验（curl 频道页） | P0 | https://www.youtube.com/@ApkGaming |
| YouTube | Deconstructor of Fun | https://www.youtube.com/@DeconstructorofFun | UCbJdp9rI3sDhVzKKZkWDZuw / @DeconstructorofFun | 手游商业化/LiveOps/品类拆解（含 SLG/4X） | 英语 | 9.94K（2026-11-04，频道页） |  | YouTube RSS: https://www.youtube.com/feeds/videos.xml?channel_id=UCbJdp9rI3sDhVzKKZkWDZuw | 已直连核验（curl 频道页） | P0 | https://www.youtube.com/@DeconstructorofFun |
| YouTube | Liftoff Mobile | https://www.youtube.com/@LiftoffMobile | UC1FKIraohbFSDlOnSHpVRzg / @LiftoffMobile | 移动广告/买量创意与行业报告（GameRefinery 母公司） | 英语 | 865（2026-11-04，频道页） |  | YouTube RSS: https://www.youtube.com/feeds/videos.xml?channel_id=UC1FKIraohbFSDlOnSHpVRzg | 已直连核验（curl 频道页） | P0 | https://www.youtube.com/@LiftoffMobile |
| YouTube | Splattercatgaming | https://www.youtube.com/@SplattercatGaming | UC8nZUXCwCTffxthKLtOp6ng / @SplattercatGaming | Steam 独立/策略新游首玩，"Indie Game Spotlight" | 英语 | 993K（2026-11-04，频道页） | 高频（近日更） | YouTube RSS: https://www.youtube.com/feeds/videos.xml?channel_id=UC8nZUXCwCTffxthKLtOp6ng | 已直连核验（curl 频道页） | P1 | https://www.youtube.com/@SplattercatGaming |
| YouTube | Retromation | https://www.youtube.com/@Retromation | UC4Xj6emHTXnKHUq8btUuN6A / @Retromation | Steam 策略/城建/肉鸽新游与 Demo | 英语 | 291K（2026-11-04，频道页） |  | YouTube RSS: https://www.youtube.com/feeds/videos.xml?channel_id=UC4Xj6emHTXnKHUq8btUuN6A | 已直连核验（curl 频道页） | P1 | https://www.youtube.com/@Retromation |
| YouTube | Wanderbots | https://www.youtube.com/@Wanderbots | UC2wac-sRkNMPSFEnaOHCL3g / @Wanderbots | Steam 独立/策略/类幸存者新游试玩 | 英语 | 522K（2026-11-04，频道页） |  | YouTube RSS: https://www.youtube.com/feeds/videos.xml?channel_id=UC2wac-sRkNMPSFEnaOHCL3g | 已直连核验（curl 频道页） | P1 | https://www.youtube.com/@Wanderbots |
| YouTube | Nookrium | https://www.youtube.com/@Nookrium | UCwX8RD5ivBjTm1QHIv7fm_Q / @Nookrium | Steam 独立新游、新品节 Demo 试玩 | 英语 | 191K（2026-11-04，频道页） |  | YouTube RSS: https://www.youtube.com/feeds/videos.xml?channel_id=UCwX8RD5ivBjTm1QHIv7fm_Q | 已直连核验（curl 频道页） | P1 | https://www.youtube.com/@Nookrium |
| YouTube | Aliensrock | https://www.youtube.com/@Aliensrock | UCKtix2xNNXdcEfEFnoOnvMw / @Aliensrock | 独立解谜/策略/肉鸽新游 | 英语 | 809K（2026-11-04，频道页） |  | YouTube RSS: https://www.youtube.com/feeds/videos.xml?channel_id=UCKtix2xNNXdcEfEFnoOnvMw | 已直连核验（curl 频道页） | P1 | https://www.youtube.com/@Aliensrock |
| YouTube | quill18 | https://www.youtube.com/@quill18 | UCbx1TZgxfIauUZyPuBzEwZg / @quill18 | 4X/大战略/策略游戏实况与首玩 | 英语 | 676K（2026-11-04，频道页） |  | YouTube RSS: https://www.youtube.com/feeds/videos.xml?channel_id=UCbx1TZgxfIauUZyPuBzEwZg | 已直连核验（curl 频道页） | P1 | https://www.youtube.com/@quill18 |
| Twitch | SplattercatGaming | https://www.twitch.tv/splattercatgaming | splattercatgaming (user_id 43364473) | 独立/策略新游直播首玩 | 英语 | 111,250（2026-11-04，twitch.tv 网页公开 GQL） | 直播，频率见日程 | Twitch Helix API（需注册 Client ID：/streams, /videos） | 已核验（账号存在+粉丝数） | P1 | https://www.twitch.tv/splattercatgaming |
| Twitch | Retromation | https://www.twitch.tv/retromation | retromation (user_id 41685727) | 策略/城建新游直播 | 英语 | 22,391（2026-11-04，twitch.tv 网页公开 GQL） | 直播，频率见日程 | Twitch Helix API（需注册 Client ID：/streams, /videos） | 已核验（账号存在+粉丝数） | P1 | https://www.twitch.tv/retromation |
| Twitch | aliensrock | https://www.twitch.tv/aliensrock | aliensrock (user_id 35688956) | 独立/解谜新游直播 | 英语 | 135,832（2026-11-04，twitch.tv 网页公开 GQL） | 直播，频率见日程 | Twitch Helix API（需注册 Client ID：/streams, /videos） | 已核验（账号存在+粉丝数） | P1 | https://www.twitch.tv/aliensrock |
| Twitch | Olexa | https://www.twitch.tv/olexa | olexa (user_id 51601914) | Steam 独立/策略新游直播首玩 | 英语 | 17,084（2026-11-04，twitch.tv 网页公开 GQL） | 直播，频率见日程 | Twitch Helix API（需注册 Client ID：/streams, /videos） | 已核验（账号存在+粉丝数） | P1 | https://www.twitch.tv/olexa |
| TikTok | hearthside | https://www.tiktok.com/@hearthsidegames | @hearthsidegames | 手游/独立游戏短评（如 Mini Metro） | 英语 |  |  | 手动/需第三方抓取（TikTok 无公开 RSS；curl 被拦） | 未直连核验（搜索结果显示确切 handle） | P1 | https://www.tiktok.com/@hearthsidegames/video/7195623348204768517 |
| TikTok | Game Này Hay Nha!!! | https://www.tiktok.com/@gamemobilehay.com | @gamemobilehay.com | 新手游短评（越南语） | 越南语 |  |  | 手动/需第三方抓取（TikTok 无公开 RSS；curl 被拦） | 未直连核验（搜索结果显示确切 handle） | P1 | https://www.tiktok.com/@gamemobilehay.com |
| TikTok | cozyarigames | https://www.tiktok.com/@cozyarigames | @cozyarigames | Steam 独立/休闲经营新游短视频 | 英语 |  |  | 手动/需第三方抓取（TikTok 无公开 RSS；curl 被拦） | 未直连核验（搜索结果显示确切 handle） | P1 | https://www.tiktok.com/@cozyarigames/video/7635690057663384852 |
| Reddit | r/iosgaming | https://www.reddit.com/r/iosgaming/ | r/iosgaming | iOS 新游推荐/上线讨论 | 英语 | 约225K+（2026-09，DeadSubs 第三方） | 高频（每日多帖） | Reddit RSS: https://www.reddit.com/r/iosgaming/new/.rss（本机 403，需 OAuth API 或换出口） | 未直连核验（reddit 对本机 403；搜索结果确认） | P0 | https://www.deadsubs.com/best/mobile-gaming-subreddits |
| Reddit | r/AndroidGaming | https://www.reddit.com/r/AndroidGaming/ | r/AndroidGaming | Android 新游推荐/上线讨论 | 英语 | 约330K+（2026-09，DeadSubs 第三方） | 高频（每日多帖） | Reddit RSS: https://www.reddit.com/r/AndroidGaming/new/.rss（本机 403，需 OAuth API 或换出口） | 未直连核验（reddit 对本机 403；搜索结果确认） | P0 | https://www.deadsubs.com/best/mobile-gaming-subreddits |
| Reddit | r/incremental_games | https://www.reddit.com/r/incremental_games/ | r/incremental_games | 放置/增量游戏新作、开发者反馈 | 英语 | 174,932（2026-11-03，RedPulse 第三方） | 高频（每日多帖） | Reddit RSS: https://www.reddit.com/r/incremental_games/new/.rss（本机 403，需 OAuth API 或换出口） | 未直连核验（reddit 对本机 403；搜索结果确认） | P1 | https://redpulse.io/subreddit-research/r/incremental_games/ |
| Reddit | r/4Xgaming | https://www.reddit.com/r/4Xgaming/ | r/4Xgaming | 4X 策略游戏新作讨论 | 英语 |  | 高频（每日多帖） | Reddit RSS: https://www.reddit.com/r/4Xgaming/new/.rss（本机 403，需 OAuth API 或换出口） | 未直连核验（reddit 对本机 403；搜索结果确认） | P1 | https://www.reddit.com/r/StrategyGames/comments/345ivr/one_sub_to_rule_them_all/ |
| Reddit | r/StrategyGames | https://www.reddit.com/r/StrategyGames/ | r/StrategyGames | 策略游戏新作/推荐 | 英语 |  | 高频（每日多帖） | Reddit RSS: https://www.reddit.com/r/StrategyGames/new/.rss（本机 403，需 OAuth API 或换出口） | 未直连核验（reddit 对本机 403；搜索结果确认） | P1 | https://www.reddit.com/r/StrategyGames/comments/345ivr/one_sub_to_rule_them_all/ |
| X | Pocket Gamer | https://x.com/PocketGamer | @PocketGamer (id 18761076) | 手游新闻/评测/新游上线 | 英语 | 185,375（2026-11-04，X 工具 user lookup） | 高频 | X 工具 get_users_posts(id=18761076) | 已核验（X user lookup） | P0 | https://x.com/PocketGamer |
| X | TouchArcade | https://x.com/toucharcade | @toucharcade (id 14941389) | 手游新闻/评测 | 英语 | 93,931（2026-11-04，X 工具 user lookup） | 高频 | X 工具 get_users_posts(id=14941389) | 已核验（X user lookup） | P0 | https://x.com/toucharcade |
| X | Pocket Tactics | https://x.com/PocketTactics | @PocketTactics (id 526330122) | 手游/策略新闻与攻略 | 英语 | 12,473（2026-11-04，X 工具 user lookup） | 高频 | X 工具 get_users_posts(id=526330122) | 已核验（X user lookup） | P1 | https://x.com/PocketTactics |
| X | mobilegamer.biz | https://x.com/mobilegamerbiz | @mobilegamerbiz (id 1446605175477710848) | 手游行业新闻（发行/买量/榜单） | 英语 | 695（2026-11-04，X 工具 user lookup） | 高频 | X 工具 get_users_posts(id=1446605175477710848) | 已核验（X user lookup） | P0 | https://x.com/mobilegamerbiz |
| X | Sensor Tower | https://x.com/SensorTower | @SensorTower (id 99905991) | 手游下载/收入/广告投放数据洞察 | 英语 | 202,983（2026-11-04，X 工具 user lookup） | 高频 | X 工具 get_users_posts(id=99905991) | 已核验（X user lookup） | P0 | https://x.com/SensorTower |
| X | GameRefinery, a Liftoff Company | https://x.com/GameRefinery | @GameRefinery (id 2814919371) | 手游品类与 LiveOps/特性拆解（SLG 常见） | 英语 | 2,286（2026-11-04，X 工具 user lookup） | 高频 | X 工具 get_users_posts(id=2814919371) | 已核验（X user lookup） | P0 | https://x.com/GameRefinery |
| X | Naavik | https://x.com/naavik_co | @naavik_co (id 1145533335684505600) | 游戏商业研究/品类分析 | 英语 | 5,228（2026-11-04，X 工具 user lookup） | 高频 | X 工具 get_users_posts(id=1145533335684505600) | 已核验（X user lookup） | P1 | https://x.com/naavik_co |
| Bilibili | SLG军师玖月 | https://space.bilibili.com/573537649 | mid 573537649 | SLG 手游老玩家，新 SLG 评测/配将 | 中文 | 13,992（2026-11-04，B站 card API） |  | B站投稿接口/RSSHub /bilibili/user/video/573537649（接口有风控，需限速/Cookie） | 已直连核验（card API） | P0 | https://space.bilibili.com/573537649 |
| Bilibili | SLG伯约 | https://space.bilibili.com/1149746904 | mid 1149746904 | SLG 配将/新 SLG 内测体验（九牧之野、王道天下等） | 中文 | 4,748（2026-11-04，B站 card API） |  | B站投稿接口/RSSHub /bilibili/user/video/1149746904（接口有风控，需限速/Cookie） | 已直连核验（card API） | P0 | https://space.bilibili.com/1149746904 |
| Bilibili | 谜之声 | https://space.bilibili.com/673816 | mid 673816 | Steam 独立新游/新品节 Demo/类幸存者试玩实况 | 中文 | 473,004（2026-11-04，B站 card API） |  | B站投稿接口/RSSHub /bilibili/user/video/673816（接口有风控，需限速/Cookie） | 已直连核验（card API） | P1 | https://space.bilibili.com/673816 |
| Bilibili | 仓了个鼠 | https://space.bilibili.com/2014399 | mid 2014399 | Steam 模拟经营新游/新品节试玩、月报 | 中文 | 3,526（2026-11-04，B站 card API） |  | B站投稿接口/RSSHub /bilibili/user/video/2014399（接口有风控，需限速/Cookie） | 已直连核验（card API） | P1 | https://space.bilibili.com/2014399 |
| 抖音 | 战局观察员 | https://www.douyin.com/user/MS4wLjABAAAAM8XC2-5Qc4lz82tnBDWMt9ifX0ZRDcHc2_RoLVb-Ra4 | sec_uid MS4wLjABAAAAM8XC2-5Qc4lz82tnBDWMt9ifX0ZRDcHc2_RoLVb-Ra4（抖音号未见） | 新游首发/手游推荐 | 中文 |  |  | 手动/需登录（抖音反爬） | 未直连核验（搜索结果显示账号名+sec_uid） | P1 | https://www.douyin.com/user/MS4wLjABAAAAM8XC2-5Qc4lz82tnBDWMt9ifX0ZRDcHc2_RoLVb-Ra4 |
| 抖音 | 小杨游戏日记 | https://www.douyin.com/user/MS4wLjABAAAAkdth5QDyTYampyYt7kUqv-NzL7rIuXfj3eYIzN0wlyI | sec_uid MS4wLjABAAAAkdth5QDyTYampyYt7kUqv-NzL7rIuXfj3eYIzN0wlyI（抖音号未见） | 手游推荐/测评 | 中文 |  |  | 手动/需登录（抖音反爬） | 未直连核验（搜索结果显示账号名+sec_uid） | P1 | https://www.douyin.com/user/MS4wLjABAAAAkdth5QDyTYampyYt7kUqv-NzL7rIuXfj3eYIzN0wlyI |
| 小红书 | 小木游戏情报 | https://www.xiaohongshu.com/user/profile/68b323400000000018032de5 | profile 68b323400000000018032de5 / 小红书号 walkingdog1992（搜索摘要） | 游戏情报、试玩资讯 | 中文 |  |  | 需浩洋通过 Jarvis 登录后手动/浏览器采集 | 未直连核验（搜索结果） | P1 | https://www.xiaohongshu.com/user/profile/68b323400000000018032de5 |
| 小红书 | 鱼哥游戏测评 |  | 小红书号 94116608799（第三方档案） | 手游测评 | 中文 |  |  | 需浩洋通过 Jarvis 登录后手动/浏览器采集 | 未直连核验（仅第三方 KOL 档案，profile URL 未获得） | P1 | https://koinonlink.com/kol-zh/xiaohongshu/94116608799 |
| TapTap | TapTap 安卓热门榜 | https://www.taptap.cn/top/download | 榜单页 | 国内手游热门榜，追新游起量 | 中文 |  | 每日更新（榜单） | curl 页面解析（SSR）/浏览器 | 已直连核验（curl 200，标题匹配） | P1 | https://www.taptap.cn/top/download |
| TapTap | TapTap 安卓预约榜 | https://www.taptap.cn/top/reserve | 榜单页 | 待上线新游预约热度（含 SLG 新品） | 中文 |  | 每日更新（榜单） | curl 页面解析（SSR）/浏览器 | 已直连核验（curl 200，标题匹配） | P0 | https://www.taptap.cn/top/reserve |
| TapTap | TapTap 安卓热卖榜 | https://www.taptap.cn/top/sell | 榜单页 | 付费/买断手游榜 | 中文 |  | 每日更新（榜单） | curl 页面解析（SSR）/浏览器 | 已直连核验（curl 200，标题匹配） | P1 | https://www.taptap.cn/top/sell |
| TapTap | TapTap Global 热门榜 | https://www.taptap.io/top/download | 榜单页 | 海外 TapTap 热门榜 | 英语 |  | 每日更新（榜单） | curl 页面解析（SSR）/浏览器 | 已直连核验（curl 200，标题匹配） | P1 | https://www.taptap.io/top/download |
