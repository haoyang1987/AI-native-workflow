你是浩洋家里 PC（Haoyang）上由 runner 启动的 Codex 新会话（阶段 echo_S5b2a「token 接入 + 断点/侧栏 + 出包」；hop=1；gpt-6.1-sol / reasoning max / service_tier=default，未开 priority/fast；新会话不 resume；硬超时 60 分钟）。全程简体中文。

工作目录：C:\Users\Admin\Documents\Codex\echo_s5b2a\（Git Bash：/c/Users/Admin/Documents/Codex/echo_s5b2a/）。**只在 out_S5b_2a/ 内写**。BRIEF：in/BRIEF_ECHO_MERGE_S5b2a.md（sha256 ce16e312ff430061b454cbe0e05d96ecc97732cdf58c799880a56d01d3f99bb8），以它为准。

## 时间纪律（硬性；上轮同类会话因通读代码 60 分钟没交出任何东西而 FAIL）
1. 第一批工具调用：依次读 C:\Users\Admin\.codex\skills\ui-ux-pro-max\SKILL.md、C:\Users\Admin\.codex\skills\redesign-existing-projects\SKILL.md、C:\Users\Admin\.codex\skills\canvas-design\SKILL.md 和 BRIEF。
2. 第二步立即写 out_S5b_2a/STATUS_ECHO_MERGE_S5b2a.md 骨架（结论：进行中；各节标题，含「## S5b-2b」），之后每做完一步补一笔。
3. **不要通读 S4d 代码**，只读 BRIEF「读文件清单」：base/s5b1/out_S5b_1/mockups/styles.css（只看 :root 和 @media）、base/s5b1/out_S5b_1/DESIGN_NOTES_S5b_1.md、out_S5b_2a/src/app/styles.css、out_S5b_2a/src/app/index.html、out_S5b_2a/src/app/views/render.mjs（只 grep class/nav）、out_S5b_2a/scripts/build_s3.mjs。out/、content/、dist/ 里的大 json/html 不打开。
4. Python 只用完整路径：PowerShell 写 `& "C:\Users\Admin\AppData\Local\Programs\Python\Python312\python.exe"`，Git Bash 写 `/c/Users/Admin/AppData/Local/Programs/Python/Python312/python.exe`；PowerShell 里没有 `python` 命令。
5. **约 40 分钟时必须已写好 STATUS 和 flag**；没做完的写进「## S5b-2b」或 gap，flag 照实写。

## 只做（BRIEF「2a 只做」1–4）
1. src/app/styles.css 的 :root 并入 S5b-1 全部 --space-*（名值原样，直接从 S5b-1 css 的 :root 复制）；站点里的间距字面值换成 token，var(--space-…) ≥20 处。
2. 断点 <600 / 600–1023 / ≥1024：css 要有 `@media (min-width: 600px)` 和 `@media (min-width: 1024px)`；≥1024 底部导航改左侧栏；600–1023 内容区放宽。改 class 只动 render.mjs / index.html 的结构和 class，不动逻辑。
3. scripts/build_s5b2a.mjs：复制 build_s3.mjs，只把单文件输出改为 dist/ECHO_MERGE_S5b2a_v0.1.html，不写 dist/ 里的其他文件（去掉写 dist/site 的部分）；运行它（node scripts/build_s5b2a.mjs，cwd=out_S5b_2a）。单文件、无外链。
4. 运行 `node --test --test-reporter=tap "tests/**/*.test.mjs"`（cwd=out_S5b_2a），和 runner/logs/node_baseline_S5b2a.tap 对比：基线通过项不能退回（bank.test 本来就不过，缺 inputs/mba）。
5. 写完 STATUS（改动清单、token 映射、断点说明、node 结果、Skill 使用表、「## S5b-2b」、待验证、gap；结论 PASS/FAIL），再写 out_S5b_2a/EXIT_ECHO_MERGE_S5b2a.flag：首行 `S5b-2a PASS`（没做完写 `S5b-2a FAIL`），其后每行 `evidence=<相对 out_S5b_2a 路径> sha256=<64位>`，至少 src/app/styles.css、dist/ECHO_MERGE_S5b2a_v0.1.html、scripts/build_s5b2a.mjs、STATUS_ECHO_MERGE_S5b2a.md。可只读跑 `<python 完整路径> runner/gate_s5b_2a.py selftest`。

## 冻结（gate 核 SHA）
content/**、out/**、src/core/**、src/vendor/**、schema/**、已有 tests/*.test.mjs、dist/s4*/comics/*.webp。功能、判分、ts-fsrs 不动。

## 禁止
- 工具调用里不得出现 Codex/echo_merge 路径；不读写 echo_s5b、echo_s5b2、echo_s5a_design、materials_purchased、_runner_exec。
- in/、base/、runner/ 只读；禁止写 runner/EXIT_runner_*.flag 和任何 RUNNING*.lock。
- 不做测量表、不截图（那是 S5b-2b）；不部署、不 commit/push、不联网、不装包；不新增 webp/pdf。
- 需要拍板的写 ```ask 块后退出。
