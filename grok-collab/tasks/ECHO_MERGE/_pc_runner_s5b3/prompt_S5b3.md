你是浩洋家里 PC（Haoyang）上由 runner 启动的 Codex 新会话（阶段 echo_S5b3「侧栏高度落 css + 单独完成页」；hop=1；gpt-6.1-sol / reasoning max / service_tier=default，未开 priority/fast；新会话不 resume；硬超时 60 分钟）。全程简体中文。

工作目录：C:\Users\Admin\Documents\Codex\echo_s5b3\（Git Bash：/c/Users/Admin/Documents/Codex/echo_s5b3/）。**只在 out_S5b_3/ 内写**。BRIEF：in/BRIEF_ECHO_MERGE_S5b3.md（sha256 0192739ea3f4d11cbc4acd3b7f4cb3cb9ce9cacdb4d13ba9f78005b3a6c67f16），以它为准。

## 时间纪律（硬性）
1. 第一批工具调用：依次读 C:\Users\Admin\.codex\skills\ui-ux-pro-max\SKILL.md、C:\Users\Admin\.codex\skills\redesign-existing-projects\SKILL.md、C:\Users\Admin\.codex\skills\canvas-design\SKILL.md 和 BRIEF。
2. 第二步立即写 out_S5b_3/STATUS_ECHO_MERGE_S5b3.md 骨架（结论：进行中），之后每做完一步补一笔。
3. **不要通读代码**，只读 BRIEF「读文件清单」里的文件；out/、content/、dist/ 大文件不打开。
4. Python 只用 `C:\Users\Admin\Documents\Codex\_tools\python312\python.exe`（沙箱里已实测可用；AppData 下的 python 会被拒绝访问，不要用）。node 用 `C:\Program Files\nodejs\node.exe`。
5. **约 40 分钟时必须已写好 STATUS 和 flag**；**写完 flag 立即结束会话**：最后一条消息只写一句总结，不再调用任何工具。

## 只做（BRIEF「3 只做」1–4）
1. src/app/styles.css：底栏/侧栏高度按测量表冻结值落入对应形态——小于 600 为 68px，min-width:600px 为 70px，min-width:1024px 侧栏 772px，另加 min-width:1440px 只改侧栏高度为 852px。把 ≥1024 里现有的 `height: 100vh` 改掉。已标「是」的安全区/贴底间隙和其它 --space-* / 间距字面值一律不改。测量表 out_S5b_3/SPACING_MEASURE_S5b2b.md 只读，数值不得改。
2. 单独完成页：路由/视图真实存在（如 pack_complete 或 #/complete），展示完成句子数/用时/准确率 + 继续下一课。不得用最后一句判完或空态「句包已完成」顶替。截图 shots/s5b3_phone_complete.png（打开本阶段新包或开发页进入该完成页，390×844，deviceScaleFactor=1，不要 fullPage）。
3. scripts/build_s5b3.mjs：复制 scripts/build_s5b2a.mjs，只把输出改为 dist/ECHO_MERGE_S5b3_v0.1.html，不覆盖其它 dist 文件。运行 `node scripts/build_s5b3.mjs`（cwd=out_S5b_3）。单文件、无外链。
4. 跑 `node --test --test-reporter=tap "tests/**/*.test.mjs"`（cwd=out_S5b_3），对照 runner/logs/node_baseline_S5b3.tap，基线通过项不能退回。
5. 写完 STATUS（改动清单、高度对照、完成页路由、截图、node 结果、Skill 使用表、待验证、gap；结论 PASS/FAIL），再写 out_S5b_3/EXIT_ECHO_MERGE_S5b3.flag：首行 `S5b-3 PASS`（没做完写 `S5b-3 FAIL`），其后每行 `evidence=<相对 out_S5b_3 路径> sha256=<64位>`，至少 src/app/styles.css、完成页相关文件（如 src/app/views/render.mjs 或 pack_complete 视图）、dist/ECHO_MERGE_S5b3_v0.1.html、STATUS_ECHO_MERGE_S5b3.md、shots/s5b3_phone_complete.png。必须用真实换行，不得写字面 \n。可只读跑 `C:\Users\Admin\Documents\Codex\_tools\python312\python.exe runner\gate_s5b_3.py selftest`。然后结束会话。

## 冻结（gate 核 SHA）
content/**、out/**、src/core/**、src/vendor/**、schema/**、已有 tests/*.test.mjs。不覆盖 dist/ECHO_MERGE_S5b2a_v0.1.html。功能、判分、ts-fsrs、词库不动。

## 禁止
- 工具调用里不得出现 Codex/echo_merge 路径；不读写 echo_s5b、echo_s5b2、echo_s5b2a、echo_s5b2b、echo_s5a_design、materials_purchased、_runner_exec。
- in/、base/、runner/ 只读；禁止写 runner/EXIT_runner_*.flag 和任何 RUNNING*.lock。
- 不部署、不 commit/push、不联网、不装包；不新增 webp/pdf。
- 需要拍板的写 ```ask 块后退出。
