# BRIEF · ECHO_MERGE S5a r2 · 设计稿尺寸适配
hop=1｜家里 PC Haoyang｜Codex gpt-6-astra，reasoning max，service_tier=default（禁 priority/fast），新会话｜写于 2026-11-05 10:10 Asia/Shanghai（Web前端开发岗）｜依据 TASK.md「2026-11-05 09:59 浩洋反馈 + 拍板」节

## 目标一句话
在 r1 图谱基础上补齐尺寸适配：三档断点 + 平板/桌面多栏重排 + 宽屏侧栏；每页出手机 390 与桌面 1440 完整画板，关键页加 iPad 竖/横；只改设计稿，不写正式实现代码。

## 浩洋原话
- 09:53「这个看上去页面里的模块没有做页面尺寸适配」
- 09:59「S5a r2 补尺寸适配……都按建议」

## 输入（只读，SHA 见 in/SHA256SUMS 与 in_r2/SHA256SUMS）
- r1 产物：`prev_out_S5a_r1/`（FLOW_MAP_S5a.png/html、flow_map.json、mockups/*.html+styles.css、frames/、DESIGN_NOTES_S5a.md、STATUS）——在它上面改，r1 文件不改。
- 问题清单：`in_r2/S5a_resp_issues.md`（sha256 c2e3fe61…，9 条）；截图与量测 `in_r2/resp_check/`（*_m390/_t768/_d1440.png、metrics.json）。
- r1 输入照旧：`in/old_project/`（真实句库词库、content/scenes/ 配图）、`in/refs/`、`in/RULES_AGENTS_s6.md`。

## 必改（逐条对应问题清单 #1–#9）
1. 断点三档：<600 手机单列｜600–1023 平板｜≥1024 横屏/桌面。容器用 `repeat(auto-fit,minmax(…))` + `clamp()` 流式；字号 clamp。
2. 多栏重排：首页 hero 横跨 + 「下一步」与「快速进入」并排（≥1024 12 栅格）；词库 ≥1024 三列卡片、600–1023 两列；进度/复习/练习 hub 平板两列、桌面多列；统计宫格桌面扩展，手机横滑。
3. 宽屏侧栏：≥1024 底部 Tab 改左侧栏（提示/note 可并入侧栏）；<1024 保留底栏，main 加 padding-bottom = 底栏高 + safe-area，**底栏不得遮打字页工具栏**。
4. 打字页：平板竖屏也可用——题面上约 40% + 作答下，作答首屏可见；≥1024 左右两栏（题面|作答）。逐词输入格去掉 `min-width:190px` 写死，改 `clamp(48px,18vw,140px)` 一类。
5. hero 不裁：装饰元素不溢出被截（scrollWidth≤clientWidth）。
6. 配图：去掉全部 `file:///C:/` 绝对路径，改相对路径（把用到的 scenes 配图拷到 `out_S5a_r2/assets/` 引用）；手机端配图折成可展开缩略（≤140px）。
7. 图谱：节点内展示该页「手机 390 + 桌面 1440」两档**完整缩略**（不裁半截），关键页再加 iPad 竖/横；`FLOW_MAP_S5a_r2.html` 不写死 3300px 画布，外层 `overflow:auto` 容器 + viewport meta，可随视口缩放。
8. r1 软注一并改：typing_done 的「下一句」→ 回 typing_active；只有课包最后一句完成才进 pack_complete，按钮名改为「完成课包」（或同义，**不得叫「下一句」**）。

## 交付物（全部写在 `out_S5a_r2/`）
1. `FLOW_MAP_S5a_r2.png`：宽 ≥2400；11 节点，每节点含手机+桌面两档完整缩略；关键页 typing_active、typing_done、wordcard_before 另加 iPad 竖 820×1180 / 横 1180×820；按钮连线标按钮名；一角图例 + 规范摘要（含三档断点）。
2. `FLOW_MAP_S5a_r2.html`（同源，响应式容器）；`flow_map.json`：`{"nodes":[{"id","name_zh","thumbs":{"phone","desktop","ipad_portrait","ipad_landscape"}}],"edges":[{"from","to","button"}]}`，路径相对 out_S5a_r2/。
3. 画板：`frames/phone/<id>.png`（宽 390×k，高 ≥844×k，整页完整）、`frames/desktop/<id>.png`（宽 1440×k，高 ≥900×k）、`frames/ipad_portrait|ipad_landscape/<id>.png`（820×1180 / 1180×820 的 k 倍），k∈{1,1.5,2,2.5,3}；由 `mockups/*.html + styles.css` 用本机 headless Chrome 截出。
4. `DESIGN_NOTES_S5a_r2.md`（简体中文：配色、字体、间距、组件、断点、侧栏、网格规则，给 S5b 用）；`STATUS_ECHO_MERGE_S5a_r2.md`（含「Skill 使用表」「问题清单对照」#1–#9 每条改法与证据图、页面清单、跳转边清单、in SHA 复核、待验证）；`EXIT_ECHO_MERGE_S5a_r2.flag`。

### 必须节点 id
home practice typing_active typing_done pack_complete wordcard_before wordcard_after wordbank reading review progress（可再加）。

## Skill（照 r1）
开工第一批工具调用依次读完 `C:\Users\Admin\.codex\skills\ui-ux-pro-max\SKILL.md`、`redesign-existing-projects\SKILL.md`、`canvas-design\SKILL.md` 并按流程用（redesign 以 prev_out_S5a_r1 + 问题清单为审计输入 Scan→Diagnose→Fix）；STATUS 写「Skill 使用表」。

## 冻结 / 禁改
- r1 设计方向（配色/字体/组件/句乐部打字形式/词卡作答前不露答案）保留，只做尺寸适配与上列改动；示例内容只取 in/old_project/content/ 真实数据。
- 只写 `out_S5a_r2/`；`in/`、`in_r2/`、`prev_out_S5a_r1/`、`runner/` 只读；**不得读写 `C:\Users\Admin\Documents\Codex\echo_merge\`**（S4c 在跑）及其它任务目录。
- 不写正式代码、不部署、不 commit/push、不上传、不联网、不装包；不开 S5b；自购资料不读不外传。
- **禁止写 `runner/EXIT_runner_*.flag` 与任何 `RUNNING*.lock`**（那是 runner 的）。

## 硬门（runner 机器门）
1. HEADER 后 25 分钟内三个 SKILL.md 读取记录；首开时三者齐之前写出 out_S5a_r2 任何 png/html → 杀会话 FAIL（满载 reopen 且已有产物例外）。
2. flow_map.json 节点齐、thumbs 文件在且尺寸合规（11 页 phone+desktop；3 关键页另 ipad 两档）；edges ≥15、button 非空、端点有效、无孤立；typing_done→typing_active 有「下一句」，typing_done→pack_complete 按钮不含「下一句」。
3. `out_S5a_r2/` 下 html/css/json/svg/js 无 `file:///` 与 `C:\Users` 绝对路径；styles.css 有 600 与 1024 断点 `@media`、含 `clamp(` 与 `minmax(`；无 `min-width:190px`；FLOW_MAP html 无 `3300px`。
4. DESIGN_NOTES/STATUS 简体中文 UTF-8，含上列关键词；PNG 宽 ≥2400。
5. EXIT 首行 `S5a_r2 PASS`，其后 `evidence=<相对 out_S5a_r2 路径> sha256=<64位>`（至少 FLOW_MAP png/html、flow_map.json、DESIGN_NOTES、STATUS），runner 重算 SHA 且 mtime 晚于会话开始。
6. 会话无 `Codex/echo_merge` 路径；in/、in_r2/、prev_out_S5a_r1/、runner/ SHA 不变。

## 当前一步 / 下一步 / 软注
- 当前：一会话出 r2，约 1.5 小时收尾，先全量粗稿再细修。
- 下一步：浩洋看 r2 → 再定 S5b（本阶段不开）。
- 软注：本机无 Playwright，用 Chrome headless + Python Pillow；要浩洋拍板的写 ask 块后退出，Jarvis 能定的写 STATUS。
