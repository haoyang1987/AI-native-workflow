# STATUS · ECHO_MERGE S4d「四册漫画并入」

更新时间：2026-11-05 Asia/Shanghai；阶段 S4d-1；hop=1；模型 gpt-6-astra / max / default；未开 priority。

## 交付结论

S4d-1 的 A–D 已完成：390 页场景索引、词→册/页映射、S4c topics/Unit 导航挂接、单文件 HTML、作答前隐藏答案、iPad 竖/横截图。切图沿用 runner/box 已提供的 `../materials_purchased/comics_webp/`，未重切、未写入切图目录。

## 场景名与切图核对

- `out/s4d_comics_index.json` 共 390 条，五册页数为：必考 111、基础 136、简单基础 65、超纲 60、补充 18。
- 每页都有 `scene_title` 与合法 `title_source`；来源计数：`text_layer` 372、`title` 18、`待命名` 0。
- `scene_title` 与 `runner/text_layer_titles.json` 逐页一致；图片路径只指向 `../../materials_purchased/comics_webp/<book_key>/page_NNN.webp`，清单 390 页与 MANIFEST 一致。
- 授权字段统一为 `purchased-personal-use`；PDF、原图、webp 未复制进交付目录或 zip。

## 词页映射与导航

- `out/s4d_word_page_map.json`：总词条 6983，已映射 6468，未映射 515，覆盖率 `0.926249`。
- 映射优先采用 S4c `comic_page`；同一词多页保留 `all_mappings`，无漫画页来源的词进入 `unmapped`，没有硬编页码。
- 反例保留 4 条：2200核心词 Unit 无漫画页（`identifiable`、`defense`）、同一词多页（`adj.`）及对应无漫画册说明。
- `out/s4d_nav.json` 保留 S4c 七册顺序、Unit 与 topics 分类；484 个 Unit 中 351 个带漫画页入口，HTML 可从 Unit 入口跳到 `#comic-<book_key>-<page>`。

## HTML、截图与测试

- `dist/ECHO_MERGE_S4d_v0.1.html` 为单文件、无外链，内联 S4d 数据；页面默认 `data-state="before"`，释义、例句和选项在点击“显示释义并作答”前隐藏。
- Playwright Chromium 截图已生成：`s4d_01_nav_reach.png`、`s4d_02_card_no_answer_before.png`、`s4d_03_ipad_portrait.png`、`s4d_04_ipad_landscape.png`；`shots/s4d_shots.json` 为 `passed=true`、`pageErrors=[]`。导航证据为 `必考词 / Unit1-1 → #comic-bikao-1`，图片自然宽度 596。
- `node --test 'tests/**/*.test.mjs'`：27/27 通过；其中 S4d 专项 3/3 通过。runner preflight 的 `gate_selftest` 已通过。

## 事实 / 待验证

- 事实：底座 `box_sync_echo_S4c.zip` SHA 与 `runner/BASE_S4c_ZIP_SHA.txt` 均为 `6f498515cd4f24e6ac76eac97e0d839a92eb285237c611e137026180702e3448`；S4/S4b/S4c 冻结 SHA 未变化；本轮未写 `runner/EXIT*`、`RUNNING*` 或 `box_sync`。
- 待验证：runner 在本会话退出时重算 `EXIT_ECHO_MERGE_S4d.flag` 证据 SHA、mtime、冻结件和材料清单；本地已先完成相同产物与截图检查。

## BRIEF 三栏建议

- 当前一步：S4d A–D 产物与自检证据已齐，等待 runner 执行终态门禁并写 runner 侧结果。
- 下一步：若终态门禁 PASS，交 Jarvis 抽查并进入后续流程；若门禁 FAIL，按失败项开 S4d-2 修复，不重切图。
- 软注：390 页均有文字层或页内标题来源，无待命名页；补充册标题保留原始全宽字母/符号，不做无来源清洗。
