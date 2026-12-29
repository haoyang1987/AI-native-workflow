# TOPIC_COMIC_NAV · PASS

结论：PASS。词库页“按阅读主题找词”的 15 类主题已直接进入对应漫画场景页；可在本主题已映射的漫画页之间翻页。桌面和手机竖屏均通过验证。

时间：2026-11-14T17:14:04+08:00；session：`01a1d945-b1a3-7f90-b3b4-9dbd0ba1dc1f`；阶段：`TOPIC_COMIC_NAV`；hop：1。

## 交付与本地打开

- 站点目录：`out/dist/site/`，共 415 个文件，与浏览器实测工作树逐文件 SHA 一致。
- 在本工作目录运行以下命令，然后打开 `http://127.0.0.1:8765/#english`。该站点使用 ES modules 和 JSON，按本地 HTTP 站点运行。

```powershell
& 'C:\Users\Admin\Documents\Codex\_tools\python312\python.exe' -B -m http.server 8765 --bind 127.0.0.1 --directory out/dist/site
```

## 改动范围

| 文件（站点目录内） | 改动 |
| --- | --- |
| `views/render.mjs` | 主题链接改为 `#comics?topic=<taxonomy id>`；收集可靠映射并按漫画页过滤；增加主题页序、返回词库、零映射空态；将已有漫画图片路径解析到包内 `./comics_webp/`。 |
| `app.mjs` | 漫画路由传入主题、词条和 taxonomy；主题漫画切页后回到页首。 |
| `styles.css` | 仅增加主题漫画网格布局和返回/页序工具栏布局。 |

仅以上 3 个前端文件与底座不同，其余 412 个文件字节不变。逐行差异见 `out/FRONTEND_TOPIC_COMIC_NAV.patch`。

## 跳转与翻页规则

1. `#english` 点击主题，例如“教育学习” → `#comics?topic=education`，落地为漫画场景图和翻页控件。
2. 主题成员只取 `s4c_words.json` 的 `topics`；通过 `comics_s4d.json` 的 `wordMap.items` 主映射及已有 `all_mappings` 收集页面。按 `book_key + page` 去重，沿用冻结漫画索引的 `global_page` 顺序。一词多主题在每个对应主题分别计入。
3. 上一页、下一页和分册链接都保留 `topic`，例如 `#comics?topic=education&book=bikao&page=2`；分册切换打开该分册在本主题内的第一张已映射页。首尾页禁用对应翻页按钮；无效页参数只回退到本主题已有页面。
4. 主题页默认不进入 `#topic` 词列表或 `#comic-word` 单词卡；旧 `#topic` 深链接保留兼容。漫画词 chip 仍可进入原 `#comic-word`，作答前后展开规则保持。
5. 无主题参数的 `#comics` 继续按全量漫画浏览；练习、中译英、场景词卡答题、拼写、听写、复习、精读入口和行为保持。

## 空态与 gap

主题没有已映射页时显示“该主题暂无已映射的漫画场景页”，提供“返回词库”；不显示漫画图、不跳转别的主题、不硬配词页。未知主题参数也提供返回词库。

底座现有 15 类均有已映射页，因此空态截图使用测试服务器内存夹具：仅提供原词库真实 gap 词 `identifiable`（`s4b-word-identifiable-5198`，原主题 `history`）。生产站点和冻结数据文件没有写入夹具。原有 515 个 gap 保持不变。

## 验证与截图

- Python 从冻结词条与映射独立计算 15 类页集合；Node 逐一验证全部 3730 个主题页节点的上一页、下一页、首尾边界与主题保留。
- 本机隔离 Chrome 实际逐一点击 15 类主题，验证漫画图片、标题、页数、跨分册翻页、分册切换、浏览器后退、刷新深链接、词 chip 和答案展开。
- 桌面 `1365×1000`；手机宽 `320` / `390` CSS px 均无横向溢出，主题漫画单栏显示，翻页按钮位于图片上方。
- 11 个非目标渲染函数与底座一致；词库原场景和练习入口区域一致。浏览器另检查 `#practice`、`#cn2en`、`#spell`、`#dictation`、`#reading`、`#review`、`#comics`，无未捕获脚本异常和 HTTP 4xx/5xx。
- 所有截图已肉眼检查；`out/QA_TOPIC_COMIC_NAV.json` 保存自动验证及截图对应路由，`out/VALIDATION_TOPIC_COMIC_NAV.json` 保存交付一致性结论。

| 截图 | 说明 |
| --- | --- |
| `out/shots/01_english_desktop.png` | 桌面词库主题点击前，15 类完整展示。 |
| `out/shots/02_topic_comic_desktop.png` | 点击“教育学习”后，主题漫画场景图、286 页中的第 1 页、主题翻页与词 chip。 |
| `out/shots/03_english_mobile.png` | 手机竖屏词库，主题点击前。 |
| `out/shots/04_topic_comic_mobile.png` | 手机竖屏主题漫画，单栏场景图、返回词库和主题翻页。 |
| `out/shots/05_empty_gap_fixture_mobile.png` | 仅含真实 gap 词的测试夹具，显示零映射空态及返回按钮。 |

## 主题页数

“词数”含该主题全部词条；“漫画页数”仅含已可靠映射的去重页，不等于词数。

| 主题 | 词数 | 漫画页数 |
| --- | ---: | ---: |
| 教育学习 | 652 | 286 |
| 科技技术 | 499 | 265 |
| 经济金融 | 711 | 306 |
| 商业管理 | 614 | 287 |
| 社会公共 | 1429 | 364 |
| 环境生态 | 614 | 283 |
| 健康医疗 | 256 | 162 |
| 心理行为 | 515 | 271 |
| 法律政治 | 415 | 234 |
| 文化艺术 | 621 | 294 |
| 历史文明 | 204 | 141 |
| 日常生活 | 515 | 230 |
| 自然科学 | 645 | 302 |
| 农业食品 | 125 | 80 |
| 媒体传播 | 406 | 225 |

## 冻结校验

- BRIEF SHA256：`47d9aac973b1bdaa2d46aebec8f88cba1a67b4022c1b0ee94d9679989d79efa3`，与 `in/BRIEF_SHA.txt` 一致。
- 底座 zip SHA256：`1816ae5c28b56d290eac97968a303f646348400036b4d2baeae315a5e348f238`，交付前再次校验，原 zip 未改写。
- `build.sha256` 内容及 HTML 内 build 标识继续为底座 `2f1360ab52472f555e5871f7df6da207faa14ca05100dd785f72004aa271326c`。
- 3 个冻结数据文件及全部 390 张 `comics_webp` 与底座 zip 实际字节的 SHA 一致；漫画索引的全部 390 个工作图片路径均能解析到包内文件。完整清单见 `out/FROZEN_SHA256_TOPIC_COMIC_NAV.json`；全站交付 SHA 见 `out/SITE_SHA256_TOPIC_COMIC_NAV.json`。

| 冻结文件（站点目录内） | SHA256 |
| --- | --- |
| `content/comics_s4d.json` | `57f1dc072c58d64ffec8f9c7ae11d64b789311af3a26b0a81d422813b8d42f2d` |
| `content/s4c_topics_taxonomy.json` | `42912e87c6068dafbe0f036efd87daa2dcf9e4a37d59e733f65559cd2e010b2a` |
| `content/s4c_words.json` | `4782c32523ba0df2fc65ab0e79828b9456bca149abb07921b7de45076aac3107` |

本轮未部署、上传、发布或 commit/push，未改 Access、Cloudflare、taxonomy、打标和任何冻结数据，未触及 S6b；无待拍板事项。本地交付 PASS，线上仍保持原版本，后续部署由 runner/Jarvis 按既定流程处理。

## 临时目录保留

自动审批以 `blocked by policy` 拒绝浏览器临时配置目录的递归清理，已保留 `work/chrome_topic_qa_1794647183359/` 和 `work/chrome_topic_qa_1794647241189/`；它们不在 `out/` 交付站点中，不影响验证结论。
