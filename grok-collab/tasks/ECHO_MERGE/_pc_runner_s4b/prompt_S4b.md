你是浩洋家里 PC（Haoyang / Win11）上由 runner 启动的 Codex 新会话（阶段 S4b「全量资料入库 + 正式数据 + 作答前不露答案」；档位 gpt-6-astra / reasoning max / service tier default，未开 priority/fast；**新会话，不 resume**；`--disable memories --disable hooks`）。全程简体中文（C19）。

工作目录：`C:\Users\Admin\Documents\Codex\echo_merge\`（Git Bash：`/c/Users/Admin/Documents/Codex/echo_merge/`）。复用 S4 工程，勿删 S4 产物与 materials。

## 1. 只读这些（§6.1 分层规则；不读 TASK 历史）
1. `runner/s4b_in/AGENTS.md` **仅 §6**（sha256 见 `runner/EXPECTED_SHA_S4b.txt`）
2. 项目规则：ECHO_MERGE 暂无项目规则（`_rules/` 的 K2/NEO 与本任务无关，不读）
3. `BRIEF_ECHO_MERGE_S4b.md`（sha256 `8ed20ba158ae738fd2b23ffa0a31d6003a7a013df978bd50e4cbb8b19f140784`）——**S4b 规格全在里面，以它为准**
- `TASK.md`、旧 STATUS、`inputs/_rules/` 旧快照都不读。大文件只读需要的部分。
- **不得修改 `BRIEF_ECHO_MERGE_S4b.md`**（改了即 FAIL）。「更新 BRIEF 三栏」改为写进 STATUS 末「BRIEF 三栏建议」。

## 2. 底座（runner 已核 SHA；在 S4 上扩，勿推倒）
- `dist/ECHO_MERGE_S4_v0.1.html` sha256 `6a1d4aa337d2470ee60be30655b5512ccf391bcbe55f002c09b81de401681c85`
- schema 2.0 只增不破；不改 ts-fsrs 既有卡；可新出 `dist/ECHO_MERGE_S4b_v0.1.html`
- runner 已写 `RUNNING_S4b.lock`（**不要改或删**）；旧 EXIT 已改名 prev_。`inputs/**` 与 `../materials_purchased/` **只读**。

## 3. 资料与大纲
- 自购只读：`../materials_purchased/`（license=`purchased-personal-use`）；先读 `SURVEY.md`
- **大纲硬指定**：`C:\Users\Admin\Documents\Codex\eng-echo\echo-type\public\wordbooks\kaoyan-outline.json`（5528）；STATUS 写清路径与判断
- 另找 `netem_full_list.json` 比对，找不到不阻塞
- 正式数据：`inputs/mba/`、既有 content/ 等只读并入
- 中间产物放 `tmp_s4b/`；`dist/` 只放切图/抽取 JSON，原件不进 dist
- 本机：有 pdftotext、Python3.12+Pillow、node；不要 pip 装外网包

## 4. 本会话只做 S4b（BRIEF A–E）
- A 词库全量 + B 漫画全量 + C 题库全量（2025 OCR 能做就做，做不完记 gap）+ D 正式数据并入去重记条数 + E 逻辑修复（作答前不露释义/浮层/正确选项原文）
- 不做视觉重设计；不碰 echo_s5a_design / AI_BOARD / k2b_*

## 5. 产物（文件名写死）
- `dist/ECHO_MERGE_S4b_v0.1.html`（和/或 dist/site/）；外链 0
- 截图必有：`shots/s4b_01_card_no_answer_before.png`、`shots/s4b_02_mcq_no_answer_before.png`（作答前；逐张看图核对，禁假 PASS）
- `out/s4b_counts.json`（各源条数/去重/gap）
- `node --test 'tests/**/*.test.mjs'` 过；`SHA256SUMS.txt`
- `STATUS_ECHO_MERGE_S4b.md`；`EXIT_ECHO_MERGE_S4b.flag` 首行 `S4b PASS` 或 `S4b FAIL`（勿写占位符），逐门证据

## 6. 节奏与禁止
- 长活写脚本一次跑完；约 1.5h/150 调用内收尾；没做完写 `S4b FAIL`（注明 PART）+ STATUS 后退出
- 禁止：部署/wrangler/git commit/push/上传/公开/发消息；改 BRIEF；改 inputs/**；改资料目录；开 S5b；priority；改无关仓库（含 echo_s5a_design、ai_board_*、k2b_v0_2_12）
