# BRIEF · ECHO_MERGE S5d A2 r2（只补缺口）
> 2026-11-12 01:26 Asia/Shanghai｜Jarvis 拍：A2 r1 硬超时，产物不齐，**不开 Fin-only**，立刻开 r2 只补缺口。
> 原 A2 口径仍以 `BRIEF_S5d_TOPICS_DEPLOY.md` sha256=`cd4fe06beb083a9787c60d6c77cb3268e0b41c89df57753b84c5b4479e9d0123` 为准，本文件只写 r2 增量。
> 负责人：Web前端开发 → 公司 PC Codex（BJQJPC-0853）。档位 gpt-6.1-sol max，priority 不开。硬超时 45 分钟；约 35 分钟必须开始收尾，来不及写 PARTIAL。不部署、不开块 B。

## 已核事实（勿再探、勿重做已完成的源码）
- r1 runner EXIT FAIL：`/workspace/tasks/ECHO_MERGE/out_S5d/EXIT_runner_echo_S5d_A2.flag` sha256=`d80f6383f0859e3f972d4f47c66a5af5486c86d2e449ecae79d498ffbefdee5d`；session `01a1cb6c-a6f2-7352-aed8-b1f4f64787e3`；01:09:17 被 45 分钟硬超时杀掉；GATE_WHY=`missing_exit_json`。
- 残包 `/workspace/tasks/ECHO_MERGE/out_S5d/box_sync_echo_S5d_A2.zip` sha256=`1b62accf254f643660b8fb328805f0a3b516fedaffe44f69fb640bc2bc9a945a`（46258673 字节）。
- **缺**：`out_S5d/EXIT_S5d_A2.json`、`STATUS_ECHO_MERGE_S5d_A2.md`、四张 A2 截图；`dist/site` 仍是 A1（23:26），`dist/site/views/render.mjs` 仍有「ECHO MERGE · S3」；`scripts/build_s5c.mjs` 未改（与 A1 相同 sha256=`bd060cab01af874322f268458886847af5754b31e3bf85673dda4aa52289e303`），最后一次 apply_patch 失败后被杀。
- **已改、可沿用**（不要重写，除非对照 BRIEF 发现功能缺口）：
  - `work/out_S5b_3/src/app/app.mjs` sha256=`6aa7c37069580676d472d4570f7b3c5fefdad16de1b96f6bf7c29cb76a3ac636`（已 load 主题词/taxonomy，已接 `#topic`）
  - `work/out_S5b_3/src/app/styles.css` sha256=`85602c2bea67dbaffa75490d4f57853ecfea4d53d6f3a2ae2d05a636af5124c5`（已加 `.topic-tabs` 等，含 520px 两列）
  - `work/out_S5b_3/src/app/views/render.mjs` sha256=`6554b58c0f3153c9299e2de1e089cee231e6bbf54f1de338069d86b6da47f753`（页头「ECHO MERGE」、进度去掉「S3」，已有 `renderTopicList` / `renderTopicTabs`）
- A1 未被覆盖，必须保持：EXIT_S5d_A1.json 磁盘 sha256=`c0222b87ac9bfff2931c07953faad02b1c923bc65256c980cf179304e225fe62`；STATUS sha256=`7a04219eff2dbb2ac9df7e226b6f801d4891f70f4c7971eaaa2e4f571b05d33c`；A1 zip sha256=`186efab85d714e49d7365257c6853fb61140115293d1d80fc63a5a127c5e3d76`；`shots/s5d_spell.png` / `s5d_dictation.png` 勿改。
- r1 收尾时 `work\comics_webp` 为空。同步 zip 本来就不打 webp，不能据此认为漫画已丢光；但开工必须先核工作树里是否还有 390 张 webp，没有就从 S5c 补回。

## 底座与开工顺序
工程目录建议新开 `C:\Users\Administrator\echo_s5d_a2_r2`，不要在已空漫画的 r1 树上直接继续。
1. 先解 A1 收口 zip `186efab8…` 做代码底座，再覆盖上述三份 r1 源码（按 SHA 核对后再覆盖）。
2. 立刻清点漫画：目标 390 张 webp（S5c zip sha256=`3a2cb38a6d2d7d52ee328ae0425c79bb05cb259d35ec7dd85bd3c90ae1c75ba5`）。若 A1 工作树或 S5c 解包里已有且张数对，直接用，禁止整包重切重压。没有才从 S5c 拷入。截图前 `naturalWidth>0` 必须能成立。
3. 只补这几项：把 `build_s5c.mjs` 补到能把主题词与 taxonomy 打进 dist（r1 已改运行时 load，但未改构建，打包站点会缺数据）；重建 `dist/site`；出 4 张截图；写 STATUS + EXIT。不要重做主题页签 UI，不要重做 A1 拼写/听写。
4. 词库 `out/s4c_words.json` 的 `topics` 与 `out/s4c_topics_taxonomy.json` 15 类不重打、不改名。npm 基线 22/25，3 项旧 fixture gap 允许保留，不得新增失败。

## 验收（EXIT 机器门）
- `out_S5d/EXIT_S5d_A2.json`（不要覆盖 A1 的 EXIT/STATUS/zip/shots）。须含 4 张截图路径+全长 SHA、标题已无「S3」（页头「ECHO MERGE · S3」「进度 · S3」都去掉；站点 `<title>` 仍是「Echo Merge · 复习工作台」）、每主题有词数、提交前藏漫画口径未改、npm 不新增失败、PC `Get-Date`、evidence 每项 path+全长 sha256。
- 截图 deviceScaleFactor=1：`s5d_topics_desktop.png`（1440）、`s5d_topics_phone.png`（390）、`s5d_topic_list.png`（某主题词列表）、`s5d_wordcard_comic.png`（单词卡带漫画，图 `naturalWidth>0`）。
- STATUS 简体中文，首行「结论：PASS」或「结论：FAIL」。
- 锁仍用 `RUNNING_S5d.lock`（可 bak 后重开），同一时刻只开一份 Codex。

## 禁止
- 不 Fin-only（本轮产物不齐）。除非 r2 在超时前已把 dist、4 张图、npm、隐藏漫画证据全部写齐，才允许按原 BRIEF 补 EXIT，否则报 Jarvis 再判。
- 不部署，不动 wrangler / Cloudflare / Access / DNS，不开块 B。
- 不改 A1 拼写/听写行为与「交卷前藏漫画」；不改词库数值、webp 内容、映射和 topics 打标；不放宽 gate 数值；不开 priority。
- 若给 A2 加测量脚本，禁止把 JS 反斜杠塞进 Python `re.sub` 的替换串（A1 已踩过，测量失败不硬改 A1 gate）。
- 不要向英语学习群或浩洋发中间过程；一次报 Jarvis（本块 EXIT 路径+sha）。

## 当前一步 / 下一步
- 当前：公司 PC 开 r2，只补构建/出包/截图/EXIT。
- 下一步：EXIT 拷回 `/workspace/tasks/ECHO_MERGE/out_S5d/` 后报 Jarvis。A1∧A2 都 Fin PASS 之后才开块 B。
