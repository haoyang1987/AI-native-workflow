# BRIEF · ECHO_MERGE S5b-1「间距 token 归并」（S5b 首段）
> 写于 2026-11-05 14:05 Asia/Shanghai｜Web前端开发岗｜依据 TASK 13:58 浩洋「开工吧」+ 13:18 Jarvis 定｜家里 PC Haoyang｜目录 `Codex\echo_s5b\`｜锁 `RUNNING_S5b.lock`｜gpt-6.1-sol max / service_tier=default（禁 priority/fast）｜hop=1｜Jarvis 14:04 审批起跑（降档 sol、硬超时 60min）

## 口径
- 11-04 23:37：S5b＝按批过的 S5a 方向实现，同时落 23:34 中译英形式、23:36 词卡藏答案、23:37 iPad 自适应；**功能、词库、ts-fsrs 数据不动**；不部署，浩洋看过再上线。
- 13:18 Jarvis：S5b 第一步把 styles.css 现有间距字面值归并进 `:root`，不新增数值。
- 一会话一阶段：本 BRIEF 只跑 **S5b-1**；S5b-2（实现）另开 BRIEF/会话。

## 底座（启动前必核，未过拒起）
- `in/box_sync_echo_S5a_r2_fin_20261105.zip` sha256 `f4a8ff02dfe9bb8f386b514bef2053e173878f6a4d4498fa2a2ec5942bb91fc6` → `runner/BASE_ZIP_SHA.txt`。
- runner 解出 `base/out_S5a_r2/`（只读），生成 `runner/BASE_SHA256SUMS.txt`；启动前+收尾后各核一次。
- `out_S5b_1/` 初始＝base 复制；Codex 只改 `mockups/styles.css` 与新建的 `DESIGN_NOTES_S5b_1.md`（由 S5a r2 DESIGN_NOTES 复制后改）、STATUS、Codex flag。

## S5b-1 只做（写死）
1. **归并**：把 `mockups/styles.css` 里间距类字面值（padding/margin/gap/row-gap/column-gap/top/right/bottom/left/inset，含 calc()/env() 内的长度）归并为 `:root` 变量，命名建议 `--space-<n>`、`--pad-card`、`--pad-list`、`--gutter`、`--page-x-m|t|d`、`--page-y-*`、`--nav-h`、`--nav-safe` 等（可调，须在 STATUS 列映射表）。
2. **只归并**：不新增数值、不改数值、不改选择器/顺序/媒体查询；新变量只写在 `:root`；每个新变量的值必须是原 css 已有字面值；同一字面值语义不同可拆多个变量（值相同）。
3. **渲染等价**：把 var() 代回后 css 与原 css 空白归一逐字节相等；间距字面值集合前后不变。
4. **DESIGN_NOTES「## 间距」表**：每行改为指向新 token（`--…` 名 + 值 + 用到的选择器）；「css 未定义」字样全删；原 css 确无字面值的项（如底栏高度）写「gap」，不补新值，并在 STATUS 列出。
5. 不改：`mockups/*.html`、`frames/`、`FLOW_MAP_S5a_r2.*`、`flow_map.json`、`assets/`（gate 核 SHA）。不重截画板（css 等价即视为画板不变）。
6. STATUS 必含：token 映射表（变量→值→原出现位置/行号）、间距字面值集合前后对照、Skill 使用表、待验证、gap。

## S5b-2（不在本会话；范围以 TASK 为准，未定处标注）
- 按 S5a r2 图谱/画板/DESIGN_NOTES 把视觉落到**正式站点代码**，含：中译英逐词分槽打字（23:34 五条）、词卡及底部释义浮层作答前不露答案（23:36）、三档断点+iPad 竖/横（23:37/r2）、≥1024 左侧栏。功能、词库、ts-fsrs 数据不动。
- 原待定五项已由 Jarvis 定，见文末「已定」。

## ECHO 硬规则（S5b 全程）
- 答案在用户作答前一律隐藏（选择题题面不出正确选项原文、释义浮层作答前不出）。
- iPad 竖屏 820×1180、横屏 1180×820 均适配并有截图证据（S5b-2）。
- 自购资料（`materials_purchased`、漫画 pdf/webp、真题扫描）**不进 zip、不外传**；S5b-1 不读。

## 硬门（runner 机器门，`gate_s5b_1.py`）
1. 底座 zip SHA＝f4a8ff02…；base/ 前后 SHA 不变；冻结件 SHA 不变。
2. css：var() 代回后与原 css 归一等价；间距字面值集合不变；新变量只在 :root、值∈原字面值；原颜色/阴影 token 不变；var(--新token) 引用 ≥20 处。
3. DESIGN_NOTES「## 间距」表 ≥8 行、每行有已定义 token 名、无「css 未定义」；简体中文 UTF-8 无乱码。
4. 会话：HEADER 后 25 分钟内三个设计 Skill（ui-ux-pro-max、redesign-existing-projects、canvas-design）有读取；工具调用中 `Codex/echo_merge` 出现 0 次。
5. Codex flag `out_S5b_1/EXIT_ECHO_MERGE_S5b_1.flag` 首行 `S5b-1 PASS`，其后 `evidence=<相对 out_S5b_1> sha256=<64位>`（至少 mockups/styles.css、DESIGN_NOTES_S5b_1.md、STATUS）；runner 自己重算 SHA 且 mtime 晚于会话开始，**不信 STATUS 抄的值**；evidence 不得在 /tmp。
6. runner EXIT `runner/EXIT_runner_echo_S5b_1.flag` 原格式：`PASS echo_S5b_1 codex_exit=0 gate_ok <time>` / `FAIL echo_S5b_1 gate:<why> codex_exit=<n> <time>`，每条 `evidence=<路径> sha256=<runner 重算>`；Codex 写 runner EXIT → FAIL。
7. **三者对齐才 PASS**：runner EXIT、Codex flag、STATUS 结论一致；任一不齐如实 FAIL，不硬凑。

## 运行参数 / 执行防护
- gpt-6.1-sol max，default tier，硬超时 **60min**；满载同档 600s×36 不降级；其他错 ≤3 次。
- `RUNNING_S5b.lock`：task/state/phase/session/pid/wrapper_pid/codex_pid/heartbeat/heartbeat_epoch，10 分钟心跳；活锁拒开第二份，残锁接管留证。
- `main()`+执行副本 `_runner_exec/echo_S5b_1/`；trap 写 `wrapper_aborted`；先 flag 后包；旧 EXIT/zip 改 prev_ 留证。
- **补开（满载 reopen，NCAP>0）且 out_S5b_1 已有产物时跳过早门**（不因「Skill 未齐先写产物」杀会话）；Skill 超时仍杀。
- zip `box_sync_echo_S5b_1.zip`：排除 `in/ base/ prev_ tmp_ box_sync_ materials_purchased/`、`*.pdf *.webp`、lock、bak。

## 禁改清单（S4d 并行隔离）
- **不得读写** `C:\Users\Admin\Documents\Codex\echo_merge\` 全部（含 `RUNNING_S4d.lock`、`dist/`、`materials_purchased/`、`out/s4d_*`）及其进程。
- 不得读写 `echo_s5a_design\`（只用 box 拷来的 Fin zip）、`ai_board_s3\`、`_runner_exec\echo_S4d\`、`_runner_exec\ai_board_S3\`。
- `echo_s5b\` 内 `in/`、`base/`、`runner/` 只读；禁止写 `runner/EXIT_runner_*.flag` 与任何 `RUNNING*.lock`。
- 不部署、不 commit/push、不上传、不联网、不装包；不开 S5b-2。

## 当前 / 下一步 / 软注
- 当前：Jarvis 已批（14:04），起 S5b-1。
- 下一步：S5b-1 PASS → 等 S4d PASS → 写 S5b-2 BRIEF。
- 软注：负值（-78px/-70px 阴影偏移）、50%（定位）不属间距可不归并，STATUS 说明即可；要浩洋拍板的写 ask 块后退出。

## 已定（Jarvis 2026-11-05 14:04）
1. S5b-2 底座＝S4d PASS 后的 zip。
2. 不单独做合并：S5b-2 直接以 S4d 产物 + S5b-1 的 css 为输入。
3. 验收截图加一张 1440 桌面（即 23:36 四张 + iPad 竖/横 + 1440 桌面）。
4. S5b-1 不补新数值；原 css 无字面值的项列为 gap。
5. S5b-2 超过一个会话（约 1.5 小时）即拆出 S5b-3。
