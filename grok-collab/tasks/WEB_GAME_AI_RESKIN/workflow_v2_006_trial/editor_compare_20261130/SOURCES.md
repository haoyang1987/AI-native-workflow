# 006 编辑器对照版 · 来源与缺口（2026-11-30）

- 日期：2026-11-30（Asia/Shanghai）
- 目录：`/workspace/tasks/WEB_GAME_AI_RESKIN/workflow_v2_006_trial/editor_compare_20261130/`
- 本趟只写新文档，不覆盖旧正稿，不改 CONFIG / 玩法 / 规则层 / 共享 `TASK.md`，不实现，不派 Codex，不联系用户。

## 用词

依据本目录 `WORDING.md`（SHA256 `72d94c78d0635ffd5c70190e246c4355f80fa10b33179ce16dc90cde30c8b4b8`）：

- 浩洋原话：身体跟着动，不能只有铁链在甩（甩=U+7529）
- 统一写：左侧长凳（凳=U+51F3）
- 验收不得写成：必须完整链弧、绕身一周才算过

## 已读来源（本岗现场复算 SHA256）

| 材料 | 路径 | SHA256 | 本岗用法 |
|---|---|---|---|
| 关卡模板 | `dev_team_skill_intake/audit_20261125_154009/extracted/gameplay-prototype-workflow/assets/level-plan-template.md` | `b6fca87ba9cdad7d9fd887b1821558692004a4910fb14dfbf8deba540a7ae917` | `LEVEL_PLAN.md` 结构：目标与依据、操作与状态、空间与路线、当前验证。另按 SOP 补「参考分段」 |
| Skill 正文 | `…/gameplay-prototype-workflow/SKILL.md` | `7a9cb627e934eb4541329d48b599f2b43d20e0ff18c94737af3b83258cd94f91` | 事实 / 推定 / 已确认改编分开；本趟只做设计，不顺带实现 |
| 流程 SOP | `…/gameplay-prototype-workflow/references/workflow-sop.md` | `0dd03fdfbc035775aeae861fb17506e844763391068ea6d5ee18749c07f59fe0` | 参考片按动作→响应→反馈→状态→动机划段；两张表；验证分层 |
| 创意方案 | `workflow_v2_006_trial/CREATIVE_PLAN.md` | `931f0ae9557ff55f69cece32a6c522283f6137ab98b784dda690af881f055a6f` | 循环与广告侧要求。广告侧只进 `LEVEL_PLAN.md` 附录 |
| 效果目标 v1.3 | `workflow_v2_006_trial/EFFECT_GOALS_v1_3.md` | `248ebff00c7a10c21a321661983550609eb8454a44ef2e1f004e6e300b2901d7` | 原话、原片抽帧、明确不改项、移动城堡录屏不得当 006 样板。验收用语改回原话，不再沿用后来收紧的写法 |
| 三项拍板 | `workflow_v2_006_trial/EFFECT_GOALS_v1_3_DECISIONS.md` | `0ccf6fd5ec3105e2736a828d624127498d6aee2d424abe0d0603fc59039f3c14` | 双门不默改、录屏只作完成度最低条不当样板。其中「不以编辑器为底座」已被浩洋在本对照版改口；旧稿字节不改 |
| 冻结登记 | `workflow_v2_006_trial/FREEZE_TECH_PLAN.md` | `c142afd1551d05e0c9b1fd62517705a1ae47f44bdd0f39e475eecc83e89389c6`（8102 字节） | 指向仍有效的契约与哈希 |
| 技术说明 v1.2 | `workflow_v2_006_trial/TECH_PLAN.md` | `c4b227eefd02d6edbedea0f1ce759f104f90d4aa326e464c39e06d1ac8e0cb49`（34285 字节） | 第 3 节布局、墙段 ID、地贴、木桌与承重柱。直接引用，不另造坐标 |
| 技术说明增补 v1.3 | `workflow_v2_006_trial/TECH_PLAN_v1_3.md` | `4743f1c87c51a93178c316c3ce5b1e979da99671e8bdd01fc72b5952a342d4fa` | 人带着链转、甩开砸墙等实现方向；不把后来收紧的验收写回本关 |
| 编辑器评估题 | `rd_whitebox_editor_review/EVAL_BRIEF.md` | `2f0be84acb4940949b4dd3aef2b653a6fc279cc4eccdf7c77090cb5091ac9c12` | 确认评估对象文件名与标题；其中无执行机现用路径 |
| 编辑器只读结论 | `rd_whitebox_editor_review/FINDINGS.md` | `3d39bd2f2d61b513e1d7d401522fbc079ce9f43fc85e7bce78691e658086c055` | 编辑器能力、默认移动城堡模板、无 Rapier、导出是关卡 JSON、两份已记录副本路径 |
| Jarvis 独立评估 v1 | `rd_whitebox_editor_review/JARVIS_INDEPENDENT_EVAL_v1.md` | `760ddbc6934433acbd08c33b77915ca3c6fd1c984508522993ffd716b9d1222c` | 历史建议不要把该 HTML 当 006 起始工程。本对照版已由浩洋改口以编辑器为底座；评估里的能力边界仍作缺口说明 |
| 编辑器分析副本 | `rd_whitebox_editor_review/whitebox_editor.html` | `b6fada8f626b187667ef34942ff3f3649bfec31d5f60d2f4858071567d29b301`（7306285 字节） | 本岗现场复算，与评审原件附件一致 |
| 评审原件附件 | `/home/box/agent-data/agents/c3dbd4df-4e36-4f95-996f-05911cae36b3/attachments/b6fada8f626b187667ef34942ff3f3649bfec31d5f60d2f4858071567d29b301.html` | 同上 | 仍存在，只读，未改 |
| EFFECT_3 官方包（对照） | `workflow_v2_006_trial/implement_v1_3_effect_3/desktop_verify_company_r1/official/006_v1.3_effect_3_playable.zip` | `08b70208d289247554ce55e853dffff2a9a376c4b0db187bffea5f8f806760f9`（6339129 字节） | 只读保留，供对照，不改写 |

以上路径凡未写绝对前缀的，根目录均为 `/workspace/tasks/WEB_GAME_AI_RESKIN/`。

也核对了 `dev_team_skill_intake/` 的试跑与对照材料、`EFFECT_GOALS_v1_3.md` 所引抽帧目录，以及 TASK 中 EFFECT_2 r10 / EFFECT_3 company r1 的既有记录。指定研发录屏只用来确认「不是 006 样板」，没有把它当操作分段来源。006 原片路径 `/workspace/tasks/K2_REPLICA_INBOX/1614_3588154883786494088.mp4` 仍在；本岗未做新的完整审片，参考分段只使用效果目标已有抽帧结论。

## 编辑器现址：已核与未核

**已核实：** 盒上分析副本与评审原件附件存在、可读、哈希一致，均为 `b6fada8f626b187667ef34942ff3f3649bfec31d5f60d2f4858071567d29b301`。FINDINGS 记录的路径与哈希与本岗复算相符。

**未核实（缺口，不猜）：**

- 公司 PC 上是否另有现用编辑器、完整路径是什么。
- 浩洋 Mac 或研发侧的现用路径。评估稿里出现的 `/Users/zhaohaoyang/Documents/Codex/2026-11-27/rd_whitebox_editor_eval/` 是当时计划给 Gemini 出评估稿的目录，不是编辑器现址，不能拿来冒充。
- 飞书或其他分发渠道上是否还有更新版本；本岗只核到上述这一份哈希。

因此：现址只核到盒上两份同哈希副本，**执行机现用路径未核实**。

## 本趟未做与故意不改

- 未实现、未改 CONFIG、未改玩法、未改规则层、未改共享 `TASK.md`、未覆盖 `CREATIVE_PLAN.md` / `EFFECT_GOALS_v1_3.md` / 冻结文件 / 旧 BRIEF。
- 未派 Codex，未联系用户。
- 未把移动城堡录屏或关卡写成 006 样板。
- BRIEF 按要求没有写禁止向浩洋交付对照包的语句。

## BRIEF 是否可派单

`BRIEF_CODEX_EDITOR_COMPARE.md` 作为派单正文已经写全：目标、机位优先级、禁 resume 名单、验收原话、对照包哈希、必读与能力缺口都在。

但还不能算「立刻可发出且执行端一定找得到底座」：编辑器在公司 PC / 研发侧的现用路径未核实。父端派单前需要把已核哈希的 HTML 放到执行机新工作目录，并把该工作副本的完整路径补进 BRIEF，然后才能派。

实现风险（编辑器无 Rapier、导出不是现成可玩包、默认模板是移动城堡）已写在 BRIEF 里，这是执行时要面对的缺口，不是稿面漏项。
