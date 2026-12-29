# BRIEF · ECHO_MERGE S5b-2「站点视觉落地·前半」
> 2026-11-05 17:45 Asia/Shanghai｜Web前端开发岗｜依据 TASK 17:31 Jarvis 拍 + 14:04 已定｜家里 PC｜目录 `Codex\echo_s5b2\`｜锁 `RUNNING_S5b2.lock`｜gpt-6.1-sol max / service_tier=default（禁 priority/fast）｜hop=1｜硬超时 60min（按当前会话起算，满载新轮重计）

## 目标
把 S5b-1 归并后的 token css 与 S5a r2 方向落到**正式站点代码**（S4d 底座），出新单文件包，补 1440 桌面截图与间距实测表；本段只做前半，后半拆 S5b-3。

## 底座（启动前必核，未过拒起）
- `in/box_sync_echo_S4d.zip` sha256 `7b981b44efbc93419561ff556bb36471446f13c43f1fc68f257b0ab4d7addfe1`（S4d PASS）→ 解到 `base/s4d/`（不含 runner/）。
- `in/box_sync_echo_S5b_1.zip` sha256 `4eba323f26344fe72db3bcd00e77233e9586fe66b933632aa8093e5c2dd4ce46` → 解到 `base/s5b1/out_S5b_1/`；其 `mockups/styles.css` 应为 `e99b5a806f741242c64a1373ff776d7e47e81fa6cf54407ec6c4f4ae8e5d75f7`。
- base/ 只读，启动前+收尾后各核一次 SHA。`out_S5b_2/` 初始＝base/s4d 复制（去 runner/，仅留 `runner/text_layer_titles.json` 供测试；旧阶段 `dist/s4*/comics/*.webp` 留作测试输入、冻结、不进 zip）。

## 口径（仍生效）
- 11-04 23:37：S5b＝按批过的 S5a 方向实现；**功能、词库、ts-fsrs 数据不动**；不部署，浩洋看过再上线。
- 23:36：作答前只显示单词/音标/词性/点读；选完才出释义例句；底部释义浮层同样作答前不出；选择题题面不得出现正确选项原文。
- 23:37：iPad 竖屏 820×1180、横屏 1180×820 适配；内容区放宽，底栏/浮层/卡片统一宽度。
- 14:04 Jarvis：直接以 S4d 产物 + S5b-1 css 为输入；截图加 1440 桌面；S5b-1 不补数值的 gap 到 S5b-2 定；超一会话拆 S5b-3。

## S5b-2 只做（前半）
1. **token 接入**：把 S5b-1 css 的 `:root` `--space-*` 变量（名与值原样）并入 `src/app/styles.css`；站点内间距字面值改用这些 token，`var(--space-…)` ≥20 处；颜色/字体 token 按 S5a r2 DESIGN_NOTES 取，不发明新色值。
2. **布局壳**：三档断点 `<600 / 600–1023 / ≥1024`（css 中须有 `min-width:600px` 与 `min-width:1024px`）；≥1024 底部导航改左侧栏；iPad 竖/横内容区放宽、底栏/浮层/卡片同宽。
3. **藏答案**：词卡、选择题、底部释义浮层作答前不露释义与正确项原文（沿用 S4d `data-state="before"` 机制，不改判分逻辑）。
4. **间距实测表** `out_S5b_2/SPACING_MEASURE_S5b2.md`：S5b-1 记 gap 的项（至少「底栏高度」，以及 DESIGN_NOTES_S5b_1「## 间距」节写 gap 的其余项），用 Playwright 打开 `base/s5b1/out_S5b_1/mockups/*.html`（390/820/1180/1440）对照 `frames/` 画板实测 getBoundingClientRect；表头固定 `| 项 | 画板来源 | 测量值 | 是否已应用 |`，来源写 base/s5b1 下相对路径，测量值带 px，是否已应用填「是/否」（否须写原因）。实测值可作新 token（命名 `--nav-h` 等），须在表中标注。
5. **出包**：新建 `scripts/build_s5b2.mjs`（可复用 build_s4d）→ `dist/ECHO_MERGE_S5b2_v0.1.html`：单文件、无外链（无 http(s)://、//、file:/// 的 src/href/url()/@import）；漫画图沿用 S4d 相对引用，本目录无图可接受，截图不要求漫画图加载。
6. **截图** `shots/`（Playwright Chromium，deviceScaleFactor=1）：phone 390×844 四张 `s5b2_phone_typing.png`（打字中）、`s5b2_phone_judged.png`（判完带成分）、`s5b2_phone_complete.png`（完成页）、`s5b2_phone_card_before.png`（词卡作答前）；`s5b2_ipad_portrait.png` 820×1180、`s5b2_ipad_landscape.png` 1180×820、`s5b2_1440_desktop.png` 1440×900；`shots/s5b2_shots.json`：`passed`、`pageErrors`、每张 `{file,width,height,answerHiddenBefore}`。
7. `node --test "tests/**/*.test.mjs"`：prestart 在种子上跑出基线（box 预演 24/25，`bank.test` 缺 inputs/mba 属基线失败）；本段后基线通过项全部仍过、新增测试全过（不得改/删已有测试）。
8. STATUS 必含：改动清单、token 映射、实测表摘要、截图清单、Skill 使用表、「## S5b-3」节（剩余项）、待验证、gap。

## S5b-3 切分点（本段不做）
- 23:34 中译英逐词分槽打字五条（参考形式、逐词格、判完带成分、完成页「下一句」）。
- 首页/词库/进度/复习/练习桌面多栏细排与 hero；逐词输入格去写死宽度。
- 本段若提前做完 1–8，不得越界做 S5b-3，只在 STATUS 记建议。

## ECHO 硬规则
- 答案作答前一律隐藏；iPad 竖/横有截图证据。
- 自购资料（`materials_purchased`、漫画 pdf/webp、真题扫描）**不读、不进 zip、不外传**。

## 硬门（runner 机器门 `gate_s5b_2.py`，以 S5b gate daf7740d… 为基础扩，不放宽）
1. 两个底座 zip SHA；base/ 前后不变；冻结件 SHA 不变：`content/**`、`out/**`、`src/core/**`、`src/vendor/**`、`schema/**`、已有 `tests/*.test.mjs`。
2. css：`src/app/styles.css` 含 S5b-1 全部 `--space-*`（名值一致），`var(--space-` ≥20，有 600/1024 两个 min-width 断点。
3. `dist/ECHO_MERGE_S5b2_v0.1.html` 存在、无外链；out_S5b_2 内无 *.pdf、无 materials_purchased，*.webp 仅限与 base 逐字节相同的旧阶段 `dist/s4*/comics/`。
4. 7 张截图存在、PNG 尺寸＝视口、`s5b2_shots.json` passed=true、pageErrors=[]、每张 answerHiddenBefore=true。
5. 实测表存在、表头一致、≥1 行、含「底栏高度」、每行有 px 值与「是/否」。
6. runner 自跑 `node --test`：基线通过项无回退、新增测试无失败。
7. 会话：HEADER 后 25 分钟内三个设计 Skill（ui-ux-pro-max、redesign-existing-projects、canvas-design）有读取；工具调用中 `Codex/echo_merge` 0 次。
8. Codex flag `out_S5b_2/EXIT_ECHO_MERGE_S5b2.flag` 首行 `S5b-2 PASS`，其后 `evidence=<相对 out_S5b_2> sha256=<64位>`（至少 src/app/styles.css、dist/ECHO_MERGE_S5b2_v0.1.html、SPACING_MEASURE_S5b2.md、shots/s5b2_shots.json、shots/s5b2_1440_desktop.png、STATUS_ECHO_MERGE_S5b2.md）；runner 重算 SHA、mtime 晚于会话开始；evidence 不得在 /tmp；STATUS 含「S5b-3」。
9. runner EXIT `runner/EXIT_runner_echo_S5b2.flag`：`PASS echo_S5b2 codex_exit=0 gate_ok <time>` / `FAIL echo_S5b2 gate:<why> …`，附 runner 重算 evidence；打包后复核 zip 无 pdf/webp、无外链，否则改 FAIL。
10. 三者（runner EXIT、Codex flag、STATUS 结论）对齐才 PASS。

## 运行参数 / 执行防护
- 满载同档 600s×36 不降级（满 6 轮报 Jarvis 换机）；其他错 ≤3 次；锁 task/state/phase/session/pid/wrapper_pid/codex_pid/heartbeat/heartbeat_epoch/capacity_first_at，10 分钟心跳。
- 执行副本 `_runner_exec/echo_S5b2/`；trap 写 wrapper_aborted；先 flag 后包；旧 EXIT/zip 改 prev_。
- zip 排除 `in/ base/ prev_ tmp_ box_sync_ materials_purchased/`、`*.pdf *.webp`、**旧阶段 `dist/s4*/comics/*.webp`**（Jarvis 17:31）、lock、bak、node_modules。
- 超时且产物齐、无 ASK、未满载：岗位杀进程后 Fin-only（不放宽、不重开），STATUS 记「会话超时未出 flag」。

## 禁改 / 隔离
- 不读写 `Codex\echo_merge\`、`echo_s5b\`、`echo_s5a_design\`、`materials_purchased\`、其他 `_runner_exec\*`。
- `in/ base/ runner/` 只读；禁写 `runner/EXIT_runner_*.flag` 与任何 `RUNNING*.lock`。
- 不部署、不 commit/push、不上传、不联网、不装包；要拍板写 ask 块后退出。

## 当前 / 下一步 / 软注
- 当前：起 S5b-2。
- 下一步：PASS → 写 S5b-3 BRIEF（中译英打字 + 页面多栏）→ 浩洋看。
- 软注：负值阴影偏移、50% 定位不算间距；漫画图在本目录不可见属预期。
