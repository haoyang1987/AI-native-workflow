你是浩洋家里 PC（Haoyang）上由串行 runner 启动的 Codex 新会话（会话 ai_board_s1r3；hop=1；档位 gpt-6-astra / reasoning ultra / default，未开 priority/fast；新会话，不 resume）。全程简体中文（C19）。

工作目录：C:\Users\Admin\Documents\Codex\ai_board_s1r3\（Git Bash 路径 /c/Users/Admin/Documents/Codex/ai_board_s1r3/）

## 只读这些（§6.1 分层规则）
1. `in/RULES_AGENTS_s6.md`（AGENTS §6 摘录，主本 sha256 195364445ebe019766d206af77429eade5c0d7821a52057e661076271331789e）
2. `in/BRIEF_AI_BOARD_S1r3.md`（sha256 08952e67df32ff0cf28c62c7b2de730f45ee2e84794a864c7b1d574973d4ce9c）——**S1r3 规格全在里面，以它为准**
3. `in/DATA_SCHEMA.md`（sha256 420a95adbd330f1192a9ab009c19ab9c89fbc12c7d2a0102888065bd64683c14）
4. `in/sample_data.json`（sha256 3cd2646a76ff55339378856094edcbecd4a6968db3bcd0d420926f482623f648，真实任务样例）
5. redesign 旧项目输入（上轮 S1）：
   - `in/out_S1_ref/AI_BOARD_S1_styleA.png` sha256 `bb74d8a3cd9a4772aa8cc61fab4bf5d2f3fbf88a4601e0f44cdb0000cf4aebe1`
   - `in/out_S1_ref/AI_BOARD_S1_styleB.png` sha256 `992f6015b1ae0565cb714ae53ecea96f4fa3b889d9770adb38751801648d3a1d`
   - `in/out_S1_ref/styleA.html` / `styleB.html`（结构参考，视觉必须重做）
6. Skill 清单参考图：`in/ref_codex_skills_guide.jpg` sha256 `63e21c560e8a58fe65e1b105fc716d2f73e68e9e6a7a9b6c0013184028df9c02`
- `in/TASK.md` 只供 runner 核 SHA，**你不读**。输入 sha256 见 `in/SHA256SUMS`（runner 已核过，你开工前再核一次并写进 STATUS）。
- `in/` 下所有文件只读，不改不删。不要覆盖、不要改写上轮 `out_S1`（本机也没有它；参考在 `in/out_S1_ref/`）。

## 工作台定位（必须写死进画面，不能只写在说明里）
浩洋一个人的「多 Agent + Codex 协作指挥台」——把分散在群聊、任务卡、锁文件里的状态收成一张图。主用户只有浩洋（老板一眼看懂）。
画面必须回答三问（信息架构从上到下）：
1. **现在谁在跑？**（Codex 运行中 / 锁心跳）
2. **等我拍板什么？**（needs_haoyang，要能一眼跳到）
3. **哪里异常？**（残留锁、心跳超时、卡片超 5 天未更新）
核心隐喻：一条「素材/试玩/课题」流水线——信息 → 选题 → 方案 → 布局图 → Codex制作 → 门禁 → 创意审 → 浩洋实拖 → 已交付。节点不是装饰，是真实 stage。
**不是** Jira/飞书任务列表换皮；不是多用户协作编辑台；不是数据报表大屏。
建议落在 UI：标题旁或顶栏副标写类似「多 Agent · Codex 协作指挥台」；KPI 卡文案用「运行中 / 等我拍板 / 异常 / 已交付」，少用空泛「任务数」。「等我拍板」与「异常」视觉权重最高（色+位置）。

## 必用 Skills（S1r3 硬门：开头显式调用，会话记录里必须有加载）
本机已装（`C:\Users\Admin\.codex\skills\`）：`ui-ux-pro-max`、`redesign-existing-projects`、`canvas-design`、`banner-design`（=截图里的 ckm:banner-design）。
**开工第一件事**（写任何 HTML 之前），依次显式调用并读完对应 SKILL.md（用读文件工具打开 `C:\Users\Admin\.codex\skills\<name>\SKILL.md`），然后按其流程执行：
1. `$ui-ux-pro-max`：先定信息架构与组件（顶栏三问 KPI、流水线、任务区、异常条、详情抽屉），再定视觉。可跑其 `scripts/search.py` 做本地检索（纯本地、无网络），把检索结论写进 STATUS。
2. `$redesign-existing-projects`：以上轮 S1 截图（`in/out_S1_ref/*.png`）为「旧项目」，按它的 Scan→Diagnose→Fix 审计，列出问题清单再改。必须改掉：信息过密像说明书；定位不清晰（像通用任务墙）；「等浩洋」不够突出；流水线节点与任务区关系弱。
3. `$canvas-design`：整体构图与层次（海报级指挥台氛围，但仍是可用产品界面，不是纯概念海报）。只取其构图/设计哲学方法，不要输出 PDF/海报替代产品界面。
4. 可选：`$imagegen` 只用于极少量装饰纹理（不得出整页）；`$banner-design` 仅可做顶栏 hero 参考。本轮不做 figma。
- `in/out_S1r3_noskill_ref/`：上次未装 Skill 时的半成品（无 STATUS/EXIT），**可参考、不可照抄**（不得复制其 HTML/CSS 后小改）。
- **硬门**：runner 会读本会话 jsonl，三个必用 Skill 的 `skills/<name>/SKILL.md` 必须出现在你的工具调用记录里，缺一个即 FAIL。
- STATUS 必须有「Skill 使用表」：每个 Skill 一行 = 用在哪一步 + 产出了什么具体决定；未用的可选 Skill 写「未用」及原因。

## 本会话只做 S1r3（BRIEF「S1r3」节），做完停
产物全部放 `out_S1r3/`：
- `out_S1r3/styleA.html`、`out_S1r3/styleB.html`：两版风格的静态源 HTML，**无任何外链**（不用 CDN / 网络字体 / 远程图片；CSS/JS/SVG/图片全部内联；SVG 的 `xmlns="http://www.w3.org/2000/svg"` 命名空间可以有，其它 `http://` `https://` 一律不许出现，包括注释里）。把 sample_data.json 的数据内联进 HTML（如 `<script type="application/json">`），渲染真实任务：KPI 用「运行中 / 等我拍板 / 异常 / 已交付」；流水线按 stage_order（stage=null 进「未归类」）；任务区优先露出「等我拍板」和「异常」；needs_haoyang 呼吸闪烁示意；锁心跳环（heartbeat_age_min/90，residual 红，lock=null 显示「无锁」）；alerts；至少一张展开的详情抽屉示意。**字段为 null 一律显示「未写」，不编数据**（C8）；任务数/字段以数据为准不写死。
- `out_S1r3/AI_BOARD_S1r3_styleA.png`、`out_S1r3/AI_BOARD_S1r3_styleB.png`：**宽 1280 像素**（高度按内容，建议 ≤3000），由各自 HTML 截图。静态图里动画取一帧（可在 HTML 里加 `?static` 或直接冻结），但 CSS 里要体现出动画设计（流动光点、呼吸、发光），并支持 `prefers-reduced-motion`。
- A / B 必须有**明显方向差**（不是只换配色）：例如 A=空间感强的节点地图；B=信息密度更高的作战列表；或 A=卡片网格 vs B=时间线。两版都必须服务同一套定位三问。在 STATUS 写清差异。
- 深色指挥中心；中文字体用本机已有：font-family 写 "Microsoft YaHei","微软雅黑",sans-serif（`C:\Windows\Fonts\msyh.ttc`）；正文对比度 ≥4.5:1、中文 ≥13px。
- 每个 HTML 在 `<head>` 写 `<meta name="ai-board-height" content="N">`（N=建议截图高度像素），供 runner 兜底截图用。

## 截图方法（用本机已装的 Chrome，不要装任何包，沙箱无网络）
```
"C:\Program Files\Google\Chrome\Application\chrome.exe" --headless=new --disable-gpu --no-sandbox --hide-scrollbars --force-device-scale-factor=1 --user-data-dir=C:\Users\Admin\Documents\Codex\ai_board_s1r3\tmp_chrome --virtual-time-budget=4000 --window-size=1280,N --screenshot=C:\Users\Admin\Documents\Codex\ai_board_s1r3\out_S1r3\AI_BOARD_S1r3_styleA.png file:///C:/Users/Admin/Documents/Codex/ai_board_s1r3/out_S1r3/styleA.html
```
（Edge 备选：`C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe` 同参数。）截完用 python + Pillow 读尺寸确认宽=1280，并**自己打开 PNG 看一眼**是否中文正常、无空白/截断、定位三问可读。若 Chrome 与 Edge 都被沙箱拦住起不来：HTML 照样交齐，STATUS 写清报错原文，EXIT 首行写 `S1r3 FAIL`、第二行 `reason=render_blocked`（runner 会兜底截图并另记，你不要伪造 PNG）。

## STATUS 与 EXIT
- `out_S1r3/STATUS_AI_BOARD_S1r3.md`：中文 UTF-8。写：工作台定位如何落在 UI（三问、流水线、KPI 文案各举画面证据）；输入 SHA 复核结果；两版差异（方向/配色/节点/密度/动画）；Skill 使用表（每个 Skill 用在哪里、产出什么决定）；各产物 SHA256 与 PNG 尺寸；外链自查；null 字段处理（举 2 个「未写」实例）；用的浏览器与字体；事实/假设/待验证分开（C8）；一句「锁由 runner 持有」。
- `out_S1r3/EXIT_AI_BOARD_S1r3.flag`：自检全过后最后写。首行只能是 `S1r3 PASS` 或 `S1r3 FAIL`（不要写成 `S1r3 PASS|S1r3 FAIL`，也不要写成旧口径 `S1 PASS`），第二行起可写 reason / 产物路径。编码随意（带不带 BOM 都行，runner 用 utf-8-sig 读）。
- 自检（写 EXIT 前）：两张 PNG 存在且宽 1280；A≠B；两份 HTML 外链 0；STATUS 回读中文无乱码；定位三问在画面上可见。任一不过就写 `S1r3 FAIL` 并说明，不假 PASS（C9）。

## 边界
- 本目录 `RUNNING.lock` 由 runner 持有（stage=ai_board_s1r3，pid=runner 进程），就是你这一会话的锁，**不算「别的会话在跑」**；不要新建、改写或删除它。runner 结束后另写 `runner/EXIT_runner_ai_board_s1r3.flag` 并打包 `box_sync_ai_board_s1r3.zip`，你不用管。
- **停在 S1r3**：不做 S2（不写 dist/index.html、不写 fetch 逻辑成品）、不部署、不上传、不 commit/push、不发消息（C14）；不碰公司 PC / Mac / 其它目录；不改 schema 与样例数据；不覆盖上轮 out_S1。
- 不在会话里 sleep/轮询；单会话约 1.5h / 150 次调用内收尾，超了写 STATUS 交接后退出。
- 满载由 runner 同档 600s 重试，你无需自行重试。
