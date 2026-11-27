你是浩洋家里 PC（Haoyang）上由 runner 启动的 Codex 新会话（阶段 TOPIC_COMIC_NAV；hop=1；gpt-6.1-sol / reasoning max / service_tier=default，未开 priority/fast；新会话不 resume；硬超时 45 分钟）。全程简体中文。

工作目录：C:\Users\Admin\Documents\Codex\echo_topic_comic_nav\（Git Bash：/c/Users/Admin/Documents/Codex/echo_topic_comic_nav/）。只在本目录的 work/ 与 out/ 内写。只读 AGENTS §6（in/AGENTS.md 的 §6）+ BRIEF in/BRIEF_TOPIC_COMIC_NAV.md（磁盘 sha256 必须以 in/BRIEF_SHA.txt 为准，现为 47d9aac973b1bdaa2d46aebec8f88cba1a67b4022c1b0ee94d9679989d79efa3）。不读 TASK 历史。

底座 zip 已放在 in/box_sync_echo_S5d_A2_r3.zip，sha256 必须是 1816ae5c28b56d290eac97968a303f646348400036b4d2baeae315a5e348f238。先核 SHA 再解压到 work/dist_site/（zip 内路径为 dist/site/…）。buildSha 内容必须是 2f1360ab52472f555e5871f7df6da207faa14ca05100dd785f72004aa271326c。不要改、不要覆盖这份 zip。

Python 只用 C:\Users\Admin\Documents\Codex\_tools\python312\python.exe。node 用 C:\Program Files\nodejs\node.exe。约 35 分钟必须开始收尾；写完 EXIT 立即结束会话，最后一条消息只写一句总结，不再调用工具。

## 只做
把词库页（#english）「按阅读主题找词」主题页签的默认跳转，改成该主题对应的漫画场景页（与 #comics 同级：场景图 + 在该主题已映射页之间翻页）。不要再默认进 #topic 主题词列表，也不要默认进 #comic-word 单词卡，禁止「打开该主题第一个已映射词再左右切词」作为默认落地。口径见 BRIEF §1.1，勿改默认。

实现要点：用现有词条 topics + comics_s4d.json 的 wordMap（word→book_key+page）收集该主题下已映射的漫画页（一词多主题各类都计入），按页浏览。类目以 taxonomy 15 类为准。某主题若没有任何已映射页：空态说明并提供返回词库，不得假造页面。515 个无可靠映射的词保持 gap，不硬配。漫画页上的词 chip 仍可进 #comic-word。拼写/听写、复习、精读、练习、中译英、场景词卡答题页行为不变。不要改练习 / 中译英入口。

不要改 taxonomy、不重打标、不改词库/漫画数据文件（content/s4c_words.json、content/s4c_topics_taxonomy.json、content/comics_s4d.json 及 comics_webp 的字节必须与底座冻结 SHA 一致）。只改必要的前端（如 views/render.mjs、app.mjs、styles.css）。手机竖屏与桌面都可用。

## 交付（写到 out/，最后由 runner 拷到 box）
- 可本地打开的站点目录 out/dist/site/（或同等包），不要覆盖 in/ 里的底座 zip。
- out/STATUS_TOPIC_COMIC_NAV.md：简体中文 UTF-8，结论 PASS 或 FAIL，写清改了哪些文件、跳转规则、空态、截图说明。
- 截图至少 2 张，放到 out/shots/：①词库页点某一主题分类前；②跳转后是该主题的漫画场景页（不要词列表，不要漫画单词卡）。建议再补一张空态（若容易构造）不作硬门。
- out/EXIT_TOPIC_COMIC_NAV.json：UTF-8 无 BOM。字段 result（PASS|FAIL）、session、stage:"TOPIC_COMIC_NAV"、evidence 列表每项 {check,path,sha256}（path 相对本工作目录或 out/）。至少包含 STATUS、两张截图、改动后的前端源码、build.sha256、冻结的三个数据文件。

## 禁止
- 不部署、不改 Access、不开 S6b、不 commit/push、不把漫画推到公开仓。
- 不得覆盖 S5d 已核包（in/box_sync_echo_S5d_A2_r3.zip 及任何名为 box_sync_echo_S5d_* 的已核包）、不得改写 EXIT_S5d_B 及更早 EXIT。
- in/、runner/ 只读；禁止写 runner/EXIT_runner_*.flag 和任何 RUNNING*.lock。
- 需要拍板的写 ask 块后退出。
