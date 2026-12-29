# 两个现成索引的真实返回记录（美国 / Facebook / Tiles Survive! / 2026-08-01–10-31）

## 结论摘要

- **索引 A（旁白含 “Maggie”）**：真实返回 **total=21**，全部 21 条记录可复核（ID、时长、首次/最后监测日期、投放天数、文案、关联广告数）。**该查询返回结构中不含 asr 文本字段，因此没有任何“asr 原词”可引用**；索引词命中只说明该素材在该索引条件下被检索到，**不代表与目标片同源**。
- **索引 B（公开文案 “Why is this game so fun”）**：在品牌 + 美国 + Facebook + 窗口内，该文案只有 **3 条**素材记录（两次不同排序返回同一集合）。**其中没有任何一条的首次监测日期是 2026-07-03 或 2026-05-22**，因此“07-03 / 05-22 初见 + 约 42–60s + 同文案”的三条件定向结果为 **0 条**。
- 两条母件 `[3eb9f](https://appgrowing-global.youcloud.com/material/3eb9faa1b50b26f2c53cdcd623e25959-202)`、`[59b81](https://appgrowing-global.youcloud.com/material/59b8190e781b368c7526d83fcebd2ff6-202)` 的记录本身仍未取得（沿用上一轮结论：基础查询集无按素材 ID 读取入口）。所以“与母件文案相同”这一点**依据的是你提供的公开文案，不是本平台字段核实**。
- 未生成任何新 ID，未做全产品列表、未排榜、未做 AI 解读/转录/上传/付费调用。

## 查询出处

| 索引 | 查询条件 | 返回总量 | 用途 |
|---|---|---:|---|
| A | appBrand=`b~NqHjHasGX6VhXnJByLyA==`；area=US；media=2；2026-08-01–2026-10-31；**asr 字段包含 “Maggie”**；按关联广告数降序 | 21 | 旁白索引结果集（复用上一轮同一索引） |
| B | 同上地区/媒体/窗口/品牌；**slogan 字段包含 “this game so fun”**（另以 “so fun” + 按最近投放降序交叉验证一次） | 3 / 3（同一集合） | 公开文案定向候选 |

## 一、索引 A：旁白 “Maggie” 的 21 条真实返回记录

字段口径：时长为视频时长（秒，来自资源 info）；“首次/最后”为平台监测首末日期（min/max），不是绝对上线/停投日；“投放天数”为窗口内有投放的天数；全部记录因检索条件本身均含 Facebook(2)。

| # | 素材 ID | 时长 | 首次监测 | 最后监测 | 投放天数 | 文案（slogan 原样） | 关联广告数 |
|---:|---|---:|---|---|---:|---|---:|
| 1 | [3dacb](https://appgrowing-global.youcloud.com/material/3dacbf17a83b653b04edc4a02a4f2c59-202) | 49s | 2026-09-10 | 2026-11-25 | 64 | Best survival game 2026 \| Tiles Survive | 39 |
| 2 | [690d7](https://appgrowing-global.youcloud.com/material/690d78b45816b17349aadbdb4821c3b4-202) | 37s | 2026-05-17 | 2026-10-17 | 68 | （空） | 18 |
| 3 | [5cfae](https://appgrowing-global.youcloud.com/material/5cfaecc2068dc9fa8efc13aafdb96a01-202) | 46s | 2026-09-26 | 2026-11-16 | 52 | Tiles Survive! | 13 |
| 4 | [303cf](https://appgrowing-global.youcloud.com/material/303cfc416f28784a58a953d4d73e8a06-202) | 52s | 2026-05-22 | 2026-08-14 | 81 | Best survival game 2026 \| Tiles Survive | 9 |
| 5 | [08401](https://appgrowing-global.youcloud.com/material/0840102cce0eff45fe05a0e83a7585ff-202) | 46s | 2026-09-26 | 2026-11-03 | 39 | Tiles Survive! | 8 |
| 6 | [8a649](https://appgrowing-global.youcloud.com/material/8a649f51cd88c75d8e95008ea1dc6eb8-202) | 59s | 2026-09-10 | 2026-10-08 | 26 | Best survival game 2026 \| Tiles Survive | 8 |
| 7 | [2fa63](https://appgrowing-global.youcloud.com/material/2fa63fc571979e7a52594473753fe672-202) | 42s | 2026-06-26 | 2026-09-28 | 39 | Best survival game 2026 \| Tiles Survive | 7 |
| 8 | [55770](https://appgrowing-global.youcloud.com/material/55770fd468bc6a6509d66d04be0bd097-202) | 56s | 2026-10-08 | 2026-10-20 | 11 | Best survival game 2026 \| Tiles Survive | 6 |
| 9 | [d56b7](https://appgrowing-global.youcloud.com/material/d56b718096b5a5855425e224785fead4-202) | 55s | 2026-05-28 | 2026-08-29 | 94 | Best survival game 2026 \| Tiles Survive | 6 |
| 10 | [14bcc](https://appgrowing-global.youcloud.com/material/14bccdbfa197aed86324ef8655a10f6d-202) | 49s | 2026-10-10 | 2026-10-19 | 10 | Best survival game 2026 \| Tiles Survive | 5 |
| 11 | [31f44](https://appgrowing-global.youcloud.com/material/31f4432a4bee16443bc3168f3039dd8b-202) | 59s | 2026-05-28 | 2026-08-25 | 90 | Best survival game 2026 \| Tiles Survive | 5 |
| 12 | [0819d](https://appgrowing-global.youcloud.com/material/0819d98ee74325cd1fbb5caf57395d36-202) | 46s | 2026-10-24 | 2026-11-25 | 33 | Guys don't be addicted to games!!! | 4 |
| 13 | [d16e9](https://appgrowing-global.youcloud.com/material/d16e947fd6376fb6cac22f9ebb3f344f-202) | 46s | 2026-10-15 | 2026-11-03 | 19 | Best survival game 2026 \| Tiles Survive | 4 |
| 14 | [3c17a](https://appgrowing-global.youcloud.com/material/3c17a2ea685abc8178e53eb35ada571e-202) | 49s | 2026-09-10 | 2026-09-23 | 9 | Best survival game 2026 \| Tiles Survive | 3 |
| 15 | [7c7b2](https://appgrowing-global.youcloud.com/material/7c7b222d49bbeae2fcc27e6e7cc43151-202) | 43s | 2026-07-30 | 2026-08-20 | 14 | Best survival game 2026 \| Tiles Survive | 3 |
| 16 | [557fe](https://appgrowing-global.youcloud.com/material/557fe77a7489e5d9544b454815d13b9a-202) | 36s | 2026-07-23 | 2026-08-14 | 14 | Best survival game 2026 \| Tiles Survive | 3 |
| 17 | [9664d](https://appgrowing-global.youcloud.com/material/9664d8deb073292063da2c3dc796e4d7-202) | 55s | 2026-10-08 | 2026-10-12 | 5 | Best survival game 2026 \| Tiles Survive | 1 |
| 18 | [be154](https://appgrowing-global.youcloud.com/material/be154385dbb08f83746b933f94656cb8-202) | 55s | 2026-09-10 | 2026-09-14 | 5 | Best survival game 2026 \| Tiles Survive | 1 |
| 19 | [37150](https://appgrowing-global.youcloud.com/material/37150f3e1fcc6c79ad40c47f6c52c9e3-202) | 44s | 2026-09-10 | 2026-09-14 | 5 | Best survival game 2026 \| Tiles Survive | 1 |
| 20 | [c017e](https://appgrowing-global.youcloud.com/material/c017e775a74c08ba16e97411aad3f456-202) | 60s | 2026-08-13 | 2026-08-15 | 3 | Best survival game 2026 \| Tiles Survive | 1 |
| 21 | 7[6c8dc](https://appgrowing-global.youcloud.com/material/6c8dc5d021a6e200af11a189b5d73bb2-202) | 42s | 2026-07-30 | 2026-08-02 | 4 | Best survival game 2026 \| Tiles Survive | 1 |

补充说明（事实层）：

- 这 21 条**均未返回 asr 文本**，仅返回“命中该 asr 索引条件”这一事实；因此**无法引用任何对白原词**，也无法据此判断与 `3eb9faa1…` / `59b8190e…` 是否同片。**索引命中不代表同片**。
- 两条母件都不在这 21 条之内。
- 其中第 4 条 `[303cf](https://appgrowing-global.youcloud.com/material/303cfc416f28784a58a953d4d73e8a06-202)`（52s，首次监测 2026-05-22）在**初见日**上与你的第二个日期条件重合，但它属于索引 A（旁白索引），文案为 “Best survival game 2026 | Tiles Survive”，**不能据此认定与母件同源**。

## 二、索引 B：公开文案 “Why is this game so fun” 的定向候选

文案原样：`🔥Why is this game so fun??!?!  😂😂 🎮Play Now👏👏`（同品牌、美国、Facebook、窗口内该文案共 3 条）

| # | 素材 ID | 初见日 | 时长 | 最近投放 | 投放天数 | 画面比例 | 关联广告数 | 是否满足“07-03 或 05-22 初见 + 42–60s” |
|---:|---|---|---:|---|---:|---|---:|---|
| 1 | [c8304](https://appgrowing-global.youcloud.com/material/c8304f39059fe762d0a1c7cd1eaed9cb-202) | 2026-09-30 | 57s | 2026-11-11 | 40 | 720×1280 | 19 | 否（初见日不符；时长 57s 符合区间） |
| 2 | [b9cfb](https://appgrowing-global.youcloud.com/material/b9cfb1ffc884c4b4de804e4a0b08219b-202) | 2026-09-30 | 21s | 2026-10-18 | 19 | 360×640 | 7 | 否（初见日与时长均不符） |
| 3 | [989fb](https://appgrowing-global.youcloud.com/material/989fbf697f2ebebd321248100c2ab912-202) | 2025-11-28 | 46s | 2026-08-03 | 9 | 360×640 | 2 | 否（初见日在窗口前；时长 46s 符合区间） |

结论（按你设定的定向条件）：

- 旧片“2026-07-03 初见”或“2026-05-22 初见” + 约 42–60s + 同文案 的候选：**0 条真实命中**。
- 该文案在窗口内的真实素材只有 3 条，初见日分别是 2026-09-30、2026-09-30、2025-11-28；其中 2 条时长落在 42–60s（57s、46s），另 1 条 21s 在区间外。
- 由于 `[3eb9f](https://appgrowing-global.youcloud.com/material/3eb9faa1b50b26f2c53cdcd623e25959-202)` 自身记录未取得，“文案相同”这一关系仅来自你提供的公开文案，本平台字段未核实其归属。

## 三、缺口与不可证事项

| 项目 | 状态 | 原因 |
|---|---|---|
| 两条母件的记录（时长/活跃期/文案/相似数/广告数） | 不可得 | 无按素材 ID 读取入口；上轮四种条件组合扫描均未检出 |
| asr 原词（对白文本） | 不可得 | 列表返回不含 asr 文本字段；按你的限制不做转录或 AI 解读 |
| 相似素材 ID 清单 | 不可得 | 仅有 `similar_cnt` 计数，无明细入口 |
| 原帖 / permalink | 不可得 | 返回结构无 post/permalink 字段 |
| 索引 A 与母件的同源关系 | 未证 | 无对白文本、无画面指纹字段可比 |

## 数据边界与置信度

- 已验证事实（高置信度）：索引 A 的 21 条记录字段、索引 B 的 3 条记录字段、两次索引的检索条件与返回总量。
- 已验证的否定结论（中高置信度）：窗口内该文案素材仅 3 条，且无一符合你设定的两个初见日。
- 未证事项：索引 A 任一条与两条母件的同源关系；两个母件自身字段。
- 未做：曝光排行、月榜、全产品列表、ID 推断生成、AI 解读、转写、上传、付费功能调用。


---
对话详情: [已隐去工作会话链接]
