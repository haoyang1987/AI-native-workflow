# BRIEF · ECHO_MERGE S5a · 整站设计稿（页面跳转图谱）
hop=1｜执行：家里 PC Haoyang，Codex gpt-6-astra，reasoning max，service_tier=default（禁 priority/fast），新会话｜写于 2026-11-04 23:45 Asia/Shanghai（Web前端开发岗）｜以 TASK.md 23:34–23:41 各节为准

## 目标一句话
给浩洋一张完整的「页面跳转图谱」PNG（可另附同源 HTML）：全站所有页面 + 按钮级跳转连线 + 每页设计缩略，供他今晚确认方向；只出设计稿，不写正式代码。

## 当前版本与输入（只读，SHA 见 in/SHA256SUMS）
- 旧项目（S3 现版，线上同源）：`in/old_project/ECHO_MERGE_S3_v0.1.html`（sha256 488a5936…6ae0）、`in/old_project/content/`（bank.v2.json 句库/词库 78 条、readings.s3.json、scenes/）、`in/old_project/scripts/build_s3.mjs`、`STATUS_ECHO_MERGE_S3.md`。
- 参考图（句乐部）：`in/refs/xhs-julebu-typing.jpg`、`xhs-julebu-grammar.jpg`、`xhs-julebu-complete.jpg`。
- 浩洋指出问题的 iPad 横屏截图：`in/refs/feedback_ipad_2334.png`、`in/refs/feedback_ipad_2336.png`（2388×1668）。
- TASK 摘录：`in/TASK_S5a_sections.md`（23:34–23:41 浩洋原话与 Jarvis 定）；规则：`in/RULES_AGENTS_s6.md`。

## 浩洋最新原话（仍生效）
- 23:34「这个部分的形式和我发的参考不一致」（中译英）
- 23:36「还有这里，答案都写在词下面了啊」（词卡三选一漏答案）
- 23:37「还有这个没有按照iPad的尺寸做自适应啊？感觉比例好奇怪」
- 23:37「用我们今天安装的网站设计skill重新设计一下这个学习站」
- 23:41「每个页面的跳转逻辑和每个页面的设计做成完整图谱给我确认就好」

## 交付物（只有这一张图谱；Jarvis 23:43 确认）
1. `out_S5a/FLOW_MAP_S5a.png`：**宽 ≥2400px**，放大能看清按钮名。内容：
   - 全站每一页一个节点，节点内放该页**设计缩略图**（手机竖屏 390×844 为主）；
   - **关键页至少「中译英打字（打字中、完成后成分标注）」和「词卡（作答前）」再配 iPad 竖屏 820×1180 与 iPad 横屏 1180×820 缩略**（横屏左右两栏：左题面右作答）；
   - 从入口到每一页、返回、完成，**按按钮连线，线上标按钮名**（如「开始练习」「下一句」「返回」「继续下一课」）；
   - 一角放图例 + 设计规范摘要（配色、字体、间距、组件）。
2. `out_S5a/FLOW_MAP_S5a.html`（可选，与 PNG 同源）。
3. `out_S5a/flow_map.json`（UTF-8）：`{"nodes":[{"id","name_zh","thumbs":{"phone":"相对路径","ipad_portrait":…,"ipad_landscape":…}}],"edges":[{"from","to","button"}]}`；runner 按它查节点与边。
4. 中间素材（**不算交付，不进交付说明**）：各页各尺寸单图放 `out_S5a/frames/<phone|ipad_portrait|ipad_landscape>/<page_id>.png`，由静态 HTML mockup 用本机 headless Chrome（`C:\Program Files\Google\Chrome\Application\chrome.exe --headless=new --screenshot --window-size=W,H`）截出；不要做三套散图拼图。
5. `out_S5a/DESIGN_NOTES_S5a.md`（简体中文，给 S5b 实现用的规范：配色、字体、间距、组件、断点）、`out_S5a/STATUS_ECHO_MERGE_S5a.md`、`out_S5a/EXIT_ECHO_MERGE_S5a.flag`。

### 必须出现的节点 id（可再加，不能少）
home(今天/首页)、practice(练习)、typing_active(中译英·打字中)、typing_done(中译英·完成后成分标注)、pack_complete(课包完成)、wordcard_before(词卡·作答前)、wordcard_after(词卡·作答后)、wordbank(词库)、reading(精读)、review(复习)、progress(进度)。typing_active 与 wordcard_before 必须有三种 thumbs。

## 设计硬要求
- 先加载并按流程使用三个 Skill：ui-ux-pro-max、redesign-existing-projects（以旧项目为审计输入 Scan→Diagnose→Fix）、canvas-design。STATUS 写「Skill 使用表」。
- 中译英按句乐部：中文大字居中（+配图位）；按单词分下划线格子逐词敲，空格进下一格，打完自动判（无输入框+检查按钮）；完成后每词上方主语/谓语/宾语/补语等成分色块、下方音标和中文，旁边一句语法提示；底部图标条（朗读、看答案、收藏、上一句、下一句）；右上进度 n/N + 计时；课包完成页显示完成句数、用时、准确率 + 继续下一课。
- 词卡作答前只显示单词、音标、词性、点读；选完才出中文释义和例句。**所有选择题题面不得出现正确选项原文**；不要全宽释义浮层（作答前也不出底部释义浮层）。
- iPad：内容区、底部导航、浮层、卡片宽度统一；字号与打字格子放大；横屏左右两栏（题面|作答，或词卡|漫画）。
- 示例内容只从 `in/old_project/content/` 的真实句库/词库取，不自编假数据。

## 冻结项与禁改项
- 词库、句库、复习记录（ts-fsrs）不动；不写正式代码（mockup HTML 只为截图）。
- 只在 `C:\Users\Admin\Documents\Codex\echo_s5a_design\` 内写；**不得读写 `C:\Users\Admin\Documents\Codex\echo_merge\`（S4 正在跑）及其它任务目录**；`in/` 只读。
- 不部署、不 commit/push、不上传、不碰 wrangler/cloudflared；不联网取素材（字体用系统字体或本地）；自购资料不外传（本阶段不需要读它）。

## 硬门与验收（runner 机器门）
1. HEADER 后 25 分钟内会话 jsonl 出现三个 `skills/<name>/SKILL.md` 读取记录；三者齐之前写出 out_S5a 下任何 .png/.html → 杀会话 FAIL。
2. FLOW_MAP_S5a.png 存在、宽 ≥2400；flow_map.json 节点含上列全部 id、每个 thumbs 文件存在且尺寸比例对（390×844 / 820×1180 / 1180×820 的 1–3 倍）；edges ≥15 条、每条 button 非空、from/to 都是已有节点、每个节点至少一条进边或出边。
3. DESIGN_NOTES 与 STATUS 为 UTF-8 简体中文；STATUS 有「Skill 使用表」。
4. EXIT 首行 `S5a PASS`；其后每行 `evidence=<相对路径> sha256=<64位>`（至少 FLOW_MAP png、flow_map.json、DESIGN_NOTES、STATUS），runner 重算一致且修改时间晚于会话开始。
5. 会话工具调用中不得出现 `Codex/echo_merge` 路径；`in/SHA256SUMS` 校验不变。

## 当前一步与下一步
- 当前：S5a 一会话出图谱。约 1.5 小时收尾，**尽量 60 分钟内出首版完整图谱**，余下时间修细节。
- 下一步：浩洋确认方向 → 夜里 S4b 全量数据 + S5b 实现（另开 BRIEF）。

## 已知软注
- 不用 Playwright（本机未装）；用 Chrome headless 截图，Python 3.12 + Pillow 13 拼图谱。
- 要浩洋拍板的写 ask 块后退出（§6.1 第 7 条）；Jarvis 能定的写 STATUS。
