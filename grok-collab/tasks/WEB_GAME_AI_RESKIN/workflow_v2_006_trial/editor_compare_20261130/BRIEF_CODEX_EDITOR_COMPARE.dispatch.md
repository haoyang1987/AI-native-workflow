# 006 编辑器对照版 · Codex 实现 BRIEF

- 日期：2026-11-30（Asia/Shanghai）
- 阶段：只准备派单稿。本稿为派单正文。父端已把编辑器和工作材料放入上列工作目录。
- 配套：先读同目录 `LEVEL_PLAN.md` 与 `SOURCES.md`。用词遵守 `WORDING.md`。

## 目标

用研发「原片白盒 · 群岛工坊」编辑器作底座，按 `LEVEL_PLAN.md` 再做一版 006「裂巷救援」可玩包，方便和现有 EFFECT_3 包对照效果。制作走 Codex **新会话、新目录**。

已冻 CONFIG、尺度、经济账、双门和玩法循环一律不改。EFFECT_3 官方包只读对照，不得改写、覆盖或拿来当「改完即用」的原件替换。旧正稿、冻结登记和既有核验目录一律不改字节。

## 机位与会话

- 执行机：公司 PC BJQJPC-0853（machineId `d812de87-cbd5-4df2-999c-d02ba6616ca1`）。不要改到家里电脑或 Mac 做本对照版实现。
- 工作目录（新目录，已建）：`C:\Users\Administrator\Documents\Codex\2026-11-30\006_editor_compare`
- 必须新会话，禁止 resume `01a22590-c1e7-7881-ac9d-6f3f2a06a391`、`01a224bc-c8ad-7000-8dbf-78571eb83b57` 以及更早 006 实现会话。不要在旧实现目录里接着改。
- hop=1。档位申请 `gpt-6.2-astra` + effort `max` + `service_tier=default`，禁 priority。HEADER 必须实核，不匹配即停，不得静默降档。
- 截止：HEADER_OK 起 90 分钟。FAIL/ASK 不自动重开。本岗与本会话都不得自建截止例程或周期性看守。

## 编辑器现址

本岗已核实、内容相同的两份副本，SHA256 均为 `b6fada8f626b187667ef34942ff3f3649bfec31d5f60d2f4858071567d29b301`（7306285 字节）：

- 分析副本：`/workspace/tasks/WEB_GAME_AI_RESKIN/rd_whitebox_editor_review/whitebox_editor.html`
- 评审原件附件：`/home/box/agent-data/agents/c3dbd4df-4e36-4f95-996f-05911cae36b3/attachments/b6fada8f626b187667ef34942ff3f3649bfec31d5f60d2f4858071567d29b301.html`

编辑器工作副本（父端已从已核哈希副本放入本工作目录，派单前须再复核 SHA256）：
`C:\Users\Administrator\Documents\Codex\2026-11-30\006_editor_compare\whitebox_editor.html`
期望 SHA256 `b6fada8f626b187667ef34942ff3f3649bfec31d5f60d2f4858071567d29b301`（7306285 字节）。哈希不一致则停，不要另找或猜测其他盘符上的编辑器。

只读材料也已放入本目录：`LEVEL_PLAN.md`、`SOURCES.md`、`WORDING.md`，以及 `refs/` 下的冻结登记、技术说明、效果目标和编辑器 FINDINGS。对照包只读副本在 `compare/006_v1.3_effect_3_playable.zip`，期望 SHA256 `08b70208d289247554ce55e853dffff2a9a376c4b0db187bffea5f8f806760f9`，严禁改写。

只读认识这份编辑器即可，不要改评审原件，也不要把该 HTML、关卡 JSON 或内部原片默认上传到外部 AI。

默认打开的是「移动城堡 · 白盒节奏优化 v3」。这不是 006。不要把移动城堡关卡、镜头或指定研发录屏 `rd_web_playable_min_bar_20261128.mp4` 当成 006 样板，也不要把移动城堡改头换面交成 006。要在编辑器底座上按 `LEVEL_PLAN.md` 做「裂巷救援」。

## 必读（只读，不改字节）

- 本目录 `LEVEL_PLAN.md`、`SOURCES.md`、`WORDING.md`
- 冻结登记 `FREEZE_TECH_PLAN.md`（SHA256 `c142afd1551d05e0c9b1fd62517705a1ae47f44bdd0f39e475eecc83e89389c6`）及其所列 `TECH_PLAN.md`、`TECH_PLAN_v1_3.md`、`EFFECT_GOALS_v1_3.md`、已批 CONFIG 快照
- 编辑器只读结论 `rd_whitebox_editor_review/FINDINGS.md`

布局、墙段 ID、地贴和物件站位以 `TECH_PLAN.md` 第 3 节为准，不要另写一套坐标。

## 验收

实拖时用游戏侧标准，不要改成更严的动画条件：

1. **身体跟着动，不能只有铁链在甩。** 一眼能看出是人在带链转。只靠手臂、躯干不转，不算过。不得写成「必须完整链弧、绕身一周才算过」。
2. 球要能甩开、带得动、有份量；转圈、甩链、砸墙只对标 006 原片，不当移动城堡为动作样板。
3. 可破墙要能稳定砸开，原位可以走进去。继续「墙被打碎」、不挂血条。先加强甩动去打已批速度门 4 m/s 与冲量门 1.15 Ns，不得默改这两门。
4. 玩法走完整循环：破墙掉砖、背运升棚、打怪收币、停稳升球、救人归营。路过升级地贴不扣费。转圈不得把人挤进左侧长凳后无法继续操作。

广告侧（前 3 秒、9:16 干净录屏、物件识别等）只作次要对照，见 `LEVEL_PLAN.md` 附录，不要写成主门。

对照包（只读，严禁改写）：

`/workspace/tasks/WEB_GAME_AI_RESKIN/workflow_v2_006_trial/implement_v1_3_effect_3/desktop_verify_company_r1/official/006_v1.3_effect_3_playable.zip`  
SHA256 `08b70208d289247554ce55e853dffff2a9a376c4b0db187bffea5f8f806760f9`（6339129 字节）

## 已知缺口（实现时如实写，不要假装没有）

据 `FINDINGS.md`：这份编辑器没有 Rapier；导出主要是关卡 JSON，不是现成的 006 可玩包；现成 scenario 也不是裂巷救援。以它为底座，是从这份编辑器出发去做出可实拖的 006 对照包，缺什么就补什么、记下缺口与最小改动。不要悄悄换回旧工程当底座，也不要为迁就编辑器去改已冻数值或玩法。

分层验证：能生成、能跑、实机玩过、视觉认可，必须分开写。不能用演示、截图或移动城堡录屏冒充 006 实拖。

## 交付

交出可在桌面浏览器实拖的对照包（新 SHA），并写明入口、所用编辑器工作副本路径与哈希、关卡文件位置，以及与 EFFECT_3 对照时还缺什么。不要改旧包和旧正稿。


## 派单补充

- 只读本 BRIEF、本目录 `LEVEL_PLAN.md` / `SOURCES.md` / `WORDING.md`、`refs/` 所列材料，以及项目规则需要时的 AGENTS 相关节；不要读旧 TASK 历史来改已冻口径。
- 产物写在本工作目录：可实拖对照包（建议 `006_editor_compare_playable.zip`）、`STATUS_EDITOR_COMPARE.md`、`HEADER_EDITOR_COMPARE.json`、`EXIT_EDITOR_COMPARE.json`。官方 EXIT 须含 result、session、stage、evidence（路径+全长 SHA）。
- 不要覆盖 EFFECT_3 官方包或 `compare/` 里的只读副本，不要改盒上旧正稿。
- 不影响效果的细节不得停流程。
