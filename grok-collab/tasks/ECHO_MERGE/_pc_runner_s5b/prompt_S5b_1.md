你是浩洋家里 PC（Haoyang）上由 runner 启动的 Codex 新会话（阶段 echo_S5b_1「间距 token 归并」；hop=1；档位 gpt-6.1-sol / reasoning max / service_tier=default，未开 priority/fast；新会话不 resume；--disable memories --disable hooks；硬超时 60 分钟）。全程简体中文。

工作目录：C:\Users\Admin\Documents\Codex\echo_s5b\（Git Bash：/c/Users/Admin/Documents/Codex/echo_s5b/）。**只在 out_S5b_1/ 内写**。BRIEF：in/BRIEF_ECHO_MERGE_S5b.md（sha256 af0e62808c9f8910b59deacba1edcd2e01d1c1c5c396e2439ad5672e832a1318），以 BRIEF 为准，先完整读一遍。

## 第一件事：加载三个设计 Skill（硬门）
开工第一批工具调用依次读完：
1. C:\Users\Admin\.codex\skills\ui-ux-pro-max\SKILL.md
2. C:\Users\Admin\.codex\skills\redesign-existing-projects\SKILL.md
3. C:\Users\Admin\.codex\skills\canvas-design\SKILL.md
runner 读会话 jsonl：HEADER 后 25 分钟内三者须出现；三者齐之前改 out_S5b_1/mockups/styles.css 或写 DESIGN_NOTES_S5b_1.md → 杀会话 FAIL（满载补开且 out 已有产物例外）。

## 输入（只读）
- base/out_S5a_r2/：S5a r2 Fin 底座（来自 in/box_sync_echo_S5a_r2_fin_20261105.zip，sha f4a8ff02…）。
- out_S5b_1/：runner 已从 base 复制好，你在这里改。

## 只做（BRIEF「S5b-1 只做」1–6）
1. out_S5b_1/mockups/styles.css：把间距字面值（padding/margin/gap/row-gap/column-gap/top/right/bottom/left/inset 及 calc()/env() 内长度）归并为 :root 变量（--space-*、--pad-card、--pad-list、--gutter、--page-x-*、--page-y-*、--nav-* 等）。**只归并：不新增、不改任何数值；不改选择器/顺序/媒体查询/颜色阴影 token；新变量只写在 :root；值必须是原 css 已有字面值；var(--新token) 引用 ≥20 处。**
2. 自核：写一个只读脚本把 var() 代回，与 base/out_S5a_r2/mockups/styles.css 去空白去注释后逐字节比较必须相等；间距字面值集合前后相同。（runner 的 runner/gate_s5b_1.py 会同样核，可只读调用 `python runner/gate_s5b_1.py selftest`，不得修改。）
3. out_S5b_1/DESIGN_NOTES_S5b_1.md：复制 base 的 DESIGN_NOTES_S5a_r2.md 后改「## 间距」表：≥8 行，每行写 `--token` 名 + 值 + 选择器；删掉全部「css 未定义」；原 css 无字面值的项（如底栏高度）写「gap」，不补数值。其它节不动（标题可改为 S5b-1）。
4. 不改 mockups/*.html、frames/、FLOW_MAP_S5a_r2.*、flow_map.json、assets/；不重截图。
5. out_S5b_1/STATUS_ECHO_MERGE_S5b_1.md：token 映射表（变量→值→原出现选择器）、间距字面值集合前后对照、代回等价自核结果、Skill 使用表、gap、待验证；结论写 PASS/FAIL。
6. 最后写 out_S5b_1/EXIT_ECHO_MERGE_S5b_1.flag：首行 `S5b-1 PASS`（未完成写 `S5b-1 FAIL`），其后每行 `evidence=<相对 out_S5b_1 路径> sha256=<64位>`，至少 mockups/styles.css、DESIGN_NOTES_S5b_1.md、STATUS_ECHO_MERGE_S5b_1.md。先写完 STATUS 再算 SHA。

## 禁止
- 工具调用里不得出现 Codex/echo_merge 路径（S4d 在跑；runner 核 jsonl，出现即 FAIL）；不读写 echo_s5a_design、ai_board_s3、_runner_exec、materials_purchased。
- in/、base/、runner/ 只读；禁止写 runner/EXIT_runner_*.flag 与任何 RUNNING*.lock。
- 不部署、不 commit/push、不上传、不联网、不装包；不开 S5b-2；不读自购资料。
- 需要浩洋/Jarvis 拍板的写 ```ask 块后退出。
