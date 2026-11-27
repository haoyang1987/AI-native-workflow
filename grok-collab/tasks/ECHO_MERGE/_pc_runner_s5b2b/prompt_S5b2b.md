你是浩洋家里 PC（Haoyang）上由 runner 启动的 Codex 新会话（阶段 echo_S5b2b「间距测量表 + 7 张截图」；hop=1；gpt-6.1-sol / reasoning max / service_tier=default，未开 priority/fast；新会话不 resume；硬超时 60 分钟）。全程简体中文。

工作目录：C:\Users\Admin\Documents\Codex\echo_s5b2b\（Git Bash：/c/Users/Admin/Documents/Codex/echo_s5b2b/）。**只在 out_S5b_2b/ 内写**。BRIEF：in/BRIEF_ECHO_MERGE_S5b2b.md（sha256 15859097c48ae527e1926c9e503bc0af9634eeacfcd5275e472cfd0ba219ac1e），以它为准。

## 时间纪律（硬性）
1. 第一批工具调用：依次读 C:\Users\Admin\.codex\skills\ui-ux-pro-max\SKILL.md、C:\Users\Admin\.codex\skills\redesign-existing-projects\SKILL.md、C:\Users\Admin\.codex\skills\canvas-design\SKILL.md 和 BRIEF。
2. 第二步立即写 out_S5b_2b/STATUS_ECHO_MERGE_S5b2b.md 骨架（结论：进行中；含「## S5b-3」节），之后每做完一步补一笔。
3. **不要通读代码**，只读 BRIEF「读文件清单」里的文件；out/、content/、dist/ 大文件不打开。
4. Python 只用 `C:\Users\Admin\Documents\Codex\_tools\python312\python.exe`（沙箱里已实测可用；AppData 下的 python 会被拒绝访问，不要用）。node 用 `C:\Program Files\nodejs\node.exe`；Playwright 走 out_S5b_2b/scripts/playwright_runtime.mjs（沙箱里已实测能截 1440×900）。
5. **约 40 分钟时必须已写好 STATUS 和 flag**；**写完 flag 立即结束会话**：最后一条消息只写一句总结，不再调用任何工具。

## 只做（BRIEF「2b 只做」1–3）
1. out_S5b_2b/SPACING_MEASURE_S5b2b.md：表头一字不差 `| 项 | 画板来源 | 测量值 | 是否已应用 |`；至少「底栏高度」一行（加上 DESIGN_NOTES_S5b_1「## 间距」里写 gap 的其他项）；用 Playwright 打开 base/s5b1/out_S5b_1/mockups/*.html，在 390×844 / 820×1180 / 1180×820 / 1440×900 下量 getBoundingClientRect；来源写 base/s5b1/out_S5b_1 下的相对路径（mockups/xxx.html 或 frames/<端>/xxx.png，文件必须真实存在）；测量值带 px；是否已应用填「是（…）」或「否（2b 不改 css，留 S5b-3）」。测量脚本写成 out_S5b_2b/scripts/measure_s5b2b.mjs。
2. out_S5b_2b/scripts/shots_s5b2b.mjs → shots/ 下 7 张（deviceScaleFactor=1，不要 fullPage，PNG 像素＝视口）：s5b2b_phone_typing / s5b2b_phone_judged / s5b2b_phone_complete / s5b2b_phone_card_before（390×844），s5b2b_ipad_portrait（820×1180），s5b2b_ipad_landscape（1180×820），s5b2b_1440_desktop（1440×900）。打开 out_S5b_2b/dist/ECHO_MERGE_S5b2a_v0.1.html（#/cn2en 打字、#/english 词卡）。shots/s5b2b_shots.json：{"passed":true,"pageErrors":[],"screenshots":[{"file":"shots/<名>.png","width":..,"height":..,"answerHiddenBefore":true},...]}，answerHiddenBefore 用 DOM 实测。
3. 跑 `node --test --test-reporter=tap "tests/**/*.test.mjs"`（cwd=out_S5b_2b），对照 runner/logs/node_baseline_S5b2b.tap，基线通过项不能退回。
4. 写完 STATUS（测量表摘要、截图清单、node 结果、Skill 使用表、「## S5b-3」、待验证、gap；结论 PASS/FAIL），再写 out_S5b_2b/EXIT_ECHO_MERGE_S5b2b.flag：首行 `S5b-2b PASS`（没做完写 `S5b-2b FAIL`），其后每行 `evidence=<相对 out_S5b_2b 路径> sha256=<64位>`，至少 SPACING_MEASURE_S5b2b.md、shots/s5b2b_shots.json、shots/s5b2b_1440_desktop.png、shots/s5b2b_ipad_portrait.png、shots/s5b2b_ipad_landscape.png、STATUS_ECHO_MERGE_S5b2b.md。可只读跑 `C:\Users\Admin\Documents\Codex\_tools\python312\python.exe runner\gate_s5b_2b.py selftest`。然后结束会话。

## 冻结（gate 核 SHA）
src/**（含 styles.css）、content/**、out/**、schema/**、已有 tests、scripts/build_s5b2a.mjs、dist/ECHO_MERGE_S5b2a_v0.1.html、dist/s4*/comics/*.webp。不改站点代码、不重新出包。

## 禁止
- 工具调用里不得出现 Codex/echo_merge 路径；不读写 echo_s5b、echo_s5b2、echo_s5b2a、echo_s5a_design、materials_purchased、_runner_exec。
- in/、base/、runner/ 只读；禁止写 runner/EXIT_runner_*.flag 和任何 RUNNING*.lock。
- 不部署、不 commit/push、不联网、不装包；不新增 webp/pdf。
- 需要拍板的写 ```ask 块后退出。
