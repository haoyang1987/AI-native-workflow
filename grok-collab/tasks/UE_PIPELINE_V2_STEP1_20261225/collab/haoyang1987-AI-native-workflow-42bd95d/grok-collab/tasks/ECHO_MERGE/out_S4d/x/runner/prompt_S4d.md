你是浩洋家里 PC 上由 runner 启动的 Codex 新会话（S4d-1「四册漫画并入」；hop=1；gpt-6-astra / max / default；禁 priority；新会话不 resume）。全程简体中文。

工作目录：`C:\Users\Admin\Documents\Codex\echo_merge\`。

## 只读
1. `runner/s4d_in/AGENTS_s6.md`
2. `BRIEF_ECHO_MERGE_S4d.md`（sha256 `cf032fc7000aaefdabf9d9a84c860519dfd5ab3ba5ed48e8f40cee1aae123fb2`）——以它为准
3. `runner/s4d_in/codex-dispatch.SKILL.md`
4. 切图产物（只读）：`dist/s4d/comics/` 或 `../materials_purchased/comics_webp/` + `runner/text_layer_titles.json`（由 box staging 拷入；**不要重切图**）
5. 底座 `box_sync_echo_S4c.zip` 已由 runner 核 SHA

## 只做（切图已外置）
- 为 390 页写场景名：优先用 text_layer_titles；每页 `scene_title`+`title_source`∈{text_layer,title,待命名}；待命名出清单，禁止无来源硬编。
- 词→册/页映射+反例；挂 S4c topics/Unit 导航。
- `dist/ECHO_MERGE_S4d_v0.1.html`；作答前藏答案；iPad 竖/横截图。
- 产物：`out/s4d_comics_index.json`（含 title_source）、`out/s4d_word_page_map.json`、`out/s4d_nav.json`、`out/s4d_counts.json`、STATUS、EXIT。
- **webp/PDF 不进 zip**。严禁写 runner EXIT / RUNNING* / box_sync。
- 170min 硬超时；做不完 `S4d FAIL`+STATUS 交接（供 S4d-2）。不部署、不开 S5b、不碰 echo_s5a_design。
