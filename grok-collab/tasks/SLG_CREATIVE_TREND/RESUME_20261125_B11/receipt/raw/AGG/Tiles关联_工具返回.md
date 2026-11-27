# Tiles Survive! 两条指定视频的定点追溯（美国 / Facebook / 2026-08-01–10-31）

## 结论摘要

- 发行主体已核验：品牌 `b~NqHjHasGX6VhXnJByLyA==`（Tiles Survive! / "Tiles Survive! – Мир плиток"），apps 列表含 **iOS 6738109752（type 101）**、Android、Galaxy(295)、RuStore(298)，开发者 FunPlus International AG，发行商 FunPlus。
- 但两条指定素材 **`[3eb9f](https://appgrowing-global.youcloud.com/material/3eb9faa1b50b26f2c53cdcd623e25959-202)`、`[59b81](https://appgrowing-global.youcloud.com/material/59b8190e781b368c7526d83fcebd2ff6-202)` 的字段级基础详情本次未能读取**：基础查询集没有“按素材 ID 直接读取记录”的入口；把 ID 当关键词检索返回 0；按品牌 + US + Facebook + 竖版视频窗口扫描四次（总量 3,418 / 1,255 / 1,496 / 50 条），前 100 行均未出现这两个 ID。
- 因此**“相似/关联视频列表”路径不可用**：现有基础查询只返回 `similar_cnt` 计数，不返回相似素材的 ID 清单，也不支持按某条素材 ID 拉取其相似项；而这两条素材连计数本身也读不到。
- 备用路径（按片中独特英文台词检索）**未产生任何可复核命中**：三次检索返回的都是同品牌的泛化素材（slogan 为 “Tiles Survive!” / “Best survival game 2026 | Tiles Survive” 等），**没有任何返回记录的可读字段里出现 PLEASE MAGGIE / LEVEL 100 CHAINSAW / JUST YOU WAIT**。
- 结论：**本轮可复核的同源剪本候选为 0 条**，可复核的原广告主贴文/帖文说明为 0 条。按你的要求不推断、不用猜测补齐；以下只列已验证事实与缺口。
- 未使用 AI 解读、未转写或上传视频、未使用付费/高级功能；未做曝光排行、未生成月榜。

## 数据口径

| 项目 | 口径 |
|---|---|
| 对象 | 两条指定视频素材记录（非市场/榜单分析） |
| 实体 | 品牌 `b~NqHjHasGX6VhXnJByLyA==`；iOS 6738109752 |
| 时间 | 2026-08-01 至 2026-10-31 |
| 地区/媒体 | area=US；media=Facebook(2) |
| 素材类型 | 竖版视频 creativeType=202（另单独验证过横向 201） |
| 排序 | 关联广告数降序（cnt_ad_id_desc），未使用曝光排序 |
| 去重 | 素材维度 |

## 工具操作与结果

| # | 操作 | 关键条件 | 返回 | 是否遇限 |
|---:|---|---|---|---|
| 1 | 品牌检索（keyword=Tiles Survive） | US，窗口内 | total=795，data 为空（关键词未命中） | 无权限/超时报错 |
| 2 | 品牌检索（keyword=Tiles） | US，窗口内 | 命中 Tiles Survive! 品牌，取得品牌 ID 与 apps 列表（含 6738109752） | 无 |
| 3 | 素材检索（keyword=PLEASE MAGGIE） | US + Facebook + 窗口，未限品牌 | 20 条，均为其他游戏/泛化素材，无台词命中 | 无 |
| 4 | 素材检索（keyword=JUST YOU WAIT） | 品牌 + US + Facebook + 窗口 | 150 条，全为同品牌泛化素材（slogan 与台词无关） | 无 |
| 5 | 素材检索（文案字段含 Kepler 类精确式）→ 本案对应改为 asr contain "Maggie" | 品牌 + US + Facebook + 窗口 | 21 条，slogan 与台词无关，无可读命中字段 | 无 |
| 6 | 素材列表扫描 A | 品牌+US+FB+竖版，cnt_ad_id 降序，第 1 页 100 行 | total=3,418；未见目标 ID | 无 |
| 7 | 素材列表扫描 B | 同上 + videoTime ≥61s | total=50；未见目标 ID | 无 |
| 8 | 素材列表扫描 C | 同上 + videoTime 46–60s | total=1,496；未见目标 ID | 无 |
| 9 | 素材列表扫描 D | 同上，窗口收窄为 2026-08-01–08-31 | total=1,255；未见目标 ID | 无 |
| 10 | 素材列表扫描 E | 改为横向视频 creativeType=201 | total=16；未见目标 ID | 无 |

说明：全部调用均正常返回，**没有出现权限、套餐、超时或服务异常**。受限项是“按 ID 读取单条素材”和“按 ID 拉取相似素材清单”这两个查询入口本身不存在于基础查询集，不是被拒绝。

## 1. 实体核验（已验证）

| 字段 | 内容 |
|---|---|
| 品牌名 | Tiles Survive!（返回名亦见 “Tiles Survive! – Мир плиток”） |
| 品牌 ID | `b~NqHjHasGX6VhXnJByLyA==` |
| iOS 应用 ID | 6738109752（type 101） |
| Android | `MaNvOyEi12C~mFDf~dlDfQ==`（201）；Galaxy `Png39JB4mYTGuWWT7NphWg==`（295）；RuStore `llpeZTM4CxjPqBYRA3QeQg==`（298） |
| 开发者 / 发行商 | FunPlus International AG / FunPlus |
| 品牌层投放概览 | adverts 20,453；material_cnt 8,870；advert_history 2025-03-13 至 2026-11-24（品牌累计口径，非本期） |
| 品牌媒体覆盖 | YouTube、TikTok、Messenger、AppLovin、Facebook (FAN)、Vungle、Facebook、Instagram（含 Facebook） |
| 预注册标记 | pre_state=1（字段语义为“做过预约/预注册”，不代表当前仍在预约） |

## 2. 两条目标素材的可复核状态

| 素材 ID | 详情页（按平台规则由 ID 构造） | 可读字段 | 状态 |
|---|---|---|---|
| [3eb9f](https://appgrowing-global.youcloud.com/material/3eb9faa1b50b26f2c53cdcd623e25959-202) | https://appgrowing-global.youcloud.com/material/[3eb9f](https://appgrowing-global.youcloud.com/material/3eb9faa1b50b26f2c53cdcd623e25959-202) | slogan、时长、媒体、平台、活跃期、关联广告数、similar_cnt 均**未取得** | 本次条件下未检出该记录 |
| [59b81](https://appgrowing-global.youcloud.com/material/59b8190e781b368c7526d83fcebd2ff6-202) | https://appgrowing-global.youcloud.com/material/[59b81](https://appgrowing-global.youcloud.com/material/59b8190e781b368c7526d83fcebd2ff6-202) | 同上，均**未取得** | 本次条件下未检出该记录 |

补充推断（标注为推断，不是数据）：在上述 A 组扫描（total=3,418，按关联广告数降序）第 1 页末行关联广告数为 10，因此若这两条素材确实在该库内且属于 US+Facebook+竖版集合，其关联广告数应偏低（个位数），排序位置在第 1 页之后。这只是排序边界推断，未经记录验证。

## 3. “相似 / 关联视频列表”路径核查

| 检查项 | 结果 |
|---|---|
| 是否存在按素材 ID 返回相似素材 ID 清单的查询 | 无。基础查询仅有 `similar_cnt`（相似素材数量）作为列表项字段 |
| 两条目标的 similar_cnt | 数据不可得（记录未取得） |
| 列表内是否可借“相似数高”反查 | 不支持按相似数关联到指定素材，只能对全品牌排序，无法建立与这两条素材的关系 |
| 原广告主贴文 / post 链接 | 数据不可得：返回结构无 ppid、permalink、post 字段 |
| 广告 ID 明细（同文件多投放单） | 数据不可得：仅有 `cnt_ad_id` 计数 |

## 4. 台词定点检索结果（备用路径）

| 检索词 | 检索字段/范围 | 返回总量 | 返回内容特征 | 能否作为同源出处 |
|---|---|---:|---|---|
| PLEASE MAGGIE | 关键词（未限品牌），US+FB+窗口 | 20 | 其他游戏与同品牌泛化素材，slogan 无该句 | 否 |
| JUST YOU WAIT | 关键词（品牌+US+FB+窗口） | 150 | 全为同品牌素材，slogan 仅 “Tiles Survive!” 等 | 否 |
| Maggie | 旁白字段包含（品牌+US+FB+窗口） | 21 | slogan 与台词无关，无可读台词命中证据 | 否 |
| LEVEL 100 CHAINSAW | 未检索 | — | 前三次均无有效命中，按“第二次为空即停”的检索纪律未继续扩大 | 否 |

结论：片中三段英文在当前可读字段（slogan、旁白索引）中**没有形成可引用的命中记录**；画面内文字不在基础可检索字段内，因此这条备用路径无法产出“确有出处”的剪本。

## 5. 可列出的候选与原帖

| 项目 | 数量 |
|---|---:|
| 可复核的同源剪本候选（含完整 ID/关系字段/时长/活跃期） | 0 |
| 可复核的原广告主贴文或帖文说明 | 0 |
| 可复核的“同一开场、更长、含地面到地下转场”的相邻时码版本 | 0 |

不做替代填充：不把同品牌其他素材（如 [8fe19](https://appgrowing-global.youcloud.com/material/8fe190ea18d9585af77ef5c1555f7d6c-202)、[690d7](https://appgrowing-global.youcloud.com/material/690d78b45816b17349aadbdb4821c3b4-202) 等）列为候选，因为与这两条原片之间**没有任何可读字段能证明同源**；两条原片互列也不构成第三来源。

## 6. 缺口清单

| 缺口 | 原因 | 影响 |
|---|---|---|
| 两条素材的基础详情（文案、时长、尺寸、媒体、平台、活跃期、关联广告数、相似数） | 基础查询集无“按素材 ID 读取”入口；ID 作关键词检索返回 0；四种排序/筛选扫描前 100 行未覆盖 | 无法给出时长、有效活跃期、渠道字段 |
| 相似素材 ID 清单 | 只有计数，无明细入口 | 首选追溯路径失败 |
| 广告条目级 ID 与投放单拆分 | 只返回计数 | 同文件多投放单无法单列 |
| 原帖 / permalink | 返回结构无该字段 | 无法给“公开原帖” |
| 画面内文字（PLEASE MAGGIE 等） | 不在 slogan/旁白等可检索字段 | 台词检索无法命中 |
| iOS 单端投放拆分 | 记录为品牌层 campaign；platform 为双端字段 | 无法证明仅 iOS 6738109752 投放 |

## 数据边界与置信度

- 已验证事实（高）：品牌与 iOS 应用 ID 的归属关系；品牌媒体覆盖含 Facebook；各次检索的返回总量与“未检出目标 ID”的结果。
- 未确认（不表述为不存在）：这两条素材是否在监测库内、其活跃期与时长。当前只能表述为“在本次 5 组条件组合的前 100 行结果内未检出”。
- 数据不可得：两条素材的字段级详情、相似素材明细、广告 ID 明细、原帖链接、画面文字检索能力。
- 结论置信度：实体核验为高；“同源剪本为 0 条”这一结果的可信度受限于上述入口缺失，属**方法受限下的零结果**，而非市场层面的否定结论。

---
对话详情: [已隐去工作会话链接]
