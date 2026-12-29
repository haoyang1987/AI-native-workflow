# S4b 词库主题分类检查（只诊断）· 2026-11-05 Asia/Shanghai
数据：out_S4b/box_sync_echo_S4b.zip → /tmp/s4b/out/s4b_words.json，items=6983。

## 结论：没有主题分类
- 字段：id/kind/subject/domain/book/word/ipa/…/difficulty/tags/source/sources。**无 topic/theme/category/scene 字段**。
- domain 全部="考研词库全量"，book 全部="kaoyan"，tags 全部=["s4b","vocabulary","purchased-personal-use"] → 均为常量，不能分类。
- 仅有的分组是 **来源分册+Unit**（sources[].book/unit/comic_page）：5528大纲 5528、基础词 2320、2200核心词 1871、必考词 1847、简单基础词 1113、超纲词 1029、补充词 254（一词可多源）。有具体 Unit 的 6573/6983=94.1%；带 comic_page 6468（92.6%）。这是「词频/难度分册+顺序单元」，**不是语义主题**。

## 资料本身有没有主题体系
- 红宝书目录 xlsx：只有「Unit→漫画页码」映射（必考111/基础136/简单基础65/超纲60 条），无主题名；超纲词按字母 A–Z 分组。
- 配套练习 PDF：按 Unit 分课，无主题标题。
- 漫画：box 上只有《补充词1-18漫画版》（其余分册漫画不在 materials_purchased）；每页一个多格场景（如 "Eden Academy"），s4b_comics.json 已有页→词映射，但没有场景主题名字段。
- 结论：**购买资料不自带语义主题分类**；可直接复用的只有 分册(难度层) × Unit × 漫画页（场景）。

## 补分类建议
1. 先用现成结构做两级导航：分册（简单基础→基础→必考→超纲/补充，即难度）→ Unit/漫画页（场景卡），零成本，覆盖 94%。
2. 再加语义主题字段 topic（如 教育/科技/经济/社会/环境/健康/心理/法律/文化/日常…约 12–15 类，贴合考研阅读题材）：用释义+例句做 LLM/词向量批量打标，人工抽检 5%；允许多标签。
3. 补充词漫画页可人工起场景名（18 页，量小）写入 s4b_comics.json 的 scene_title。
4. 剩余 410 条仅 5528大纲/补充 无 Unit 的词，归入「大纲补充」桶。
