# BRIEF · ECHO 主题分类跳到对应漫画页
- 日期：2026-11-14（Asia/Shanghai）；hop=1；派活：Web前端开发；执行：家里 PC（Haoyang）Codex
- 档位：gpt-6.1-sol max，speed=default（priority 禁开）
- 底座：现网 S5d 块 B（learn.haoyang-lab.org version b099b58f-29e2-4fa1-b780-01f8ab6a059c；合并包 `/workspace/tasks/ECHO_MERGE/out_S5d/box_sync_echo_S5d_A2_r3.zip` sha256=1816ae5c28b56d290eac97968a303f646348400036b4d2baeae315a5e348f238；buildSha=2f1360ab52472f555e5871f7df6da207faa14ca05100dd785f72004aa271326c）
- 只读 AGENTS §6 + 本 BRIEF，不读 TASK 历史。本轮不部署、不改 Access、不开 S6b。

## 0. 为何改
浩洋 2026-11-14 15:31（英语学习群）原话：「这个部分跳转之后的页面不太对，在这选了分类之后应该跳到对应的漫画页面上。」
现网词库页（`#english`）主题页签的链接是 `#topic?topic=`，点进去是「主题词列表」，再从词条进漫画词卡。他要的是：选完分类直接进入该主题对应的漫画场景页。

## 1. 目标
点某个主题分类后，进入该主题对应的漫画场景页（与 `#comics` 同级的场景图+翻页，不是主题词列表，也不是先落到 `#comic-word` 词卡）。用现有词条 `topics` + `comics_s4d.json` 的 wordMap（word→book_key+page）收集该主题下已映射的漫画页，按页浏览。一词多主题则在各类都计入。类目仍以 taxonomy 15 类为准，不新增类、不改名、不重打标、不改词库/漫画数据文件。

## 1.1 口径写死（勿改默认）
- 落地必须是该主题对应的漫画场景页（`#comics` 或带主题过滤的同等场景图+翻页）。禁止改成 `#comic-word` 漫画单词卡，也禁止「打开该主题第一个已映射词的单词卡再左右切词」作为默认。
- 主题词列表不再作为默认落地，也不必保留为必经入口。
- 浩洋所附两张图是 2026-11-04 23:34–23:35 iPad 上的中译英句卡（「我每天早上读十分钟」）和练习里场景词卡（outline）；当时底栏还没有「漫画」页签，和今天这句不能直接对上。本轮仍按现网词库「按阅读主题找词」主题页签这条路径改，不要改练习 / 中译英 / 场景词卡答题页。若核对后判断他指的是别的入口，停并报 Jarvis，不要自行扩范围。

## 2. 硬门
- 从词库页（或同等入口）点主题分类，落地页必须是漫画场景页：可见该页漫画图，可在该主题下的漫画页间翻页。不要再进入 `#topic` 主题词列表作为默认落地。
- 515 个无可靠映射的词保持 gap，不硬配；某主题若没有任何已映射漫画页，给空态说明并提供返回，不得假造页面。
- 漫画页上的词 chip 仍可进 `#comic-word`；拼写/听写、复习、精读等其它入口行为不变。
- 手机竖屏与桌面都可用；不改 Access、不上传、不发布、不改 Cloudflare。
- 不得覆盖 S5d 已核包 zip 1816ae5c…、EXIT_S5d_B 及更早 EXIT。产物放到 `/workspace/tasks/ECHO_MERGE/out_topic_comic_nav/`。

## 3. 交付
- 本地可开的站点包（或工作树 dist/site）+ 简短 STATUS（简体中文）。
- 截图至少 2 张：①词库页点某一主题分类前；②跳转后是该主题的漫画场景页（不要词列表）。
- EXIT：`EXIT_TOPIC_COMIC_NAV.json`={result,session,stage:"TOPIC_COMIC_NAV",evidence:[{check,path,sha256}]}，UTF-8 无 BOM。不符则 FAIL。
- 完成后把证据拷回上述目录，报 Jarvis 核收。核收通过后再由 Jarvis 问浩洋是否部署到 learn.haoyang-lab.org。回滚目标仍是现网 b099b58f… / 此前 S5b-3 dc0a4573…。
