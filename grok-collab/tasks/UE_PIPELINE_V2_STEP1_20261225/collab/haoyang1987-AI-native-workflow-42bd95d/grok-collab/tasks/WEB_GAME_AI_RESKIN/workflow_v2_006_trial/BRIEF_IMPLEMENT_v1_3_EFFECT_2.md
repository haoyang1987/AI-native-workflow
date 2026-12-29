# 006 工作流 v2 试跑 · 实现 BRIEF（v1.3 效果收口 · EFFECT_2）

阶段：IMPLEMENT_v1_3_EFFECT_2
hop=1
执行机：本趟实际机位为 Mac HaoyangMacBook Pro（machineId `1c4e281f-300d-4b31-ae1e-6f044a08cd59`，用户 `zhaohaoyang`，家目录 `/Users/zhaohaoyang`）。启动当下再查：公司 PC BJQJPC-0853（machineId `d812de87-cbd5-4df2-999c-d02ba6616ca1`）仍有 LogonUI.exe（PID 66460，2026-11-29 08:19:14 Asia/Shanghai），未在公司 PC 启动。家里电脑 WIN-20261115RFX（machineId `087ab802-b470-4619-a432-169f1d9776e8`）未锁屏，但本趟不得在家里电脑开实现或再空跑（上一趟官方 EXIT=FAIL，会话 `01a223d1-aed0-7513-91b5-546f0debecf0`，reason=EXEC_REAL_POLICY_REJECTION，`CryptUnprotectData failed: 2148073483`；同套已授权 flags 在未锁屏探查会话 `01a2249e-bf2e-72e3-8c8f-584f184344f7` 仍失败）。Mac 保持锁屏，用官方 CLI 后台启动；不要抢前台，不要解锁，不要往主屏发键。不要杀无关进程，尤其不要杀 ChatGPT 常驻 app-server / exec-server。不要改家里电脑沙箱策略，不要改全局 config.toml。
工作目录：必须用 Mac 新目录 `/Users/zhaohaoyang/Documents/Codex/2026-11-29/006_workflow_v2_impl_v1_3_effect_2`。必须是新目录、新会话。不要用探查目录 `/Users/zhaohaoyang/Documents/Codex/2026-11-29/006_exec_probe_mac` 当工程，也不要 resume 探查会话 `01a224ac-913e-7951-9501-b0e2e0e0e2a3`。不要在 `006_workflow_v2_impl_v1_3`、`006_workflow_v2_impl_v1_3_effect`、`006_workflow_v2_impl_v1_2`、`006_workflow_v2_techplan_v1_3` 或桌面核验目录里接着改，也不要改它们的已有字节。起点为上一版 v1.3 实现工程只读瘦包拷贝（公司 PC 源目录 `C:\Users\Administrator\codex-runs\006_workflow_v2_impl_v1_3` 打出的瘦包，不删不移不改源目录；本趟现场重算 SHA256 `5a0aff2786b17317b149758c5a5bc616b42a60f8ffdfccf35b6606fd3a506aed`，28758179 字节，与公司 PC `_transfer` 原件及盒上拷贝一致）。不要把官方 zip 当起点解压。

## 目标一句话
另开官方 Codex 新会话，只按已冻 v1.3 技术方案（`TECH_PLAN.md` 正文 + `TECH_PLAN_v1_3.md` 四处增补）把第 8 轮桌面手拖暴露的效果做出来，交出新的可运行包（新 SHA）。本会话不得自称能玩或已交实拖，不得把当前或旧官方 zip 交给浩洋。

## 当前版本与输入 SHA
实现只认冻结登记中的路径与 SHA256；拷入本目录后必须现场重算，须与下列完全一致，一字不改。不要改这些原件。

- 现网冻结登记（v1.2 正文 + v1.3 增补，21:58）：`FREEZE_TECH_PLAN.md` SHA256 `c142afd1551d05e0c9b1fd62517705a1ae47f44bdd0f39e475eecc83e89389c6`（8102 字节）
- 已冻结技术说明 v1.2 正文（字节未改）：`TECH_PLAN.md` SHA256 `c4b227eefd02d6edbedea0f1ce759f104f90d4aa326e464c39e06d1ac8e0cb49`（34285 字节）
- 已冻结技术说明增补 v1.3：`TECH_PLAN_v1_3.md` SHA256 `4743f1c87c51a93178c316c3ce5b1e979da99671e8bdd01fc72b5952a342d4fa`（8201 字节）
- v1.3 资产实盘：`K2_ASSETS_RAW_INVENTORY_v1_3.md` SHA256 `9d7199aa53e141bf6a2a09bc05529b96beed60f0f73ae2a870ed62fbedd316bf`（2192 字节）
- 已核效果目标：`EFFECT_GOALS_v1_3.md` SHA256 `248ebff00c7a10c21a321661983550609eb8454a44ef2e1f004e6e300b2901d7`（14960 字节）
- 三项拍板：`EFFECT_GOALS_v1_3_DECISIONS.md` SHA256 `0ccf6fd5ec3105e2736a828d624127498d6aee2d424abe0d0603fc59039f3c14`（1775 字节）
- 已批配置快照：`inputs/CONFIG_APPROVED_SNAPSHOT.json` SHA256 `90f61c67fe504c87a9a97a12175599a48a90c1f75df4ec43c38de57ec270862e`
- 已批运行键说明：`APPROVED_RUNTIME_KEYS.md` SHA256 `619258ea53bedafe74ee8c0d5e094d3d51c5d71bc3446d95f7fae946bcd18e71`；37 键子集 SHA256 `6692bf2eeac58582bce9ae276c38056c47527b664e3a574d97722a8a1259a096`
- AGENTS §6 摘录（只读）：`rules/AGENTS_SECTION6.md` SHA256 `ab5228150dcbe2a620ba8a189bb0e08a5a54e3463a4122c8f99b1f2f120c6c54`
- 工作流 v2（只读规则，不得当实现底座）：`rules/PLAYABLE_DEMO_WORKFLOW.md` SHA256 `dfac7e31571e4c60d7f9c4b6994d8efd81b948c35afd4fe6efcb62184e5f8a7a`
- K2 角色试装说明：`BRIEF_K2_SKIN_v02.md` SHA256 `0be379b187ad2446e8ae6105e58f185b6ee83e45ab8f01874a6186c934ae2e72`
- 上一版 v1.3 官方包（只读，严禁改写或覆盖）：`packages/006_v1.3_playable.zip` 与 `implement_v1_3/006_v1.3_playable.zip` SHA256 `fedc7782c29faa52b5eed3823512ed44db76b4b3f921edba09ada7399e4b1712`（6338422 字节）。其官方 EXIT=FAIL 原件也不要改写。
- 上一版 v1.2 正式包（只读，严禁覆盖）：`packages/006_v1.2_playable.zip` SHA256 `c538492f862a4a5e336450fd7de43bc33054ed93c0f5cbf0fe2a0a02e350eb05`

原片与指定研发录屏只作路径引用，不要上传外部，也不要把视频拷进本工作目录。公司原片/模型/内部工程不默认上传外部 AI。
- 对标原片（盒上路径，只引用）：`/workspace/tasks/K2_REPLICA_INBOX/1614_3588154883786494088.mp4`
- 指定研发录屏（盒上路径，只引用）：`/workspace/tasks/WEB_GAME_AI_RESKIN/workflow_v2_006_trial/refs/rd_web_playable_min_bar_20261128.mp4`

第 8 轮桌面手拖证据（只读对照，不要改写 r1–r8 任何文件）：目录 `implement_v1_3/desktop_verify_r8/`。确认站在内侧北砖墙前：`05b_walk4_after.png` SHA256 `ae92cfeee17139760f14958a85883f212ff018c6deaa5fb8647150b591c0b4b1`；纠正后砸墙站位：`08c_nudge_east_after.png` SHA256 `23e829edfaa5601d0b7db3b16dfcb2a0c98ff589a4c35571d5b81b01421f8f63`；第四次加强甩后墙仍完好：`09d_smash4_inner_wall_after.png` SHA256 `730ea8ccad4c0c11c39d6a18d2f26e02de4904091a738995957bc999d0704366`；结束帧：`12_final.png` SHA256 `fc22439a50f2663746047c73961d05c321eba4b9183f67b4f6994ff4a519b010`。该墙是穿过牌楼进入内侧院子后、连向下一间房、墙后有女人和骷髅的那面厚北砖墙。

## 本阶段底座
本轮底座是已冻结技术说明 v1.2 正文 + 已冻 v1.3 增补 + 已核效果目标与三项拍板 + 已冻 CONFIG，以及上一版 v1.3 实现工程的只读拷贝（公司 PC 源目录 `C:\Users\Administrator\codex-runs\006_workflow_v2_impl_v1_3`，不删不移不改其已有字节）。不要 resume 任何旧会话。不要再对同一份 `fedc7782…` zip 做桌面手拖。不以群岛工坊/研发编辑器 HTML、移动城堡玩法或 16:9 编辑器壳为底座。不另写一版技术说明，不改冻结文档字节。

## 冻结项与禁改项
只按已冻结 v1.2 正文与 v1.3 增补实现，不改玩法循环，不改已批经济 CONFIG，不改已冻尺度与双门：
- 墙顶 2.40 m；仓棚 0/1/2 级顶 3.00 / 3.42 / 3.84 m；牌楼梁顶 2.94 m；门洞梁下净高 2.30 m、门净宽 3.00 m
- 墙石、落地可收集砖、背运砖统一 0.561×0.362×0.420 m；砌法 6 皮、石高 0.362、皮距 0.380、压顶 0.120
- 角色缩放、`camera_width` 10.8、链长 2.16 m、球半径 0.34 / 0.425 / 0.51 m、质量 2.80 kg
- 已批经济/战斗键一律不动，含砸墙速度门 4 m/s 与冲量门 1.15 Ns
- 卸货 (−1.40, 3.60)、投币 (3.10, 4.00)、英雄开局 (0, 4.40)、升棚圆心 (−1.15, 1.25)、仓棚占地 X∈[−4.65,−1.85]、Z∈[2.0,5.2] 均不得改
- 相机仍为正交俯角 43°，偏移 (0, 16·tan43°, 16)
- 技术方案里不写、实现里也不改门。若镜头或坐标必须动，只列待拍板并停止交回，不得写成已决定，不得自批解冻

`CREATIVE_PLAN.md` 第九章两项建议改值只作观察，不得落地，不得写入实现契约、代码或配置。

发现技术说明有错，或必须动已冻尺度/经济账/双门：停止实现，在 `STATUS_IMPLEMENT_v1_3_EFFECT_2.md` / `EXIT_IMPLEMENT_v1_3_EFFECT_2.json` 写清问题，交回父端，不得自批解冻，也不要再静默重开一轮实现。

禁止：不 resume 任何旧会话（名单见下）；不改写或删除其他课题的锁，也不改写已退出的历史锁（含 `RUNNING_IMPLEMENT_v1_3.lock`、`RUNNING_IMPLEMENT_v1_3_EFFECT.lock` 及其 `.home_live` / header 快照、`RUNNING.lock`、`RUNNING_IMPLEMENT.lock`、`RUNNING_IMPLEMENT_v1_1.lock`、`RUNNING_IMPLEMENT_v1_2.lock`、`RUNNING_REVISE_TECH_PLAN.lock`、`RUNNING_REVISE_TECH_PLAN_v1_2.lock`、`RUNNING_WRITE_TECH_PLAN_v1_3.lock`、`RUNNING_V05_BRICK.lock`，以及旧 EXIT `EXIT_IMPLEMENT_v1_3_EFFECT.json` 等）；不改共享 TASK、本 BRIEF 正文（工作目录副本的截止行除外，由 runner 追加；盒上 BRIEF 原件不得追加）或规则层；不改现网冻结 `TECH_PLAN.md` / `TECH_PLAN_v1_3.md` / `FREEZE_TECH_PLAN.md` / `CREATIVE_PLAN.md` / `inputs/CONFIG_APPROVED_SNAPSHOT.json` 字节；不覆盖上一版官方包 `006_v1.3_playable.zip`（`fedc7782…`）及其 EXIT 原件，也不覆盖 `006_v1.2_playable.zip`；不外传公司资产，不付费、发布、上传、提交；不建通用编辑器，不套 Phaser 产品试玩主线，不启 T-2，不跑正式素材录屏发布流水。一律不得删除任何文件或目录（含 rm、Remove-Item、rd、del、清空、把文件改成空文件冒充清理）。缓存和临时目录一律留在工作目录。收口锁只写 `state=exited`，不要删锁文件。不要杀任何进程。不抢内部 hub:60423，不读 token。不要先改启动器、不要把包交浩洋。

## 本阶段要做什么
先查清第 8 轮那面内侧北砖墙砸不开的原因，再在不改 CONFIG 的前提下把四点效果做出来。不要因不影响效果的细节停流程。技术方案尽量简单，不要设过多审核与限制。

查因（必须先写进 STATUS，再动手改）：
1. 这面墙是不是关卡里的可破 `A-front`。
2. 加强甩动是否打到这面墙上。
3. 速度/冲量有没有达到已批双门 4 m/s 与 1.15 Ns。

若查下来必须改门才能砸开：停住，把该次输入、撞点、两项实测值和结论写入 STATUS/EXIT，交回父端待报 Jarvis，不要默改 CONFIG，也不要再静默重开一轮实现。

然后在不改 CONFIG 数值的前提下修物理、碰撞或发力，落实：
1. 人带着链转完整链弧，身体跟着转，不是只有链在甩。
2. 握把发力甩开。传力沿用已冻方案：运动学握把、八段动态链和单个动态 CCD 球，由 Rapier 求解。转圈、甩链、砸墙只对标 006 原片。指定研发录屏只作观感与完成度最低条，不当 006 动作样板。
3. 沿用已批双门，加强甩动须能砸开第 8 轮确认的那面内侧北砖墙，并从同一破口进房。
4. 继续用已可见的 v0.2 K2_SKIN（英雄与幸存者），不要回退。不要为补建筑再整屏停在纯色低模。不等建筑凑齐再交包。

本会话不得自称能玩或已交实拖。不要再对同一份 `fedc7782…` zip 做第 9 轮桌面手拖。软件渲染/Headless 不能代替能玩。若本会话官方 EXIT 仍只是沙箱 GPU 出画问题（例如 Chrome/Edge 子进程 `0xC0000022`），不要在沙箱里重试出画；把新包和证据交回，由父端走真实桌面核验。新包必须另记 SHA，不得改写 `fedc7782…` 原件。启动器改成纯 ASCII CRLF `start.cmd` + PowerShell `serve.ps1` HttpListener（不依赖 Python）这一步留到交浩洋前，本会话不要先改、也不要因此停住出包。

## 硬门与验收
硬约束：Three.js + Rapier；视觉与物理分离；单一固定步长按技术说明（1/60 累加器）；导出名契约以冻结技术说明为准；禁止读错后静默走回退布局。

交付合格标准：交出新的可运行包（zip + 本地服务启动方式，新 SHA，不要覆盖 `006_v1.3_playable.zip` 或 `006_v1.2_playable.zip`），落实上述四点效果，并写清交包缺口与砸墙查因。对照图或试跑录屏只留在本工作目录证据里，不能代替新包，也不能写成已交实拖。

必须检查项：`STATUS_IMPLEMENT_v1_3_EFFECT_2.md`（中文 UTF-8）；`HEADER_IMPLEMENT_v1_3_EFFECT_2.json`；`EXIT_IMPLEMENT_v1_3_EFFECT_2.json`，字段 result（PASS|FAIL）、session、stage=`IMPLEMENT_v1_3_EFFECT_2`、evidence 必须是对象列表 `[{check,path,sha256}, ...]`，禁止把 evidence 写成文件名字符串列表，禁止 evidence 为空列表还自称 PASS。未结 ASK 不可 PASS。不要把 Codex 或 STATUS 自称 PASS 当成官方结论；官方 EXIT 由 runner 校验后写定。依据文件不要求 mtime 晚于 HEADER，该门只适用于本会话产出；SHA 仍须重算一致。覆盖前保留会话原件，绝不要改写成 PASS 凑门。另须交出：新包（建议 `006_v1.3_effect_2_playable.zip`）；查因与缺口清单 `PACKAGE_GAPS_IMPLEMENT_v1_3_EFFECT_2.md`（须写清该墙是否为可破 A-front、是否打到墙上、速度/冲量实测）。沙箱出画不是本阶段硬门；沙箱 GPU 失败时仍须交出新包和查因，EXIT 写明原因，不要为出画在沙箱里空转。

档位：申请 `gpt-6.2-sol` + effort `max` + `service_tier=default`，禁 priority。必须 `--ignore-user-config`，并加 `-s workspace-write`。本趟在 Mac 启动，不要带 `windows.sandbox`（那是 Windows 参数）。HEADER 必须实核模型、effort、tier、priority_open=false，以及 sandbox.type 为 workspace-write；若仍是 read-only，立刻停、交回，不要再试探权限，不要改全局 config.toml。不要 danger-full-access，不要 bypass，不要 --resume。官方 exe 用 `/Applications/ChatGPT.app/Contents/Resources/codex-cli/CodexCLI.app/Contents/MacOS/codex`，不要用 `/Users/zhaohaoyang/.local/bin/codex`。满载：同档每 10 分钟重试，最多 6 轮不降级，然后报父端，不要自行改回家里电脑开实现。不匹配即停，无静默回退、不得默默降档。截止：HEADER_OK 起 90 分钟。FAIL/ASK 不自动重开。HEADER_OK 把会话 id、HEADER 时刻和截止时刻交回父端；本岗与本会话都不得自建截止例程或周期性看守。官方 EXIT 一写到工作目录，制作线须立刻交回，不必空等。

谁能决定：涉及已冻数值的改动须浩洋批。若查下来必须改门才能砸开，先停报父端/待交 Jarvis，不默改已批 CONFIG。本会话不能写成能玩或已交实拖。

## 浩洋最新原话（只留仍生效的）
- 要直接看 006 正式包；不要因不影响效果的细节停流程。不要只交截图或短录屏就停。
- 已实拖 v1.2 正式包后的效果意见：转圈时角色身体要跟着动，不能只有铁链在甩；链球甩动的物理表现要明显更接近 006 原片（研发录屏仍是观感/完成度最低标准）；墙要能砸开；美术风格要明显更贴近 K2。
- 实现可以（且本轮默认）用 6.2 sol max。

## 档位与启动
申请 `gpt-6.2-sol` + effort `max` + `service_tier=default`，禁 priority。启动形如：`codex exec --ignore-user-config --skip-git-repo-check -s workspace-write -m gpt-6.2-sol -c model_reasoning_effort="max" -c service_tier="default" -C <workdir>`。可保留 `--json --color never`、`project_doc_max_bytes=0`。不要带 `windows.sandbox`。官方 exe 用上述 ChatGPT.app 自带二进制。

## 禁 resume
必须新会话。禁止 resume 至少包括：上一趟效果收口失败会话 `01a223d1-aed0-7513-91b5-546f0debecf0`、家里电脑探查会话 `01a2249e-bf2e-72e3-8c8f-584f184344f7`、本趟 Mac 探查会话 `01a224ac-913e-7951-9501-b0e2e0e0e2a3`，以及原名单：上一版实现 `01a2227d-aab6-7941-bb08-7178642656ec`、写稿 `01a22267-cf2f-7252-b9ba-0b8edfdecee5`、hop3 `01a221c5-9595-71e1-b190-5009f74b976e`、`01a2216d`、`01a22165`、`01a220d8`、`01a21e20`、`01a21fac`、`01a21db6`、`01a21d0f`、`01a21bbb`，以及更早的 `01a21aff` / `01a21738` / `01a21712` / `01a21735` / `01a21746` / `01a21797` / `01a2132e` / `01a21690` / `01a21183`。不要在这些旧会话上开 hop2。本趟结束后也不要 resume 本趟新会话去开下一轮。

## 当前一步与下一步
当前一步：IMPLEMENT_v1_3_EFFECT_2，查清砸墙原因并落实四点效果，交出新包。
下一步：官方 EXIT 交回父端；本会话不得自称能玩或已交实拖，不得自冻、不得改已批 CONFIG，不得直接发给浩洋。若沙箱出画失败，把新包交回后由父端走真实桌面核验。

## 已知软注
- 抽帧与局部帧不是完整审片，不得写成整片已验。
- 指定研发录屏只作网页试玩观感/完成度最低条，不当 006 动作样板。
- 第 8 轮 `PLAY_RESULT=RAN` 不表示四点打满，也不是能玩或可交实拖。
- 上一版 v1.3 实现工程只作起点拷贝，源目录只读。官方 FAIL 原件与 `fedc7782…` 不改写。
- 上一趟 IMPLEMENT_v1_3_EFFECT 官方 EXIT=FAIL（会话 `01a223d1`，reason=EXEC_REAL_POLICY_REJECTION，`CryptUnprotectData failed: 2148073483`）；家里电脑探查会话 `01a2249e` 同样失败。本趟不得在家里电脑再空跑，不得 resume 上述会话，也不得 resume Mac 探查会话 `01a224ac`。
- 链节线性阻尼 0.12→0.80 父端已接受，不必回改。

## 截止时间
HEADER_OK 北京时间 +90 分钟，实启前禁止造具体时刻，HEADER_OK 后由 runner 只把截止行追加到工作目录 BRIEF 副本，不要改盒上 BRIEF 原件。本岗不自建截止例程。

## 只读范围
只读 AGENTS §6 摘录 + 工作流 v2 + 本 BRIEF + 冻结登记表内文件 + CONFIG/键 + K2 试装说明 + 第 8 轮指定静帧；不读 TASK 历史（除 BRIEF 指定）。不得真实上传/提交/发布。hop=1，不得超过 3 层。

## 产物路径
工作目录内：新包（建议 `006_v1.3_effect_2_playable.zip`）、`STATUS_IMPLEMENT_v1_3_EFFECT_2.md`、`HEADER_IMPLEMENT_v1_3_EFFECT_2.json`、`EXIT_IMPLEMENT_v1_3_EFFECT_2.json`、`PACKAGE_GAPS_IMPLEMENT_v1_3_EFFECT_2.md`。副本收回盒上 `/workspace/tasks/WEB_GAME_AI_RESKIN/workflow_v2_006_trial/implement_v1_3_effect_2/`，新包另存 `packages/`（不要覆盖 `packages/006_v1.3_playable.zip` 或 `packages/006_v1.2_playable.zip`）。严禁覆盖现网冻结正文与登记、旧 BRIEF/EXIT/锁、r1–r8 桌面核验证据。
