# Foundation: Galactic Frontier — 隔间走廊开头同源剪本检索（美国 / Facebook / 2026-08-01–10-31）

## 结论摘要

- **按“高度特征组合”的检索接口不存在。** 平台现有画面标签（resourceElement）共 52 项，全部为粗粒度类目，**不含**蓝色短发、太空站、卫生间/隔间、洗手间/淋浴/厕门、绿色液体中的任何一项；最接近的只有 Crew、Gates、Three-part Horizontal/Vertical Split Screen、3D、Fiction Style、Man/Woman，无法组合出你要求的特征型检索，也不能据此证明同源。
- **“Kepler is under attack”的 OCR/ASR 索引在本产品、本期内为 0 命中**：旁白字段包含 “Kepler” 返回 total=0；关键词 “Kepler” 返回 total=0。
- **逐秒画面描述字段只有“按素材 ID 取回”这一入口，没有“按描述文本反查素材”的检索入口**；而取回该字段需要调用 AI 解读类能力，你已明确排除，因此**本轮无法读取任何候选的画面描述来验证同源**。
- 结果：**可列出的同源候选 0 条**，没有可复核的新 ID、无详情页可指向（除你给的母件本身）。不生成推断 ID。

## 检索接口核查

| 路径 | 是否存在 | 证据 | 结论 |
|---|---|---|---|
| 画面描述字段“反查素材”（按描述文本搜索） | 无 | 素材检索仅支持关键词、文案/旁白/开发者/域名等指定字段的高级检索；画面描述不作为可检索字段 | 不存在该接口 |
| 按素材 ID 读取已存画面描述 | 有，但需 AI 解读类调用 | 该字段仅在“素材卖点/AI解读”批量取回时返回，需传入素材 ID | 你已排除该能力，本轮不调用 |
| 画面标签（resourceElement）组合检索 | 有接口，但标签粒度不足 | filterOptions 返回 resourceElement 全量 52 项 | 无法表达你要求的特征 |
| OCR/ASR 文本索引检索 | 有接口（旁白字段包含式） | 以 “Kepler” 检索返回 total=0 | 本期内该索引无此文本 |

## 一、现有画面标签体系核查（52 项全量）

| 类别 | 现有可用标签 | 与你要求特征的差距 |
|---|---|---|
| 人物 | Character Gender / Character Face / Character Age Group / Character Type / Number of Characters / Man / Woman / Crew / Solo / Group / Youth / Middle-aged / Senior / Caucasian Face / African Face / Asian Face | 只能描述性别、人数、人群，**不能描述“蓝色短发”**（无发色、发型标签） |
| 场景 | Real Scene / 2D / 3D / Fiction Style / Realist Style / Anime Style / Western Style / Dark Style / Ice & Snow / Gates | **无太空站、无卫生间/隔间、无洗手间/淋浴/厕门**；Gates 语义为门/闸类通用标签，不能等同隔间门 |
| 构图/画面 | Three-part Horizontal Split Screen / Three-part Vertical Split Screen / Visual Elements / Visual Format / Visual Style | 仅有“三分屏”这类结构标签，无法锁定“隔间走廊”内容 |
| 道具/物件 | Weapon / Cold Weapon / Firearm / Vehicle / Automotive / Motorcycle / Phone / Coin / Cash / Animal | **无绿色液体、无舱室、无淋浴设施** |
| 其他 | Sub-gameplay / Holiday Atmosphere（Christmas、Halloween）/ Zombie / Ninja / Anime Characters / Pixel Style / Minimalist style / Classic Chinese style / Western Style 等 | 与本片特征无关 |

说明：上述为标签枚举层面的核查结论；**没有执行任何“靠近似标签凑特征”的检索**，因为候选无法排除噪声、也无法证明同源，会违反你“只列有实际返回的同源候选”的要求。

## 二、OCR / ASR 索引核查（“Kepler is under attack”）

| 检索 | 条件 | 返回 | 说明 |
|---|---|---:|---|
| 旁白字段包含 “Kepler” | 品牌 `mqqNcnqS6bgQGSXJeGfsRw==` + US + Facebook(2) + 2026-08-01–10-31 | **0** | 该期内该产品的旁白索引无此文本 |
| 关键词 “Kepler” | 同上（品牌内） | **0** | 关键词路径同样无命中 |
| （历史对照）关键词 “Kepler is under attack” | 同地区/媒体/窗口，但**未限品牌** | 34 | 返回项文案为 “😱Your ship is under attack‼️”，属关键词模糊命中（ship/attack 等词），**不是** OCR/ASR 命中，不能作为出处 |

结论：**画面内字幕 “Kepler is under attack” 目前只能从母件自身的画面描述字段读到，未被索引成可反查其他剪本的检索词。**

## 三、同源候选清单

| 序号 | 素材 ID | 详情页 | 进入候选的原因 | 时长 | 出现区间 |
|---|---|---|---|---|---|
| — | — | — | — | — | — |

**本轮 0 条。** 原因：特征型检索接口不存在、标签粒度不足、OCR/ASR 索引 0 命中、且无“按描述反查”接口。按你的要求，不回到同发行文案路径（上一轮已列过的 3 条同文案更长视频不再计入候选），也不返回同产品全量列表。

## 四、母件 0–12 秒的已存画面描述（机器描述，复用本轮会话已取回内容）

对象：`[cdcce](https://appgrowing-global.youcloud.com/material/cdcced3886e819362c98cbc105ba497f-202)`
字段来源：平台的逐段画面描述（机器生成），**不是**本轮新增解读；以下为该字段上一轮已返回、我上一轮已提取的要点。

| 时段 | 已存字段要点（机器描述） |
|---|---|
| 0–11s | 三格分屏；浴室淋浴间场景；机械人角色；蓝发机械人；地面格栅；冷色调 |
| 11–12s | 该分段在字段中存在；上一轮引述未展开其文字，本轮不补写、不推断 |
| 12–13s | 上下分屏；演播台/主播；陨石撞击行星、飞船飞越星球；出现英文警示语，字段原文引用 “Kepler is under attack”；底部标注 “NOT ACTUAL GAMEPLAY” |

覆盖边界（须注意）：
- 该字段只覆盖部分时间段；母件其他时段（如 24–33s、35–39s、42–48s 等）在返回中为空。
- 字段文本本身未在本轮重新取回，因此上表是**上一轮已提取要点的复述**，不是逐字原文引用；本轮不重新调用取回能力（按你的限制）。
- 该字段为平台机器生成描述，不是广告主提供素材说明。

## 五、广告主原文（与机器描述分开）

| 项目 | 内容 | 来源字段 |
|---|---|---|
| 母件投放文案 | “The wait is over! 🚀 #Foundation is NOW LIVE! Build your empire among the stars! ✨” | creative.slogan（上一轮已取回） |
| 落地页/原帖文案 | 数据不可得 | 无 post/permalink 字段 |
| 广告主自述素材说明 | 数据不可得 | 返回结构无该字段 |

## 数据边界与置信度

- 已验证事实（高）：resourceElement 全量 52 项标签清单；旁白包含 “Kepler” 与关键词 “Kepler” 在品牌+US+Facebook+窗口内均为 0 命中；不存在按画面描述反查素材的接口。
- 已验证的否定结论（中高）：本期该产品在美国 Facebook 的公开视频中，无任何记录在可检索文本索引里出现 “Kepler”。
- 未证事项：是否存在**画面同源但文本不同**的其他剪本。这类剪本无法通过任何现有可检索字段被发现，只能靠画面描述或人工比对；前者需按 ID 取回（你已排除），后者不在本轮范围。
- 未做：AI 解读/卖点取回、转写、上传、付费功能、曝光排行、月榜、全产品列表、推断生成 ID。
- 结论置信度：接口与索引层面的否定结论为高；"同源剪本为 0" 属**能力受限下的零结果**，不等于库内不存在。

---
对话详情: [已隐去工作会话链接]
