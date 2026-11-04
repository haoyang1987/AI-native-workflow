# BRIEF · AI_BOARD v1「可交互可视化任务看板」
> 写于 2026-11-04 11:45 Asia/Shanghai｜Jarvis 起草｜执行：Codex（建议 gpt-6-astra max / default，禁 priority）｜新会话｜规则主本 `/workspace/tasks/_rules/AGENTS.md` sha256 `195364445ebe019766d206af77429eade5c0d7821a52057e661076271331789e`

## 目标一句话
把文字版任务看板做成深色指挥中心风格的单文件可视化看板：S1 出 2 版风格静态图给浩洋选，S2 做可交互成品。

## 输入 / 冻结
- 数据：`sample_data.json` sha256 `3cd2646a76ff55339378856094edcbecd4a6968db3bcd0d420926f482623f648`（真实任务，schema_version=1）
- schema：`DATA_SCHEMA.md` sha256 `420a95adbd330f1192a9ab009c19ab9c89fbc12c7d2a0102888065bd64683c14`；只读 data.json，**不改 schema、不解析 TASK.md**；字段为 null 显示「未写」，不编。
- 禁止：外链 CDN/字体/图片（全部内联或自带）；部署、推远程、改 box 脚本；改其它任务目录。部署由 Jarvis 在 box 做。

## 设计口径（浩洋 11:41 / 11:42，Jarvis 定稿）
- 深色指挥中心；保持可读性（正文对比度 ≥4.5:1，中文 ≥13px）。
- 顶部 KPI 计数卡：运行中 / 等浩洋 / 异常（alerts 数）/ 已交付；待浩洋拍板与异常带红点。
- 顶部水平流水线图：节点按 `stage_order`，每节点上按 status_column 着色的任务点；连线有流动光点动画；节点按状态发光；`needs_haoyang` 任务呼吸闪烁；stage=null 的任务放「未归类」区，不丢。
- 锁心跳环形进度：heartbeat_age_min / 90 分钟阈值，residual 红色；lock=null 显示「无锁」。
- 按项目 / 状态筛选；点任务 → 侧滑详情抽屉（版本、负责人、下一步、锁、latest_status 摘要、pending_decisions、exit_flags、task_md_path）。
- 动画总开关（记 localStorage）；`prefers-reduced-motion: reduce` 时默认关动画。
- 桌面优先（1280），手机 390 宽可用（流水线可横滑、抽屉全屏）。

## S1（本次只做 S1，做完停）
1. 出 2 版风格静态图 PNG，1280 宽，用 sample_data.json 的真实任务渲染（可用临时 HTML + 无头浏览器截图）：A / B 两个方向需有明显区别（如配色、节点形态、信息密度）。
2. 产物：`out_S1/AI_BOARD_S1_styleA.png`、`out_S1/AI_BOARD_S1_styleB.png`（附各自源 HTML `out_S1/styleA.html` / `styleB.html`）。
3. STATUS：`STATUS_AI_BOARD_S1.md`（中文 UTF-8：两版差异说明、各文件 SHA256、截图尺寸）。
4. EXIT：`EXIT_AI_BOARD_S1.flag`（首行 `S1 PASS|S1 FAIL`）。
5. **停在 S1**：一对一报 Jarvis，等浩洋选，不开 S2。

## S2（浩洋选定后另开会话）
1. 产物：`dist/index.html` 单文件，运行时 `fetch('data.json')`（同目录），每 60 秒重新 fetch，失败保留上次数据并提示。
2. 自测（写入 STATUS）：
   - 用 sample_data.json 本地起静态服务打开，console 0 报错；外链 0（列出 grep 结果）。
   - 截图 1280 宽与 390 宽各至少：总览、筛选后、抽屉打开。
   - 反例不崩：`tasks: [] / alerts: []`；所有可空字段全 null；lock=null；latest_status=null。
3. STATUS：`STATUS_AI_BOARD_S2.md`；EXIT：`EXIT_AI_BOARD_S2.flag`（首行 `S2 PASS|S2 FAIL`）；附 dist/index.html SHA256。
4. 不部署；交 Jarvis 放 box `/workspace/side-tools/ai-board/public/` 部署。

## 当前一步 / 下一步 / 软注
- 当前：S1 待派（Web 派活，Codex 新会话）。
- 下一步：S1 PASS → Jarvis 发卡浩洋选 A/B → 更新本节 → 派 S2。
- 软注：box 侧 data.json 每 10 分钟随 refresh.sh 更新；样例是 11:43 快照，任务数/字段以 schema 为准，勿写死。
