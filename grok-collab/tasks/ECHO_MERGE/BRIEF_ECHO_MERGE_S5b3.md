# BRIEF · ECHO_MERGE S5b-3「侧栏高度落 css + 单独完成页」
> 2026-11-05 21:55 Asia/Shanghai｜Web前端开发岗｜依据浩洋批（经 Jarvis 转）开 S5b-3，不部署｜家里 PC `Codex\echo_s5b3\`｜锁 `RUNNING_S5b3.lock`｜gpt-6.1-sol max / service_tier=default（禁 priority/fast）｜hop=1｜硬超时 60min（按当前会话起算，满载新轮重计）

## 目标
只补 S5b-2b 两处 gap：① ≥1024 侧栏形态下，把测量表「底栏高度」对应量到的侧栏高度按 SPEC 写入 css；② 补单独完成页（不得用最后一句判完状态顶替）。数值冻结自测量表，勿另改其它间距。

## 底座（启动前必核）
- `in/box_sync_echo_S5b2b_fix.zip` SHA256 全长 `ac6c326cf9415909e5713d3a4bf433f194b08a91ef92ab0ae947a75f30b7172b`（S5b-2b PASS）。
- zip 内可能带 `out_S5b_2b/` 或 `x/out_S5b_2b/` 嵌套；prestart 剥前缀后落到可跑的 `base/s5b2b/`（src/dist/scripts），再复制为工作树 `out_S5b_3/`。
- 现网包名仍是 `dist/ECHO_MERGE_S5b2a_v0.1.html`（不要覆盖）。本阶段新建 `scripts/build_s5b3.mjs`，输出 `dist/ECHO_MERGE_S5b3_v0.1.html`。
- 测量表只读：`out_S5b_3/SPACING_MEASURE_S5b2b.md`（SHA `43c129c6f1ceec7a6a324c9da7abdeb13a3a587c8564dc81be31047c9a03e56a`）。数值冻结：390=68 / 820=70 / 1180=772 / 1440=852。

## node 基线
prestart 在种子上跑 `node --test --test-reporter=tap "tests/**/*.test.mjs"` → `runner/logs/node_baseline_S5b3.tap`。门：基线通过项不退回、新增失败为 0。（`bank.test` 缺 `inputs/mba` 记 gap，属打包排除。）

## Python / node
- Python 只用 `C:\Users\Admin\Documents\Codex\_tools\python312\python.exe`（AppData / WindowsApps 的 python 沙箱会拒）。
- node 用 `C:\Program Files\nodejs\node.exe`。

## 口径（仍生效）
功能、词库、判分、ts-fsrs 数据不动；作答前不露释义与正确项原文；不部署。

## 3 只做
1. `src/app/styles.css`：把「底栏高度」按表落入对应形态（只改高度，其它间距不动）：
   - <600（390 档）：`.bottom-nav` 高度 `68px`；
   - 600–1023（820 档）：`.bottom-nav` 高度 `70px`（写在 `min-width:600px`）；
   - ≥1024 侧栏：1180 档高度 `772px`（写在 `min-width:1024px`）；1440 档高度 `852px`（另加 `min-width:1440px`，该查询里只改侧栏高度）。
   - 当前 ≥1024 侧栏用的 `height: 100vh` 必须改掉，改成上表数值。
   - 已标「是」的勿改：底栏安全区 padding-bottom 8/8/12/12、主内容底部安全区 0、底栏贴底间隙 0/0/24/24。`--space-*` 名值与其它已有间距字面值一律不动。
2. 单独完成页：路由/视图真实存在（推荐 `pack_complete` 或 `#/complete`），显示完成句子数 / 用时 / 准确率 +「继续下一课」。不得把「最后一句判完」或空态「句包已完成」当完成页。截图 `shots/s5b3_phone_complete.png`（390×844，deviceScaleFactor=1，不用 fullPage）必须是该页。可新建 `scripts/shots_s5b3.mjs`（模板 `scripts/shots_s5b2b.mjs` / `scripts/playwright_runtime.mjs`）。
3. `scripts/build_s5b3.mjs`：以 `scripts/build_s5b2a.mjs` 为模板，只把输出改为 `dist/ECHO_MERGE_S5b3_v0.1.html`，不覆盖 dist/ 里其它文件；单文件、无外链。
4. `STATUS_ECHO_MERGE_S5b3.md`：改动清单、高度对照（68/70/772/852）、完成页路由说明、截图、node 结果、Skill 使用表、待验证、gap。

## 可改 / 冻结
- 可改：`src/app/styles.css`、`src/app/views/render.mjs`（及完成页必要的少量 view/路由）、`src/app/index.html` 结构/class、新建 build/shots 脚本、STATUS/flag/shots、测量表复核（只可追加「是否已应用」说明，不改测量数值）。
- 冻结：`content/**`、`out/**`、`src/core/**`、`src/vendor/**`、`schema/**`、已有 `tests/*.test.mjs`、词库/判分/ts-fsrs 逻辑与数据；不覆盖 `dist/ECHO_MERGE_S5b2a_v0.1.html`。

## 读文件清单（只读这些，不要通读代码）
BRIEF；三个设计 Skill 的 SKILL.md；`out_S5b_3/SPACING_MEASURE_S5b2b.md`；`out_S5b_3/src/app/styles.css`（只看 `.bottom-nav` 与 ≥1024 媒体查询）；`out_S5b_3/src/app/index.html`；`out_S5b_3/src/app/views/render.mjs`（只 grep 路由/完成/class）；`out_S5b_3/scripts/build_s5b2a.mjs`；截图时再读 `scripts/shots_s5b2b.mjs` 与 `scripts/playwright_runtime.mjs`。out/、content/、dist/ 大 json/html 不打开。

## 执行要求
- 开头先写 STATUS 骨架（结论「进行中」），做一步补一步。
- **约 40 分钟必须写好 STATUS 和 flag**；**写完 flag 立即结束会话**（最后一条消息只写一句总结，不再调用任何工具）。
- Codex flag 必须用真实换行写多行：首行 `S5b-3 PASS` 或 `S5b-3 FAIL`，其后每行一条 `evidence=… sha256=…`；不得写字面 `\n`（S5b-2b 因此 exit_first_line FAIL）。

## 硬门（`gate_s5b_3.py`）
1. 底座 zip SHA 全长 `ac6c326cf9415909e5713d3a4bf433f194b08a91ef92ab0ae947a75f30b7172b`；base/ 前后不变；冻结件 SHA＝base。
2. css：种子里全部 `--space-*` 名值保持；`var(--space-` ≥20；`min-width:600px` 与 `min-width:1024px` 仍在；底栏/侧栏高度按 68/70/772/852 落入对应媒体查询；已标「是」的安全区/贴底间隙未改。
3. 单独完成页：源码有独立路由/视图（如 `pack_complete`），且能截到 `shots/s5b3_phone_complete.png`（390×844）。
4. `dist/ECHO_MERGE_S5b3_v0.1.html` 存在、无外链；不覆盖旧 2a 包；out 无 pdf、无 materials_purchased；不新增 webp。
5. runner 自己跑 node：基线通过项不退回，新增失败为 0。
6. 会话：HEADER 后 25 分钟内三个设计 Skill 都读过；工具调用里 `Codex/echo_merge` 0 次。
7. Codex flag `out_S5b_3/EXIT_ECHO_MERGE_S5b3.flag` 首行 `S5b-3 PASS`，evidence 至少有 `src/app/styles.css`、完成页相关文件、`dist/ECHO_MERGE_S5b3_v0.1.html`、`STATUS_ECHO_MERGE_S5b3.md`、`shots/s5b3_phone_complete.png`；runner 重算 SHA，mtime 晚于会话开始，不在 /tmp；STATUS 中文无乱码。
8. runner EXIT `PASS echo_S5b3 codex_exit=0 gate_ok`；打包后 zipcheck（无 pdf/webp/外链）；runner EXIT、Codex flag、STATUS 三者对齐才 PASS。

## 运行防护
满载同档 600s×36 不降级（满 6 轮报 Jarvis 换机）；锁带 state/PID/心跳/capacity_first_at；zip 排除 in/ base/ prev_ tmp_ box_sync_ materials_purchased/、*.pdf *.webp、旧阶段 dist/s4*/comics webp、lock、bak。超时：产物齐、无 ASK、没满载 → 岗位 Fin-only，STATUS 写「会话超时未出 flag」；产物不齐 → 停报。

## 禁改 / 隔离
不读写 `echo_merge\ echo_s5b\ echo_s5b2\ echo_s5b2a\ echo_s5b2b\ echo_s5a_design\ materials_purchased\` 和其他 `_runner_exec\*`；in/ base/ runner/ 只读；不写 runner EXIT 和 RUNNING*.lock；不部署、不 push、不联网、不装包；要拍板就写 ask 块后退出。

## 当前 / 下一步 / 软注
- 当前：起 S5b-3。下一步：PASS 后岗位报 Jarvis，交浩洋看；不部署。
- gap：bank.test 缺 inputs/mba；2b 完成页曾 fallback 到最后一句判完（本段必须改掉）。
