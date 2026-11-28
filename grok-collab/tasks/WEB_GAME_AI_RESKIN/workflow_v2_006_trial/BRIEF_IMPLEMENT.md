# 006 工作流 v2 试跑 · 实现 BRIEF

阶段：IMPLEMENT
hop=1
执行机：公司 PC BJQJPC-0853（machineId `d812de87-cbd5-4df2-999c-d02ba6616ca1`）
工作目录：`C:\Users\Administrator\codex-runs\006_workflow_v2_impl\`

## 目标一句话
另开官方 Codex 新会话，只按已冻结技术说明 + 创意方案里的「做成什么样」+ 已冻 CONFIG 实现 006 工作流 v2 试跑的垂直切片；本会话不出包、不启 T-2、不改 v0.5 冻结数值，不能写成能玩或可交实拖。

## 当前版本与包/CONFIG 锁 SHA
实现只认冻结登记中的路径与 SHA；拷入本目录后必须现场重算，须与下列完全一致，一字不改。

- 冻结登记：`FREEZE_TECH_PLAN.md` SHA256 `13864f8db0b81494c31fcd132518b12bb513571cfb89671d4498ce4734b87d1b`
- 已冻结技术说明 v1.0：`TECH_PLAN.md` SHA256 `dff4ab1ff77a386a364d55d05719f931c5a0733a7d80183b1052dcca29ac3630`（21745 字节）
- 创意方案 v1（只用「做成什么样」，即第 I–VIII 章效果目标）：`CREATIVE_PLAN.md` SHA256 `931f0ae9557ff55f69cece32a6c522283f6137ab98b784dda690af881f055a6f`
- 已批配置快照：`inputs/CONFIG_APPROVED_SNAPSHOT.json` SHA256 `90f61c67fe504c87a9a97a12175599a48a90c1f75df4ec43c38de57ec270862e`
- 工作流 v2（只读规则，不得当实现底座）：`rules/PLAYABLE_DEMO_WORKFLOW.md` 磁盘 SHA256 `dfac7e31571e4c60d7f9c4b6994d8efd81b948c35afd4fe6efcb62184e5f8a7a`。开工说明文内自引旧 SHA `9f6cf6c7…` 勿用，以盘 SHA 为准。
- 开工说明：`TRIAL_KICKOFF.md` SHA256 `b0048d4a8d211e5fd0292c24241c9e7fdc00122de4b57e78d084d9f8b7a0303a`
- 已批运行键说明：`APPROVED_RUNTIME_KEYS.md` SHA256 `619258ea53bedafe74ee8c0d5e094d3d51c5d71bc3446d95f7fae946bcd18e71`；37 键子集 SHA256 `6692bf2eeac58582bce9ae276c38056c47527b664e3a574d97722a8a1259a096`
- AGENTS §6 摘录（只读）：`rules/AGENTS_SECTION6.md` SHA256 `ab5228150dcbe2a620ba8a189bb0e08a5a54e3463a4122c8f99b1f2f120c6c54`

官方写稿 `EXIT_TECH_PLAN.json` result 仍为 FAIL（依据文件被判 `evidence_mtime_before_header`）。Jarvis 已做内容核并登记冻结，不以 STATUS 自称 PASS 为据，也不把该官方 EXIT 改写成 PASS。不要改 `TECH_PLAN.md` 字节，不要改依据文件时间戳来凑过门。

写稿会话 `01a21d0f-b664-7963-98d9-84c35a422a37` 禁止 resume。本阶段无待接着改的现成工程，不以研发编辑器 HTML、上一轮 Gemini 控 Codex 试验包或 v0.5 砖工程源码树为底座，也不要把那些路径拷入或写进本工作目录。

## 冻结项与禁改项
只按已冻结技术说明实现。v0.5 定稿数值一律不动：
- 墙顶 2.40 m；仓棚 0/1/2 级顶 3.00 / 3.42 / 3.84 m（升级 `3.00 + 0.42 × tier`）；牌楼梁顶 2.94 m
- 墙石、落地可收集砖、背运砖统一 0.561×0.362×0.420 m；砸法 6 皮、石高 0.362、皮距 0.380、压顶 0.120
- 角色缩放、`camera_width` 10.8、链长 2.16 m、球半径 0.34 / 0.425 / 0.51 m、质量 2.80 kg
- 已批经济/战斗键（含 `brick_per_wall_unit`=3、`visible_brick_layers_max`=6、仓棚升级砖耗与容量等）一律不动

`CREATIVE_PLAN.md` 第九章两项（牌楼梁顶造型余量约 0.25–0.35 m、改大球质量/阻尼）只作观察，本轮不得实现，不得写入实现契约、代码或配置。不要转抄该章建议数字去改已冻值。

发现技术说明有错，或与创意方案「做成什么样」、已冻 CONFIG、冻结尺度对不上：停止实现，在 `STATUS_IMPLEMENT.md` / `EXIT_IMPLEMENT.json` 写清问题，交回制作线修订并重新冻结。禁止在实现里悄悄改冻结决定。

禁止：不 resume 任何旧会话（尤其写稿 `01a21d0f-b664-7963-98d9-84c35a422a37`、v0.5 改砖 `01a21bbb-5f7a-7351-abe4-6502ab9e5dd8`，以及 `01a21aff` / `01a21738` / `01a21712` / `01a21735` / `01a21746` / `01a21797` / `01a2132e` / `01a21690` / `01a21183`）；不改写或删除其他课题的锁（含 `RUNNING_V05_BRICK.lock`、`RUNNING_BOARD_NEXT.lock`、写稿目录已收口锁）；不改共享 TASK、本 BRIEF 正文（截止行除外，由 runner 追加）或规则层；不改已冻结的 `TECH_PLAN.md` / `FREEZE_TECH_PLAN.md` / `CREATIVE_PLAN.md` / `inputs/CONFIG_APPROVED_SNAPSHOT.json` 字节；不外传公司资产，不付费、发布、上传、提交；不建通用编辑器，不套 Phaser 产品试玩主线，不出包，不启 T-2，不跑正式素材录屏发布流水，不能写成能玩或可交实拖。

## 硬门与验收
硬约束：Three.js + Rapier；视觉与物理分离；单一固定步长按技术说明（1/60 累加器）；导出名契约（`RUNTIME_CONFIG` / `SCALE_SPEC` / `LEVEL_LAYOUT` / `PHYSICS_SPEC` / `SKIN` 等，以冻结技术说明为准）；禁止读错后静默走回退布局或用闲置代码顶上。

交付合格标准：按冻结技术说明在本新目录实现可运行的垂直切片，并落实工作流 §3.2 与技术说明第 1–8 节已钉死的契约（配置与导出名、主运行路径、布局坐标、碰撞与外形一致、实际相机、1/60 累加器、按 tick 同核重播与换肤分离、9:16 干净录屏规格、交接证据项）。对照图或试跑录屏若产出，只留在本工作目录证据里，由父端交 Jarvis，不要直接发给浩洋。

必须检查项：`STATUS_IMPLEMENT.md`（中文 UTF-8）；`HEADER_IMPLEMENT.json`；`EXIT_IMPLEMENT.json`，字段 result（PASS|FAIL）、session、stage=IMPLEMENT、evidence[{check,path,sha256}]；未结 ASK 不可 PASS。不要把 Codex 或 STATUS 自称 PASS 当成官方结论；官方 EXIT 由 runner 校验后写定。依据文件（冻结登记、技术说明、创意方案、CONFIG、规则等派工前已放入的输入）不要求 mtime 晚于 HEADER，该门只适用于本会话产出；SHA 仍须重算一致。

谁能决定：涉及已冻数值的改动须浩洋批（C15）。发现技术说明有错则停止并交回修订、重新冻结。对照图或试跑录屏先交 Jarvis，再决定是否请浩洋实拖。本会话不能写成能玩或可交实拖。

## 浩洋最新原话（只留仍生效的）
- t1519u：墙高「就按照这版走吧」；砖块体积可以小一点，墙碎后收集作建造材料才不突兀。后经选择卡定「就按这版走」，砖尺度按 v0.5 改砖定稿冻结。
- t1529u：按模型优势与编辑器可参考点调整试玩 demo 工作流，并用最新流程迭代 006 试效果。
- t1530u：技术方案须用 6.2 astra xmax 或 ultra；实现可以（且本轮默认）用 6.2 sol max。本步是实现，申请 6.2 sol max / default，禁 priority。
- 本轮不出包、不录正式素材、不启 T-2，不能写成能玩。

## 当前一步与下一步
当前一步：IMPLEMENT，按已冻结技术说明实现垂直切片。
下一步：本会话不得出包、不得启 T-2；对照图或试跑录屏若有，只留工作目录证据，由父端交 Jarvis。冻结技术说明有错则停止、交回修订并重新冻结，不得进入出包。

## 已知软注
- 已批快照 `fixed_dt_seconds` 为 1/60；技术说明已钉死 1/60 累加器，禁止与 1/120 或变步长静默混用。
- 公司 PC 桌面 Chrome 曾在出画面前崩溃；不要重开 GPU 排查。Headless/软件渲染不能替代能玩。若桌面实拍失败，记失败与已有证据，不要把脚本重播或无画面写成能玩。
- 写稿官方 EXIT 为 FAIL，冻结仍已登记；实现不依赖把该 EXIT 改写成 PASS。
- 可借鉴的只是工作流机制描述与已冻结契约，不是搬编辑器工程或上一轮试验包。

## 截止时间
HEADER_OK 北京时间 +90 分钟，实启前禁止造具体时刻，HEADER_OK 后由 runner 写回本 BRIEF。

## 只读范围
只读 AGENTS §6 摘录 + 工作流 v2 + 开工说明 + 本 BRIEF + 冻结登记 + 已冻结技术说明 + 创意方案「做成什么样」（第 I–VIII 章）+ 已冻 CONFIG + 已批运行键说明；不读 TASK 历史，不带规划会话聊天记录。不得真实上传/提交/发布。hop=1，不得超过 3 层。

## 产物路径
工作目录内：按技术说明实现的可运行垂直切片、`STATUS_IMPLEMENT.md`、`HEADER_IMPLEMENT.json`、`EXIT_IMPLEMENT.json`。对照图或试跑录屏若有，只留本目录证据。

运行截止：2026-11-28T01:23:22+08:00（北京时间，HEADER_OK+90分钟）。
