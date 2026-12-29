# 006 工作流 v2 试跑 · 写技术说明 BRIEF

阶段：WRITE_TECH_PLAN
hop=1
执行机：公司 PC BJQJPC-0853（machineId `d812de87-cbd5-4df2-999c-d02ba6616ca1`）
工作目录：`C:\Users\Administrator\codex-runs\006_workflow_v2_techplan\`

## 目标一句话
另开官方 Codex 新会话，只写并准备冻结 006 工作流 v2 试跑的技术说明；本会话不实现、不出包、不录屏、不启 T-2，不能写成能玩。

## 当前版本与包/CONFIG 锁 SHA
- 工作流 v2：`rules/PLAYABLE_DEMO_WORKFLOW.md`，磁盘 SHA256 `dfac7e31571e4c60d7f9c4b6994d8efd81b948c35afd4fe6efcb62184e5f8a7a`。开工说明文内自引旧 SHA `9f6cf6c7…` 勿用，以盘 SHA 为准。
- 开工说明：`TRIAL_KICKOFF.md` SHA256 `b0048d4a8d211e5fd0292c24241c9e7fdc00122de4b57e78d084d9f8b7a0303a`
- 创意方案 v1（Gemini Canvas 导出原文，禁止改写）：`CREATIVE_PLAN.md` SHA256 `931f0ae9557ff55f69cece32a6c522283f6137ab98b784dda690af881f055a6f`（22496 字节）
- 已批配置快照：`inputs/CONFIG_APPROVED_SNAPSHOT.json` SHA256 `90f61c67fe504c87a9a97a12175599a48a90c1f75df4ec43c38de57ec270862e`
- 已批运行键 37 个子集 SHA256 `6692bf2eeac58582bce9ae276c38056c47527b664e3a574d97722a8a1259a096`（说明见 `APPROVED_RUNTIME_KEYS.md`，该说明 SHA256 `619258ea53bedafe74ee8c0d5e094d3d51c5d71bc3446d95f7fae946bcd18e71`）
- v0.5 改砖定稿量测：`inputs/MEASUREMENTS_V05_BRICK.md` SHA256 `2326b6a1993baebc29da49469aaae4f493c58bd6a65ee9c1633a9cc16a9f9186`
- AGENTS §6 摘录：`rules/AGENTS_SECTION6.md` SHA256 `ab5228150dcbe2a620ba8a189bb0e08a5a54e3463a4122c8f99b1f2f120c6c54`（源 AGENTS.md SHA256 `e3f6632dcd15fd9e1424f33ef153eacaa3c877259eba537993a3ae39fd83f34b`）
- 官方 `EXIT_MODIFY_V05_BRICK.json` SHA256 `687add0cc254dde61e69099d10d9007f6000f98e45e8a2d4d6e49826d211e691`，result=PASS；desktop_capture frames=0。只作背景，不要 resume 会话 `01a21bbb-5f7a-7351-abe4-6502ab9e5dd8`，不要改写该 EXIT。

本阶段无待实现的包树，不以任何现成工程为底座。

## 冻结项与禁改项
v0.5 定稿数值一律不动，也不得写进技术说明当成要改的值：
- 墙顶 2.40 m；仓棚 0/1/2 级顶 3.00 / 3.42 / 3.84 m（升级 `3.00 + 0.42 × tier`）；牌楼梁顶 2.94 m
- 墙石、落地可收集砖、背运砖统一 0.561×0.362×0.420 m；砸法 6 皮、石高 0.362、皮距 0.380、压顶 0.120
- 角色缩放、`camera_width` 10.8、链长 2.16 m、球半径 0.34→0.425→0.51 m、质量暂留 2.80 kg
- 已批经济/战斗键（含 `brick_per_wall_unit`=3、`visible_brick_layers_max`=6、仓棚升级砖耗与容量等）一律不动

`CREATIVE_PLAN.md` 第九章两项建议改值只作观察，不得写入技术说明正文或契约，本轮不作修改。不要转抄该章建议数字。若把它们写进正文契约，本阶段失败。

禁止：不以研发编辑器 HTML 为底座，不把该文件读入或当作实现起点；不接着改上一轮 Gemini 控 Codex 试验包，不把该轮工程路径写入本稿；不 resume 任何旧会话（尤其 `01a21bbb`、v0.5 墙高会话、BOARD_NEXT）；不改写或删除其他课题的锁；不改共享 TASK、本 BRIEF 正文（截止行除外，由 runner 追加）或规则层；不外传公司资产，不付费、发布、上传、提交；本会话不实现、不出包、不录屏、不启 T-2、不能写成能玩。

## 硬门与验收
交付合格标准：写出可冻结的 `TECH_PLAN.md`（标来源 Codex、版本、日期 Asia/Shanghai），在已批约束（Three.js + Rapier、视觉与物理分离、单一固定步长）下重写契约，并钉死工作流 §3.2 各项：
- 配置与导出名契约（实现必须按同一套导出名读取，禁止读错后静默走回退布局）
- 运行时真正走的路径（写了但闲置的模型、相机或系统要标明，不得当成已接入）
- 布局坐标与创意方案 / config 一致
- 关键建筑与道具的碰撞是否存在，且与可见外形一致
- 实际使用的相机类型
- 固定步长的具体值，以及用累加器推进的方式；全项目只认一种固定步长，禁止与 1/120 或变步长静默混用
- 玩家输入如何按 tick（或等价固定步）记录，并在同一个模拟函数上重播；演示若有，须与手玩共用同一套核心，玩家操作即接管当前段；快进或定位必须用同一 `update` 按固定子步走完，不得另写一套时间轴动画冒充可重播
- 皮肤 / 外观数据与关卡、玩法、物理配置分开；换外观不得拆掉可重播轨迹，也不得改结算对照所用的玩法快照
- 9:16 干净录屏的导出规格（画布比例、是否藏壳、容器格式）；不得把 16:9 抓屏，或只靠 CSS 藏壳、实际没有按 9:16 导出的「录制视图」，写成已经满足本条
- 交接必须提交的证据项（输入轨迹或等价记录、结算快照对照、日志字段、录屏、SHA）；不得要求或声称产物里不存在的字段；交接证据项须能在产物里对上

必须检查项：`STATUS_TECH_PLAN.md`（中文 UTF-8）；`HEADER_TECH_PLAN.json`；`EXIT_TECH_PLAN.json`，字段 result（PASS|FAIL）、session、stage=WRITE_TECH_PLAN、evidence[{check,path,sha256}]；未结 ASK 不可 PASS；第九章建议改值未写入技术说明正文契约。

可选改进项：无。本阶段不做实现对照图或试跑录屏。

谁能决定：本阶段只写技术说明。未冻结不得开工实现。涉及已冻数值的改动须浩洋批（C15）。对照图或试跑录屏以后先交 Jarvis，再决定是否请浩洋实拖。

## 浩洋最新原话（只留仍生效的）
- t1519u：墙高「就按照这版走吧」；砖块体积可以小一点，墙碎后收集作建造材料才不突兀。后经选择卡定「就按这版走」，砖尺度按 v0.5 改砖定稿冻结。
- t1529u：按模型优势与编辑器可参考点调整试玩 demo 工作流，并用最新流程迭代 006 试效果。
- t1530u：技术方案须用 6.2 astra xmax 或 ultra；实现可以（且本轮默认）用 6.2 sol max。本步是写技术方案，申请 6.2 astra ultra / default，禁 priority。
- 本轮不出包、不录正式素材、不启 T-2，不能写成能玩。

## 当前一步与下一步
当前一步：WRITE_TECH_PLAN，只写技术说明并准备冻结。
下一步：技术说明冻结（路径+SHA）后，另开实现会话；本会话不得进入实现。

## 已知软注
- 已批快照 `fixed_dt_seconds` 为 1/60 量级；技术说明须钉死实际采用的那一种固定步长与累加器，禁止与 1/120 或变步长静默混用。
- 公司 PC 桌面 Chrome 曾在出画面前崩溃；v0.5 正式墙高 EXIT 曾因清理实拍临时目录被策略拒绝而 FAIL。本阶段不实现、不录屏、不重开 GPU 排查。
- 量测图为 90 px/m 离线正投影，不是桌面实拍，不能当能玩。
- 可借鉴的只是工作流 §4 的机制描述，须在已批约束下重写契约，不是搬编辑器工程。

## 截止时间
HEADER_OK 北京时间 +90 分钟，实启前禁止造具体时刻，HEADER_OK 后由 runner 写回本 BRIEF。

## 只读范围
只读 AGENTS §6 摘录 + 工作流 v2 + 开工说明 + 本 BRIEF + 创意方案 + 已冻 CONFIG/量测快照 + 已批运行键说明；不读 TASK 历史。不得真实上传/提交/发布。hop=1，不得超过 3 层。

## 产物路径
工作目录内：`TECH_PLAN.md`、`STATUS_TECH_PLAN.md`、`HEADER_TECH_PLAN.json`、`EXIT_TECH_PLAN.json`。

运行截止：2026-11-27T22:21:42+08:00（北京时间，HEADER_OK+90分钟）。
