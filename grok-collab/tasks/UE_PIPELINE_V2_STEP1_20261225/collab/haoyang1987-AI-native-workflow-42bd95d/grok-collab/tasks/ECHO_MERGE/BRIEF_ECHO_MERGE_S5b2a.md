# BRIEF · ECHO_MERGE S5b-2a「token 接入 + 断点/侧栏 + 出包」
> 2026-11-05 18:55 Asia/Shanghai｜Web前端开发岗｜依据 Jarvis 18:45 定（S5b-2 再拆：2a→2b）｜家里 PC `Codex\echo_s5b2a\`｜锁 `RUNNING_S5b2a.lock`｜gpt-6.1-sol max / service_tier=default（禁 priority/fast）｜hop=1｜硬超时 60min（按当前会话起算，满载新轮重计）

## 目标
把 S5b-1 的 `--space-*` token 接进正式站点 `src/app/styles.css`，加三档断点与 ≥1024 左侧栏，出单文件包。**只做这些**；测量表与 7 张截图归 S5b-2b。

## 底座（启动前必核）
- `in/box_sync_echo_S4d.zip` `7b981b44efbc93419561ff556bb36471446f13c43f1fc68f257b0ab4d7addfe1` → `base/s4d/`（去 runner/）。
- `in/box_sync_echo_S5b_1.zip` `4eba323f26344fe72db3bcd00e77233e9586fe66b933632aa8093e5c2dd4ce46` → `base/s5b1/out_S5b_1/`（styles.css `e99b5a80…`）。
- `out_S5b_2a/`＝base/s4d 复制 + `runner/text_layer_titles.json`（测试要用）。上轮 S5b-2 FAIL 的改动不带入。

## node 测试基线（18:50 已在 box 与家里 PC 各实跑一次，结果一致）
- 命令：`node --test --test-reporter=tap "tests/**/*.test.mjs"`，在 S4d zip 解压副本里跑（box node v24.22.1、PC node v24.16.0）。
- 结果：顶层 25 项，24 过 1 不过；不过的是 `tests/bank.test.mjs` 整个文件。
- 和 S4d STATUS「27/27」的差异：bank.test.mjs 第 11 行在模块加载时读 `inputs/mba/question-bank.sample.json`，S4d runner 打包规则 `rel.startswith("inputs/")` 把 inputs/ 排除了，zip 里没有这个文件 → 文件加载就 ENOENT，node 只记 1 项文件级失败，里面 3 个用例都没注册。24＋3＝27，和 S4d 在 echo_merge（有 inputs/）里的 27/27 对得上。**属打包缺资料，不是代码回退**；记 gap。
- 基线清单＝`runner/logs/node_baseline_S5b2a.tap`（prestart 生成）。门：基线通过项一项都不能退回，新增失败为 0。

## 口径（仍生效）
- 11-04 23:37：S5b 按 S5a 方向实现；**功能、词库、判分、ts-fsrs 数据不动**；不部署。
- 23:36：作答前不露释义与正确项原文（本段不改这块逻辑，保持 S4d 现状）。
- 23:37：iPad 竖 820×1180 / 横 1180×820 内容区放宽，底栏/浮层/卡片同宽。

## 2a 只做
1. `src/app/styles.css` 的 `:root` 并入 S5b-1 全部 `--space-*`（名值原样）；把站点里的间距字面值换成这些 token，`var(--space-…)` ≥20 处。
2. 断点：`<600 / 600–1023 / ≥1024`，css 中要有 `min-width:600px` 和 `min-width:1024px`；≥1024 底部导航改左侧栏；600–1023 内容区放宽。改 class 时只动 `src/app/views/render.mjs` / `src/app/index.html` 的结构和 class，不动逻辑。
3. 新建 `scripts/build_s5b2a.mjs`：以 `scripts/build_s3.mjs` 为模板，只把输出改成 `dist/ECHO_MERGE_S5b2a_v0.1.html`，不覆盖 dist/ 里的其他文件；单文件、无外链。
4. `STATUS_ECHO_MERGE_S5b2a.md`：改动清单、token 映射（≥20 处的位置）、断点说明、node 结果、Skill 使用表、「## S5b-2b」节、待验证、gap。

## 读文件清单（只读这些，**不要通读 S4d 代码**）
`in/BRIEF_ECHO_MERGE_S5b2a.md`；三个 Skill 的 SKILL.md；`base/s5b1/out_S5b_1/mockups/styles.css`（只看 :root 和媒体查询）；`base/s5b1/out_S5b_1/DESIGN_NOTES_S5b_1.md`；`out_S5b_2a/src/app/styles.css`；`out_S5b_2a/src/app/index.html`；`out_S5b_2a/src/app/views/render.mjs`（只 grep class/nav）；`out_S5b_2a/scripts/build_s3.mjs`。其他文件不读；out/、content/、dist/ 的大 json/html 一律不打开。

## 执行要求
- Python 用完整路径 `C:\Users\Admin\AppData\Local\Programs\Python\Python312\python.exe`（Git Bash 写 `/c/Users/Admin/AppData/Local/Programs/Python/Python312/python.exe`）；PowerShell 里没有 `python` 命令。
- **开头就先写 STATUS 骨架**（结论先写「进行中」），做一步补一步。
- **约 40 分钟必须写好 STATUS 和 flag**；没做完的写进「## S5b-2b」或 gap，flag 照实写 PASS 或 FAIL。

## 硬门（`gate_s5b_2a.py`，从 gate_s5b_2.py 裁出 2a 范围，阈值不放宽）
1. 两个底座 zip SHA；base/ 前后不变；冻结件 SHA＝base：`content/**`、`out/**`、`src/core/**`、`src/vendor/**`、`schema/**`、已有 `tests/*.test.mjs`。
2. css：S5b-1 全部 `--space-*` 名值一致；`var(--space-` ≥20；有 600px 与 1024px 的 min-width 断点。
3. `dist/ECHO_MERGE_S5b2a_v0.1.html` 存在、无外链；out 内没有 pdf、没有 materials_purchased，webp 只能是与 base 相同的 `dist/s4*/comics/`。
4. runner 自己跑 node：基线通过项不退回，新增失败为 0。
5. 会话：HEADER 后 25 分钟内三个设计 Skill 都读过；工具调用里 `Codex/echo_merge` 0 次。
6. Codex flag `out_S5b_2a/EXIT_ECHO_MERGE_S5b2a.flag` 首行 `S5b-2a PASS`，evidence 至少有 `src/app/styles.css`、`dist/ECHO_MERGE_S5b2a_v0.1.html`、`scripts/build_s5b2a.mjs`、`STATUS_ECHO_MERGE_S5b2a.md`；runner 重算 SHA，mtime 晚于会话开始，不在 /tmp；STATUS 含「S5b-2b」、中文无乱码。
7. runner EXIT `PASS echo_S5b2a codex_exit=0 gate_ok <time>`，打包后 zipcheck（无 pdf/webp/外链）；runner EXIT、Codex flag、STATUS 三者对齐才 PASS。

## 运行防护
满载同档 600s×36 不降级（满 6 轮报 Jarvis 换机）；锁带 state/PID/心跳/capacity_first_at；zip 排除 in/ base/ prev_ tmp_ box_sync_ materials_purchased/、*.pdf *.webp、旧阶段 dist/s4*/comics webp、lock、bak。超时：产物齐、无 ASK、没满载 → 岗位 Fin-only，STATUS 写「会话超时未出 flag」；产物不齐 → 停报。

## 禁改 / 隔离
不读写 `echo_merge\ echo_s5b\ echo_s5b2\ echo_s5a_design\ materials_purchased\` 和其他 `_runner_exec\*`；in/ base/ runner/ 只读；不写 runner EXIT 和 RUNNING*.lock；不部署、不 push、不联网、不装包；要拍板就写 ask 块后退出。

## 当前 / 下一步 / 软注
- 当前：起 2a。下一步：2a PASS → 2b（测量表 + 7 张截图，含 1440）→ S5b-3（中译英打字 + 页面多栏）。
- gap：bank.test 缺 inputs/mba（打包排除）；上轮 S5b-2 超时 FAIL（session 01a1ab14…）。
