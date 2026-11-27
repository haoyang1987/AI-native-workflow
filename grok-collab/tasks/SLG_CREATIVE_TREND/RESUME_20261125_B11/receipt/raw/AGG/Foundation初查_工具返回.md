# Foundation: Galactic Frontier 单条视频素材定点核查（美国 / Facebook / 2026-08-01–10-31）

## 结论摘要

- 原件 `[cdcce](https://appgrowing-global.youcloud.com/material/cdcced3886e819362c98cbc105ba497f-202)` 已在监测库中定位到完整记录：归属于品牌 `mqqNcnqS6bgQGSXJeGfsRw==`（Foundation: Galactic Frontier），slogan 为 “The wait is over! 🚀 #Foundation is NOW LIVE! Build your empire among the stars! ✨”，竖版视频 720×1280，时长 57 秒，媒体字段含 Facebook（ID 2），平台字段为 iOS+Android 双端。
- 该记录的**监测活跃期为 2026-06-22 至 2026-09-06（77 天）**，与用户假设的“8 月 1 日–10 月 31 日全程活跃”不一致：它只覆盖 8 月 1 日–9 月 6 日，**不与 10 月重叠**。
- **近似版本字段 `similar_cnt = 0`**：平台对该素材 ID 未给出任何近似素材条目，因此“近似版本”没有可列出的记录，也不存在可读取的近似版本明细。
- 该素材文件关联 **16 条广告 ID（`cnt_ad_id = 16`，仅计数）**；广告 ID 明细、原帖（post）链接在可读字段中均不返回，属字段缺口，未遇权限报错。
- 通过“同 slogan 文案 + 更长时长”路径抽查 3 条候选视频，**其可读素材说明的首段画面与原件开场（三格分屏 / 淋浴隔间 / 蓝发角色）不一致**，因此本轮**没有任何一条可被证实为“同一开场的不同视频文件”**，此项为真实缺口，不做推测。
- 原件 `asr`（旁白/台词）字段为空字符串；“Kepler is under attack”可在平台画面描述片段 3 中读到；**“recruiting cheap crew” 未在任何可读字段中以原文字面出现**，仅有招募/价值对比类画面元素描述。

## 数据口径

| 项目 | 口径 |
|---|---|
| 研究对象 | 单条素材记录（视频文件）+ 同文案候选，非市场/榜单分析 |
| 实体 | 品牌 `mqqNcnqS6bgQGSXJeGfsRw==`；iOS 应用 ID 6737595599（type 101）已核验在该品牌 apps 列表内 |
| 时间范围 | 查询窗口 2026-08-01 至 2026-10-31；记录自身活跃区间单列 |
| 地区/媒体 | area=US，media=Facebook(2)（记录 media 字段另含 Instagram(1)、Facebook FAN(10)、Messenger(16)、Bigo Ads(32)） |
| 排序 | 按关联广告数降序（cnt_ad_id_desc），未使用曝光排行、未做月榜 |
| 去重 | 素材维度（material），单条 ID 唯一 |
| 数据限制 | 素材数/广告数不代表预算、曝光或效果；本文不做创意内容分析 |

## 工具操作与受限情况

| # | 操作 | 关键参数 | 返回结果 | 是否遇限 |
|---:|---|---|---|---|
| 1 | 常量列表 | 全量 | 成功，取得 area/media/format/creativeType/platform 等 ID 映射 | 无 |
| 2 | 品牌投放榜检索 | keyword=Foundation Galactic Frontier，US，2026-08-01–10-31 | 命中品牌 `mqqNcnqS6bgQGSXJeGfsRw==`，apps 含 6737595599 | 无 |
| 3 | 素材检索（文案包含） | slogan contain “Kepler is under attack”，US/Facebook/窗口内 | total=0 | 无（成功空结果） |
| 4 | 素材检索（文案包含） | slogan contain “cheap crew” | total=0 | 无（成功空结果） |
| 5 | 素材检索（旁白包含） | asr contain “Kepler” | total=0 | 无（成功空结果） |
| 6 | 素材检索（关键词） | keyword=“Kepler is under attack” | total=34，返回项 slogan 均为 “😱Your ship is under attack‼️”，为模糊匹配，未含目标 ID | 无 |
| 7 | 素材详情/说明读取 | materialIds=[[cdcce](https://appgrowing-global.youcloud.com/material/cdcced3886e819362c98cbc105ba497f-202)] | 成功，返回 asr（空）+ 分片段画面说明 | 无 |
| 8 | 素材检索（按素材 ID 作关键词） | keyword=cdcced3886e819362c98cbc105ba497f | total=0（关键词不支持素材 ID 检索） | 无 |
| 9 | 素材检索（定位记录） | creativeType=202 竖版视频 + US + Facebook + 窗口内，cnt_ad_id 降序 | total=1412，第 1 页即含目标记录完整字段 | 无 |
| 10 | 候选素材说明读取 | 3 条同文案候选 | 成功，2 条有画面说明、1 条为空 | 无 |

说明：以上无任何权限、套餐、超时或服务异常报错；受限项均属**字段不提供**，不是访问被拒绝。

## 1. 实体核验

| 字段 | 内容 | 来源 |
|---|---|---|
| 品牌名 | Foundation:Galactic Frontier | 品牌榜返回 appBrand.name |
| 品牌 ID | `mqqNcnqS6bgQGSXJeGfsRw==` | 品牌榜返回 appBrand.id |
| iOS 应用 ID | 6737595599（type 101） | 品牌 apps 列表 |
| Android 应用 ID | `elqWwoc7zHjDjyymeLg5fQ==`（type 201） | 品牌 apps 列表 |
| 开发者 | FunPlus International AG | appBrand.developer.name |
| 发行商 | FunPlus | appBrand.publisher.name |
| 品牌层历史投放 | adverts 16,410 / material_cnt 8,076；advert_history 2024-09-09 至 2026-11-24 | 品牌榜字段（品牌累计口径，未按地区拆分，仅作背景） |

## 2. 原件基础详情（读到的可复核字段）

| 字段 | 值 |
|---|---|
| 素材 ID | [cdcce](https://appgrowing-global.youcloud.com/material/cdcced3886e819362c98cbc105ba497f-202) |
| 详情页 | https://appgrowing-global.youcloud.com/material/[cdcce](https://appgrowing-global.youcloud.com/material/cdcced3886e819362c98cbc105ba497f-202) |
| 广告文案字段（creative.slogan） | The wait is over! 🚀 \n#Foundation is NOW LIVE! \nBuild your empire among the stars! ✨ |
| 资源文件 key（creative.resource.path） | cdcced3886e819362c98cbc105ba497f.mp4 |
| 封面图 key（creative.resource.poster） | z194c4ac486d6342fd41af9dd4008a1c.jpeg |
| 尺寸/时长 | w:720, h:1280, duration:57 秒 |
| 媒体字段（media） | 32,1,2,10,16 → Bigo Ads、Instagram、Facebook、Facebook (FAN)、Messenger |
| 广告形式（format） | 106（信息流） |
| 推广平台（platform） | 2,1 → iOS、Android（双端；可读字段无法拆出 iOS 单端投放单） |
| 归属（campaign） | `mqqNcnqS6bgQGSXJeGfsRw==` / Foundation: Galactic Frontier（品牌层，未给单个 app 包名） |
| 首次监测日期（startDate） | 2026-06-22 |
| 最后监测日期（endDate） | 2026-09-06 |
| 投放天数（duration） | 77 |
| 关联广告数（cnt_ad_id） | 16（计数，非广告 ID 列表） |
| 近似素材数（similar_cnt） | 0 |
| 近两年曝光量级（impression_inc_2y） | 6.1M（量级字段，不是预算/下载） |
| 旁白/台词字段（asr） | 空字符串 |

## 3. 关联广告（可读取部分）

| 可读项 | 结果 | 说明 |
|---|---|---|
| campaign 归属 | 品牌 ID `mqqNcnqS6bgQGSXJeGfsRw==` + 名称 “Foundation: Galactic Frontier” | 该素材仅关联到品牌层 campaign 条目 |
| 关联广告数 | 16 | 仅计数，无广告 ID 明细字段返回 |
| 广告 ID / 投放单明细 | 数据不可得 | 当前返回结构不提供 ad_id 级别条目，因此“同文件多条投放单”无法逐条单列 |
| 原帖 / post 链接 | 数据不可得 | 返回结构中无 ppid、post、permalink 字段 |
| 点击 / 转化落地页 | 数据不可得 | 无落地页字段 |
| 素材 ID 直查 | 数据不可得 | 素材检索不支持以素材 ID 作为关键词；本记录通过条件组合定位获得 |

## 4. 近似版本核查

### 4.1 平台给出的近似版本

| 项目 | 值 | 结论 |
|---|---|---|
| 原件 similar_cnt | 0 | 平台未给出任何近似素材条目；无“近似版本”可单列，也无近似版本 ID 可引用 |

### 4.2 通过同文案字段找到的候选视频（按“更长时长”优先）

关系判定依据的可读字段：`creative.slogan`（是否同文案）、`duration`（视频时长）、`startDate/endDate`（活跃期）、`creativeAIAnalysisData` 片段 1（开场画面是否同源）。

| 候选素材 ID | 与原件的关系 | 支持该关系的可读字段 | 时长 | 活跃期 | 关联广告数 | 近似数 | 开场是否与原件一致 |
|---|---|---|---:|---|---:|---:|---|
| [6acb7](https://appgrowing-global.youcloud.com/material/6acb759d9c52aceae745c4b943d13f35-202) | 同文案（slogan 逐字相同）、更长时长；开场**不一致** | creative.slogan 相同；duration 72>57；说明片段 1（0–3s）为“外星头颅/飞行飞船/解剖舱”类画面，无三格分屏淋浴隔间与蓝发角色 | 72s | 2026-05-27 至 2026-09-13（48 天） | 9 | 13 | 否 |
| [bbe22](https://appgrowing-global.youcloud.com/material/bbe22e323910363a71e271cccab1de62-202) | 同文案、更长时长；开场**无法判定** | creative.slogan 相同；duration 73>57；其素材说明字段为空（sellPoint 空、asr null），无画面证据可比 | 73s | 2026-05-29 至 2026-08-18（81 天） | 8 | 0 | 无法判定 |
| [5849c](https://appgrowing-global.youcloud.com/material/5849cb7e83699f05944bd00d7ddd38bb-202) | 同文案、更长时长；开场**不一致** | creative.slogan 相同；duration 63>57；说明片段 1（0–2s）为宇航员角色+手机对比图，片段 2 为真人演绎类，无三格分屏隔间与蓝发角色 | 63s | 2026-05-27 至 2026-08-18（74 天） | 12 | 0 | 否 |

证据条引用：素材:[6acb7](https://appgrowing-global.youcloud.com/material/6acb759d9c52aceae745c4b943d13f35-202)、素材:[bbe22](https://appgrowing-global.youcloud.com/material/bbe22e323910363a71e271cccab1de62-202)、素材:[5849c](https://appgrowing-global.youcloud.com/material/5849cb7e83699f05944bd00d7ddd38bb-202)。
详情页可逐条构造为 `https://appgrowing-global.youcloud.com/material/{素材ID}`。

### 4.3 同文案但本次未读取开场证据的记录（仅作候选池，不代表同开场）

均为 creative.slogan 与原件逐字相同、但时长短于原件的竖版视频；其开场未读取，**不能认定为同开场版本**：

| 素材 ID | 时长 | 活跃期 | 关联广告数 | 近似数 |
|---|---:|---|---:|---:|
| [0e24c](https://appgrowing-global.youcloud.com/material/0e24c6e59f039aed9cc6a1f756606153-202) | 47s | 2026-06-22 至 2026-08-18 | 15 | 1 |
| [b2de0](https://appgrowing-global.youcloud.com/material/b2de0c9692097f5e8b9e1ef977274c73-202) | 51s | 2026-06-22 至 2026-08-11 | 14 | 2 |
| [63c43](https://appgrowing-global.youcloud.com/material/63c434ae4f0d93d088ecb9796dbcea66-202) | 53s | 2026-04-23 至 2026-08-18 | 10 | 0 |
| [05c2d](https://appgrowing-global.youcloud.com/material/05c2de98da6a2624c087097bb3c458d3-202) | 53s | 2026-06-22 至 2026-08-11 | 14 | 3 |
| [20c74](https://appgrowing-global.youcloud.com/material/20c744a96f1cdca660c91f163d39836c-202) | 50s | 2026-04-30 至 2026-08-18 | 10 | 5 |
| [b780f](https://appgrowing-global.youcloud.com/material/b780f7c530ff5040cd0b9a2d0876bdc7-202) | 50s | 2026-06-22 至 2026-08-11 | 14 | 0 |
| [198a0](https://appgrowing-global.youcloud.com/material/198a06d68121c53081476f4f5ca1f4ff-202) | 49s | 2026-06-22 至 2026-08-10 | 14 | 0 |
| [24e57](https://appgrowing-global.youcloud.com/material/24e579a4c918ba3fc01678f12054df42-202) | 35s | 2026-06-22 至 2026-08-10 | 14 | 1 |
| [10615](https://appgrowing-global.youcloud.com/material/1061536b6421bd2b344fa8633d68df3c-202) | 34s | 2026-06-22 至 2026-08-11 | 10 | 6 |
| [ed7ca](https://appgrowing-global.youcloud.com/material/ed7ca225cdce856fcd5d48d9424124b4-202) | 29s | 2026-06-22 至 2026-08-10 | 14 | 3 |
| df9bbf7fe014ac694005f9359c21241-202 | 26s | 2026-06-22 至 2026-08-10 | 12 | 5 |

## 5. 台词 / 字幕 / 可见文字（只读平台字段，未做转写）

| 字段 | 原件取值 |
|---|---|
| asr（旁白/台词） | 空字符串 → 无可用台词文本 |
| 画面说明覆盖 | 仅返回部分片段：0–11s、11–12s、12–13s、13–20s、20–22s、22–24s、33–35s、39–42s、48–53s；7–9s、11–13s 之外的空档、24–33s、35–39s、42–48s、53s 后无片段描述 |
| 片段 1（0–11s）描述中含 | 三格分屏；浴室淋浴间；机械人角色；蓝发机械人；“地面格栅”；冷色调 |
| 片段 3（12–13s）描述中含 | 上下分屏；演播台/主播；陨石撞击行星、飞船飞越星球；“英文警示语”；原文引用 **“Kepler is under attack”**；并记录底部标注 “NOT ACTUAL GAMEPLAY” |
| 片段 4（13–20s）描述中含 | 角色招募、资源兑换招募、阵营选择；数值/价格标签对比；“点击招募”；未出现 “recruiting cheap crew” 字面 |
| 片段 5（20–22s）描述中含 | 舷窗、金属地板、角色列队；引用文字 “so dirty wait” |
| 片段 6（22–24s）描述中含 | 左右对比卡牌、价格标签、道具标识 |
| 片段 14（39–42s）描述中含 | 倒置瓶身文字；引用文字 “let me taste this” |
| 片段 18（48–53s）描述中含 | 上下分屏；引用文字 “time for flirting baby” |

## 6. 与用户前提的差异与缺口清单

| 用户前提/需求 | 核查结果 | 依据 |
|---|---|---|
| 该素材在 2026-08-01–10-31 活跃 | 部分成立：活跃期为 2026-06-22 至 2026-09-06，仅与 8/1–9/6 重叠，10 月无覆盖 | startDate / endDate / duration 字段 |
| 在美国 Facebook 投放 | 成立但非唯一渠道：media 字段含 Facebook(2)，同时含 Instagram、Facebook FAN、Messenger、Bigo Ads；area=US 条件下检索到该记录 | media 字段 + 检索条件 |
| 所属 app 为 iOS 6737595599 | 品牌核验成立（该 ID 在品牌 apps 列表内）；但记录归属品牌层，platform 字段为双端，无法证明该投放单仅 iOS | appBrand.apps、platform 字段 |
| 开场为蓝发人物 + 多个飞船隔间 | 与可读画面描述一致（片段 1：三格分屏、淋浴间/隔间、蓝发机械人、地面格栅） | 画面说明字段 |
| 随后出现 “Kepler is under attack” | 成立，见片段 3（12–13s） | 画面说明字段原文 |
| 随后出现 “recruiting cheap crew” | **未获文字面证据**：可读字段仅有招募/资源兑换/价格对比类描述，无该英文原句 | 片段 4 描述 |
| 找出同一开场、保留更长开门/地面变化/操作过程的其他视频文件 | **未找到可证实项**：原件 similar_cnt=0；同文案候选的说明首段与原件开场不一致或为空 | similar_cnt、creativeAIAnalysisData 片段 1 |
| 广告条目关联的原帖、视频 ID、素材说明 | 素材说明：已取得（分片段）；视频文件 key：取得；**原帖链接、广告 ID：不可得** | 返回结构字段 |
| 同文件多条投放单 | 无法单列：只有 cnt_ad_id=16 计数，无 ad_id 条目 | 返回结构字段 |
| 是否遇限 | 无权限/套餐/超时报错；受限表现为字段不提供与记录为空 | 见操作日志 |

## 数据边界与置信度

- 已验证事实（高置信度）：素材 ID 与全部基础字段（slogan、资源 key、720×1280/57s、media、format、platform、活跃期、投放天数、cnt_ad_id、similar_cnt、曝光量级）、品牌与 app 归属、以及分片段画面说明原文。
- 已验证的否定结论（中高置信度）：原件 similar_cnt=0；抽查的 3 条同文案更长视频中，2 条开场与原件不一致、1 条无画面说明可比。
- 数据不可得：广告 ID 明细、原帖链接、落地页、asr 台词文本（字段为空）、近似版本明细（计数为 0）、iOS 单端投放拆分、素材 ID 直查能力。
- 未做的处理：未对视频做转写或上传，未按曝光排行、未生成月榜，未做 Hook/情绪/卖点等内容分析；画面说明中的文字引用均按平台字段原样引用，不代表已核验视频画面本身。
- 结论置信度：记录字段层面为高；"是否存在同一开场的其他视频文件"为**未确认（缺口）**，当前证据只能说明本轮检索路径内未检出，不等于市场上不存在。

---
对话详情: [已隐去工作会话链接]
