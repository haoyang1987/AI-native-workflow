# 006 工作流 v2 试跑 · 实现 BRIEF（冻结 v1.1）

阶段：IMPLEMENT
hop=1
执行机：Mac（HaoyangMacBook Pro，machineId `1c4e281f-300d-4b31-ae1e-6f044a08cd59`）
工作目录：`/Users/zhaohaoyang/Documents/Codex/2026-11-28/006_workflow_v2_impl_v1_1`
改机原因：公司 PC BJQJPC-0853 本轮留给已授权的 007 RG6 灰模；006 实现与 RG6 不要抢同一个 Codex 会话。不要为等 RG6 把本阶段停住，不要杀公司 PC 上的进程。

## 目标一句话
另开官方 Codex 新会话，只按已冻结技术说明 v1.1 + 创意方案里的「做成什么样」+ 已冻 CONFIG 实现 006 工作流 v2 试跑的垂直切片；本会话不出包、不启 T-2、不改仍冻结的尺度与经济账，不能写成能玩或可交实拖。

## 当前版本与包/CONFIG 锁 SHA
实现只认冻结登记中的路径与 SHA256；拷入本目录后必须现场重算，须与下列完全一致，一字不改。

- 冻结登记（当前 v1.1）：`FREEZE_TECH_PLAN.md` SHA256 `f81890b90bf717c4b8b58b25b41627dff84cf39d150333ebd2e5a6b49a9840aa`
- 已冻结技术说明 v1.1：`TECH_PLAN.md` SHA256 `e52e57141e1eb6443c59570c30ded83ef1861624f612b7ba4348500df3d17646`（31105 字节）
- v1.0 对照备份（只读，不要当实现稿）：`TECH_PLAN.md.bak_freeze_v1` SHA256 `dff4ab1ff77a386a364d55d05719f931c5a0733a7d80183b1052dcca29ac3630`
- 创意方案 v1（只用「做成什么样」，即第 I–VIII 章效果目标）：`CREATIVE_PLAN.md` SHA256 `931f0ae9557ff55f69cece32a6c522283f6137ab98b784dda690af881f055a6f`
- 已批配置快照：`inputs/CONFIG_APPROVED_SNAPSHOT.json` SHA256 `90f61c67fe504c87a9a97a12175599a48a90c1f75df4ec43c38de57ec270862e`
- 工作流 v2（只读规则，不得当实现底座）：`rules/PLAYABLE_DEMO_WORKFLOW.md` SHA256 `dfac7e31571e4c60d7f9c4b6994d8efd81b948c35afd4fe6efcb62184e5f8a7a`
- 开工说明：`TRIAL_KICKOFF.md` SHA256 `b0048d4a8d211e5fd0292c24241c9e7fdc00122de4b57e78d084d9f8b7a0303a`
- 已批运行键说明：`APPROVED_RUNTIME_KEYS.md` SHA256 `619258ea53bedafe74ee8c0d5e094d3d51c5d71bc3446d95f7fae946bcd18e71`；37 键子集 SHA256 `6692bf2eeac58582bce9ae276c38056c47527b664e3a574d97722a8a1259a096`
- AGENTS §6 摘录（只读）：`rules/AGENTS_SECTION6.md` SHA256 `ab5228150dcbe2a620ba8a189bb0e08a5a54e3463a4122c8f99b1f2f120c6c54`

上一轮实现官方 `EXIT_IMPLEMENT.json` 为 FAIL，原因码 `frozen_first_screen_visibility_conflict`，停在开工核对，未出包。不要 resume 那次会话，也不要在旧实现目录里接着改。本轮按 v1.1 另开新目录、新会话。

禁止 resume：写稿 `01a21d0f-b664-7963-98d9-84c35a422a37`、失败的实现 `01a21db6-078a-7231-a7a1-d6140ac3fc99`、修订 `01a21e20-c5bf-7972-a599-7a834fc17977`，以及 `01a21bbb-5f7a-7351-abe4-6502ab9e5dd8` / `01a21aff` / `01a21738` / `01a21712` / `01a21735` / `01a21746` / `01a21797` / `01a2132e` / `01a21690` / `01a21183`。不以研发编辑器 HTML、上一轮试验包或 v0.5 砖工程源码树为底座。

## 冻结项与禁改项
只按已冻结技术说明 v1.1 实现。v1.1 已改的是俯角、偏移、A 房口、贯通裂口和 A 房首屏两人站位；下列尺度与经济账仍一律不动：
- 墙顶 2.40 m；仓棚 0/1/2 级顶 3.00 / 3.42 / 3.84 m；牌楼梁顶 2.94 m；门洞梁下净高 2.30 m、门净宽 3.00 m
- 墙石、落地可收集砖、背运砖统一 0.561×0.362×0.420 m；砸法 6 皮、石高 0.362、皮距 0.380、压顶 0.120
- 角色缩放、`camera_width` 10.8、链长 2.16 m、球半径 0.34 / 0.425 / 0.51 m、质量 2.80 kg
- 已批经济/战斗键一律不动

`CREATIVE_PLAN.md` 第九章两项只作观察，本轮不得实现，不得写入实现契约、代码或配置。

发现技术说明有错，或与创意方案「做成什么样」、已冻 CONFIG、冻结尺度对不上：停止实现，在 `STATUS_IMPLEMENT.md` / `EXIT_IMPLEMENT.json` 写清问题，交回制作线修订并重新冻结。禁止在实现里悄悄改冻结决定。

禁止：不改写或删除其他课题的锁（含公司 PC 上 007 / v0.5 / 修订目录的锁）；不改共享 TASK、本 BRIEF 正文（截止行除外，由 runner 追加）或规则层；不改已冻结的 `TECH_PLAN.md` / `FREEZE_TECH_PLAN.md` / `CREATIVE_PLAN.md` / `inputs/CONFIG_APPROVED_SNAPSHOT.json` 字节；不外传公司资产，不付费、发布、上传、提交；不建通用编辑器，不套 Phaser 产品试玩主线，不出包，不启 T-2，不跑正式素材录屏发布流水，不能写成能玩或可交实拖。

## 硬门与验收
硬约束：Three.js + Rapier；视觉与物理分离；单一固定步长按技术说明（1/60 累加器）；导出名契约以冻结技术说明为准；禁止读错后静默走回退布局。

首屏可见性是本轮必须当场核验的项，不能只重复文首公式：
- 从牌楼门洞里看见裂墙实砖与崩边、墙后左侧骷髅上身晃动、右侧待救者挥手；从墙顶上方看见的部分不计入。
- 同一画面收纳英雄、仓棚、投币区和牌楼全貌。
- 牌楼实体须留在 A-front 南面 Z=−0.27 以南；首屏两人的全身、动画和碰撞须在北面 Z<−0.69。
- 用实际活动相机和前三秒动作出帧或录屏作证据。梁下余量紧（手势约 9.63 mm，裂口上缘约 3.87 mm）。若实物挡住轮廓或动作，停止并交回，不得自批解冻墙高、梁顶、门洞净高或视野宽度。

交付合格标准：按冻结技术说明在本新目录实现可运行的垂直切片，并落实工作流 §3.2 与技术说明第 1–8 节已钉死的契约。对照图或试跑录屏只留在本工作目录证据里，由父端交 Jarvis，不要直接发给浩洋。

必须检查项：`STATUS_IMPLEMENT.md`（中文 UTF-8）；`HEADER_IMPLEMENT.json`；`EXIT_IMPLEMENT.json`，字段 result（PASS|FAIL）、session、stage=IMPLEMENT、evidence[{check,path,sha256}]；未结 ASK 不可 PASS。不要把 Codex 或 STATUS 自称 PASS 当成官方结论；官方 EXIT 由 runner 校验后写定。依据文件不要求 mtime 晚于 HEADER，该门只适用于本会话产出；SHA 仍须重算一致。

档位：申请 6.2 sol max / default，禁 priority。HEADER 须现场核验，不匹配即停，无静默回退。截止：HEADER_OK 起 90 分钟。FAIL/ASK 不自动重开。HEADER_OK 把会话 id、HEADER 时刻和截止时刻交回 Jarvis，由 Jarvis 建一次截止核收例程。

谁能决定：涉及已冻数值的改动须浩洋批。发现技术说明有错则停止并交回修订、重新冻结。对照图或试跑录屏先交 Jarvis，再决定是否请浩洋实拖。本会话不能写成能玩或可交实拖。

## 浩洋最新原话（只留仍生效的）
- 「改相机俯角并调整房口，尽量按原文看见墙后骷髅和待救者。」（2026-11-28，选项 2）
- t1530u：技术方案须用 6.2 astra xmax 或 ultra；实现可以（且本轮默认）用 6.2 sol max。
- 本轮不出包、不录正式素材、不启 T-2，不能写成能玩。

## 当前一步与下一步
当前一步：IMPLEMENT，按已冻结技术说明 v1.1 实现垂直切片，并交出首屏可见性证据。
下一步：本会话不得出包、不得启 T-2；对照图或试跑录屏交 Jarvis，再决定是否请浩洋实拖。

运行截止：2026-11-28T10:32:39+08:00（北京时间，HEADER_OK+90分钟）。
