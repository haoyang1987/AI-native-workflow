# 006 工作流 v2 试跑 · 写技术说明 BRIEF v1.3

阶段：WRITE_TECH_PLAN_v1_3
hop=1
执行机：公司 PC BJQJPC-0853（machineId `d812de87-cbd5-4df2-999c-d02ba6616ca1`）
工作目录：`C:\Users\Administrator\codex-runs\006_workflow_v2_techplan_v1_3`

## 目标一句话
另开官方 Codex 新会话，对已冻结 v1.2 技术说明做简要增补/修订候选，写清如何达到已核效果目标 v1.3 四点；本会话不实现、不出包、不录屏、不冻结、不交浩洋，不能写成能玩或已冻结。

## 当前版本与输入 SHA
开工前已在盒上复算，现场只读副本须与下列完全一致，一字不改。不要改这些原件。

- 已核效果目标：`EFFECT_GOALS_v1_3.md` SHA256 `248ebff00c7a10c21a321661983550609eb8454a44ef2e1f004e6e300b2901d7`（14960 字节）
- 拍板三项：`EFFECT_GOALS_v1_3_DECISIONS.md` SHA256 `0ccf6fd5ec3105e2736a828d624127498d6aee2d424abe0d0603fc59039f3c14`（1775 字节）
- 现网冻结技术说明 v1.2（只读参照，严禁覆盖）：`TECH_PLAN.md` SHA256 `c4b227eefd02d6edbedea0f1ce759f104f90d4aa326e464c39e06d1ac8e0cb49`（34285 字节）
- 现网冻结登记 v1.2（只读，严禁覆盖）：`FREEZE_TECH_PLAN.md` SHA256 `7cdde285fe341846e270a74371e7382751961e697be8895812d786c7999ab5c9`
- 创意方案 v1（只用「做成什么样」，即第 I–VIII 章）：`CREATIVE_PLAN.md` SHA256 `931f0ae9557ff55f69cece32a6c522283f6137ab98b784dda690af881f055a6f`
- 已批配置快照：`inputs/CONFIG_APPROVED_SNAPSHOT.json` SHA256 `90f61c67fe504c87a9a97a12175599a48a90c1f75df4ec43c38de57ec270862e`
- 已批运行键 37 个子集 SHA256 `6692bf2eeac58582bce9ae276c38056c47527b664e3a574d97722a8a1259a096`（说明见 `APPROVED_RUNTIME_KEYS.md`，该说明 SHA256 `619258ea53bedafe74ee8c0d5e094d3d51c5d71bc3446d95f7fae946bcd18e71`）
- AGENTS §6 摘录：`rules/AGENTS_SECTION6.md` SHA256 `ab5228150dcbe2a620ba8a189bb0e08a5a54e3463a4122c8f99b1f2f120c6c54`（源 AGENTS.md SHA256 `e3f6632dcd15fd9e1424f33ef153eacaa3c877259eba537993a3ae39fd83f34b`）
- 工作流 v2：`rules/PLAYABLE_DEMO_WORKFLOW.md` SHA256 `dfac7e31571e4c60d7f9c4b6994d8efd81b948c35afd4fe6efcb62184e5f8a7a`
- K2 角色试装说明：`BRIEF_K2_SKIN_v02.md` SHA256 `0be379b187ad2446e8ae6105e58f185b6ee83e45ab8f01874a6186c934ae2e72`
- K2 资产盘点说明：`K2_ASSET_INTAKE.md` SHA256 `363029ce4ac15a8bc3de0c9e231b74b059a52cacf9339a0cf7153e9f74d4ec6b`
- v0.5 改砖定稿量测（只读尺度对照）：`inputs/MEASUREMENTS_V05_BRICK.md` SHA256 `2326b6a1993baebc29da49469aaae4f493c58bd6a65ee9c1633a9cc16a9f9186`

原片与指定研发录屏、抽帧只作路径引用，不要上传外部，也不要把视频拷进本工作目录。
- 对标原片（盒上路径，只引用）：`/workspace/tasks/K2_REPLICA_INBOX/1614_3588154883786494088.mp4`
- 指定研发录屏（盒上路径，只引用）：`/workspace/tasks/WEB_GAME_AI_RESKIN/workflow_v2_006_trial/refs/rd_web_playable_min_bar_20261128.mp4`

## 本阶段底座
本轮底座是已冻结技术说明 v1.2 + 已核效果目标 v1.3 + 拍板三项。可参考的 v1.2 实现在公司 PC `C:\Users\Administrator\codex-runs\006_workflow_v2_impl_v1_2`（只读，不改其字节，不 resume `01a221c5-9595-71e1-b190-5009f74b976e`）。不要用实现目录当本阶段工作目录，不要另开空目录覆盖已有实现。不以群岛工坊/研发编辑器 HTML 为底座，不以任何现成编辑器工程为底座。

这是对已冻结 v1.2 技术说明的简要增补/修订候选，不是从零重写全部布局证明，也不是实现。候选稿写到本工作目录 `TECH_PLAN_v1_3.md`。严禁覆盖工作目录里的只读 `TECH_PLAN.md` / `FREEZE_TECH_PLAN.md`，更严禁覆盖盒上现网冻结原件。

## 冻结项与禁改项
已批经济 CONFIG 与 v1.2 已冻项一律不动，也不得在本稿写成要改的值：
- 墙顶 2.40 m；仓棚 0/1/2 级顶 3.00 / 3.42 / 3.84 m；牌楼梁顶 2.94 m
- 墙石、落地可收集砖、背运砖统一 0.561×0.362×0.420 m；砸法 6 皮、石高 0.362、皮距 0.380、压顶 0.120
- 角色缩放、`camera_width` 10.8、链长 2.16 m、球三档半径 0.34→0.425→0.51 m 与质量 2.80 kg
- 已批经济/战斗键（含速度门 4 m/s、冲量门 1.15 Ns）一律不动
- 006 玩法循环不改
- 相机俯角 43° 与 v1.2 布局坐标继续有效，除非效果必须动；若必须动只能标「待拍板」，不得写成已决定

`CREATIVE_PLAN.md` 第九章两项建议改值只作观察，不得写入技术说明正文或契约，本轮不作修改。不要转抄该章建议数字。若把它们写进正文契约，本阶段失败。

不改已批经济 CONFIG。技术方案里不写改门。不以群岛工坊/研发编辑器 HTML 为底座，不把移动城堡的玩法、镜头或 16:9 编辑器壳做成 006。不现编资产，不为贴图改已冻尺度。抽帧与 3 秒 review 不是完整审片，不得写成整片已验。原片部分帧的双端球只作观感观察，不改单球三档循环。

禁止：不 resume 任何旧会话（名单见下）；不改写或删除其他课题的锁，也不改写已退出的历史锁（`RUNNING.lock`、`RUNNING_IMPLEMENT_v1_2.lock`、`RUNNING_REVISE_TECH_PLAN_v1_2.lock` 等）；不改共享 TASK、本 BRIEF 正文（工作目录副本的截止行除外，由 runner 追加；盒上 BRIEF 原件不得追加）或规则层；不改现网冻结 `TECH_PLAN.md` / `FREEZE_TECH_PLAN.md` / `CREATIVE_PLAN.md` / `inputs/CONFIG_APPROVED_SNAPSHOT.json` 字节；不外传公司资产，不付费、发布、上传、提交；本会话不实现、不出包、不录屏、不自冻、不交浩洋，不能写成能玩或已冻结。一律不得删除任何文件或目录（含 rm、Remove-Item、rd、del、清空、把文件改成空文件冒充清理）。缓存和临时目录一律留在工作目录。

## 必须回答如何达到已核效果目标四点
少设审核和限制，但仍须能被 Jarvis 核冻。必须回答：

1. 转圈时躯干、肩线、脚步跟着转，不能只靠左手 IK。不能只有铁链在甩。
2. 链球甩动的物理表现要明显更接近 006 原片；要能看出甩开、带得动、有份量。转圈、甩链、砸墙只对标 006 原片。指定研发录屏只作网页试玩的观感与完成度最低条，不当 006 动作样板，也不等另补 006 玩法录屏。
3. 用这种加强后的甩动，打过现有速度门 4 m/s 与冲量门 1.15 Ns，稳定砸开可破坏墙并走进去。技术方案里不写改门。若实现时加强后仍不能稳定砸开，方案里写明：先停报 Jarvis，不默改已批 CONFIG。
4. 美术明显更贴近 K2：角色必须用 v0.2 K2_SKIN（不另起底座）。写方案时对 `C:\Users\Administrator\playable_k2\k2_assets_raw\` 做一次如实盘点，不因此推迟开写；能转进包的建筑换多少换多少，缺口如实写进方案；换不了的建筑不要整屏停在纯色低模，用与 K2 协调的正式材质顶上。不现编资产，不为贴图改已冻尺度。

仍是 Three.js + Rapier、视觉与物理分离、固定步长 1/60、同输入可重播。交付口径仍是以后交可运行正式包，本会话只写方案。

## 硬门与验收
交付合格标准：写出可交 Jarvis 核冻的候选稿 `TECH_PLAN_v1_3.md`（标来源 Codex、版本、日期 Asia/Shanghai），简要说明如何在已冻边界内达到上述四点，而不是从零重写全部布局证明。

必须检查项：`STATUS_TECH_PLAN_v1_3.md`（中文 UTF-8）；`HEADER_TECH_PLAN_v1_3.json`；`EXIT_TECH_PLAN_v1_3.json`，字段 result（PASS|FAIL）、session、stage=WRITE_TECH_PLAN_v1_3、evidence 必须是对象列表 `[{check,path,sha256}, ...]`，禁止把 evidence 写成文件名字符串列表，禁止 evidence 为空列表还自称 PASS。未结 ASK 不可 PASS。第九章建议改值未写入技术说明正文契约。本会话不能写成能玩或已冻结。可选：`k2_assets_raw` 盘点记录。

谁能决定：本阶段只写候选技术说明。未由 Jarvis 核冻前不得开工实现，本会话不得自冻。涉及已冻数值的改动须浩洋批。若实现时加强甩动后仍不能稳定砸开，先停报 Jarvis，不默改已批 CONFIG。

## 浩洋最新原话（只留仍生效的）
- 要直接看 006 正式包；不要因不影响效果的细节停流程。
- 已实拖 v1.2 正式包后的效果意见：转圈时角色身体要跟着动，不能只有铁链在甩；链球甩动的物理表现要明显更接近 006 原片和研发录屏（研发录屏仍是观感/完成度最低标准）；墙要能砸开；美术风格要明显更贴近 K2。
- t1530u：技术方案须用 6.2 astra xmax 或 ultra。本步是写简要技术方案，申请 6.2 astra ultra / default，禁 priority；若 ultra 不可用，可用 max（即 xmax），必须如实写实际档位，不得默默降到 max 以下，不得购买。

## 档位与启动
申请 `gpt-6.2-astra` + effort `ultra` + `service_tier=default`，禁 priority。必须 `--ignore-user-config`（用户 config 现为 model=gpt-6.2-astra、model_reasoning_effort=max 且 windows.sandbox=elevated，ignore 后 elevated 会被丢掉），因此还要 CLI `-c windows.sandbox="elevated"` 和 `-s workspace-write`。HEADER 必须实核模型、effort、tier、priority_open=false，以及 sandbox.type 为 workspace-write；若仍是 read-only，立刻停、交回父端，不要静默重试改权限。不要改全局 config.toml，不要 danger-full-access，不要 bypass，不要 --resume。官方 exe 用现场 WindowsApps 官方二进制，不要用 `AppData\Local\OpenAI\Codex\bin` 或 `~\.local\bin\codex`。满载：同档每 10 分钟重试，最多 6 轮不降级，然后报父端。

## 禁 resume
必须新会话。禁止 resume 至少包括：`01a221c5-9595-71e1-b190-5009f74b976e`、`01a2216d`、`01a22165`、`01a220d8`、`01a21e20`、`01a21fac`、`01a21db6`、`01a21d0f`、`01a21bbb`，以及更早的 `01a21aff` / `01a21738` / `01a21712` / `01a21735` / `01a21746` / `01a21797` / `01a2132e` / `01a21690` / `01a21183`。本趟结束后也不要 resume 本趟新会话去开实现。

## 当前一步与下一步
当前一步：WRITE_TECH_PLAN_v1_3，只写简要技术方案候选。
下一步：交 Jarvis 核冻后再另开实现会话；本会话不得进入实现、不得自冻、不得出包、不得交浩洋。

## 已知软注
- 抽帧与 3 秒 review 不是完整审片，不得把局部帧写成整片已验。
- 指定研发录屏只作网页试玩观感/完成度最低条，不当 006 动作样板。
- k2_assets_raw 盘点如实写、不推迟开写；缺口如实交代。
- 可参考 v1.2 实现，但那是只读参照，不是本会话底座改写对象。

## 截止时间
HEADER_OK 北京时间 +90 分钟，实启前禁止造具体时刻，HEADER_OK 后由 runner 只把截止行追加到工作目录 BRIEF 副本，不要改盒上 BRIEF 原件。

## 只读范围
只读 AGENTS §6 摘录 + 工作流 v2 + 本 BRIEF + 效果目标/拍板 + 冻结 v1.2 + CONFIG/键 + K2 试装/资产盘点说明；不读 TASK 历史（除 BRIEF 指定的效果目标/拍板文件）。不得真实上传/提交/发布。hop=1，不得超过 3 层。

## 产物路径
工作目录内：`TECH_PLAN_v1_3.md`、`STATUS_TECH_PLAN_v1_3.md`、`HEADER_TECH_PLAN_v1_3.json`、`EXIT_TECH_PLAN_v1_3.json`。可选 k2_assets_raw 盘点记录。副本收回盒上 `/workspace/tasks/WEB_GAME_AI_RESKIN/workflow_v2_006_trial/write_techplan_v1_3/`，严禁覆盖现网冻结 `TECH_PLAN.md` 与 `FREEZE_TECH_PLAN.md` 以及任何旧 EXIT/锁/BRIEF 原件。
