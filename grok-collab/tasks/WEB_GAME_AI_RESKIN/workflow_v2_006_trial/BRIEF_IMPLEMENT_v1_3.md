# 006 工作流 v2 试跑 · 实现 BRIEF（冻结 v1.2 正文 + v1.3 增补）

阶段：IMPLEMENT_v1_3
hop=1
执行机：必须用公司 PC BJQJPC-0853（machineId `d812de87-cbd5-4df2-999c-d02ba6616ca1`）。不要自行改去家里电脑或 Mac。不要为等其他课题把本阶段停住，不要杀无关进程，尤其不要杀 ChatGPT 常驻 app-server / exec-server。
工作目录：必须用 `C:\Users\Administrator\codex-runs\006_workflow_v2_impl_v1_3`。必须是新目录、新会话。不要用 `006_workflow_v2_impl_v1_2` 或 `006_workflow_v2_techplan_v1_3` 当本轮工作目录，也不要改它们的已有字节。可将 v1.2 实现工程（只读拷贝，不删不移源目录）作起点拷进本目录。

## 目标一句话
另开官方 Codex 新会话，在 v1.2 已能跑的包上落实已冻 v1.3 增补，交出可在 Chrome／Edge 实拖的正式包（zip + 类似 v1.2 的 `start.cmd` 本地服务启动方式，不要要求双击 index.html）。本会话不得自称能玩或已交实拖。核冻不等于能玩或可交实拖。

## 当前版本与输入 SHA
实现只认冻结登记中的路径与 SHA256；拷入本目录后必须现场重算，须与下列完全一致，一字不改。不要改这些原件。

- 现网冻结登记（v1.2 正文 + v1.3 增补，21:58）：`FREEZE_TECH_PLAN.md` SHA256 `c142afd1551d05e0c9b1fd62517705a1ae47f44bdd0f39e475eecc83e89389c6`（8102 字节）
- 已冻结技术说明 v1.2 正文（字节未改）：`TECH_PLAN.md` SHA256 `c4b227eefd02d6edbedea0f1ce759f104f90d4aa326e464c39e06d1ac8e0cb49`（34285 字节）
- 已冻结技术说明增补 v1.3：`TECH_PLAN_v1_3.md` SHA256 `4743f1c87c51a93178c316c3ce5b1e979da99671e8bdd01fc72b5952a342d4fa`（8201 字节）
- v1.3 资产实盘：`K2_ASSETS_RAW_INVENTORY_v1_3.md` SHA256 `9d7199aa53e141bf6a2a09bc05529b96beed60f0f73ae2a870ed62fbedd316bf`（2192 字节）
- 已核效果目标：`EFFECT_GOALS_v1_3.md` SHA256 `248ebff00c7a10c21a321661983550609eb8454a44ef2e1f004e6e300b2901d7`（14960 字节）
- 三项拍板：`EFFECT_GOALS_v1_3_DECISIONS.md` SHA256 `0ccf6fd5ec3105e2736a828d624127498d6aee2d424abe0d0603fc59039f3c14`（1775 字节）
- 上一版 v1.2 冻结登记备份（只读对照）：`FREEZE_TECH_PLAN.md.bak_v1.2` SHA256 `7cdde285fe341846e270a74371e7382751961e697be8895812d786c7999ab5c9`（7013 字节）
- v1.1 对照备份（只读，不要当实现稿）：`TECH_PLAN.md.bak_freeze_v1_1` SHA256 `e52e57141e1eb6443c59570c30ded83ef1861624f612b7ba4348500df3d17646`（31105 字节）
- v1.0 对照备份（只读）：`TECH_PLAN.md.bak_freeze_v1` SHA256 `dff4ab1ff77a386a364d55d05719f931c5a0733a7d80183b1052dcca29ac3630`（21745 字节）
- 创意方案 v1（只用「做成什么样」，即第 I–VIII 章；第九章建议改值只作观察，不得落地）：`CREATIVE_PLAN.md` SHA256 `931f0ae9557ff55f69cece32a6c522283f6137ab98b784dda690af881f055a6f`
- 已批配置快照：`inputs/CONFIG_APPROVED_SNAPSHOT.json` SHA256 `90f61c67fe504c87a9a97a12175599a48a90c1f75df4ec43c38de57ec270862e`
- 已批运行键说明：`APPROVED_RUNTIME_KEYS.md` SHA256 `619258ea53bedafe74ee8c0d5e094d3d51c5d71bc3446d95f7fae946bcd18e71`；37 键子集 SHA256 `6692bf2eeac58582bce9ae276c38056c47527b664e3a574d97722a8a1259a096`
- AGENTS §6 摘录（只读）：`rules/AGENTS_SECTION6.md` SHA256 `ab5228150dcbe2a620ba8a189bb0e08a5a54e3463a4122c8f99b1f2f120c6c54`
- 工作流 v2（只读规则，不得当实现底座）：`rules/PLAYABLE_DEMO_WORKFLOW.md` SHA256 `dfac7e31571e4c60d7f9c4b6994d8efd81b948c35afd4fe6efcb62184e5f8a7a`
- K2 角色试装说明：`BRIEF_K2_SKIN_v02.md` SHA256 `0be379b187ad2446e8ae6105e58f185b6ee83e45ab8f01874a6186c934ae2e72`
- K2 资产盘点说明：`K2_ASSET_INTAKE.md` SHA256 `363029ce4ac15a8bc3de0c9e231b74b059a52cacf9339a0cf7153e9f74d4ec6b`
- K2 试装开工说明：`START_K2_SKIN.md` SHA256 `377ffb84c34ad4113e73aee478e0941dca3dc7356658df865a380738b8f39cca`
- 盒上底座包（只读，严禁覆盖）：`packages/006_v1.2_playable.zip` SHA256 `c538492f862a4a5e336450fd7de43bc33054ed93c0f5cbf0fe2a0a02e350eb05`。本机只读参照也可看 `C:\Users\Administrator\codex-runs\006_playable_packages\006_v1.2_playable.zip`，不要改它的字节。

原片与指定研发录屏只作路径引用，不要上传外部，也不要把视频拷进本工作目录。公司原片/模型/内部工程不默认上传外部 AI。
- 对标原片（盒上路径，只引用）：`/workspace/tasks/K2_REPLICA_INBOX/1614_3588154883786494088.mp4`
- 指定研发录屏（盒上路径，只引用）：`/workspace/tasks/WEB_GAME_AI_RESKIN/workflow_v2_006_trial/refs/rd_web_playable_min_bar_20261128.mp4`

## 本阶段底座
本轮底座是已冻结技术说明 v1.2 正文 + 已冻 v1.3 增补 + 已核效果目标与三项拍板 + 已冻 CONFIG。可把公司 PC `C:\Users\Administrator\codex-runs\006_workflow_v2_impl_v1_2` 的实现工程只读拷贝作起点（不删不移源目录，不改其已有字节）。不要在旧实现目录或写稿目录里接着改，不要 resume 任何旧会话。不以群岛工坊/研发编辑器 HTML、移动城堡玩法或 16:9 编辑器壳为底座。

## 冻结项与禁改项
只按已冻结 v1.2 正文与 v1.3 增补实现，不改玩法循环，不改已批经济 CONFIG，不改已冻尺度与双门：
- 墙顶 2.40 m；仓棚 0/1/2 级顶 3.00 / 3.42 / 3.84 m；牌楼梁顶 2.94 m；门洞梁下净高 2.30 m、门净宽 3.00 m
- 墙石、落地可收集砖、背运砖统一 0.561×0.362×0.420 m；砸法 6 皮、石高 0.362、皮距 0.380、压顶 0.120
- 角色缩放、`camera_width` 10.8、链长 2.16 m、球半径 0.34 / 0.425 / 0.51 m、质量 2.80 kg
- 已批经济/战斗键一律不动，含砸墙速度门 4 m/s 与冲量门 1.15 Ns
- 卸货 (−1.40, 3.60)、投币 (3.10, 4.00)、英雄开局 (0, 4.40)、升棚圆心 (−1.15, 1.25)、仓棚占地 X∈[−4.65,−1.85]、Z∈[2.0,5.2] 均不得改
- 相机仍为正交俯角 43°，偏移 (0, 16·tan43°, 16)
- 技术方案里不写、实现里也不改门。若镜头或坐标必须动，只列待拍板并停止交回，不得写成已决定，不得自批解冻

`CREATIVE_PLAN.md` 第九章两项建议改值只作观察，不得落地，不得写入实现契约、代码或配置。

发现技术说明有错，或必须动已冻尺度/经济账/双门：停止实现，在 `STATUS_IMPLEMENT_v1_3.md` / `EXIT_IMPLEMENT_v1_3.json` 写清问题，交回父端，不得自批解冻。

禁止：不 resume 任何旧会话（名单见下）；不改写或删除其他课题的锁，也不改写已退出的历史锁（`RUNNING.lock`、`RUNNING_IMPLEMENT.lock`、`RUNNING_IMPLEMENT_v1_1.lock`、`RUNNING_IMPLEMENT_v1_2.lock`、`RUNNING_REVISE_TECH_PLAN.lock`、`RUNNING_REVISE_TECH_PLAN_v1_2.lock`、`RUNNING_WRITE_TECH_PLAN_v1_3.lock` 等）；不改共享 TASK、本 BRIEF 正文（工作目录副本的截止行除外，由 runner 追加；盒上 BRIEF 原件不得追加）或规则层；不改现网冻结 `TECH_PLAN.md` / `TECH_PLAN_v1_3.md` / `FREEZE_TECH_PLAN.md` / `CREATIVE_PLAN.md` / `inputs/CONFIG_APPROVED_SNAPSHOT.json` 字节；不覆盖底座包 `006_v1.2_playable.zip`；不外传公司资产，不付费、发布、上传、提交；不建通用编辑器，不套 Phaser 产品试玩主线，不启 T-2，不跑正式素材录屏发布流水。一律不得删除任何文件或目录（含 rm、Remove-Item、rd、del、清空、把文件改成空文件冒充清理）。缓存和临时目录一律留在工作目录。收口锁只写 `state=exited`，不要删锁文件。不要杀任何进程。不抢内部 hub:60423，不读 token。

## 本阶段要做什么
在 v1.2 已能跑的包上落实已冻 v1.3 增补，不改玩法循环，不改已批经济 CONFIG，不改已冻尺度与双门。

1. 人带着链转：行进方向与挥动转角分开；按住时从当前姿势累进连续转角，原地能转；髋带动躯干转向，支撑脚着地段留在原位。手臂 IK 贴到与模拟相同的唯一世界握点；关闭手臂修正后也应读得出人在转。
2. 握把发力甩开、有牵引、有份量。传力沿用 v1.2 运动学握把、八段动态链和单个动态 CCD 球，由 Rapier 求解。转圈、甩链、砸墙只对标 006 原片。指定研发录屏只作观感与完成度最低条，不当 006 动作样板，也不等另补 006 玩法录屏。不引入群岛工坊 HTML、移动城堡玩法或 16:9 编辑器壳。玩法仍为单球三档。
3. 砸墙进房：沿用双门 4 m/s 与 1.15 Ns，**不改门**。用加强后的甩动砸开 `A-front` 实砖，再从同一破口走进 A 房。**若加强甩动后实拖仍不能稳定砸开，先停并在 STATUS/EXIT 如实写明该次输入、撞点、两项实测值及破段结果，交回父端待报 Jarvis，不默改已批 CONFIG。**
4. 角色必须用 v0.2 K2_SKIN（英雄与三名幸存者）。建筑能从授权来源转进包的逐件替换；缺网格部位保留冻结外壳，用与 K2 协调的正式材质覆盖。不现编资产，不为贴图改已冻尺度。不等建筑凑齐再交包。交包时分列实换模型、正式材质覆盖和剩余缺口。盘点结论见 `K2_ASSETS_RAW_INVENTORY_v1_3.md`：散装 93 FBX 均为角色/配件，0 GLB/glTF，未核出可直接进包的仓棚/牌楼/可破砖墙/铺地。不要把 UE 归档入口写成成品。本机盘点路径：`C:\Users\Administrator\playable_k2\k2_assets_raw\`。

不要因不影响效果的细节停流程（例如 v1.2 曾观察的砖横移 0.138 m、链偏差约 85 mm、无头取证）。不要只交截图或短录屏就停。软件渲染/Headless 不能代替能玩；包须能在桌面 Chrome/Edge 打开出游戏画面。本会话不得自称能玩或已交实拖。

## 硬门与验收
硬约束：Three.js + Rapier；视觉与物理分离；单一固定步长按技术说明（1/60 累加器）；导出名契约以冻结技术说明为准；禁止读错后静默走回退布局。

交付合格标准：交出可运行正式包（zip + 启动方式，类似 v1.2 的 `start.cmd` 本地服务，不要要求双击 index.html），落实 v1.2 正文第 1–8 节已钉死的契约与 v1.3 增补四点，并写清交包缺口清单。对照图、评审视频或试跑录屏只留在本工作目录证据里，不能代替正式包。

必须检查项：`STATUS_IMPLEMENT_v1_3.md`（中文 UTF-8）；`HEADER_IMPLEMENT_v1_3.json`；`EXIT_IMPLEMENT_v1_3.json`，字段 result（PASS|FAIL）、session、stage=IMPLEMENT_v1_3、evidence 必须是对象列表 `[{check,path,sha256}, ...]`，禁止把 evidence 写成文件名字符串列表，禁止 evidence 为空列表还自称 PASS。未结 ASK 不可 PASS。不要把 Codex 或 STATUS 自称 PASS 当成官方结论；官方 EXIT 由 runner 校验后写定。依据文件不要求 mtime 晚于 HEADER，该门只适用于本会话产出；SHA 仍须重算一致。覆盖前保留会话原件，绝不要改写成 PASS 凑门。另须交出：可运行正式包（新包，不要覆盖 `006_v1.2_playable.zip`）；交包缺口清单 `PACKAGE_GAPS_IMPLEMENT_v1_3.md`（分列实换模型、正式材质覆盖、剩余缺口）；默认 9:16 评审视频（若能出，不能代替正式包）。

档位：申请 `gpt-6.2-sol` + effort `max` + `service_tier=default`，禁 priority。必须 `--ignore-user-config`，并加 CLI `-c windows.sandbox="elevated"` 与 `-s workspace-write`。HEADER 必须实核模型、effort、tier、priority_open=false，以及 sandbox.type 为 workspace-write；若仍是 read-only，立刻停、交回，不要再试探权限，不要改全局 config.toml。不要 danger-full-access，不要 bypass，不要 --resume。官方 exe 用现场 WindowsApps 官方二进制，不要用 `AppData\Local\OpenAI\Codex\bin` 或 `~\.local\bin\codex`。满载：同档每 10 分钟重试，最多 6 轮不降级，然后报父端。不匹配即停，无静默回退、不得默默降档。截止：HEADER_OK 起 90 分钟。FAIL/ASK 不自动重开。HEADER_OK 把会话 id、HEADER 时刻和截止时刻交回父端，由 Jarvis 建一次截止核收例程（只作兜底）；本岗不得自建第二份截止。官方 EXIT 一写到工作目录，制作线须立刻交回，不必等到截止例程。

谁能决定：涉及已冻数值的改动须浩洋批。发现技术说明有错则停止并交回修订、重新冻结。若加强甩动后仍不能稳定砸开，先停报父端/待交 Jarvis，不默改已批 CONFIG。本会话不能写成能玩或已交实拖。

## 浩洋最新原话（只留仍生效的）
- 要直接看 006 正式包；不要因不影响效果的细节停流程。不要只交截图或短录屏就停。
- 已实拖 v1.2 正式包后的效果意见：转圈时角色身体要跟着动，不能只有铁链在甩；链球甩动的物理表现要明显更接近 006 原片（研发录屏仍是观感/完成度最低标准）；墙要能砸开；美术风格要明显更贴近 K2。
- t1530u：实现可以（且本轮默认）用 6.2 sol max。

## 档位与启动
申请 `gpt-6.2-sol` + effort `max` + `service_tier=default`，禁 priority。启动形如：`codex exec --ignore-user-config --skip-git-repo-check -s workspace-write -m gpt-6.2-sol -c model_reasoning_effort="max" -c service_tier="default" -c windows.sandbox="elevated" -C <workdir>`。可保留 `--json --color never`、`project_doc_max_bytes=0`。

## 禁 resume
必须新会话。禁止 resume 至少包括：本轮写稿 `01a22267-cf2f-7252-b9ba-0b8edfdecee5`、hop3 `01a221c5-9595-71e1-b190-5009f74b976e`、`01a2216d`、`01a22165`、`01a220d8`、`01a21e20`、`01a21fac`、`01a21db6`、`01a21d0f`、`01a21bbb`，以及更早的 `01a21aff` / `01a21738` / `01a21712` / `01a21735` / `01a21746` / `01a21797` / `01a2132e` / `01a21690` / `01a21183`。本趟结束后也不要 resume 本趟新会话去开下一轮。

## 当前一步与下一步
当前一步：IMPLEMENT_v1_3，落实已冻 v1.3 增补并交出可运行正式包。
下一步：官方 EXIT 交回父端；本会话不得自称能玩或已交实拖，不得自冻、不得改已批 CONFIG，不得直接发给浩洋。

## 已知软注
- 抽帧与局部帧不是完整审片，不得写成整片已验。
- 指定研发录屏只作网页试玩观感/完成度最低条，不当 006 动作样板。
- k2_assets_raw 已有实盘，不等建筑凑齐再交包；缺口如实交代。
- v1.2 实现只作起点拷贝，源目录只读。

## 截止时间
HEADER_OK 北京时间 +90 分钟，实启前禁止造具体时刻，HEADER_OK 后由 runner 只把截止行追加到工作目录 BRIEF 副本，不要改盒上 BRIEF 原件。

## 只读范围
只读 AGENTS §6 摘录 + 工作流 v2 + 本 BRIEF + 冻结登记表内文件 + CONFIG/键 + K2 试装说明；不读 TASK 历史（除 BRIEF 指定）。不得真实上传/提交/发布。hop=1，不得超过 3 层。

## 产物路径
工作目录内：可运行正式包（建议 `006_v1.3_playable.zip`，须含 `start.cmd` 或同等本地服务启动方式）、`STATUS_IMPLEMENT_v1_3.md`、`HEADER_IMPLEMENT_v1_3.json`、`EXIT_IMPLEMENT_v1_3.json`、`PACKAGE_GAPS_IMPLEMENT_v1_3.md`；默认 9:16 评审视频（若能出）。副本收回盒上 `/workspace/tasks/WEB_GAME_AI_RESKIN/workflow_v2_006_trial/implement_v1_3/`，新包另存 `packages/`（不要覆盖 `packages/006_v1.2_playable.zip`）。严禁覆盖现网冻结正文与登记、旧 BRIEF/EXIT/锁。
