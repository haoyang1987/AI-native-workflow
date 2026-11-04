你是浩洋家里 PC（Haoyang）上由串行 runner 启动的 Codex 新会话（会话 ai_board_s1；档位 gpt-6-astra / reasoning max / default，未开 priority/fast；新会话，不 resume）。全程简体中文（C19）。

工作目录：C:\Users\Admin\Documents\Codex\ai_board_s1\（Git Bash 路径 /c/Users/Admin/Documents/Codex/ai_board_s1/）

## 只读这些（§6.1 分层规则）
1. `in/RULES_AGENTS_s6.md`（AGENTS §6 摘录，主本 sha256 195364445ebe019766d206af77429eade5c0d7821a52057e661076271331789e）
2. `in/BRIEF_AI_BOARD_v1.md`（sha256 a646ab38104ab02f8df4544b0a1c865c8e8340d41a189ab55856c96145fdb380）——S1 规格全在里面，以它为准
3. `in/DATA_SCHEMA.md`（sha256 420a95adbd330f1192a9ab009c19ab9c89fbc12c7d2a0102888065bd64683c14）
4. `in/sample_data.json`（sha256 3cd2646a76ff55339378856094edcbecd4a6968db3bcd0d420926f482623f648，真实任务样例）
- `in/TASK.md` 只供 runner 核 SHA，**你不读**。输入 sha256 见 `in/SHA256SUMS`（runner 已核过，你开工前再核一次并写进 STATUS）。
- `in/` 下所有文件只读，不改不删。

## 本会话只做 S1（BRIEF「S1」节），做完停
产物全部放 `out_S1/`：
- `out_S1/styleA.html`、`out_S1/styleB.html`：两版风格的静态源 HTML，**无任何外链**（不用 CDN / 网络字体 / 远程图片；CSS/JS/SVG/图片全部内联；SVG 的 `xmlns="http://www.w3.org/2000/svg"` 命名空间可以有，其它 `http://` `https://` 一律不许出现，包括注释里）。把 sample_data.json 的数据内联进 HTML（如 `<script type="application/json">`），渲染真实任务：KPI 计数卡、流水线（按 stage_order，stage=null 进「未归类」）、任务点按 status_column 着色、needs_haoyang 标记、锁心跳环（heartbeat_age_min/90，residual 红，lock=null 显示「无锁」）、alerts、筛选条、至少一张展开的详情抽屉示意。**字段为 null 一律显示「未写」，不编数据**（C8）；任务数/字段以数据为准不写死。
- `out_S1/AI_BOARD_S1_styleA.png`、`out_S1/AI_BOARD_S1_styleB.png`：**宽 1280 像素**（高度按内容，建议 ≤3000），由各自 HTML 截图。静态图里动画取一帧（可在 HTML 里加 `?static` 或直接冻结），但 CSS 里要体现出动画设计（流动光点、呼吸、发光），并支持 `prefers-reduced-motion`。
- A / B 必须明显不同：配色、节点形态、信息密度至少两项不同（例如 A=赛博青蓝霓虹 + 圆形发光节点 + 宽松；B=琥珀/洋红战术雷达 + 六边形/轨道节点 + 高密度表格侧栏）。在 STATUS 写清差异。
- 中文字体用本机已有：font-family 写 "Microsoft YaHei","微软雅黑",sans-serif（`C:\Windows\Fonts\msyh.ttc`）；正文对比度 ≥4.5:1、中文 ≥13px。
- 每个 HTML 在 `<head>` 写 `<meta name="ai-board-height" content="N">`（N=建议截图高度像素），供 runner 兜底截图用。

## 截图方法（用本机已装的 Chrome，不要装任何包，沙箱无网络）
```
"C:\Program Files\Google\Chrome\Application\chrome.exe" --headless=new --disable-gpu --no-sandbox --hide-scrollbars --force-device-scale-factor=1 --user-data-dir=C:\Users\Admin\Documents\Codex\ai_board_s1\tmp_chrome --virtual-time-budget=4000 --window-size=1280,N --screenshot=C:\Users\Admin\Documents\Codex\ai_board_s1\out_S1\AI_BOARD_S1_styleA.png file:///C:/Users/Admin/Documents/Codex/ai_board_s1/out_S1/styleA.html
```
（Edge 备选：`C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe` 同参数。）截完用 python + Pillow 13（已装）读尺寸确认宽=1280，并**自己打开 PNG 看一眼**是否中文正常、无空白/截断。若 Chrome 与 Edge 都被沙箱拦住起不来：HTML 照样交齐，STATUS 写清报错原文，EXIT 首行写 `S1 FAIL`、第二行 `reason=render_blocked`（runner 会兜底截图并另记，你不要伪造 PNG）。

## STATUS 与 EXIT
- `out_S1/STATUS_AI_BOARD_S1.md`：中文 UTF-8。写：输入 SHA 复核结果；两版差异说明（配色/节点/密度/动画设计）；各产物 SHA256 与 PNG 尺寸；外链自查（列出对两份 HTML 搜 `http://` `https://` 的结果）；null 字段处理（举 2 个「未写」实例）；用的浏览器与字体；事实/假设/待验证分开（C8）；一句「锁由 runner 持有」。
- `out_S1/EXIT_AI_BOARD_S1.flag`：自检全过后最后写。首行只能是 `S1 PASS` 或 `S1 FAIL`（不要写成 `S1 PASS|S1 FAIL`），第二行起可写 reason / 产物路径。编码随意（带不带 BOM 都行，runner 用 utf-8-sig 读）。
- 自检（写 EXIT 前）：两张 PNG 存在且宽 1280；A≠B；两份 HTML 外链 0；STATUS 回读中文无乱码。任一不过就写 `S1 FAIL` 并说明，不假 PASS（C9）。

## 边界
- 本目录 `RUNNING.lock` 由 runner 持有（stage=ai_board_s1，pid=runner 进程），就是你这一会话的锁，**不算「别的会话在跑」**；不要新建、改写或删除它。runner 结束后另写 `runner/EXIT_runner_ai_board_s1.flag` 并打包 `box_sync_ai_board_s1.zip`，你不用管。
- **停在 S1**：不做 S2（不写 dist/index.html、不写 fetch 逻辑成品）、不部署、不上传、不 commit/push、不发消息（C14）；不碰公司 PC / Mac / 其它目录；不改 schema 与样例数据。
- 不在会话里 sleep/轮询；单会话约 1.5h / 150 次调用内收尾，超了写 STATUS 交接后退出。
- 满载由 runner 同档 600s 重试，你无需自行重试。
