# T-3 / 006 v0.5 / MODIFY_V05（hop=1）

## 目标一句话
在 v0.4 底座上另开 v0.5，只把房间墙顶从 1.80 m 加到 2.40 m（可见顶与碰撞顶一致，12 段墙全部到位）。仓棚和牌楼不动。改完用与 v0.4 相同的世界米制量法，出具「英雄贴着房间墙」的 v0.4 / v0.5 同尺对照图，先交 Jarvis 看。不要出包或录屏。

## 授权与执行机
浩洋原文（Jarvis 会话 5e70bd5f-a81f-454e-ae5d-468c4aafcecc，父端已 ReadTranscript 核见）：
- 先选「还要再改」，原话「墙有点太矮了」（只提墙，未说仓棚）。
- position 6997 选择卡「墙加到 2.40 米可以吗？」：选定「可以，按 2.40 米改，仓棚和牌楼不动」。
详见 APPROVAL.json。TASK.md 2026-11-27 10:59 节已记录同一范围。

执行机：优先公司 PC BJQJPC-0853（machineId d812de87-cbd5-4df2-999c-d02ba6616ca1）。开跑前必须现场核指挥台 BOARD_NEXT 会话 `01a21797-0ec4-73a0-86a4-cde27355f0a7` 是否还在跑（盒上锁 `/workspace/tasks/WORKBENCH_VIZ/RUNNING_BOARD_NEXT.lock`，HEADER 2026-11-26 19:21:46，截止 20:51:46，最后心跳 19:28:37，现已过期；锁内 pid/wrapper_winpid=18840，codex_winpid=24808，工作目录 `C:\Users\Administrator\codex-runs\board_next`）。若会话还在跑：不要碰该目录、不要改写该锁、不要占用其桌面 Chrome，改在 Mac 另开目录做（不得写入 `/Users/zhaohaoyang/Documents/Codex/2026-11-26/web_game_ai_reskin_006_demo_v03/app/` 或其 verify_mac 目录）。若进程已不在：用公司 PC，另开目录，仍然不要改写或删除那把过期锁（交给指挥台 owner 处理）。

严禁覆盖或写入：`C:\Users\Administrator\codex-runs\006_gameplay_v04_scale`（v0.4 工作区与证据只读复制），以及 Mac 上的 v0.3 核验包。不要改写旧正式 EXIT（EXIT_MODIFY.json、EXIT_VERIFY.json、EXIT_VERIFY_MAC.json、EXIT_MODIFY_V04.json）。

本阶段新工作目录建议：公司 PC 用 `C:\Users\Administrator\codex-runs\006_gameplay_v05_wall\`；若改到 Mac，用 `/Users/zhaohaoyang/Documents/Codex/2026-11-27/web_game_ai_reskin_006_demo_v05/`。从 v0.4 工作区只读复制后再改，复制后先核下列 SHA 再动手：
- app/config.json `9e049b67073ae10849943f6ebe5340948a79127bbb07cb03ff0e764844b524d3`（wall_height=1.80）
- app/src/layout.js `7cda0b2651f8b06755e19b5095d1a79156cd5abb75d6110b3ac5f819a83d802d`
- app/src/art.js `2a8eb85c3e5cd4f083a261c83f7b8a2536e85e275f4de651aea0d410314a92d4`
- app/src/sim.js `68ba969e08278bde2120b40ee4a0c7f4a2015015be541a5f26373d0f2b8400e4`

v0.4 另上的锁已被父端备份后移除，本阶段另上 `/workspace/tasks/WEB_GAME_AI_RESKIN/RUNNING_V05.lock`（及工作目录内对应锁），stage=MODIFY_V05 hop=1。不要复用或改写指挥台锁。

## 当前版本与冻结 SHA
v0.4 正式 EXIT_MODIFY_V04.json SHA `4d948e8140e43af989c744a0c23d402bece7b47b00173be218d145dd376b40f0`。
已批运行键子集 SHA `6692bf2eeac58582bce9ae276c38056c47527b664e3a574d97722a8a1259a096`（37 键，v0.4 已核与快照一致），本阶段仍不得改这些键。
批准配置快照 CONFIG_APPROVED_SNAPSHOT.json SHA `90f61c67fe504c87a9a97a12175599a48a90c1f75df4ec43c38de57ec270862e`。
对照底图：v0.4「英雄贴着房间墙」`room_wall_comparison.png` SHA `efd29d17353dde2c7178d1d7147d9d08ab04ee3eac485c5bda7c9d23e66a9f5e`。量法与 v0.4 报告一致：世界 Y 向上、脚底到头顶含发、墙到可见顶面与碰撞顶、90 px/m 同尺立面。

本阶段只写新文件 EXIT_MODIFY_V05.json、STATUS_MODIFY_V05.md、HEADER_MODIFY_V05.json 与 evidence_v05/。

## 档位与启动
本阶段含视觉判断，目标 gpt-6.2-astra / ultra / default，禁止 priority，不能静默降档。新会话，不 resume 任何旧会话（不是 01a21738、01a21712、01a21735、01a21746、01a21797、01a2132e、01a21690、01a21183）。
公司 PC 以现场核过的官方完整包为准，参考路径须加引号：`C:\Program Files\WindowsApps\OpenAI.Codex_26.1120.6357.0_x64__2p2nqsd0c76g0\app\resources\codex.exe`（若已升级，以实际仍存在的官方 exe 为准）。启动：`codex exec -m gpt-6.2-astra -c model_reasoning_effort="ultra" -c service_tier="default" -s workspace-write --ignore-user-config -c windows.sandbox="elevated" --skip-git-repo-check`。不要改全局 config.toml，不要 danger-full-access，不要 bypass，不要 priority。
若改到 Mac：以 `$HOME/.local/bin/codex` 或现场核过的路径为准，`codex exec -m gpt-6.2-astra -c model_reasoning_effort="ultra" -c service_tier="default" -s workspace-write --skip-git-repo-check`，不要套用 windows.sandbox，不要无故加 --ignore-user-config。
HEADER 须实核模型/推理/档位与 sandbox（workspace-write，工作目录可写）。若 HEADER 变成只读，或出现真实 exec 策略拒绝：立即停，不二次试探、不改权限。满载则同档每 10 分钟重试，最多 6 轮，不降级。

## 冻结项与禁改项
不要改：仓棚公式（0 级屋顶主体上沿仍 3.00 m，升级 `3.00 + 0.42 × tier`）、牌楼 2.94 m、街屋、角色缩放、hero.glb / survivor.glb、`camera_width` 10.8、`effective_chain_length_m` 2.16、`ball_radii_m`、`ball_mass_kg_per_level`、`warehouse_upgrade_brick_costs`、`brick_capacities`、`unique_wall_units` 12、拾取/救援半径、`base_old_values`。不要重开玩法制作，不要修 v0.3 核验里的砖地贴误扣（那是另一条线），不要出包，不要录屏，不要启 T-2，不要外传公司资产，不要付费、发布、上传、提交。不要改全局 Codex 配置。不要改写或删除 RUNNING_BOARD_NEXT.lock。范围保持 Three.js+Rapier。不要把软件渲染或 Headless 当能玩证据。

## 硬门与验收
本阶段要改的（已授权）：
1. `wall_height`：1.80 → **2.40**。可见顶与碰撞顶都必须是 2.40 m，12 段墙全部到位。砌法可按 v0.4 现有两皮加压顶等比加高，或加一皮，但标高必须是 2.40 m。
2. 仓棚、牌楼、街屋、角色、相机一律不动。

交付合格标准（宣称本阶段完成须同时成立）：
- 上述改动已落在 v0.5 工作目录；已批键与仓棚公式、牌楼 2.94 m、街屋尺寸未变。
- 用与 v0.4 相同的世界米制量法，出具至少「英雄贴着房间墙」的 v0.4 / v0.5 同尺对照图和测量表，写清英雄身高、墙可见顶、墙碰撞顶、牌楼顶、仓棚 0 级屋顶上沿。本轮比例审阅可用同尺立面量测图。
- 对照图优先桌面 Chrome 实拍；若公司 PC 再次出画面前崩溃：不要重开 GPU 排查，用同尺立面量测图交回，并如实写明实拍缺口。不要因此改去占用 BOARD_NEXT 的桌面 Chrome。
- 结果先交父端转 Jarvis 看，不要直接交浩洋，不要出包或录屏。

谁能决定：超出已授权范围（改仓棚/牌楼/相机/缩小角色，或把墙改成别的高度）必须停并交回，不默改。

## 当前一步与下一步
当前 MODIFY_V05：从 v0.4 只读复制后只改墙高并出对照。
下一步：Jarvis 先看对照，再决定是否给浩洋看；出包、录屏、以及 v0.3 路过砖地贴误扣的修复，都另开阶段。
阶段停止：90 分钟内尽力完成；未完成写实际结果/剩余，禁止伪 PASS；不在模型会话 wait/sleep 看守长活。真实策略拒绝或 HEADER 只读立即停。

## 已知软注
v0.4 已把墙做到 1.80 m、仓棚 0 级顶 3.00 m、牌楼 2.94 m；浩洋看对照后认为墙仍太矮，已批加到 2.40 m，使墙明显高于 1.97 m 英雄，且仍低于牌楼和仓棚。v0.3 Mac 正式核验为 FAIL（路过砖地贴误扣并升仓棚），本阶段不修那一项。公司 PC 桌面 Chrome 曾在出画面前崩溃（退出码 -1073741790），不要重开诊断。

## 截止时间
HEADER_OK 北京时间 +90 分钟，由 runner 写入 HEADER_MODIFY_V05.json 与本 BRIEF 运行栏；当前未实启，禁止造具体时刻。父端建唯一截止兜底，本岗不另建例程或周期轮询。

## 产物路径
STATUS_MODIFY_V05.md（中文 UTF-8）、evidence_v05/（对照图、测量 JSON、config 差）、EXIT_MODIFY_V05.json、HEADER_MODIFY_V05.json。
EXIT 字段：result（PASS|FAIL）、session、stage=MODIFY_V05、evidence[{check,path,sha256}]；未结 ASK 不可 PASS。runner 须校验本阶段 EXIT 路径+SHA。

## 当前一步/下一步/软注（Codex 收尾更新）
当前一步：尚未实启。下一步：改墙高出对照。软注：真实未测项如实写。

运行截止：2026-11-27T12:44:41+08:00（北京时间，HEADER_OK+90分钟）。
