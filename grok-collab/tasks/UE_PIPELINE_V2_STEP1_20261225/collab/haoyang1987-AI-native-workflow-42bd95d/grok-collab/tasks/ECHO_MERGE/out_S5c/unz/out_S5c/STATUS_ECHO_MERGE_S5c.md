结论：PASS

本轮完成 ECHO_MERGE S5c「漫画补回·只本地」：以 S5b-3 底座解压到 `work\out_S5b_3\`，在主站 `src/app` 增加漫画入口、漫画场景页和带漫画的单词卡路由；S4d 的 390 页索引与词页映射接入 `content/comics_s4d.json`。未改词库数值、未回写 `in\`、未改写 `C:\Users\Administrator\materials_purchased\comics_webp\`，未做任何对外发布或代码推送动作。

输入核验：`in\BRIEF_S5c_COMICS_LOCAL.md` SHA256 为 `8b65e254c265e1eb919a976d6ddd1b59a672bf36119fbe2387550150f4a7c4c1`；底座 `in\box_sync_echo_S5b3.zip` SHA256 为 `383203c328090ce3eb5f29a423d9b18ec1fdd2bd3cc36e16bec2de7c9a86bbb6`；`in\SHA256SUMS_webp.txt` SHA256 为 `9dd9806914c031ecb4e627a6ed7998ec46ce7384f2cb0420023eb934521aa351`；`in\MANIFEST.json` SHA256 为 `13f66e15cf7c74f6702ad2af525edc14751dc092dccada4821d17d52753aaa6b`。`out_S5c\source_sha_check.json` 记录了 `in\comics_webp` 与只读副本的逐张核验结果：两边均 390 张、41,906,986 bytes、0 mismatch。

工作副本：从已核源的 `in\comics_webp` 生成 `work\comics_webp\`，Pillow `quality=80`、LANCZOS；390 张全部重编码，17 张长边超过 1600 的图按比例缩放，最终长边最大 1600，工作副本共 40,487,170 bytes。缩放统计见 `work\comics_resize_summary.json`，源核验见 `out_S5c\source_sha_check.json`。源图和外部只读副本均未改。

接入结果：`work\out_S5b_3\content\comics_s4d.json` 保留 S4d 的 390 页、6468/6983 映射和 515 个未匹配 gap；页面使用 `work_image` 指向工作副本。主站新增 `#comics` 漫画入口、`#comics?book=bikao&page=14` 场景页、`#comic-word?word=candidate` 漫画单词卡；单词卡作答前使用 `data-state="before"`，`.answer-panel` 隐藏且未输出完整释义。

截图与快照：`out_S5c\shots\s5c_shots.json` 含 4 张 PNG 及对应 HTML 快照。入口、单词卡、场景页均为 1280×900；手机图为 390×844、deviceScaleFactor=1。四张图的真实漫画 `naturalWidth` 均为 596；快照图片 src 均为相对 `../../work/comics_webp/...` 的本地路径，直接用 Chrome 打开仍能加载；快照检查显示单词卡保持 `before`、答案面板 `display:none`、无横向溢出。`out_S5c\s5c_checks.json` 汇总了文件存在、PNG 尺寸、图片加载、状态和溢出门。

Node 基线：在 `work\out_S5b_3\` 执行 `npm test`，25 项中 22 pass、3 fail。失败均为底座已知 fixture 缺口：`inputs\mba\question-bank.sample.json` 缺失；旧 S4 `dist\s4\comics` fixture 缺失；旧 S4b `dist\s4b\comics` fixture 缺失。其余 22 项通过，S5c 自有构建、截图、快照和漫画图片门禁全部通过，没有新增回归；原有旧产物未覆盖。

构建产物：`work\out_S5b_3\dist\site\` 为本地静态站，`build.sha256` 为 `c28567b8f2d28d52a9a810e222997e84775944c8344b0688f02e2f2e5b86a225`；另生成 `work\out_S5b_3\dist\ECHO_MERGE_S5c_v0.1.html`。站点仅引用本机工作副本，不包含漫画 webp 文件本身；`out_S5c\` 交付目录不含 `.webp`、`.pdf` 或 `materials_purchased`。

gap：515 个未匹配词只保留在 `work\out_S5b_3\out\s4d_word_page_map.json` 的 `unmapped` 数组，本轮未硬配页码。
