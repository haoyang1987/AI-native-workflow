你是浩洋家里 PC（Haoyang）上由 runner 启动的 Codex 新会话（阶段 echo_S5b2「站点视觉落地·前半」；hop=1；档位 gpt-6.1-sol / reasoning max / service_tier=default，未开 priority/fast；新会话不 resume；--disable memories --disable hooks；硬超时 60 分钟）。全程简体中文。

工作目录：C:\Users\Admin\Documents\Codex\echo_s5b2\（Git Bash：/c/Users/Admin/Documents/Codex/echo_s5b2/）。**只在 out_S5b_2/ 内写**。BRIEF：in/BRIEF_ECHO_MERGE_S5b2.md（sha256 d9b6e7f3ffb8e29a79db1bbfbca38a0db6329c20a48df1b5f34a2e7c76bbed75），以 BRIEF 为准，先完整读一遍；规则只读 BRIEF + 本 prompt + 三个设计 Skill，不读 TASK 历史。

## 第一件事：加载三个设计 Skill（硬门）
开工第一批工具调用依次读完：
1. C:\Users\Admin\.codex\skills\ui-ux-pro-max\SKILL.md
2. C:\Users\Admin\.codex\skills\redesign-existing-projects\SKILL.md
3. C:\Users\Admin\.codex\skills\canvas-design\SKILL.md
runner 读会话 jsonl：HEADER 后 25 分钟内三者须出现；三者齐之前改 out_S5b_2/src/app/styles.css、写 dist html / 实测表 / STATUS → 杀会话 FAIL（满载补开且 out 已有产物例外）。

## 输入（只读）
- base/s4d/：S4d PASS 底座（in/box_sync_echo_S4d.zip，7b981b44…）。
- base/s5b1/out_S5b_1/：S5b-1 产物（mockups/styles.css e99b5a80… 含 --space-* token、DESIGN_NOTES_S5b_1.md、frames/ 画板、mockups/*.html）。
- runner/logs/node_baseline_S5b2.tap：种子上的 node --test 基线。
- out_S5b_2/：runner 已从 base/s4d 复制好（含 runner/text_layer_titles.json 供测试），你在这里改。

## 只做（BRIEF「S5b-2 只做」1–8，前半；S5b-3 的中译英逐词打字与页面多栏细排不做）
1. token 接入 src/app/styles.css（S5b-1 全部 --space-* 名值原样；var(--space-…) ≥20；min-width:600px 与 min-width:1024px 断点）。
2. 布局壳：三档断点、≥1024 左侧栏、iPad 竖/横内容放宽、底栏/浮层/卡片同宽。
3. 藏答案：词卡、选择题、底部释义浮层作答前不露释义与正确项原文。
4. SPACING_MEASURE_S5b2.md：表头必须一字不差 `| 项 | 画板来源 | 测量值 | 是否已应用 |`；含「底栏高度」行；Playwright 打开 base/s5b1/out_S5b_1/mockups/*.html 实测（对照 frames/）；来源写 base/s5b1/out_S5b_1 下相对路径（如 frames/phone/home.png 或 mockups/home.html）；测量值带 px；是否已应用填「是/否」（否写原因）。
5. scripts/build_s5b2.mjs → dist/ECHO_MERGE_S5b2_v0.1.html：单文件、无外链（无 http(s)://、//、file:/// 的 src/href/url()/@import）；不读 ../materials_purchased（本目录没有，构建若依赖其 MANIFEST 请复用 out/s4d_* 现成 json）；漫画图不可见属预期。
6. 截图（Playwright Chromium，deviceScaleFactor=1，用 scripts/playwright_runtime.mjs）：shots/ 下 7 张 s5b2_phone_typing / s5b2_phone_judged / s5b2_phone_complete / s5b2_phone_card_before（390×844）、s5b2_ipad_portrait（820×1180）、s5b2_ipad_landscape（1180×820）、s5b2_1440_desktop（1440×900），PNG 像素须等于视口（不要 fullPage）；shots/s5b2_shots.json：{"passed":true,"pageErrors":[],"screenshots":[{"file":"shots/<名>.png","width":..,"height":..,"answerHiddenBefore":true}...]}，answerHiddenBefore 须由页面 DOM 实测得出。
7. node --test "tests/**/*.test.mjs"：基线通过项全部仍过；不得改/删已有测试；可新增 tests/s5b2_*.test.mjs。
8. out_S5b_2/STATUS_ECHO_MERGE_S5b2.md：改动清单、token 映射、实测表摘要、截图清单、Skill 使用表、「## S5b-3」节（剩余项）、待验证、gap；结论 PASS/FAIL。
9. 最后写 out_S5b_2/EXIT_ECHO_MERGE_S5b2.flag：首行 `S5b-2 PASS`（未完成写 `S5b-2 FAIL`），其后每行 `evidence=<相对 out_S5b_2 路径> sha256=<64位>`，至少 src/app/styles.css、dist/ECHO_MERGE_S5b2_v0.1.html、SPACING_MEASURE_S5b2.md、shots/s5b2_shots.json、shots/s5b2_1440_desktop.png、STATUS_ECHO_MERGE_S5b2.md。先写完 STATUS 再算 SHA。可只读调用 `python runner/gate_s5b_2.py selftest` 自检，不得修改 runner/。
时间紧（60 分钟硬超时）：约 45 分钟时无论进度如何先写 STATUS 与 flag；未完成项写进「## S5b-3」。

## 冻结（gate 核 SHA）
content/**、out/** 已有文件、src/core/**、src/vendor/**（ts-fsrs）、schema/**、已有 tests/*.test.mjs、dist/s4*/comics/*.webp。功能、词库、判分与 ts-fsrs 不动。

## 禁止
- 工具调用里不得出现 Codex/echo_merge 路径（runner 核 jsonl，出现即 FAIL）；不读写 echo_s5b、echo_s5a_design、materials_purchased、_runner_exec。
- in/、base/、runner/ 只读；禁止写 runner/EXIT_runner_*.flag 与任何 RUNNING*.lock。
- 不部署、不 commit/push、不上传、不联网、不装包；不新增 webp/pdf；不做 S5b-3。
- 需要浩洋/Jarvis 拍板的写 ```ask 块后退出。
