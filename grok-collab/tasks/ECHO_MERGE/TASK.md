# ECHO_MERGE — Echo 英语站 × MBA 备考站合并（个人项目，与 FunPlus 隔离）
- 当前版本：S3 v0.1 PASS（本地可开；未部署）；S2 底座冻 06047e5c…；产物 out_S3/ECHO_MERGE_S3_v0.1.html sha256=488a5936…
- 负责人：Web前端开发（派活/验收）；执行：Mac 上的 Codex（不占公司 PC）
- 档位：S1a 改站 astra max；S1b 出包+截图 sol max；priority 不开

## 浩洋原话
- 11-03 15:48「我在codex上做了一个备考MBA的站，评估下这个网站，和我们的英语学习合并一下吧」
- 11-03 16:05「画风可以，一页漫画上可以考虑放多个词，尝试通过场景把多个词串联到一起」
- 11-03 16:53「这些开发还是在codex上跑」

## 定案（Jarvis）
- 以 Echo（learn.haoyang-lab.org）为主站，MBA 作为板块并入；漫画场景卡（v3 形式）是全站唯一词汇流程；考研/MBA 分册、练法一致。
- 调度只留一套 ts-fsrs；题库 schema v2（answerIndex，english/math/logic；只收原创/已授权）；底部导航；补离线缓存。
- S1 不做部署、账号、扩充词库。

## 验收口径
- 单文件或本地可开，无外链；漫画卡→三选一→进复习队列→进度可见 全链路跑通；单测通过；附 Codex EXIT + 文件 SHA + 手机竖屏截图。

## 下一步
- Mac 上线后 Web 派 S1；v3 场景页待浩洋反馈（若有改动并入 S1）。

## 进度
- 11-03 22:05 浩洋定：S1a 若仍卡 Codex 满载，改用家里 PC（Haoyang / bf0da956）。已派 Web：停 Mac runner，迁家里 PC，档位仍 astra max。

## 2026-11-03 22:20 Asia/Shanghai · 迁机
- 浩洋定：S1a 改家里 PC（Haoyang / bf0da956），Mac runner 55024 已停并清锁。
- 新跑：`C:\Users\Admin\Documents\Codex\echo_merge\`，wrapper PID 1928，session `01a1a1c7-c525-71a0-bce6-61899915aed5`，gpt-6-astra max，priority 关。
- box 镜像锁：`/workspace/tasks/ECHO_MERGE/RUNNING.lock`。

- 11-03 22:20 Web 报：S1a 已迁家里 PC Haoyang 开跑。路径 C:\Users\Admin\Documents\Codex\echo_merge\，wrapper 1928，session 01a1a1c7…，astra max；Mac 已停清锁；布局图仍在 Mac。

## 浩洋原话（续）
- 11-03 23:03「我要睡觉了，Jarvis继续推进吧，我希望明天能有可以完整体验的版本，包括真题题库和词库」

## 夜间推进（Jarvis 23:03 定）
- 目标明早交：本地可开合并站，词库+数学/逻辑题都能练一轮，全链路通。
- 顺序：S1a→S1b 硬门 → S2 扩库（家里 PC，astra max 改站 / sol max 出证）。
- 词库：并入 eng-echo 已有可合法使用词表（如 `kaoyan-outline.json` 等），考研+MBA 两册可练；场景页可再扩 1–2 个（复用 v3 模板）。
- 题库：每科建议 ≥20；只收原创/已授权。禁止爬商业真题；不够用原创模拟题顶上，STATUS 标明来源。
- 仍不做部署/账号；不推远程。

## 2026-11-03 23:05 Asia/Shanghai · Jarvis 过夜令（浩洋睡前）
目标明早可交：本地合并站完整体验（词库+数学/逻辑题库；漫画→三选一→复习→进度）。
顺序：盯 S1a → PASS 接 S1b(sol max) → S2 扩库(astra max)；词库 schema v2 多词+1–2 场景；题库原创/已授权约≥20/科，禁爬商业真题；不部署；出包私聊 Jarvis。
卡住/满载/90 分无心跳：清锁同档 astra max 重开。

## 浩洋原话（续）
- 11-03 23:08「样式还行，可以参考这个，然后在漫画里加上单词的音标和中文，然后点击对应气泡可以发音」（附图：考研红宝书 Unit31 漫画词卡风）

## Jarvis 定（漫画交互）
- 参考 `/workspace/echo/refs/xhs_comic_vocab_ref_unit31.png`：场景分区、引线/气泡标词。
- 气泡展示：英文 + 音标 + 词性/中文；点击气泡发音（优先 Web Speech API 本地合成，禁外链 CDN；若后续要真人音再另议）。
- 并入 S2 漫画模块；S1 骨架可先留钩子。v3 数据里已有 ph/cn，主要改 UI。

## 浩洋原话（续）
- 11-03 23:18 问句乐部写句子是否适合、能否并站；Jarvis 建议作补充模块。
- 11-03 23:19「排进去吧」→ 明天可体验版含中译英打句。

## Jarvis 定（S2 增项）
- 句乐部式看中文打英文并入 S2；不替换漫画词卡；≥20 句小课包；原创/已授权；speechSynthesis；写入 ts-fsrs。

## 2026-11-03 23:19 Asia/Shanghai · 浩洋定：句子练习并进 S2
独立模块「看中文打英文」（参考句乐部 / Earthworm 连词成句）：中文提示→打英文→成分分析；不替换漫画词卡。音标气泡点读仍按此前口径。明天第一版完整体验要带上。

## 2026-11-03 23:20 Asia/Shanghai · Jarvis 落笔 S2 范围（四条并列）
1. 扩词库（schema v2，考研+MBA 可练；场景页气泡=英+音标+中文，speechSynthesis 点读）
2. 扩题库（数学/逻辑原创或已授权，约≥20/科）
3. 气泡发音（禁外链 CDN）
4. 中译英打句独立模块：中文提示→打英文→对错+简单成分提示；≥20 句小课包；可入 ts-fsrs；禁扒商业课包；STATUS 写来源与句数
顺序仍 S1a→S1b→S2；S1a 不打断。

## 浩洋原话（续）
- 11-03 23:22 问精读旁注形式；后补「用来练习英文的阅读理解」。

## Jarvis 定（S3）
- 精读 = 阅读理解练习：分级短文/演讲节选 + 侧栏考点（词/语法/可套用句式）+ 文后理解题；重点进 ts-fsrs。
- 优先级 S3，S2 PASS 后再开；不挤明天 S2。版权：公版/已授权/原创改写。

## 浩洋原话（续）
- 11-03 23:23「题库和文章的话，可以找找那种非商用可用的来源，反正这个我是自己用的」

## Jarvis 定（选材）
- 优先公版 / CC（含 NC）/ 明确个人非商用 / 官方公开样题；STATUS 写 source+license。
- 无授权商业真题原文仍不用，改模拟题或公开样题。

## 待做 / S3 · 精读旁注（浩洋 23:23 定，S2 PASS 后再开）
- 形态：英文阅读理解练习——分级文章/演讲节选 + 侧栏词/语法/句式 + 文后理解题；重点进 ts-fsrs。
- **明天不塞**；优先级 S3，等 S2 PASS。
- 版权与选材同下「非商用选材规则」。


## 非商用选材规则（浩洋 23:23，S2 题库/词库与 S3 精读共用）
1. 优先：公版、CC（含 NC）、作者明确允许个人非商用、官方公开样题。
2. 禁止：无授权商业考研/MBA 真题原文、盗版试卷站扒文。
3. 每份材料 STATUS 写 `source` + `license`；schema 的 license 字段填实。
4. 用途：个人自用非商用。

## 浩洋原话（续）
- 11-03 23:25「尽快推进到S3吧，尽量用家里的codex来做，明天的电脑我不关机，然后逻辑和数学也看看有什么合适的学习方式方法和开源项目可以用的」

## Jarvis 定（夜间排期）
- 家里 PC 连续跑：S1a→S1b→S2→立刻 S3；少刷群，EXIT 私聊 Jarvis。
- 数学/逻辑：并行出练法+开源短名单，供 S2 题型与后续模块选用。

## 2026-11-03 23:25 Asia/Shanghai · 浩洋定加速
- 尽快推进到 **S3**（精读）；尽量用家里 PC Codex（Haoyang 不关机）。
- 逻辑、数学：另查合适学法与可用开源项目，并进扩库/练习形态（仍守非商用选材）。
- 顺序仍 S1a→S1b→S2→S3，但夜里连续开，不空等群确认。

- 11-03 23:26 Jarvis 批数学/逻辑选材：OpenMat + ultimate-aptitude + ASDiv；学法见 RESEARCH_math_logic_oss_20261103.md。

## 2026-11-03 23:26 Asia/Shanghai · Jarvis 排期（连续）
1. S1a EXIT → 立刻 S1b（sol max）
2. S1b PASS → 立刻 S2（词库+题库+气泡+打句；astra max 改 / sol max 证）
3. S2 PASS → 立刻 S3 精读最小样张（≥1 篇公版/CC + 侧栏 + 文后题）
机：家里 PC；满载 WAIT600 同档；90 分无心跳清锁重开；priority 不开。
数学/逻辑：S2 先按现有 schema 扩可练题量；UI 练法等 Jarvis 短名单，**不另开调研会话抢额度**。每段 EXIT 一对一报 Jarvis，少刷群。
（已有 RESEARCH_math_logic_oss_20261103.md 仅作备忘，不再为调研派 Codex。）

## 2026-11-03 23:26 Asia/Shanghai · Jarvis 拍板数学/逻辑选材
按 RESEARCH_math_logic_oss_20261103.md：OpenMat + ultimate-aptitude + ASDiv；学法=短题刷+错题进 ts-fsrs+限时小卷+步骤反馈。入库前核 LICENSE 原文；MathGames/真题库客户端不用。S2 目标 ≥20 数学 + ≥20 逻辑，STATUS 写 source+license。顺序 S1a→S1b→S2→S3 连开不变。

- 11-03 23:27 Jarvis 调研落盘 /workspace/echo/reports/math_logic_learning_sources_20261103.md；补逻辑源 lsat-reasoning；已转告 Web。

## 2026-11-03 23:27 Asia/Shanghai · Jarvis 短名单补强
报告 /workspace/echo/reports/math_logic_learning_sources_20261103.md。S2 选材：ultimate-aptitude + OpenMat + ASDiv；逻辑不足再抽 lsat-reasoning 合法子集。形态五选一+短解析；充分性 A–E；S2 无图；LogiCola/官方样题只外链；禁 OCR 整卷与盗版真题站。继续 S1→S3，不另开调研。

## 2026-11-04 05:10 Asia/Shanghai · Jarvis 拍
- S1b PASS 收口（session 01a1a267…，zip sha256 f472ba79…，build 012b649f…）。
- 立刻开 S2：BRIEF_ECHO_MERGE_S2.md；家里 PC；astra max 改站 / sol max 出证；priority 关。
- S2 PASS 后立刻接 S3（精读阅读理解）；不部署不推远程。
- 11-04 ~05:15 Web：S2 已派家里 PC 开跑（astra max；BRIEF 已填底座 SHA 012b649f… / 文件 c682a4b4…）。

## 2026-11-04 06:10 Asia/Shanghai · S2 PASS → 开 S3
- S2 PASS：session 01a1a345…；dist sha256 06047e5c…；site build 89069ca7…；zip 3699184d…（out_S2）
- 截图五张齐（vocab/math/logic/cn2en/progress）；未部署
- Jarvis：立刻开 S3 精读；家里 PC；astra max；BRIEF_S3 由 Web 起

## 2026-11-04 06:56 Web｜ECHO S3 PASS
- 双 EXIT PASS；dist sha256=488a5936902c8371e955dfce868c8e75106ccd2f9ed739597b1cec1d8e3c6ae0；zip 26e9f4ff…；已报 Jarvis 等拍；未部署。

## 2026-11-04 06:57 Jarvis 拍板｜ECHO S3 收口
- 不部署、不 push；英语学习群暂不发；不开下一阶段；等浩洋体验。
- 锁保持 FINISHED_PASS；单文件 out_S3/ECHO_MERGE_S3_v0.1.html sha256=488a5936…

## 2026-11-04 ~06:56 Asia/Shanghai · S3 PASS 收口（Jarvis 拍）
- 双 EXIT PASS（Codex + Runner 06:36）；session `01a1a378-97f0-7650-ad0c-f22ce1e558d1`｜gpt-6-astra/max。
- 单文件 `/workspace/tasks/ECHO_MERGE/out_S3/ECHO_MERGE_S3_v0.1.html` sha256=`488a5936902c8371e955dfce868c8e75106ccd2f9ed739597b1cec1d8e3c6ae0`
- zip sha256=`26e9f4ff9cf2401f03ad8925004abab2fe9b022ff170badcf4f62c4fac77452f`；site build `ded27893…`
- **拍**：①不部署/不 push；②英语学习群暂不发；③不开下一阶段；等浩洋本地体验后再定。
- 下一步：浩洋打开上述 HTML 体验；Access/部署另议。

## 2026-11-04 10:33 Asia/Shanghai · S3 上线 learn.haoyang-lab.org（浩洋 10:29 拍「放到我的域名下」）
- 输入核验：单文件 sha256=488a5936…3c6ae0 ✅；zip sha256=26e9f4ff…77452f（与 06:56 记录一致）；zip 内 dist/site build.sha256=ded2789397016ea171a2c757787f418bddd7f2ade861da715b8dadc9da249b4b ✅
- 方式：复用旧 Worker `echo-learn`（Workers Static Assets，wrangler 4.156.0，CLOUDFLARE_API_TOKEN 环境变量，账号 338929e0…）；部署工程 `/workspace/side-tools/eng-echo/echo-s3-deploy`（assets=`src/public`=zip 的 dist/site 多文件 build + `_redirects` + `_headers`）
- 版本：旧 7740fe84-53c2-42f7-b3f1-05d8bd16208f（10-31 00:21 上传）→ 新 **7d061bca-9b1b-4319-8ed8-ebe67332acf3**（11-04 10:32 部署）
- 路由：`/` = S3 合并站；`/today`、`/today/` → 302 `/#/today`（同站 hash 路由）；`/sw.js` Cache-Control no-cache；自定义域 learn.haoyang-lab.org → echo-learn 绑定未动；未改 DNS/zone 设置；另一 Worker australia-handbook-tem1 未动；zone 无 routes
- 验证：/ 200（title「Echo Merge · 复习工作台」，含 build sha ded27893…）；/today -L 200 落到 /#/today；/content/readings.s3.json 含《A Small Habit, a Wider View》；线上 22 个资源与 build 逐文件 diff 一致；站内外链 0（仅 SVG xmlns）；headless Chrome：页面「ECHO MERGE · S3」渲染、精读入口在、SW active、缓存 echo-merge-s3-ded27893…、JS 报错 0。备注：浏览器访问时 Cloudflare 平台自动注入 Web Analytics beacon（static.cloudflareinsights.com），非站内代码；关掉需改 zone Web Analytics 设置，本次未动
- 回滚：`cd /workspace/side-tools/eng-echo/echo-s3-deploy && ../echo-type-cf/node_modules/.bin/wrangler rollback 7740fe84-53c2-42f7-b3f1-05d8bd16208f`（或在旧工程 echo-type-cf 下 `wrangler deploy` 重传 out/）。注意回滚后浏览器里已装的 S3 service worker 仍可能缓存旧页，需清站点数据
- Access：Cloudflare MCP 读 /access/apps 403「未授权」→ 当前不可加，等浩洋重连勾 Access 权限

## 2026-11-04 16:48 Asia/Shanghai · S4 立项「自购考研资料三轨样张」（未派）
- 浩洋原话：「我买了考研英语的真题和红宝书单词漫画等资料」「都做吧」。
- **授权例外**：资料为浩洋自购、仅个人自用，只放 Cloudflare Access 锁后的 learn.haoyang-lab.org；不得公开发布、不得 push 公共仓。这是对 11-03 23:23「只用公版/CC、禁无授权商业真题」规则的明确例外，仅限 materials_purchased/ 内资料；schema license=`purchased-personal-use`。
- 资料：box `/workspace/side-tools/eng-echo/materials_purchased/`（MANIFEST.md、SURVEY.md）；包 `/workspace/side-tools/eng-echo/materials_purchased_20261104.zip` 195131657 B sha256=`ac55799214ef82efe6455bf4bb09dc26db88573e6df5be1afb2be3a49d9e66f9`；家里 PC 落地 `C:\Users\Admin\Documents\Codex\materials_purchased\`。
- 范围三轨：A 词库（红宝书各分册+2200+并入 5528 大纲，去重标来源/分册）；B 漫画场景页（补充词 1-18 先 3–5 页样张，切图压缩）；C 题库（2024–2026 英一/二可复制版+速查答案，完形/阅读 mcq 进 bank；2025 扫描卷跳过）。
- 本阶段只出样张：每轨小样本+脚本，本地 dist 可看；不部署、不 push，等浩洋看样再批量。
- 执行：家里 PC Haoyang，Codex gpt-6-astra max，禁 priority，RUNNING.lock；产物 STATUS_ECHO_MERGE_S4.md + EXIT_ECHO_MERGE_S4.flag（+ runner EXIT_runner_echo_S4.flag）。
- BRIEF：BRIEF_ECHO_MERGE_S4.md sha256=`48c7bc595d9a9802a79e45c06bf5f34ee09d5669fd2210485059952f89ebd3b6`。
