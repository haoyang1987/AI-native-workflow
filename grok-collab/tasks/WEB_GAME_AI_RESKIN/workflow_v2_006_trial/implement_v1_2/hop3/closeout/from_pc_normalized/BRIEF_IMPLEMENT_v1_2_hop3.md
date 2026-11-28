# 006 工作流 v2 试跑 · 实现 BRIEF（冻结 v1.2 · 第三趟收口）

阶段：IMPLEMENT
hop=3（try 3）
执行机：必须仍用公司 PC BJQJPC-0853（machineId `d812de87-cbd5-4df2-999c-d02ba6616ca1`）。
工作目录：必须仍用 `C:\Users\Administrator\codex-runs\006_workflow_v2_impl_v1_2`。这是为了保留第二趟已经写出的实现，不是另开空目录重做，也不是 resume 旧会话。不要改机，不要换目录，不要为等其他课题把本阶段停住，不要杀无关进程。

## 目标一句话
另开官方 Codex 新会话，在保留第二趟已有实现的前提下，禁止任何删除，把垂直切片的官方证据收齐并写出本趟官方 EXIT。本会话不出包、不启 T-2、不改仍冻结的尺度与经济账，不能写成能玩或可交实拖。

## 本趟是什么、不是什么
第二趟（会话 `01a2216d-67d5-7c13-bd82-b6d3cc0b4ac2`）官方 `EXIT_IMPLEMENT.json` 已由 Jarvis 核收为 FAIL，原因码 `EXEC_REAL_POLICY_REJECTION`。根因是收尾用 PowerShell `Remove-Item` 清理自建目录 `.npm-implement-cache` 与 `.review-qc-01a2216d`，整段命令被策略拒绝。这不是官方内容通过，也不是内容已否决。

父端抽查（不得当作本趟官方 PASS）：
- 过程产物里的 `gameplay.json` 写明冻结技术说明 v1.2，`config_raw_sha` / 37 键子集 SHA 与冻结一致。
- 布局中的相机（43°、偏移 (0, 14.92024, 16)、正交 10.8×19.2）、英雄开局 (0, 4.40)、卸货 (−1.40, 3.60)、升棚圆心 (−1.15, 1.25)、投币 (3.10, 4.00)、仓棚占地，与冻结一致。
- 开场截图可见 0 级仓棚、投砖升棚地贴与对侧「10 金币」地贴，门洞内可见骷髅与待救者；另有 10665 tick 回放比对一致。这些只说明工作目录里可能已有可继续收口的实现，不能代替本趟官方硬门。

本趟不是从零重做。先确认工作目录里的实现还在（源码、可运行切片、第二趟过程证据），再按冻结技术说明补齐并重跑官方取证。若工作目录已被清空或关键实现缺失，立即停止并交回 Jarvis，不要静默另开空目录重写。

## 当前版本与包/CONFIG 锁 SHA
实现只认冻结登记中的路径与 SHA256；现场重算须与下列完全一致，一字不改。不要改现网冻结原件，也不要改盒上 `BRIEF_IMPLEMENT_v1_2.md` 原件（SHA256 `33500d045151ac3690b8767a0d01700a64a3455238379c3fad89dabbdeb06dcc`，8811 字节）。本文件才是第三趟 BRIEF。

- 冻结登记（当前 v1.2）：`FREEZE_TECH_PLAN.md` SHA256 `7cdde285fe341846e270a74371e7382751961e697be8895812d786c7999ab5c9`（7013 字节）
- 已冻结技术说明 v1.2：`TECH_PLAN.md` SHA256 `c4b227eefd02d6edbedea0f1ce759f104f90d4aa326e464c39e06d1ac8e0cb49`（34285 字节）
- v1.1 对照备份（只读，不要当实现稿）：`TECH_PLAN.md.bak_freeze_v1_1` SHA256 `e52e57141e1eb6443c59570c30ded83ef1861624f612b7ba4348500df3d17646`
- v1.0 对照备份（只读）：`TECH_PLAN.md.bak_freeze_v1` SHA256 `dff4ab1ff77a386a364d55d05719f931c5a0733a7d80183b1052dcca29ac3630`
- 创意方案 v1（只用「做成什么样」，即第 I–VIII 章效果目标）：`CREATIVE_PLAN.md` SHA256 `931f0ae9557ff55f69cece32a6c522283f6137ab98b784dda690af881f055a6f`
- 已批配置快照：`inputs/CONFIG_APPROVED_SNAPSHOT.json` SHA256 `90f61c67fe504c87a9a97a12175599a48a90c1f75df4ec43c38de57ec270862e`
- 工作流 v2（只读规则，不得当实现底座）：`rules/PLAYABLE_DEMO_WORKFLOW.md` SHA256 `dfac7e31571e4c60d7f9c4b6994d8efd81b948c35afd4fe6efcb62184e5f8a7a`
- 开工说明：`TRIAL_KICKOFF.md` SHA256 `b0048d4a8d211e5fd0292c24241c9e7fdc00122de4b57e78d084d9f8b7a0303a`
- 已批运行键说明：`APPROVED_RUNTIME_KEYS.md` SHA256 `619258ea53bedafe74ee8c0d5e094d3d51c5d71bc3446d95f7fae946bcd18e71`；37 键子集 SHA256 `6692bf2eeac58582bce9ae276c38056c47527b664e3a574d97722a8a1259a096`
- AGENTS §6 摘录（只读）：`rules/AGENTS_SECTION6.md` SHA256 `ab5228150dcbe2a620ba8a189bb0e08a5a54e3463a4122c8f99b1f2f120c6c54`

必须原样保留、禁止改写字节的官方失败记录：
- 第一趟官方 FAIL：`EXIT_IMPLEMENT.json.prev_` SHA256 `da4278d08aadfc6e5112062dabca2eaafc17105fe5236e3bee87bdfdb2fc6d2b`（原因 `HEADER_SANDBOX_STILL_READ_ONLY`）
- 第二趟官方 FAIL：现网 `EXIT_IMPLEMENT.json` SHA256 `7f5a82255c29fb917538390cd60044d3f24dbb24bb6be3117a7cd7fc77806bf3`（420 字节，原因 `EXEC_REAL_POLICY_REJECTION`，会话 `01a2216d-67d5-7c13-bd82-b6d3cc0b4ac2`）。开工写本趟新 EXIT 之前，先把它改名为 `EXIT_IMPLEMENT.json.hop2_fail_`，改名后 SHA 必须仍是上述值。不要覆盖、不要改写成 PASS。
- 第二趟会话原件（若还在）：`EXIT_IMPLEMENT.json.session_written_20261128_183142` SHA256 `85b2c59faa7e39553508a078ab85fb93a9baad37f7a736c1d498923fe49572c2`

禁止 resume：第二趟 `01a2216d-67d5-7c13-bd82-b6d3cc0b4ac2`、第一趟 `01a22165-c96f-7f11-9b74-861a4ab83c47`、写稿 `01a21d0f-b664-7963-98d9-84c35a422a37`、失败的实现 `01a21db6-078a-7231-a7a1-d6140ac3fc99` / `01a21fac-eb81-7940-a2a7-f73e088eb90b`、修订 v1.1 `01a21e20-c5bf-7972-a599-7a834fc17977`、修订 v1.2 `01a220d8-cf51-7a03-a371-b4e88fa2a182`，以及 `01a21bbb-5f7a-7351-abe4-6502ab9e5dd8` / `01a21aff` / `01a21738` / `01a21712` / `01a21735` / `01a21746` / `01a21797` / `01a2132e` / `01a21690` / `01a21183`。本趟结束后也不要 resume 本趟新会话去开下一轮。不以研发编辑器 HTML、上一轮试验包或 v0.5 砖工程源码树为底座。

## 冻结项与禁改项
只按已冻结技术说明 v1.2 收口或修补实现。下列尺度与经济账仍一律不动：
- 墙顶 2.40 m；仓棚 0/1/2 级顶 3.00 / 3.42 / 3.84 m；牌楼梁顶 2.94 m；门洞梁下净高 2.30 m、门净宽 3.00 m
- 墙石、落地可收集砖、背运砖统一 0.561×0.362×0.420 m；砸法 6 皮、石高 0.362、皮距 0.380、压顶 0.120
- 角色缩放、`camera_width` 10.8、链长 2.16 m、球半径 0.34 / 0.425 / 0.51 m、质量 2.80 kg
- 已批经济/战斗键一律不动
- 卸货 (−1.40, 3.60)、投币 (3.10, 4.00)、英雄开局 (0, 4.40)、升棚圆心 (−1.15, 1.25) 半径 0.65 m、仓棚占地 X∈[−4.65,−1.85]、Z∈[2.0,5.2] 均不得改
- 相机仍为正交俯角 43°，偏移 (0, 16·tan43°, 16)

`CREATIVE_PLAN.md` 第九章两项只作观察，本轮不得实现，不得写入实现契约、代码或配置。

发现技术说明有错，或与创意方案「做成什么样」、已冻 CONFIG、冻结尺度对不上：停止实现，在 `STATUS_IMPLEMENT.md` / `EXIT_IMPLEMENT.json` 写清问题，交回制作线修订并重新冻结。禁止在实现里悄悄改冻结决定。

禁止：不改写或删除其他课题的锁；不改共享 TASK、本 BRIEF 正文（截止行除外，由 runner 追加）或规则层；不改已冻结的 `TECH_PLAN.md` / `FREEZE_TECH_PLAN.md` / `CREATIVE_PLAN.md` / `inputs/CONFIG_APPROVED_SNAPSHOT.json` 字节；不外传公司资产，不付费、发布、上传、提交；不建通用编辑器，不套 Phaser 产品试玩主线，不出包，不启 T-2，不跑正式素材录屏发布流水，不能写成能玩或可交实拖。

## 清理禁令（本趟最硬的一条）
本趟以及 runner 收尾，一律不得删除任何文件或目录。包括但不限于：`rm`、`rm -rf`、PowerShell `Remove-Item` / `rd` / `rmdir` / `del`、清空目录、把文件改成空文件冒充清理，以及对 `.npm-implement-cache`、`.review-qc-*`、临时目录或工作目录的逐项删除。上一份实现 BRIEF 里「需要清理时逐项删除」在公司 PC 上同样会被策略拒绝，本趟作废该例外。临时目录和缓存一律留在工作目录里，不要清理。

启动方式沿用第二趟已过门的做法：`--ignore-user-config`、`-s workspace-write`，并传 `-c windows.sandbox="elevated"`。不改全局 `config.toml`，不开 danger-full-access / bypass，不开 priority。HEADER 必须实核 `sandbox.type` 为可写（workspace-write）且工作目录可写；若加了 elevated 后仍是 read-only，立刻停、交回，不要再试探权限。

## 硬门与验收
硬约束：Three.js + Rapier；视觉与物理分离；单一固定步长按技术说明（1/60 累加器）；导出名契约以冻结技术说明为准；禁止读错后静默走回退布局。

若现有实现对未改冻结即可修的实现缺陷，可在本趟新会话里修并重取证；若要对冻结项解冻或改数值，停止交回。

首屏可见性是本轮必须当场核验的项，不能只重复文内公式，也不能只沿用第二趟过程截图当官方证据：
- 同一画面须看见 0 级仓棚与投砖升棚整盘（盘边及投砖图案）、对侧「10 金币」投币整盘、英雄，以及从牌楼门洞里看见的裂墙实砖与崩边、墙后左侧骷髅上身晃动、右侧待救者挥手；从墙顶上方看见的部分不计入。
- 牌楼实体须留在 A-front 南面 Z=−0.27 以南；与升棚盘同一 X 范围的牌楼低位实体南沿须在 Z≤+0.55。这是布局避让，不是改门洞或墙高。仓棚北缘与盘南缘相隔 0.10 m，棚东外缘与盘西缘相隔 0.05 m。若实物牌楼或仓棚放不进这些空隙，停止并交回，不得改已冻建筑尺度来迁就地面。
- 首屏两人的全身、动画和碰撞须在北面 Z<−0.69。
- 用实际活动相机和前三秒动作出帧或录屏作证据。梁下余量紧（手势约 9.63 mm，裂口上缘约 3.87 mm）。若实物挡住轮廓或动作，停止并交回，不得自批解冻墙高、梁顶、门洞净高或视野宽度。

交付合格标准：按冻结技术说明，在本工作目录得到可运行的垂直切片，并落实工作流 §3.2 与技术说明第 1–8 节已钉死的契约。对照图或试跑录屏只留在本工作目录证据里，由父端交 Jarvis，不要直接发给浩洋。

必须检查项：`STATUS_IMPLEMENT.md`（中文 UTF-8）；`HEADER_IMPLEMENT.json`；本趟新的 `EXIT_IMPLEMENT.json`，字段 result（PASS|FAIL）、session、stage=IMPLEMENT、evidence 必须是对象列表 `[{check,path,sha256}, ...]`，禁止把 evidence 写成文件名字符串列表，禁止 evidence 为空列表还自称 PASS。未结 ASK 不可 PASS。不要把 Codex 或 STATUS 自称 PASS 当成官方结论；官方 EXIT 由 runner 校验后写定。依据文件不要求 mtime 晚于 HEADER，该门只适用于本会话产出；SHA 仍须重算一致。不得把第二趟或第一趟官方 FAIL 当作本趟结果。

档位：申请 6.2 sol max / default，禁 priority。HEADER 须现场核验，不匹配即停，无静默回退。截止：HEADER_OK 起 90 分钟。FAIL/ASK 不自动重开。HEADER_OK 把会话 id、HEADER 时刻和截止时刻交回 Jarvis，由 Jarvis 建一次截止核收例程（只作兜底）；本岗不得自建第二份截止。官方 EXIT 一写到工作目录，制作线须立刻交回 Jarvis 收口，不必等到截止例程。

谁能决定：涉及已冻数值的改动须浩洋批。发现技术说明有错则停止并交回修订、重新冻结。对照图或试跑录屏先交 Jarvis，再决定是否请浩洋实拖。本会话不能写成能玩或可交实拖。

## 浩洋最新原话（只留仍生效的）
- 「改相机俯角并调整房口，尽量按原文看见墙后骷髅和待救者。」（2026-11-28，选项 2）
- t1530u：技术方案须用 6.2 astra xmax 或 ultra；实现可以（且本轮默认）用 6.2 sol max。
- 本轮不出包、不录正式素材、不启 T-2，不能写成能玩。

## 当前一步与下一步
当前一步：IMPLEMENT 第三趟，在禁止任何删除的前提下，保留第二趟已有实现，补齐官方证据并写出本趟官方 EXIT。
下一步：本会话不得出包、不得启 T-2；对照图或试跑录屏交 Jarvis，再决定是否请浩洋实拖。

运行截止：2026-11-28T20:18:49+08:00（北京时间，HEADER_OK+90分钟）。
