# 006 工作流 v2 试跑 · 实现 BRIEF（v1.3 效果收口 · EFFECT_3）

阶段：IMPLEMENT_v1_3_EFFECT_3
hop=1
执行机：本趟机位为 Mac HaoyangMacBook Pro（machineId `1c4e281f-300d-4b31-ae1e-6f044a08cd59`，用户 `zhaohaoyang`，家目录 `/Users/zhaohaoyang`）。公司 PC BJQJPC-0853（machineId `d812de87-cbd5-4df2-999c-d02ba6616ca1`）正在跑 007 SEAM_R1，不要抢、不要在该公司 PC 开本趟实现，不要杀其进程。家里电脑 WIN-20261115RFX（machineId `087ab802-b470-4619-a432-169f1d9776e8`）只留作日后真实桌面手拖，不要再用同一套 Windows flags 开 Codex 实现，不要改家里电脑沙箱。Mac 可保持锁屏，用官方 CLI 后台启动；不要抢前台，不要解锁，不要往主屏发键。不要杀无关进程，尤其不要杀 ChatGPT 常驻 app-server / exec-server，也不要杀 007 相关进程。不要改全局 config.toml。不要占用 007 候选目录 `/Users/zhaohaoyang/Documents/Codex/2026-11-29/K2_007A01_seam_r1`。
工作目录：必须用 Mac 新目录 `/Users/zhaohaoyang/Documents/Codex/2026-11-29/006_workflow_v2_impl_v1_3_effect_3`。必须是新目录、新会话。不要在 `006_workflow_v2_impl_v1_3_effect_2`、`006_workflow_v2_impl_v1_3_effect`、`006_workflow_v2_impl_v1_3`、`006_workflow_v2_impl_v1_2`、`006_exec_probe_mac` 或任何桌面核验目录里接着改，也不要改它们的已有字节。起点为 EFFECT_2 工程只读瘦包拷贝（Mac 源目录 `/Users/zhaohaoyang/Documents/Codex/2026-11-29/006_workflow_v2_impl_v1_3_effect_2`，不删不移不改源目录；瘦包现场重算 SHA 并记入 SOURCE_COPY_RECEIPT）。不要把官方 zip `de60ea68c820eba1404a0dad21148c20979ac4838a5e70259f85f277d1a6cc7f` 当起点解压，也不要改写它。不要用更早的 v1.3 瘦包 `5a0aff2786b17317b149758c5a5bc616b42a60f8ffdfccf35b6606fd3a506aed` 当本趟起点。

## 目标一句话
另开官方 Codex 新会话，只收口第 1 点（人带着链转完整链弧，身体跟着转），在不回退第 2、3、4 点的前提下交出新的可运行包（新 SHA）。本会话不得自称能玩或已交实拖，不得把此包或旧官方 zip 交给浩洋，不得对同一份 `de60ea68…` zip 再做第 11 轮手拖。

## 当前版本与输入 SHA
实现只认冻结登记中的路径与 SHA256；拷入本目录后必须现场重算，须与下列完全一致，一字不改。不要改这些原件。

- 现网冻结登记：`FREEZE_TECH_PLAN.md` SHA256 `c142afd1551d05e0c9b1fd62517705a1ae47f44bdd0f39e475eecc83e89389c6`（8102 字节）
- 已冻结技术说明 v1.2 正文：`TECH_PLAN.md` SHA256 `c4b227eefd02d6edbedea0f1ce759f104f90d4aa326e464c39e06d1ac8e0cb49`（34285 字节）
- 已冻结技术说明增补 v1.3：`TECH_PLAN_v1_3.md` SHA256 `4743f1c87c51a93178c316c3ce5b1e979da99671e8bdd01fc72b5952a342d4fa`（8201 字节）
- v1.3 资产实盘：`K2_ASSETS_RAW_INVENTORY_v1_3.md` SHA256 `9d7199aa53e141bf6a2a09bc05529b96beed60f0f73ae2a870ed62fbedd316bf`（2192 字节）
- 已核效果目标：`EFFECT_GOALS_v1_3.md` SHA256 `248ebff00c7a10c21a321661983550609eb8454a44ef2e1f004e6e300b2901d7`（14960 字节）
- 三项拍板：`EFFECT_GOALS_v1_3_DECISIONS.md` SHA256 `0ccf6fd5ec3105e2736a828d624127498d6aee2d424abe0d0603fc59039f3c14`（1775 字节）
- 已批配置快照：`inputs/CONFIG_APPROVED_SNAPSHOT.json` SHA256 `90f61c67fe504c87a9a97a12175599a48a90c1f75df4ec43c38de57ec270862e`
- 已批运行键说明：`APPROVED_RUNTIME_KEYS.md` SHA256 `619258ea53bedafe74ee8c0d5e094d3d51c5d71bc3446d95f7fae946bcd18e71`；37 键子集 SHA256 `6692bf2eeac58582bce9ae276c38056c47527b664e3a574d97722a8a1259a096`
- AGENTS §6 摘录（只读）：`rules/AGENTS_SECTION6.md` SHA256 `ab5228150dcbe2a620ba8a189bb0e08a5a54e3463a4122c8f99b1f2f120c6c54`
- 工作流 v2（只读规则，不得当实现底座）：`rules/PLAYABLE_DEMO_WORKFLOW.md` SHA256 `dfac7e31571e4c60d7f9c4b6994d8efd81b948c35afd4fe6efcb62184e5f8a7a`
- K2 角色试装说明：`BRIEF_K2_SKIN_v02.md` SHA256 `0be379b187ad2446e8ae6105e58f185b6ee83e45ab8f01874a6186c934ae2e72`
- EFFECT_2 官方包（只读，严禁改写或覆盖）：`implement_v1_3_effect_2/006_v1.3_effect_2_playable.zip` SHA256 `de60ea68c820eba1404a0dad21148c20979ac4838a5e70259f85f277d1a6cc7f`（6338062 字节）。其官方 EXIT、`.mac_exit`、r9/r10 证据也不要改写。
- 上一版 v1.3 官方包（只读，严禁改写）：SHA256 `fedc7782c29faa52b5eed3823512ed44db76b4b3f921edba09ada7399e4b1712`（6338422 字节）
- 上一版 v1.2 正式包（只读，严禁覆盖）：SHA256 `c538492f862a4a5e336450fd7de43bc33054ed93c0f5cbf0fe2a0a02e350eb05`

原片与指定研发录屏只作路径引用，不要上传外部，也不要把视频拷进本工作目录。公司原片/模型/内部工程不默认上传外部 AI。
- 对标原片（盒上路径，只引用）：`/workspace/tasks/K2_REPLICA_INBOX/1614_3588154883786494088.mp4`
- 指定研发录屏（盒上路径，只引用）：`/workspace/tasks/WEB_GAME_AI_RESKIN/workflow_v2_006_trial/refs/rd_web_playable_min_bar_20261128.mp4`

第 10 轮桌面手拖证据（只读对照，不要改写 r1–r10 任何文件）：目录 `implement_v1_3_effect_2/desktop_verify_r10/`。STATUS SHA256 `aebbc9642804ea97e9340a5f312fb240464d053cd8e36a53a042bd72ca741b14`（7735 字节）。第 1 点失败形态：内院摇杆绕圈人挤到左侧长凳、链贴身（`stills/07_spin_mid.png` SHA256 `7a8026f050ff58d195c17e9777b7b34745f3765793cbfa1aafccfbd3219a0ec3`，`stills/sheet_joy_spin.jpg` SHA256 `b553faa14fb035c64ef44419b689f27a7f0847756da2def1f33a079dd7c628cf`）；进房后右侧画圆可见身体转向和链球甩出，但未见绕身一周完整圈（`stills/12_chain_arc_mid.png` SHA256 `e5fe7190f9a27df9d88aa857dcca1f820c2cf560a82576b9e999402b2f5da48b`，`stills/sheet_chain_arc.jpg` SHA256 `207d2e43b7fa05c8cc7703832d6a7f15a136ed939a060710230e15749f0d504e`）。第 2、3、4 点已成立的对照：`stills/09_smash1_inner_wall_mid.png` SHA256 `0d4a89cf01b49fc77b6e92e2b6eb927b503837bc8c3f0f0ee828f2ef0a991d97`；`stills/10_breach_walk_after.png` SHA256 `cc71d46c6be019ab36b1b3c75cff1a5e0a39c04bd8349513aa944b6d57f6b6b9`；`stills/sheet_smash1.jpg`、`stills/sheet_enter.jpg`。目标墙仍是 `B-front`（穿过牌楼进内院后、女人与骷髅前的厚墙）。

## 本阶段底座
本轮底座是已冻结技术说明 v1.2 正文 + 已冻 v1.3 增补 + 已核效果目标与三项拍板 + 已冻 CONFIG，以及 EFFECT_2 工程的只读瘦包拷贝（Mac 源目录如上，不删不移不改其已有字节）。不要 resume 任何旧会话。不要再对同一份 `de60ea68…` zip 做桌面手拖。不以群岛工坊/研发编辑器 HTML、移动城堡玩法或 16:9 编辑器壳为底座。不另写一版技术说明，不改冻结文档字节。

## 冻结项与禁改项
只按已冻结 v1.2 正文与 v1.3 增补实现，不改玩法循环，不改已批经济 CONFIG，不改已冻尺度与双门：
- 墙顶 2.40 m；仓棚 0/1/2 级顶 3.00 / 3.42 / 3.84 m；牌楼梁顶 2.94 m；门洞梁下净高 2.30 m、门净宽 3.00 m
- 墙石、落地可收集砖、背运砖统一 0.561×0.362×0.420 m；砌法 6 皮、石高 0.362、皮距 0.380、压顶 0.120
- 角色缩放、`camera_width` 10.8、链长 2.16 m、球半径 0.34 / 0.425 / 0.51 m、质量 2.80 kg
- 已批经济/战斗键一律不动，含砸墙速度门 4 m/s 与冲量门 1.15 Ns
- 卸货 (−1.40, 3.60)、投币 (3.10, 4.00)、英雄开局 (0, 4.40)、升棚圆心 (−1.15, 1.25)、仓棚占地 X∈[−4.65,−1.85]、Z∈[2.0,5.2] 均不得改
- 链节线性阻尼 0.80 父端已接受，不必回改。EFFECT_2 为砸墙已改且不得回退的实现细节（未改 CONFIG）：链节角阻尼 `8`、软 CCD 预测 `0` m，以及握把发力/接触识读方面已使第 2、3 点在 r10 成立的改动。不得为收口第 1 点而退回这些，也不得回退 v0.2 K2_SKIN。
- 不改官方启动器（交浩洋前再改；本会话不要先改，也不要因此停住出包）

## 本阶段要做的
范围只收口第 1 点：人带着链转完整链弧，身体跟着转。内院用摇杆绕圈时，不得再把人挤到左侧长凳、链贴身；进房后只见身体转向和部分甩弧、不见绕身一周，也不算过。转圈、甩链、砸墙只对标 006 原片。指定研发录屏只作观感与完成度最低条，不当 006 动作样板。

第 2、3、4 点本轮已在 r10 真实桌面成立，不得回退：
2. 握把发力甩开。
3. 沿用已批双门砸开 `B-front`，并从同一破口进女人与骷髅房间。
4. 继续用已可见的 v0.2 K2_SKIN（英雄与幸存者），不要回退。

必须改门才能保住砸墙则停住交父端/Jarvis，不得自行改门，不得默改 CONFIG。本会话不得自称能玩或已交实拖。软件渲染/Headless 不能代替能玩。若官方 EXIT 仍只是沙箱出画或绑定本地端口失败，不要在沙箱里重试出画；把新包和证据交回，由父端走真实桌面核验。新包必须另记 SHA，不得改写 `de60ea68…` 或 `fedc7782…` 原件。

## 硬门与验收
硬约束：Three.js + Rapier；视觉与物理分离；单一固定步长按技术说明（1/60 累加器）；导出名契约以冻结技术说明为准；禁止读错后静默走回退布局。

交付合格标准：交出新的可运行包（zip + 本地服务启动方式，新 SHA，不要覆盖 `006_v1.3_effect_2_playable.zip`、`006_v1.3_playable.zip` 或 `006_v1.2_playable.zip`），落实第 1 点且不回退第 2、3、4 点，并写清交包缺口。对照图或试跑录屏只留在本工作目录证据里，不能代替新包，也不能写成已交实拖。

必须检查项：`STATUS_IMPLEMENT_v1_3_EFFECT_3.md`（中文 UTF-8）；`HEADER_IMPLEMENT_v1_3_EFFECT_3.json`；`EXIT_IMPLEMENT_v1_3_EFFECT_3.json`，字段 result（PASS|FAIL）、session、stage=`IMPLEMENT_v1_3_EFFECT_3`、evidence 必须是对象列表 `[{check,path,sha256}, ...]`，禁止把 evidence 写成文件名字符串列表，禁止 evidence 为空列表还自称 PASS。未结 ASK 不可 PASS。不要把 Codex 或 STATUS 自称 PASS 当成官方结论；官方 EXIT 由 runner 校验后写定。依据文件不要求 mtime 晚于 HEADER，该门只适用于本会话产出；SHA 仍须重算一致。覆盖前保留会话原件，绝不要改写成 PASS 凑门。另须交出：新包（建议 `006_v1.3_effect_3_playable.zip`）；缺口清单 `PACKAGE_GAPS_IMPLEMENT_v1_3_EFFECT_3.md`（须写清第 1 点如何收口，以及第 2、3、4 点未回退的依据）。沙箱出画不是本阶段硬门；沙箱或绑端口失败时仍须交出新包和缺口说明，EXIT 写明原因，不要为出画在沙箱里空转。

档位：申请 `gpt-6.2-sol` + effort `max` + `service_tier=default`，禁 priority。必须 `--ignore-user-config`，并加 `-s workspace-write`。本趟在 Mac 启动，不要带 `windows.sandbox`。HEADER 必须实核模型、effort、tier、priority_open=false，以及 sandbox.type 为 workspace-write；若仍是 read-only，立刻停、交回，不要再试探权限，不要改全局 config.toml。不要 danger-full-access，不要 bypass，不要 --resume。官方 exe 用 `/Applications/ChatGPT.app/Contents/Resources/codex-cli/CodexCLI.app/Contents/MacOS/codex`，不要用 `/Users/zhaohaoyang/.local/bin/codex`。满载：同档每 10 分钟重试，最多 6 轮不降级，然后报父端，不要自行改回家里电脑或公司 PC 开实现。不匹配即停，无静默回退、不得默默降档。截止：HEADER_OK 起 90 分钟。FAIL/ASK 不自动重开。HEADER_OK 把会话 id、HEADER 时刻和截止时刻交回父端；本岗与本会话都不得自建截止例程或周期性看守。官方 EXIT 一写到工作目录，制作线须立刻交回，不必空等。

谁能决定：涉及已冻数值的改动须浩洋批。若必须改门才能保住砸墙，先停报父端/待交 Jarvis，不默改已批 CONFIG。本会话不能写成能玩或已交实拖。

## 浩洋最新原话（只留仍生效的）
- 要直接看 006 正式包；不要因不影响效果的细节停流程。不要只交截图或短录屏就停。
- 已实拖 v1.2 正式包后的效果意见：转圈时角色身体要跟着动，不能只有铁链在甩；链球甩动的物理表现要明显更接近 006 原片（研发录屏仍是观感/完成度最低标准）；墙要能砸开；美术风格要明显更贴近 K2。
- 实现可以（且本轮默认）用 6.2 sol max。
- 2026-11-29 11:44 在选择卡回复：「可以，现在就用家里这台核验」。该授权仅覆盖当时家里电脑桌面手拖，不表示此包可交实拖。

## 档位与启动
申请 `gpt-6.2-sol` + effort `max` + `service_tier=default`，禁 priority。启动形如：`codex exec --ignore-user-config --skip-git-repo-check -s workspace-write -m gpt-6.2-sol -c model_reasoning_effort="max" -c service_tier="default" -C <workdir>`。可保留 `--json --color never`、`project_doc_max_bytes=0`。不要带 `windows.sandbox`。官方 exe 用上述 ChatGPT.app 自带二进制。

## 禁 resume
必须新会话。禁止 resume 至少包括：EFFECT_2 实现 `01a224bc-c8ad-7000-8dbf-78571eb83b57`、EFFECT 失败实现 `01a223d1-aed0-7513-91b5-546f0debecf0`、家里电脑探查 `01a2249e-bf2e-72e3-8c8f-584f184344f7`、Mac 探查 `01a224ac-913e-7951-9501-b0e2e0e0e2a3`，以及原名单：上一版实现 `01a2227d-aab6-7941-bb08-7178642656ec`、写稿 `01a22267-cf2f-7252-b9ba-0b8edfdecee5`、hop3 `01a221c5-9595-71e1-b190-5009f74b976e`、`01a2216d`、`01a22165`、`01a220d8`、`01a21e20`、`01a21fac`、`01a21db6`、`01a21d0f`、`01a21bbb`，以及更早的 `01a21aff` / `01a21738` / `01a21712` / `01a21735` / `01a21746` / `01a21797` / `01a2132e` / `01a21690` / `01a21183`。不要在这些旧会话上开 hop2。本趟结束后也不要 resume 本趟新会话去开下一轮。

## 当前一步与下一步
当前一步：IMPLEMENT_v1_3_EFFECT_3，只收口第 1 点完整链弧，不回退第 2、3、4 点，交出新包。
下一步：官方 EXIT 交回父端；本会话不得自称能玩或已交实拖，不得自冻、不得改已批 CONFIG，不得直接发给浩洋。若沙箱出画或绑端口失败，把新包交回后由父端走真实桌面核验。

## 已知软注
- 抽帧与局部帧不是完整审片，不得写成整片已验。离线破墙或离线转圈不能写成已手拖打满。
- 指定研发录屏只作网页试玩观感/完成度最低条，不当 006 动作样板。
- 第 10 轮 `PLAY_RESULT=RAN` 不表示四点打满，也不是能玩或可交实拖。Jarvis 已核收：第 1 点不成立，第 2、3、4 点成立。
- EFFECT_2 工程只作起点拷贝，源目录只读。官方包 `de60ea68…`、旧包 `fedc7782…`、EXIT `533e2441…`、`.mac_exit` `7e79c012…`、r9/r10 证据均不改写。
- 不得在家里电脑用同一套 flags 再开 Codex 实现。不得抢公司 PC 上的 007 SEAM_R1。

## 截止时间
HEADER_OK 北京时间 +90 分钟，实启前禁止造具体时刻，HEADER_OK 后由 runner 只把截止行追加到工作目录 BRIEF 副本，不要改盒上 BRIEF 原件。本岗不自建截止例程。

## 只读范围
只读 AGENTS §6 摘录 + 工作流 v2 + 本 BRIEF + 冻结登记表内文件 + CONFIG/键 + K2 试装说明 + 第 10 轮指定静帧；不读 TASK 历史（除 BRIEF 指定）。不得真实上传/提交/发布。hop=1，不得超过 3 层。

## 产物路径
工作目录内：新包（建议 `006_v1.3_effect_3_playable.zip`）、`STATUS_IMPLEMENT_v1_3_EFFECT_3.md`、`HEADER_IMPLEMENT_v1_3_EFFECT_3.json`、`EXIT_IMPLEMENT_v1_3_EFFECT_3.json`、`PACKAGE_GAPS_IMPLEMENT_v1_3_EFFECT_3.md`。副本收回盒上 `/workspace/tasks/WEB_GAME_AI_RESKIN/workflow_v2_006_trial/implement_v1_3_effect_3/`，新包另存，不要覆盖 `packages/006_v1.3_playable.zip`、`packages/006_v1.2_playable.zip` 或 `implement_v1_3_effect_2/006_v1.3_effect_2_playable.zip`。严禁覆盖现网冻结正文与登记、旧 BRIEF/EXIT/锁、r1–r10 桌面核验证据。
