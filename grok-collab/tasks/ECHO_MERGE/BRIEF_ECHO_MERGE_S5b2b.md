# BRIEF · ECHO_MERGE S5b-2b「间距测量表 + 7 张截图」
> 2026-11-05 20:10 Asia/Shanghai｜Web前端开发岗｜依据 Jarvis 19:56 定（2a PASS 后开 2b）｜家里 PC `Codex\echo_s5b2b\`｜锁 `RUNNING_S5b2b.lock`｜gpt-6.1-sol max / service_tier=default（禁 priority/fast）｜hop=1｜硬超时 60min（按当前会话起算，满载新轮重计）

## 目标
对照 S5b-1 画板实测 S5b-1 记 gap 的缺值间距项，写测量表；给 2a 站点包拍 7 张截图（含 1440 桌面、iPad 竖/横）。**站点代码不改**。

## 底座（启动前必核）
- `in/box_sync_echo_S5b2a.zip` `7664379e0e4ff84c982ab4f11f4c8d0b3ec4016affdf1f58453b1b22ba40a0d3`（2a PASS）→ `base/s5b2a/out_S5b_2a/`。
- `in/box_sync_echo_S5b_1.zip` `4eba323f26344fe72db3bcd00e77233e9586fe66b933632aa8093e5c2dd4ce46` → `base/s5b1/out_S5b_1/`（画板 frames/、mockups/*.html）。
- `in/box_sync_echo_S4d.zip` `7b981b44efbc93419561ff556bb36471446f13c43f1fc68f257b0ab4d7addfe1` → 只取 `dist/s4*/comics/*.webp` 到 `base/s4d/`，补回种子供既有测试（2a 打包排除了 webp），不进 zip。
- `out_S5b_2b/`＝base/s5b2a/out_S5b_2a 复制 + 上述 webp。

## node 基线
prestart 在种子上跑 `node --test --test-reporter=tap "tests/**/*.test.mjs"` → `runner/logs/node_baseline_S5b2b.tap`（box 预演 24/25；`bank.test` 缺 inputs/mba，是 S4d 打包排除 inputs/ 造成的，已记 gap）。门：基线通过项不退回、新增失败为 0。

## Python（已在 PC 上实测）
- Codex 沙箱（Windows restricted token）对 `C:\Users\Admin\AppData\Local\Programs\Python\Python312\python.exe` 和 WindowsApps 的 python 都拒绝访问（CreateProcessAsUserW 5），2a 会话就是这里失败的。
- 可用：`C:\Users\Admin\Documents\Codex\_tools\python312\python.exe`（Python 3.12.10，从原安装目录整份复制）。19:58 用 `codex sandbox -c sandbox_mode=workspace-write` 实测能起，能跑 `gate_s5b_2a.py selftest` → PASS。
- 同一沙箱里 node＋`scripts/playwright_runtime.mjs` 能起 Chromium 截 1440×900，已实测 PW_OK。

## 2b 只做
1. **测量表** `out_S5b_2b/SPACING_MEASURE_S5b2b.md`：项＝S5b-1 `DESIGN_NOTES_S5b_1.md`「## 间距」节写 gap 的项（至少「底栏高度」，安全区底距等同节 gap 项一并列）。用 Playwright 打开 `base/s5b1/out_S5b_1/mockups/*.html`，在 390×844 / 820×1180 / 1180×820 / 1440×900 下量 getBoundingClientRect，对照 `frames/` 同名画板。表头固定 `| 项 | 画板来源 | 测量值 | 是否已应用 |`；来源写 base/s5b1/out_S5b_1 下的相对路径（如 `mockups/home.html`、`frames/phone/home.png`）；测量值带 px（多视口写在同格）；是否已应用：在 2a 站点 css 里已有同值就填「是（token/选择器）」，否则「否（2b 不改 css，留 S5b-3）」。
2. **截图** `out_S5b_2b/shots/`：新建 `scripts/shots_s5b2b.mjs`（以 `scripts/shots_s3.mjs` 为模板，用 `scripts/playwright_runtime.mjs`），打开 `dist/ECHO_MERGE_S5b2a_v0.1.html`，deviceScaleFactor=1，不用 fullPage：
   - 390×844：`s5b2b_phone_typing.png`（`#/cn2en` 作答中）、`s5b2b_phone_judged.png`（提交判完）、`s5b2b_phone_complete.png`（句包完成页，没有完成页就截最后一句判完后的状态并在 STATUS 说明）、`s5b2b_phone_card_before.png`（`#/english` 词卡作答前）；
   - `s5b2b_ipad_portrait.png` 820×1180、`s5b2b_ipad_landscape.png` 1180×820、`s5b2b_1440_desktop.png` 1440×900（这三张拍词卡或首页，选能看出布局的页面）。
   - `shots/s5b2b_shots.json`：`{"passed":true,"pageErrors":[],"screenshots":[{"file","width","height","answerHiddenBefore"}]}`；answerHiddenBefore 用 DOM 实测（作答前释义/参考答案/正确项原文不可见）。
3. `STATUS_ECHO_MERGE_S5b2b.md`：测量表摘要、截图清单、node 结果、Skill 使用表、「## S5b-3」节（剩余：中译英逐词打字、页面多栏、测量值落 css）、待验证、gap。

## 读文件清单（只读这些，不要通读代码）
BRIEF；三个 Skill 的 SKILL.md；`base/s5b1/out_S5b_1/DESIGN_NOTES_S5b_1.md`（只看「## 间距」）；`base/s5b1/out_S5b_1/mockups/home.html`（看结构）；`out_S5b_2a` 种子里的 `scripts/shots_s3.mjs`、`scripts/playwright_runtime.mjs`、`src/app/styles.css`（只 grep bottom-nav / safe-area）、`src/app/views/render.mjs`（只 grep data-action / class 选择器）。out/、content/、dist/ 的大文件不打开。

## 执行要求
- Python 只用 `C:\Users\Admin\Documents\Codex\_tools\python312\python.exe`；node 用 `C:\Program Files\nodejs\node.exe`。
- 开头先写 STATUS 骨架（结论「进行中」），做一步补一步。
- 约 40 分钟必须写好 STATUS 和 flag；**写完 flag 立即结束会话**（最后一条消息简短总结，不再调工具）。

## 硬门（`gate_s5b_2b.py`，从 gate_s5b_2.py 裁出 2b 范围，阈值不放宽）
1. 三个底座 zip SHA；base/ 前后不变；冻结＝base/s5b2a：`content/** out/** src/** schema/**`、已有 tests、`scripts/build_s5b2a.mjs`、`dist/ECHO_MERGE_S5b2a_v0.1.html`；css 仍满足 2a 门（S5b-1 token、var≥20、600/1024 断点）。
2. dist html 无外链；out 内没有 pdf、没有 materials_purchased，webp 只能是与 base/s4d 相同的旧阶段文件。
3. 7 张 PNG 存在、尺寸＝视口；s5b2b_shots.json passed=true、pageErrors=[]、每张 answerHiddenBefore=true。
4. 测量表存在、表头一致、≥1 行、含「底栏高度」、每行有 px 值和「是/否」、来源文件存在。
5. runner 自己跑 node：基线通过项不退回。
6. 会话：HEADER 后 25 分钟内三个设计 Skill 有读取；工具调用里 `Codex/echo_merge` 0 次。
7. Codex flag `out_S5b_2b/EXIT_ECHO_MERGE_S5b2b.flag` 首行 `S5b-2b PASS`，evidence 至少有 SPACING_MEASURE_S5b2b.md、shots/s5b2b_shots.json、shots/s5b2b_1440_desktop.png、shots/s5b2b_ipad_portrait.png、shots/s5b2b_ipad_landscape.png、STATUS；runner 重算 SHA、mtime 晚于会话开始、不在 /tmp；STATUS 含「S5b-3」。
8. runner EXIT `PASS echo_S5b2b codex_exit=0 gate_ok`；打包后 zipcheck（无 pdf/webp/外链，含测量表）；三者对齐才 PASS。

## 运行防护
满载同档 600s×36 不降级（满 6 轮报 Jarvis 换机）；锁带 state/PID/心跳/capacity_first_at；zip 排除 in/ base/ prev_ tmp_ box_sync_ materials_purchased/、*.pdf *.webp、旧阶段 dist/s4*/comics webp、lock、bak。超时：产物齐、无 ASK、没满载 → 岗位 Fin-only；产物不齐 → 停报。

## 禁改 / 隔离
不读写 `echo_merge\ echo_s5b\ echo_s5b2\ echo_s5b2a\ echo_s5a_design\ materials_purchased\` 和其他 `_runner_exec\*`；in/ base/ runner/ 只读；不写 runner EXIT 和 RUNNING*.lock；不改 src/、css、dist 包；不部署、不 push、不联网、不装包；要拍板就写 ask 块后退出。

## 当前 / 下一步 / 软注
- 当前：起 2b。下一步：2b PASS → S5b-3（中译英逐词打字 + 页面多栏 + 测量值落 css）→ 浩洋看。
- gap：bank.test 缺 inputs/mba；2a 会话超时未自行退出（Fin-only 收尾）；漫画图不进本目录。
