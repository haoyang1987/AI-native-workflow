# BRIEF · ECHO_MERGE S4c「词库主题分类 + 分册/Unit 导航」
> 写于 2026-11-05 10:12 Asia/Shanghai｜Web前端开发岗，依据 TASK.md「2026-11-05 09:59 浩洋反馈 + 拍板」节｜家里 PC Haoyang｜Codex gpt-6-astra max / default（禁 priority/fast）｜新会话不 resume｜hop=1

## 浩洋原话
- 09:54「还有就是，词库是否有跟着资料做主题分类」
- 09:59「S5a r2 补尺寸适配，词库加 12–15 类主题，都按建议」

## 底座（S4b PASS，冻结不改）
- 目录 `C:\Users\Admin\Documents\Codex\echo_merge\`；S4b 交付 zip `box_sync_echo_S4b.zip` sha256 `f36d973199bb71dc77219eb770b2843e334861434de78379a12fd129552ae352`
- `dist/ECHO_MERGE_S4b_v0.1.html`（c8ac6685…）、`dist/ECHO_MERGE_S4_v0.1.html`、`out/s4b_*.json`、`STATUS/EXIT_ECHO_MERGE_S4b.*`、`BRIEF_ECHO_MERGE_S4b.md` **一律不改**（runner 前后核 SHA，见 `runner/FROZEN_SHA_S4c.txt`）
- 诊断：`runner/s4c_in/S4b_wordbank_topic_check.md`（sha256 3f88bd0b…）：6983 词无主题字段；仅 分册×Unit×漫画页；Unit 覆盖 94.1%；无真实 Unit（只有 outline/supplement）410 词
- schema 2.0 只增字段不破；ts-fsrs 既有卡不动；作答前不露释义口径不变

## 本阶段只做（数据 + 导航，不做视觉重设计）
**A 类目表先落盘**：`out/s4c_topics_taxonomy.json` = 12–15 类考研阅读常见题材（如 教育/科技/经济/商业管理/社会/环境/健康医疗/心理/法律政治/文化艺术/历史/日常生活/自然科学…），每类 `id`(英文小写)/`name_zh`/`desc`/`signals`(判定线索)。**先写它，再打标**（runner 查 mtime：类目表早于词表）。
**B 批量打标**：基于 `out/s4b_words.json`，用每词中文释义 + 英文/中文例句做规则/词表/本地统计打标（**不联网、不调外部模型/API、不 pip 装外网包**）；新增 `topics`：数组 1–3 个类目 id，全 6983 词都要有；可加 `topic_basis`（命中线索简述）。输出 `out/s4c_words.json`（id 集合与 s4b 完全一致，s4b 原字段保留不改值）。
**C 抽检 5% 留证**：随机种子写明，抽 ≥350 词（ceil(6983×5%)）逐条人工核看释义+例句，判 ok/fixed，fixed 的改回 s4c_words；`out/s4c_topic_audit.json`（`population`/`sample_size`/`seed`/`items[{id,word,topics_before,topics_after,verdict,note}]`/`accuracy`）+ `out/s4c_topic_audit.md`（中文小结）。
**D 两级导航**：分册（简单基础→基础→必考→2200核心→超纲→补充词）→ Unit/漫画页；每词加 `nav`：数组 `[{book,unit,comic_page}]`；无真实 Unit 的 410 词另加 `{book:"大纲补充",unit:"大纲补充"}`；树写 `out/s4c_nav.json`。
**E 漫画场景名**：补充词漫画 18 页逐页看图/文本层起中文场景名 → `out/s4c_comics.json` 每页 `scene_title`（中文，非空，18 页互不相同），其余字段照 s4b。
**F 新版本页面**：`dist/ECHO_MERGE_S4c_v0.1.html`（可复用 build 脚本另出，**不覆盖 S4b html**）：词库页加 主题筛选 + 分册→Unit/漫画页 导航；外链 0；原件 PDF/xlsx 不进 dist。
**G 计数**：`out/s4c_counts.json`：每类词数、多标签分布、单类最大占比、大纲补充数、Unit 覆盖、抽检准确率。

## 产物 / 门
- 截图（Playwright Chromium，逐张看图）：`shots/s4c_01_topic_filter.png`、`shots/s4c_02_book_unit_nav.png`、`shots/s4c_03_card_no_answer_before.png`
- 单测：`node --test 'tests/**/*.test.mjs'` 全过（新增 `tests/s4c_topics.test.mjs`）；`SHA256SUMS_S4c.txt`
- `STATUS_ECHO_MERGE_S4c.md`（中文 UTF-8）：类目表、各类计数、打标方法、抽检结论、大纲补充数、授权引用 `purchased-personal-use`、事实/假设/待验证、末尾「BRIEF 三栏建议」
- `EXIT_ECHO_MERGE_S4c.flag`：首行严格 `S4c PASS` 或 `S4c FAIL`；其后每行 `evidence=<相对 echo_merge 路径> sha256=<64位>`，至少：类目表、s4c_words、audit json、nav、s4c_comics、counts、S4c html、三张截图、STATUS（写完 STATUS 再算 SHA，之后不改）
- runner 机器门：类目 12–15 且 id 唯一；6983 词都有合法 topics；每类 ≥1 词、单类 ≤60%；抽检 ≥350 且 id 存在；410 词有大纲补充；漫画 18 页 scene_title 中文且不重复；S4b/S4 冻结件 SHA 不变；外链 0；单测过；资料未变；EXIT evidence SHA 重算一致且 mtime 晚于会话开始

## 资料与授权
- 自购 `C:\Users\Admin\Documents\Codex\materials_purchased\` 只读，license `purchased-personal-use`，仅个人自用；不外传、不进 zip、不 push；本阶段一般只需读 s4b 产物，看漫画可读 `dist/s4b/comics/*.webp`

## 禁止
部署 / wrangler / git commit / push / 上传 / 公开 / 发消息；改本 BRIEF；改 S4、S4b 已交付物；改 `inputs/**` 与资料原件；碰 `echo_s5a_design`（S5a r2 在跑）/ AI_BOARD / K2B / `k2b_*`；开 S5b；priority/fast；**写 `runner/EXIT_runner_*.flag` 或任何 `RUNNING*.lock`**（runner 专用）；改 `runner/` 下文件

## 锁 / 停止
- 锁 `RUNNING_S4c.lock`（box+PC，键 state，带 PID+心跳）；有锁且进程活不开第二份；90 分钟无心跳才清锁
- 满载同档每 600s 重试最多 36 轮不降级；约 1.5h/150 调用收尾，没做完写 `S4c FAIL`（注明 PART）+ STATUS

## 当前一步 / 下一步 / 软注
- 当前：S4c 一会话做 A–G
- 下一步：S4c PASS → 报 Jarvis；词库页视觉随 S5b（未开）
- 软注：可多标签；拿不准的词归最贴近的 1 类并在 topic_basis 记「弱」；2025 OCR 不在本阶段
