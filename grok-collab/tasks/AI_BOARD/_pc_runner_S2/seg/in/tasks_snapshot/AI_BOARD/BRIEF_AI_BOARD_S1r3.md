# BRIEF · AI_BOARD S1r3「装好设计 Skill 后按工作台定位重做风格图」
> 写于 2026-11-04 19:30 Asia/Shanghai｜以 S1r2 BRIEF 为基础改写（定位与产物不变）｜阶段名 `ai_board_s1r3`｜执行：Codex（gpt-6-astra **ultra** / default，禁 priority）｜新会话｜规则主本 `/workspace/tasks/_rules/AGENTS.md` sha256 `195364445ebe019766d206af77429eade5c0d7821a52057e661076271331789e`

## 目标一句话
用 Codex Skills（以 ui-ux-pro-max + redesign-existing-projects 为主）按「工作台定位」重出 2 版风格静态图，让浩洋一眼能认出这是他的多 Agent + Codex 协作指挥台，而不是普通项目管理看板。

## 工作台定位（必须写进画面，不能只写在说明里）
- **是什么**：浩洋一个人的「多 Agent + Codex 协作指挥台」。把分散在群聊、任务卡、锁文件里的状态，收成一张图。
- **给谁看**：主用户只有浩洋（老板一眼看懂）；Jarvis 运维次之。不做给全员填报的看板。
- **要回答的三问**（信息架构按此排序，从上到下）：
  1. **现在谁在跑？**（Codex 运行中 / 锁心跳）
  2. **等我拍板什么？**（needs_haoyang，要能一眼跳到）
  3. **哪里异常？**（残留锁、心跳超时、卡片超 5 天未更新）
- **核心隐喻**：一条「素材/试玩/课题」流水线——信息 → 选题 → 方案 → 布局图 → Codex制作 → 门禁 → 创意审 → 浩洋实拖 → 已交付。节点不是装饰，是真实 stage。
- **不是什么**：不是 Jira/飞书任务列表换皮；不是多用户协作编辑台；不是数据报表大屏。文案、布局、密度都要服务「老板扫一眼就能决策」。
- **建议落在 UI 上的定位句**（可微调措辞，不可改意）：标题旁或顶栏副标写类似「多 Agent · Codex 协作指挥台」；KPI 卡文案用「运行中 / 等我拍板 / 异常 / 已交付」，少用空泛的「任务数」。

## 输入 / 冻结
- 数据：`sample_data.json` sha256 `3cd2646a76ff55339378856094edcbecd4a6968db3bcd0d420926f482623f648`（真实任务，schema_version=1）
- schema：`DATA_SCHEMA.md` sha256 `420a95adbd330f1192a9ab009c19ab9c89fbc12c7d2a0102888065bd64683c14`；只读 data.json，**不改 schema、不解析 TASK.md**；字段为 null 显示「未写」，不编。
- 上轮参考（要 redesign，不是微调描边）：
  - `out_S1/AI_BOARD_S1_styleA.png` sha256 `bb74d8a3cd9a4772aa8cc61fab4bf5d2f3fbf88a4601e0f44cdb0000cf4aebe1`
  - `out_S1/AI_BOARD_S1_styleB.png` sha256 `992f6015b1ae0565cb714ae53ecea96f4fa3b889d9770adb38751801648d3a1d`
  - 对应 `out_S1/styleA.html` / `styleB.html`（可作结构参考，视觉必须重做）
- Skill 清单参考图：`ref_codex_skills_guide.jpg` sha256 `63e21c560e8a58fe65e1b105fc716d2f73e68e9e6a7a9b6c0013184028df9c02`（浩洋 14:44 发来）
- 禁止：外链 CDN/字体/图片（全部内联或自带）；部署、推远程、改 box 脚本；改其它任务目录；开 S2。部署由 Jarvis 在 box 做。

## 为什么有 S1r3
S1r2（会话 01a1a5a7…）开跑时家里 PC 没装设计 Skill，会话只加载了 imagegen，已于 19:05 停掉；半成品备份在 `out_S1r2_noskill/`（无 STATUS/EXIT）。现已在 `C:\Users\Admin\.codex\skills\` 装好：`ui-ux-pro-max`、`redesign-existing-projects`、`canvas-design`、`banner-design`（即截图里的 ckm:banner-design）。本轮必须真用上它们。
- `out_S1r2_noskill/` **可参考不可照抄**：可看它哪里好/哪里不足，但 S1r3 的两版要按 Skill 流程重新出，不得复制其 HTML/CSS 结构后小改。

## Skill 调用硬规定（S1r3 新增）
- 会话开头（动手写任何 HTML 前）显式调用 `$ui-ux-pro-max`、`$redesign-existing-projects`、`$canvas-design`：逐个打开并读完对应 `C:\Users\Admin\.codex\skills\<name>\SKILL.md`，按其流程执行（ui-ux-pro-max 可跑其 `scripts/search.py` 本地检索，纯本地无网络）。
- STATUS 必须有「Skill 使用表」：每个 Skill 一行，写清用在哪一步、产出了什么决定（例：配色/字体/组件取自 ui-ux-pro-max 哪条检索结果；redesign 审计列出的旧版问题清单与对应修改；canvas-design 的设计哲学/构图决定）。未用到的可选 Skill 写「未用」及原因。
- **硬门**：runner 读本会话 jsonl，`ui-ux-pro-max`、`redesign-existing-projects`、`canvas-design` 三个 `skills/<name>/SKILL.md` 都必须出现在工具调用（读文件）记录里，缺任一 → S1r3 FAIL。

## 必用 Codex Skills（按顺序）
1. **`$ui-ux-pro-max`**：先定信息架构与组件（顶栏三问 KPI、流水线、任务区、异常条、详情抽屉），再定视觉。
2. **`$redesign-existing-projects`**：以上轮 styleA/styleB 截图为「旧项目」，做视觉升级，不要换汤不换药。
3. **`$canvas-design`**：整体构图与层次（海报级指挥台氛围，但仍是可用产品界面，不是纯概念海报）。
4. 可选：`$imagegen` 只用于极少量装饰纹理/封面概念；**不要**用它直接出整页可交互 HTML。`$banner-design`（ckm:banner-design）仅可做顶栏 hero 参考。`$figma-generate-design` 本轮不做，除非两版静态图都过了还不够再另开。
5. 新手口径：先选对 Skill，再写清尺寸（1280 宽）、风格（深色指挥台）、用途（老板扫一眼决策）。

## 设计硬要求（相对上轮）
- 上轮问题（必须改掉）：信息过密像说明书；定位不清晰（看起来像通用任务墙）；「等浩洋」不够突出；流水线节点与任务区关系弱。
- 深色指挥中心；正文对比度 ≥4.5:1，中文 ≥13px；动画在静态图里用「流光/发光」示意即可（真动效留给 S2）。
- 顶部 KPI：**运行中 / 等我拍板 / 异常 / 已交付**；「等我拍板」与「异常」必须视觉权重最高（色+位置）。
- 流水线：按 `stage_order`；`needs_haoyang` 呼吸闪烁示意；锁心跳环形进度（90 分钟阈值）；stage=null 进「未归类」，不丢。
- 任务区：优先露出「等我拍板」和「异常」任务；普通进行中可降密度。点任务 → 侧滑详情抽屉（静态图里画开一扇）。
- A/B 两版要有**明显方向差**（不是只换配色）：例如 A=空间感强的节点地图；B=信息密度更高的作战列表；或 A=卡片网格 vs B=时间线。两版都必须服务同一套定位三问。
- 桌面 1280 宽；可附一张 390 宽示意，非必须。

## S1r3（本次只做本阶段，做完停）
1. 用上列 Skills 重设计后，出 2 版风格静态图 PNG，1280 宽，用 sample_data.json 真实任务渲染（临时 HTML + 无头浏览器截图）。
2. 产物目录：`out_S1r3/`
   - `AI_BOARD_S1r3_styleA.png`、`AI_BOARD_S1r3_styleB.png`
   - 各自源 HTML：`styleA.html` / `styleB.html`
3. STATUS：`STATUS_AI_BOARD_S1r3.md`（中文 UTF-8：工作台定位如何体现在 UI、两版差异、Skill 使用表（每个 Skill 用在哪里）、各文件 SHA256、截图尺寸）。
4. EXIT（硬门含：两 PNG 宽 1280、A≠B、外链 0、STATUS 中文、会话 jsonl 有三个必用 Skill 的加载记录）：`EXIT_AI_BOARD_S1r3.flag`（首行 `S1r3 PASS|S1r3 FAIL`）。门禁读 flag 用 utf-8-sig + strip BOM；FAIL 带 BOM 仍须判 FAIL。
5. **停在 S1r3**：一对一报 Jarvis 两张 PNG 路径；等浩洋选；不开 S2、不部署。

## S2（浩洋选定后另开会话，本轮不写）
沿用 BRIEF_AI_BOARD_v1.md 的 S2 口径：单文件 `dist/index.html` + fetch data.json + 自测。

## 当前一步 / 下一步 / 软注
- 当前：S1r3 待派（家里 PC，Codex 新会话，gpt-6-astra ultra / default，禁 priority；满载同档 600s 重试）。
- 下一步：S1r3 PASS → Jarvis 发卡浩洋选 A/B → 更新本节 → 派 S2。
- 软注：S1r2 因未装 Skill 停（STOPPED_NOSKILL），不算交付；sample_data 是 11:43 快照，勿写死任务数；本轮必须自己写 STATUS+EXIT。
