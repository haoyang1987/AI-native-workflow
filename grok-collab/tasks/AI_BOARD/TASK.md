# AI_BOARD · AI 工作流任务看板（可交互可视化版）
> 本卡是该任务唯一准的版本。查不到写"待补"，不编；区分 事实 / 假设 / 待验证。
- 编号：AI_BOARD　项目：AI应用　类型：工具（看板前端）
- 创建：2026-11-04 11:43 Asia/Shanghai by Jarvis
- 当前版本：v0 文字版在线（board.haoyang-lab.org + Access）；S1 风格图已出但 EXIT FAIL 留档；**S1r2 重设计待跑**
- 状态：S1r2 待派 Codex（astra ultra，用 Codex Skills 按工作台定位重出 2 版风格图）
- 负责人：Web前端开发（派活/验收）；执行：Codex（gpt-6-astra ultra / default）；数据层与部署：Jarvis（box）

## 工作台定位（2026-11-04 14:45 Jarvis 落笔，浩洋要求「说清楚」）
- 浩洋一个人的「多 Agent + Codex 协作指挥台」：把群聊/任务卡/锁里的状态收成一张图。
- 三问优先：①现在谁在跑 ②等我拍板什么 ③哪里异常。不是 Jira 换皮，不是全员填报台。
- 流水线：信息→选题→方案→布局图→Codex制作→门禁→创意审→浩洋实拖→已交付。

## 浩洋原话
- 2026-11-04 11:41「看版我看到了，全是字啊。。。给我做一个可交互的可视化看版吧，用codex来做」
- 2026-11-04 11:42「炫酷直观一点的，设计一下UIUE」
- 2026-11-04 14:44「利用这些skill让codex重新设计一下，说清楚我们这个工作台的定位」（附图：Codex Skills 常用清单，含 ui-ux-pro-max / redesign-existing-projects / canvas-design 等）

## 定案（Jarvis）
- S1（旧）：两版 PNG 已出（A 青蓝圆环卡片 / B 暗金六边形列表），流断缺 STATUS→EXIT FAIL 留档；PNG 作 redesign 输入。
- S1r2：必用 `$ui-ux-pro-max` + `$redesign-existing-projects` + `$canvas-design`；画面上要体现定位三问；档位 astra ultra；禁 priority。
- 数据只读 `data.json`；前端不解析 TASK.md。box `gen_board.py` + refresh.sh 每 10 分钟有变才部署。
- 文字版 index.html 保留到可视化版交付为止。

## 阶段
- S1：已跑完留档 FAIL（产物可用）。
- **S1r2（当前）**：按定位 + Skills 重出 2 版风格 PNG → 浩洋选 → 停。
- S2：选定后做可交互成品，Jarvis 部署。

## 文件
- BRIEF：`BRIEF_AI_BOARD_S1r2.md`（当前）｜旧 `BRIEF_AI_BOARD_v1.md` 仅作 S2 参考
- schema：`DATA_SCHEMA.md`；样例：`sample_data.json`
- Skill 参考图：`ref_codex_skills_guide.jpg`
- 上轮图：`out_S1/AI_BOARD_S1_styleA.png` / `styleB.png`

## 下一步
1. Web 派 Codex 跑 S1r2（astra ultra），交 `out_S1r2/` 两张 PNG + STATUS + EXIT → Jarvis 发卡浩洋选。
2. 浩洋选定 → 派 S2。
3. S2 PASS → Jarvis 部署替换文字版。
