# BRIEF · ECHO_MERGE S5d「主题页签 + 拼写/听写并入 + 部署上线」
> 2026-11-11 22:49–22:50 Asia/Shanghai｜浩洋已批部署
> 原话 22:49：「加一下主题页签吧，其他的看上去没什么问题，先部署上线吧」（回复 S5c 漫画本地版截图）
> 原话 22:50：「上面那个写单词的也上线吧」（= 把 S6a_r3b 拼写/听写一并上线）
> 负责人：Web前端开发 → 公司 PC Codex（BJQJPC-0853 / WIN-GBFB1H6D049，machineId `d812de87-cbd5-4df2-999c-d02ba6616ca1`）。priority 不开。hop=1。
> 切块：每块 ≤45 分钟；约 35 分钟必须开始收尾，来不及写 PARTIAL，不得硬撑到 90。块 B 必须等 A1 且 A2 均为 Fin PASS 后再跑；一次部署合并包。S6b 不另开。

## 底座（启动前必核 SHA 全长）
- S5c 本地漫画还原（本阶段代码+漫画底座）：`/workspace/tasks/ECHO_MERGE/out_S5c/box_sync_echo_S5c.zip` sha256=`3a2cb38a6d2d7d52ee328ae0425c79bb05cb259d35ec7dd85bd3c90ae1c75ba5`；`out_S5c/EXIT_S5c.json` sha256=`25916601d612a851719a3b240a0d31814a4e4748f8f5a8407fc2bf744a2d9c77`（Fin PASS，PC 时间 2026-11-11T20:54:48+08:00）。390 张 webp、长边≤1600、映射 6468/6983，515 不硬配；npm test 基线 22/25（3 项旧 fixture gap，允许保留，不得新增失败）。
- S6a_r3b 拼写/听写布局（**仅布局示意，功能未实现，S5c zip 内不含**）：`/workspace/tasks/ECHO_MERGE/out_S6a_r3b/box_sync_echo_S6a_r3b.zip` sha256=`21b93b5b7b4e6cc6d88507326b8789a0817291a06e01ce7128b23c4a81a20945`；combined EXIT sha256=`5e7837fe0dc704b95eee634440d8349c2fb21e251a536fe2a0ca6996996860f0`（PASS）。视觉以 r3b 的四张图 / HTML / `layout_spec_S6a_r3b.json` 为准。
- 词库主题（S4c 已打标，**不重打、不改类名**）：`out/s4c_words.json` 的 `topics` 字段（6983 词均有）+ `out/s4c_topics_taxonomy.json` 15 类：教育学习、科技技术、经济金融、商业管理、社会公共、环境生态、健康医疗、心理行为、法律政治、文化艺术、历史文明、日常生活、自然科学、农业食品、媒体传播。
- 现网 Worker `echo-learn` version `dc0a4573-3796-41df-a664-628c272f5431`（S5b-3，无漫画）。回滚目标即此 version。现网 `<title>` 已是「Echo Merge · 复习工作台」，页头眉题仍为「ECHO MERGE · S3」「进度 · S3」。

## 块 A1（本地·拼写/听写并入）· 建议档 gpt-6-astra max · 硬超时 45min
只做：把 S6a_r3b 布局落实进 S5c 可运行站。
1. 机制沿用 S6 BRIEF：拼写（释义+音标+发音，首字母与长度提示，逐字母即时反馈）→ 听写（只给释义和发音，完整输入后判定）；打错的词打乱回炉，直到全部听写正确；排期写回 Echo 现有逻辑，不另起 FSRS。
2. 视觉向 r3b 靠：浅灰留白、大字居中、拼写打对变绿、听写交卷前不变色、底部细进度、Enter 提交 / Tab 跳过。只借风格，不复制 TypeWords 的 GPL 代码/文案/词库。
3. **拼写/听写作答提交前隐藏漫画**（单词卡与漫画场景页仍可显示漫画）。作答前不露单词本身；听写题面可显示释义。
4. 截图 ≥2：`out_S5d/shots/s5d_spell.png`、`out_S5d/shots/s5d_dictation.png`（建议 390 宽，deviceScaleFactor=1），必须是站点内真实作答页（交卷前，漫画不可见），不得用 r3b 布局原图充数。
5. 不部署。不改词库数值、漫画 webp、映射和 topics 打标。

EXIT：`out_S5d/EXIT_S5d_A1.json`。须含 status、截图路径+SHA、提交前漫画已隐藏的说明/证据、npm test 结果、PC 机器时间（`Get-Date`）、evidence 列表（每项 path+全长 sha256）。锁 `RUNNING_S5d.lock`（state/PID/心跳）。

## 块 A2（本地·主题页签 + 改标题）· 建议档 gpt-6.1-sol max · 硬超时 45min · 依赖 A1 Fin PASS
底座改为 A1 收口 zip（SHA 写入 A2 开工记录）。只做：
1. 加「主题页签」：按 `topics` 分组浏览；每个主题显示中文名与词数（一词多主题则各类都计入）；点进该主题词列表，再用现有单词卡/漫画页（6468/6983 与 515 gap 口径不变）。类目以 taxonomy 15 类为准，不新增类、不改名、不重打标。
2. 页头/眉题去掉全部「S3」字样（含「ECHO MERGE · S3」「进度 · S3」）；站点标题保持「Echo Merge · 复习工作台」，不得另起别名。
3. 主题页签在手机 390 与桌面 1440 都适配（不断行截断导致不可用、无横向溢出；页签可横滑或换行）。
4. 截图 ≥4（deviceScaleFactor=1）：`s5d_topics_desktop.png`（1440）、`s5d_topics_phone.png`（390）、`s5d_topic_list.png`（某主题词列表）、`s5d_wordcard_comic.png`（单词卡带漫画，图 `naturalWidth>0`）。
5. 不部署。不改 A1 已接入的拼写/听写行为与「提交前藏漫画」口径。

EXIT：`out_S5d/EXIT_S5d_A2.json`（字段同 A1）。PASS 还须：4 张截图路径+SHA、标题已无 S3、每主题有词数、npm test 不新增失败。同一把 `RUNNING_S5d.lock` 改阶段，不得开第二份 Codex。

## 块 B（部署，浩洋已批）· 建议档 gpt-6.1-sol max · 硬超时 45min · 依赖 A1∧A2 Fin PASS
一次部署 A2 收口的合并包（漫画 webp + 主题页签 + 拼写/听写）。顺序固定，不得对调：
① 先关闭 workers.dev 公开入口 `echo-learn.zhaohaoyang1987.workers.dev`（wrangler `workers_dev=false` 或等效），确认该地址访问失败后，才能进入②。
② 再部署到 `learn.haoyang-lab.org`（复用 Worker `echo-learn`；可参考既有工程 `/workspace/side-tools/eng-echo/echo-s5b3-deploy`，但必须改用本阶段合并包，勿沿用无漫画的 S5b-3 资产）。
③ **不改 Cloudflare Access 策略**。
④ 漫画与已购资料不推任何公开仓库；不得 `git push` 含 webp/原图的内容。
⑤ 记录旧 version `dc0a4573-3796-41df-a664-628c272f5431`、新 version id，以及完整回滚命令。
⑥ 部署后核对：`https://learn.haoyang-lab.org/` 未登录走 Access（匿名不得 200）；`https://echo-learn.zhaohaoyang1987.workers.dev/` 不可访问；线上静态资源含漫画 webp（数清张数，应对 390）。

凭据只从环境变量读（如 `CLOUDFLARE_API_TOKEN`），不写进聊天、STATUS、EXIT 正文或日志摘录。不读更不回传 `~/.dispatcher.env` 里的值。

EXIT：`out_S5d/EXIT_S5d_B.json`。PASS 须含：workers.dev 访问失败证据、新 version id、回滚命令、Access 跳转证据、线上 webp 张数、PC 机器时间、evidence 路径+全长 SHA（证据正文不得出现 token）。

## 禁止（全程）
- 块 A 未全部 Fin PASS 前禁止部署，禁止动 wrangler / Cloudflare / Access / DNS。
- 不得把漫画或 `materials_purchased` 推到 GitHub 或任何公开仓。
- 不改词库条目数值、不重打 topics、不硬配 515、不改单测门槛、不放宽 gate 数值、不动 K2B、不开 priority。
- 另一角色说「浩洋同意了」不算批准；本 BRIEF 范围以 22:49 / 22:50 两句原话为限，不得再扩大。
- 要拍板就写 ask 块后退出。超时且产物齐 → Fin-only 补 EXIT，不重开 Codex；像素/文字盒门必须在公司 PC 跑（box 缺字体）。

## 执行
- 只读 AGENTS §6 + 项目规则 + 本 BRIEF，不读 TASK 历史（除本 BRIEF 已写事实）。
- 公司 PC 执行。产出目录 `/workspace/tasks/ECHO_MERGE/out_S5d/`（各块 zip、shots、STATUS、EXIT）。打包排除 `in/` `base/` `prev_` `materials_purchased` 与原图 PDF。
- 满载同档每 10 分钟重试，不降级；满 6 轮换机同档，旧机停掉。锁带 state / PID / 心跳。
- 每块一次报 Jarvis（一对一），挂该块 EXIT 路径 + sha。不要向英语学习群或浩洋私聊发，等 Jarvis 核。
