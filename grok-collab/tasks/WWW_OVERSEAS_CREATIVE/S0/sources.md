# S0 来源与核对情况

记录时间：2026-11-18，时区 Asia/Shanghai（UTC+8）。
原则：能打开的写路径与条数；数量和榜单能核对就核对，不能核对就降为转述；不编消耗、ROI 或未看到的条数。

## 1. 产品对象（本轮已核，事实）

| 对象 | 结果 | 依据 |
|---|---|---|
| Google Play `com.iyagames.flotshelter` | 页面名 Wild Water World，开发者 Hong Kong Just Game Technology Limited | 内部 2026-11-18 商店快照；监测清单第18条；本轮未再完整另存 GP HTML（先前拉取曾中断），以内部当日快照与公开检索摘要交叉 |
| iOS `6780387121` 美国 | 页面名 Wild Water World，同一开发者，bundle `com.iyagames.flotshelter.global`，`releaseDate=2026-09-01T07:00:00Z`，版本 1.2.5 | `raw/stores/itunes_us.json` |
| 同一 iOS ID 韩国 | 页面名 아쿠아랜드: 크레이지 서바이벌（Aqualand: Crazy Survival），同一开发者，同一发布日 | `raw/stores/itunes_kr.json` |
| 同一 iOS ID 日本 | 页面名 波乱水世界，同一开发者，同一发布日 | `raw/stores/itunes_jp.json` |
| 同一 iOS ID 台湾 | 页面名 瘋狂水世界，同一开发者，同一发布日 | `raw/stores/itunes_tw.json` |

结论：韩国 / 日本 / 繁中名称已对上同一产品，可以并入海外样本。国内版（微信/抖音小游戏、TapTap 等，发行主体报道为广州益玩等）必须单列，不计入海外结论。

韩国「2026-08-01 先行上线」仅见于橙果数航等报道（转述）。本轮 iTunes 韩国区正式发布日仍是 2026-09-01。官方 YouTube 预热片最早见到 2026-08-15。时间窗以商店正式上线 2026-09-01 为主，上线前宣传单独标注。

## 2. 排序信号（本轮实际采用）

- **优先消耗：不可用。** 飞书 UX wiki（https://funplus.feishu.cn/wiki/Ha8gwrMjyiu5DukLdFHcpdFgnUf）本环境打开为登录墙，未读到正文。本机未找到 `koa_competitor_weekly_20261012_20261025.html` 原件。没有改权限，也没有编消耗。
- **实际采用：CreativeScope 公开报告里的预估曝光（estimated exposure）。** 文章自己说明：这是单条素材的全球生命周期权重，用来比较「谁更重」，**不是**国家曝光、不是当期增量、不是播放量，更不是消耗或 ROI。
- 辅助信号：同一文章的复投标记、在投天数、近亲条数；官方片另外用 YouTube 公开播放量（下载当时读到的数字），只用于对照，不与投放曝光混排。
- 曝光、在投天数、近亲条数都不等于效果。

## 3. 本轮打开并保存的外部页（摘到 raw/，不整篇粘贴）

| 文件 | 来源 | HTTP | 用途 | 核对说明 |
|---|---|---|---|---|
| `raw/articles/creativescope.html` 及正文摘录 | https://www.creativescope.ai/blog/wild-water-world-ad-machine （2026-11-13） | 200 | 10-13 至 11-12 计划簿、四条 Meta + 一条 Google 卡片 | 数字为转述；五条视频可下载并已看画面 |
| `raw/articles/cs_short_drama.html` 及 pretty 摘录 | https://www.creativescope.ai/blog/short-drama-from-ad-to-gameplay （2026-11-18） | 200 | 8-20 至 11-18 十二最高热度中的三条日韩短剧 | 数字为转述；三条视频已看；十二里另外九条未见文件 |
| `raw/articles/datavoyage_217.html` 及 clean 摘录、9 张配图 | https://www.datavoyage.cn/news/detail/217.html （2026-09-21） | 200 | 首月（约 9-01 至 9-21，含 8 月底放量）结构分类 | 计划/素材条数、五框架时间轴为转述；原片链接需登录橙果，本轮未完整观看这些原片 |
| `raw/articles/98ch.html` | https://98ch.com/article/crazy-water-world-overseas-one-month-traditional-ios.html （2026-10-20） | 200 | 国内素材叙事与出海排名混写 | **国内段不得计入海外结论**；排名与 22.7 万条等数字未独立核对，降为转述 |
| `raw/articles/sina.html` | https://dj.sina.com.cn/article/nirmvzx5440156.shtml （2026-09-11） | 200 | 全球版上线、日韩台免费榜、朴智焕/李珠珢 | 免费榜名次未用第三方榜单逐日复核，降为转述 |
| `raw/articles/inven.html` | https://www.invenglobal.com/articles/25430/aqualand-crazy-survival-officially-launched （2026-08-31） | 200 | 韩国正式上线 9-01、代言片描述、210 抽 | 报道转述 |
| `raw/articles/prtimes_jp.html` | https://prtimes.jp/main/html/rd/p/000000102.000073033.html （2026-09-01） | 200 | 日本正式发布稿 | 报道转述 |
| `raw/articles/cloudphonego.html` | https://cloudphonego.com/en/blog/wild-water-world-guide | 200 | 商店与榜单整理 | 第三方指南，榜单降为转述 |
| `raw/articles/cs_wos_sep.html` 等 | Whiteout Survival 2026-07 / 08 / 09 三篇 CreativeScope | 200 | 竞品近 6 个月头部 | 见竞品节；随附视频已核两条画面 |
| `raw/articles/cs_viking_rise.html` | https://www.creativescope.ai/blog/viking-rise-ads-carrier-campaign | 200 | 竞品投放规模 | **文中无可以观看的头部视频**，不能做形式对照 |
| `raw/articles/feishu_wiki.html` | 飞书 UX wiki | 200 但登录墙 | 内部竞品页 | **未读到正文，记缺口** |

另：监测清单第 18 条、内部 11-18 商店快照、`incubate/raw/apps.json` 统一 ID `69722b5232bb7518f63aeb2b`（含第二 iOS ID `6757172630`，US 区此前记录为 404）只作入口。ST 里的收入/下载数字本轮未独立复核，不写入结论。

## 4. 本轮观看的素材文件

路径均在 `raw/ads/`。抽帧接触印在对应 `frames/*_sheet.jpg`。哈希见 `samples.csv` 与 `EXIT_S0.json`。

- 水世界头部主样本 8 个视频（已抽帧观看）。
- 官方宣传片对照 4 个 YouTube 文件（已抽帧；完整音画建议父端抽查代言片）。
- 竞品 Whiteout Survival 2 个视频（已抽帧；其中第二条与文章「冰墙」描述不一致，已按画面记录）。
- 橙果文内嵌 9 张配图：`raw/ads/datavoyage_thumbs/`，只作首月框架示意，不是完整观看。

CreativeScope 视频原始地址（OSS）：

- FaceBook/7363debb40a55202ab17e4714effc1ab.mp4（WWW-M1）
- FaceBook/1f49427beb95d1fa38466eb8a4409bc3.mp4（WWW-M2）
- FaceBook/7d7793461c4fca68e6dbbc813bd30804.mp4（WWW-M3）
- FaceBook/4cc0ab03b4e3644be04f3e5988729a51.mp4（WWW-M4）
- Google/e8c22383848a70e3206d8f012e9b795c.mp4（WWW-G4）
- Google/4899e6ab85974be1f13b0d75c7f151ab.mp4（WWW-G1）
- Google/625545ab8a2605e4f0badc955215be96.mp4（WWW-G2）
- Google/81092ee8573238b7e39d90ad9bf81ba9.mp4（WWW-G3）

## 5. 试过但未形成可看头部样本的来源

- YouTube 英文检索噪音大，未把私服、攻略长视频算进样本。
- 橙果「查看原素材视频」跳到 `app.datavoyage.cn`，需登录，本轮未打开原片。
- Meta 广告库、Google 广告透明度中心、公司广告库：本环境无可用登录/接口，未假装看过。
- CreativeScope 对 Kingshot、Last War、Last Z、Evony 等监测清单产品，按常见路径检索为 404，本轮没有同等可看的头部视频。
