# AI_BOARD · AI 工作流任务看板（可交互可视化版）
> 本卡是该任务唯一准的版本。查不到写"待补"，不编；区分 事实 / 假设 / 待验证。
- 编号：AI_BOARD　项目：AI应用　类型：工具（看板前端）
- 创建：2026-11-04 11:43 Asia/Shanghai by Jarvis
- 当前版本：S2 已上线 board.haoyang-lab.org（11-05 10:18 部署；refresh.sh 每 10 分钟有变才部署）；S3 Codex 在跑（家里 PC ai_board_s3，session 01a1a9d7…，11:54 起）
- 状态：进行中——S3（分段显示当前步+停留时长+读 RUNNING*.lock）Codex 在跑，心跳 12:03（RUNNING_AI_BOARD_S3.lock）；S2 线上照用；S3 交 EXIT 后 Jarvis 核、浩洋看过再上线
- 状态行（2026-11-04 23:30 Web前端开发；旧，已被 S2 PASS/上线取代）：**S2 HEADER 已出，等 EXIT**｜家里 PC，会话 01a1a72b-d5a8-7a72-b49e-0600b46611f5，gpt-6-astra/max/default，BRIEF sha256 bbf6318a…（新口径：样式按三问重设计 + 三个设计 Skill 硬门）；看守见 out_S2/WATCH_HINTS_S2.md；S1r3 实为 PASS（23:02），见 out_S1r3/STATUS_S1r3.md
- 负责人：Web前端开发（派活/验收）；执行：家里 PC Codex（S2/S3 均 gpt-6-astra max / default）；数据层与部署：Jarvis（box）

## 工作台定位（2026-11-04 14:45 Jarvis 落笔，浩洋要求「说清楚」）
- 浩洋一个人的「多 Agent + Codex 协作指挥台」：把群聊/任务卡/锁里的状态收成一张图。
- 三问优先：①现在谁在跑 ②等我拍板什么 ③哪里异常。不是 Jira 换皮，不是全员填报台。
- 流水线：信息→选题→方案→布局图→Codex制作→门禁→创意审→浩洋实拖→已交付。

## 浩洋原话
- 2026-11-04 11:41「看版我看到了，全是字啊。。。给我做一个可交互的可视化看版吧，用codex来做」
- 2026-11-04 11:42「炫酷直观一点的，设计一下UIUE」
- 2026-11-04 14:44「利用这些skill让codex重新设计一下，说清楚我们这个工作台的定位」（附图：Codex Skills 常用清单，含 ui-ux-pro-max / redesign-existing-projects / canvas-design 等）

## 定案（Jarvis）
- S1（旧）：两版 PNG 已出（A 青蓝圆环卡片 / B 暗金六边形列表），流断缺 STATUS→EXIT FAIL 留档；PNG 作 redesign 输入。
- S1r2：必用 `$ui-ux-pro-max` + `$redesign-existing-projects` + `$canvas-design`；画面上要体现定位三问；档位 astra ultra；禁 priority。
- 数据只读 `data.json`；前端不解析 TASK.md。box `gen_board.py` + refresh.sh 每 10 分钟有变才部署。
- 文字版 index.html 保留到可视化版交付为止。

## 阶段
- S1：已跑完留档 FAIL（产物可用）。
- **S1r2（当前）**：按定位 + Skills 重出 2 版风格 PNG → 浩洋选 → 停。
- S2：选定后做可交互成品，Jarvis 部署。

## 文件
- BRIEF：`BRIEF_AI_BOARD_S1r2.md`（当前）｜旧 `BRIEF_AI_BOARD_v1.md` 仅作 S2 参考
- schema：`DATA_SCHEMA.md`；样例：`sample_data.json`
- Skill 参考图：`ref_codex_skills_guide.jpg`
- 上轮图：`out_S1/AI_BOARD_S1_styleA.png` / `styleB.png`

## 下一步
- 当前（11-05 刷新）：等 S3 Codex 交 EXIT → Jarvis 核 → 浩洋看过后走 refresh.sh 上线（以下 1–3 为旧下一步，S1r2/S2 已过）
1. Web 派 Codex 跑 S1r2（astra ultra），交 `out_S1r2/` 两张 PNG + STATUS + EXIT → Jarvis 发卡浩洋选。
2. 浩洋选定 → 派 S2。
3. S2 PASS → Jarvis 部署替换文字版。

## 2026-11-04 23:11 浩洋反馈原话
「可以考虑基于这个逻辑和我们过往做的所有任务的完整过程以及我的工作任务属性和情况来设计这个工作台，不过因为我派发任务主要还是通过各个回话，所以新的工作台应该不需要承载太多任务派发之类的内容」
Jarvis 定 S2 口径：只读看板，不做派活入口；借 taskboard 的议题记忆/回执/状态机逻辑；用 /workspace/tasks 全部历史卡（版本链、FAIL 原因、等拍板时长）校准分类；回答三问（谁在跑/等拍板/哪里异常）。
S2 页面结构（专家建议，Jarvis 采纳）：①等拍板置顶，一句结论+卡链接+会话链接；②卡住区：心跳超时/满载重试/EXIT FAIL，标卡多久、卡哪岗；③按 K1/K2/NEO/孵化/发行提效/AI 应用分组，每任务只显当前版本、下一步、负责人，不铺历史。数据全自动读卡/锁/EXIT/taskboard。

## 2026-11-04 23:15 浩洋拍板
Mac 导出定时任务：先不建；taskboard cloudflared 入口：先不动。S2 taskboard 路显示「未接入」，只读 /workspace/tasks 卡/锁/EXIT。

## 2026-11-04 23:24 S1r3 收口
EXIT PASS（Codex 23:00 / runner 23:02，会话 01a1a645…，三 Skill 已读）；A/B 已被浩洋 23:21 作废，S2 按需求+skill 重设计样式。

## 2026-11-05 01:20 Asia/Shanghai · Jarvis 定 AI_BOARD S2 PASS（验收 r1，不重开）
同 S5a：r1 已过三 skill 并写出产物；满载后 r2 被早门误杀。核：data.json schema v2（13 卡）、index 只读（「不派活、不写回」文案）、反例自测 7/7 PASS、Skill 表齐、taskboard=未接入。EXIT 由 Jarvis 补写。gap：gen_board.py 实测 SHA 与 STATUS 自报不一致。不部署。早门修落到本段 runner（与 echo S5a 同口径）。

## 2026-11-05 10:08 Asia/Shanghai · 浩洋口径（AI 应用群）
- 浩洋原话：「taskboard不一定非要接入，主要还是依据我们当前的工作流和任务模式来设计」。
- Jarvis 落：taskboard 从「待接入」降为可选，不再作为 S3 前置；工作台数据源以现有工作流为准——任务卡 TASK.md、RUNNING*.lock（谁在跑）、EXIT/STATUS（结果+异常）、【需浩洋决定】/待拍板项。S2 的「taskboard 未接入」提示行去掉或改为不显示。
- 10:08 Jarvis 拍（AI 专家建议）：S3 按实际流程分段显示每张卡当前步——布局图待审 → Codex 制作 → EXIT 自测 → 创意审 → 等浩洋实拖/拍板；每张卡显示停留时长和下一步该谁动。数据从 TASK/lock/EXIT/STATUS 推断，推不出的标「未知」不猜。taskboard 不再作为目标。S2 部署仍等浩洋。

## 2026-11-05 10:09 Asia/Shanghai · 浩洋批 S2 部署（AI 应用群）
- 浩洋原话：「可以部署到域名下，这和内容的开发不冲突」。
- Jarvis 落：S2 部署到 board.haoyang-lab.org（Cloudflare Access 只放浩洋邮箱，保持锁）；部署前去掉「taskboard 未接入」提示行；S3 内容开发并行不受影响。

## 2026-11-05 10:18 Asia/Shanghai · S2 已部署上线
- https://board.haoyang-lab.org （Worker ai-board 新版 b93c1b61-64a9-41ef-8026-5ff57240f837，100%；回滚 bf6cafca-e9f9-449f-9b7c-324ba4f6f31a + 拷回 /workspace/side-tools/ai-board/backup_v0_20261105/refresh.sh，见 ROLLBACK.txt）。
- Access 7f186d4d… 已覆盖，720h，只放 zhaohaoyang1987@gmail.com；未登录 / 与 /data.json 均 302 到 Access；workers.dev 关闭。
- 去掉 taskboard 提示：s2/index.html 71344f31…→884d1036…；gen_board.py 未改（data.json 仍留 taskboard 字段供自测第6条）。data.json 1d41deaf…（13 卡）。
- refresh.sh 切 S2（cb95c7df…），每 10 分钟刷，有变化才部署，满 60 分钟强制部署一次。
- S3 待办：生成器只读 RUNNING.lock，需扩到 RUNNING*.lock（如 ECHO_MERGE 的 RUNNING_S4c/S5a_r2.lock）。

## 2026-11-05 11:21 Asia/Shanghai · 浩洋：S3 开
- 浩洋原话（回复 S2 上线消息）：「先按照当前方式继续做吧」。
- Jarvis 落：S2 线上照用；开 S3，按 10:08 口径（分段显示每卡当前步+停留时长+下一步谁动，推不出标「未知」）+ 生成器读 RUNNING*.lock。派 Web前端开发，astra max，不部署（S3 交 EXIT 后 Jarvis 核，再走 refresh.sh 上线，需浩洋看过）。

## 2026-11-05 11:24 Asia/Shanghai · 修「任务卡」打不开
- 浩洋报：任务卡点进去打不开（链接指向 tasks/X/TASK.md，public 里没有）。
- Jarvis 修：新增 s2/render_cards.py，把每卡 TASK.md 渲染成 public/tasks/X/TASK.html（只读副本，带返回），data.json 链接改 .html；refresh.sh 接入（旧版备份 backup_v0_20261105/refresh.s2_pre_cards.sh），卡内容变化也触发部署。已上线 b1515cbc-634a-46eb-8c57-595621fb53dc；子页未登录同样 302 到 Access。

## 2026-11-05 11:30 Asia/Shanghai · BRIEF 已写，待 Jarvis 审 sha，未起
- Web前端开发岗执行助手：只写 `BRIEF_AI_BOARD_S3.md` + `_pc_runner_S3/`，box 自测 gate PASS；**未在 PC 启 Codex、未上锁 running、未部署、未 push、未改线上**。
- BRIEF sha256 与字节数见卡末 Web 回报；产物目录计划 `out_S3/`；执行机家里 PC `ai_board_s3` + 锁 `RUNNING_AI_BOARD_S3.lock`（不碰 ECHO 两锁）。
- 等 Jarvis 审 sha 后再起。

## 2026-11-05 11:40 Asia/Shanghai · BRIEF/runner 按 Jarvis 审改修订（仍未起）
- 纳入 11:24 render_cards.py + 现版 refresh.sh（只读拷入 `_pc_runner_S3/seg/in/`）；gate 实跑 render_cards 核 TASK.html；反例补 card_link 格式/缺 html。设计 Skill 仍不强制。未启 Codex。

## 2026-11-05 11:54 Asia/Shanghai · S3 已起
- 家里 PC `ai_board_s3`；session `01a1a9d7-71ad-7e30-a636-540871738730`；gpt-6-astra/max/default；锁 RUNNING_AI_BOARD_S3.lock（box+PC）；未碰 ECHO 锁；未部署。WATCH：`WATCH_HINTS_S3.md`。

## 2026-11-05 12:16 Asia/Shanghai · Jarvis 刷新卡头（按末段归并，历史不动）

## 2026-11-05 13:53 Asia/Shanghai · S3 runner FAIL（gate 格式）→ Jarvis 拍修 gate + Fin-only
- runner FAIL 13:39:57，Codex flag 写 PASS，zip ebbce0f4…。原因有两条：cases 的 id/pass 字段 schema 对不上；card_link 写在嵌套的 decision 里，gate 只读顶层。BRIEF 没规定这两处格式，所以算 gate 的问题。
- 拍：cases 必须 10 条、id 唯一、pass 或 passed 为 true，并核对每类反例都在；card_link 改成递归找；render 检查对 13 张卡全跑；其余门不放宽；STATUS 补「未知」项数。三者对齐才 PASS。PASS 后出本地截图，不部署，等浩洋看。

## 2026-11-05 14:00 Asia/Shanghai · S3 Fin PASS
- EXIT PASS 13:56:46，zip 12897789…，gate f6c22c83…，13 卡中未知 2 张（K2_004P01、K2_005A01）。
- Jarvis 批：在本地合进 12:10 版 s2，补 sha 行解析和缺 html 反例，查新鲜度；不部署，等浩洋看。

## 2026-11-05 14:12 Asia/Shanghai · S3 合并细则（Jarvis 定）
- 满载重试没到换机门槛（6 轮或 1 小时）只标黄色，不算异常；没改动的文件按 SHA 豁免新鲜度检查，不准用重新拷贝绕过；STATUS 扫描排除解压副本；status_verdict 剔掉「0 fail」；合并用的证据挪出 tasks 目录。

## 2026-11-05 14:16 Asia/Shanghai · S3 合并第三轮（Jarvis 定）
- runner 锁加 capacity_first_at，要写进 codex-dispatch；锁里没有这个字段时，看板只按「满 6 轮」变红。副本目录按前缀或后缀匹配；新鲜度豁免按「相对路径 + SHA」匹配。

## 2026-11-05 14:25 Asia/Shanghai · 浩洋批 S3 上线，已部署
- 线上换成 gen_board 4d6b84f3… / index 8545f199…；Worker 版本 3c28bc46…；备份在 s2.bak_pre_s3_20261105_142435；回滚命令见 s3_merge/out/FINAL_REPORT.md 第 6 节。

## 2026-11-26 16:54 Asia/Shanghai · 浩洋澄清「工作台」并改 owner
- 浩洋原话：「工作台不是要看整个AI工作流状况的么，和试玩广告有什么关系」「所以我才说把长期任务分派出去，让专职owner来持续推进啊」。
- Jarvis 此前把「工作台」误当成可玩创意/试玩方案，已纠正。本卡与现网 https://board.haoyang-lab.org 才是工作台（一人指挥台：谁在跑、等拍板什么、哪里异常）。
- 2026-11-25 Gemini 评审结论见 `/workspace/tasks/WORKBENCH_VIZ/gemini_review_20261125/GEMINI_ANALYSIS_RAW.md`。修正方向：首页=3 台机器槽位+严格真异常+待你出场；L2=单趟轨迹+产物审视台；先拆清现有异常再改界面。
- 即日起由 **AI 应用专家** 专职持续推进，不再停在等选择卡。需要浩洋拍板时由 Jarvis 出卡。Web前端开发按需被调度做实现。飞书全文如尚未补发，由 owner 准备正文。
