# T-3 / 006 v0.4 / MODIFY_V04（hop=1）

## 目标一句话
在 v0.3 包上另开 v0.4，只改角色与建筑比例：加回高参照，并把墙和仓棚加高。改完用与比例报告相同的世界米制量法出对照图，先交 Jarvis 看，不出现包或录屏。不要改、不要写入正在跑的 Mac 核验包。

## 授权与执行机
浩洋原文（Jarvis 会话 5e70bd5f-a81f-454e-ae5d-468c4aafcecc，父端已 ReadTranscript 核见）：
- position 6934：「这角色和建筑的比例不对啊。」
- position 6965 选择卡「比例按哪种方式改？」：浩洋选定「加回高参照，墙和仓棚也加高」（另一选项是「先只加回高参照，先不动数值」）。选卡前已向他说明：加回约 3 米视觉参照，墙加到至少 1.80 米，仓棚顶加到约 3 米，相机先不动。选定后当面确认了这些数。
详见 APPROVAL.json。

执行机：优先公司 PC BJQJPC-0853（machineId d812de87-cbd5-4df2-999c-d02ba6616ca1）。不要占用仍在核验的 Mac（截止 2026-11-26 18:26:46 北京时间之前不要在 Mac 开本阶段会话）。
严禁写入或改动：`/Users/zhaohaoyang/Documents/Codex/2026-11-26/web_game_ai_reskin_006_demo_v03/app/` 以及其 verify_mac 工作目录。不要打断会话 01a21712-3dba-7711-8144-63918b931be0。不要覆盖 v0.2 目录，不要覆盖公司 PC 上的 v0.3 工作区 `C:\\Users\\Administrator\\codex-runs\\006_gameplay_v03_T3_r2`（只可读作参考）。

本阶段新工作目录（建议）：`C:\\Users\\Administrator\\codex-runs\\006_gameplay_v04_scale\\`
底座：把已核 SHA 的 v0.3 zip 原样解压进去再改（zip SHA `d848109d5b2b28067ea2520df80f72c63ac13071991c24f7e93381405f38b899`，Box 路径 `/workspace/tasks/WEB_GAME_AI_RESKIN/gameplay_v03/mac_trial/WEB_GAME_AI_RESKIN_006_v0.3_app.zip`）。解压后先核 config.json SHA `82b5c6442a70a293a0fcddb06b057b99671802dfb9bf43f2ea4fd404e9c5d4ed` 再动手。

## 当前版本与冻结 SHA
批准配置快照（经济/物理基准，不得改）CONFIG_APPROVED_SNAPSHOT.json SHA `90f61c67fe504c87a9a97a12175599a48a90c1f75df4ec43c38de57ec270862e`。
比例对照报告 SHA `8e1661b7934c1ee307b9502d5071e4a371c1c43b2f7ba920450faa24e6b82877`，测量 `28dcc98fb125f1b4fab8737e58dfeaa5beeeffb3010162f1a9537e5a6587048d`。量法必须与该报告第 2 节一致（世界 Y 向上、脚底到头顶含发、墙到顶面、仓棚屋顶上沿）。

公司 PC 旧正式旗不得改写：EXIT_MODIFY.json SHA `75cb1a93e5a84a3389f5ce08ca128bdf68ce8b6943bf315ffcbf941b136b6ba1`；EXIT_VERIFY.json SHA `545ec17ddf8cb2916dd4262e9d7bc6d3d9a8cfcbef2e7de140788bbe73b31ff2`。Mac 核验产物也不要改写。本阶段只写新文件 EXIT_MODIFY_V04.json、STATUS_MODIFY_V04.md、HEADER_MODIFY_V04.json 与 evidence_v04/。

## 档位与启动
本阶段含视觉判断，目标 gpt-6.2-astra / ultra / default，禁 priority，不能静默降档。新会话，不 resume 任何旧会话（不是 01a21712、01a2132e、01a21690、01a21183）。
公司 PC 以现场核过的官方完整包为准，参考路径需加引号：`C:\\Program Files\\WindowsApps\\OpenAI.Codex_26.1120.6357.0_x64__2p2nqsd0c76g0\\app\\resources\\codex.exe`（若已升级，以实际仍存在的官方 exe 为准，先核版本）。启动：`codex exec -m gpt-6.2-astra -c model_reasoning_effort="ultra" -c service_tier="default" -s workspace-write --ignore-user-config -c windows.sandbox="elevated" --skip-git-repo-check`。不要改全局 config.toml，不要 danger-full-access，不要 bypass，不要 priority。HEADER 须实核模型/推理/档位与 sandbox（应为 workspace-write，工作目录可写）。若 HEADER 变成只读，或出现真实 exec 策略拒绝：立即停，不二次试探、不改权限。满载则同档每 10 分钟重试，最多 6 轮，不降级。满 6 轮仍未起再报父端，不要改去占用仍在核验的 Mac。

## 冻结项与禁改项
不要改已批键：`effective_chain_length_m` 2.16、`ball_radii_m`、`ball_mass_kg_per_level`、`warehouse_upgrade_brick_costs`、`brick_capacities`、`unique_wall_units`、拾取/救援半径、`follower_distance_m`、`base_old_values`、`visible_brick_layers_max`。不要改 `camera_width`。不要缩小 K2 角色，不要改 hero.glb / survivor.glb 或加载器额外 scale。不要重开玩法制作，不要出包，不要录屏，不要启 T-2，不要外传公司资产，不要调外部 AI，不要付费、发布、上传、提交。不要改全局 Codex 配置。冻结 Blender006/007 与旧 v0.1/v0.2/v0.3 正式旗。范围保持 Three.js+Rapier。不要把软件渲染或 Headless 当能玩证据。

## 硬门与验收
本阶段要改的（已授权）：
1. `wall_height`：1.65 → **1.80**（回到 v0.2 物理墙；墙本身仍可略低于 1.97m 英雄，高参照靠牌楼/街屋）。碰撞与视觉一起改到 1.80。墙体加压顶，砌法回到 v0.2 那种偏大砌石（v0.2 为两皮约 0.89m 加压顶，合计约 1.80m；不要继续用无压顶的 0.55m 三薄皮）。
2. 仓棚 0 级屋顶：2.21 → **约 3.0m**（落在 2.8–3.2 内，按 3.0 取值）。`art.js` 的 `warehouse()` 与 `sim.js` 的 `raiseShed` 公式一起改。升级档仍要看得出在长高（可平移基数并保留级差，例如原公式 `2+tier*0.42` 需改成能让 0 级屋顶约 3.0m、更高档继续递增）。改完把新公式写进 STATUS 与 EXIT。
3. 显示项（可只改显示、不参与碰撞也可以）：
   - 每间房加回约 2.8–3.0m 的视觉牌楼/标识（量级对齐 v0.2 背面骷髅牌楼约 2.99m）。
   - 营地可加 2.5–2.8m 级不碰撞街屋，作为尺度参照。
4. 不要改相机、不要缩小角色、不要改已批战斗/经济数值。

交付合格标准（宣称本阶段完成须同时成立）：
- 上述改动已落在 v0.4 工作目录，且已批键的 SHA/数值未变。
- 用与 inputs/PROPORTION_REPORT.md 第 2 节相同的世界米制量法，出具对照图和测量表：至少包括「英雄贴着房间墙」和「营地仓棚旁」。写清英雄身高、墙高、牌楼/标识顶、仓棚屋顶上沿、街屋墙身。对照对象是改前 v0.3（墙 1.65 / 棚 2.21 / 无牌楼）与本版 v0.4。
- 对照图优先用公司 PC 桌面 Chrome（非 Headless）实拍。若再次出现与此前相同的出画面前 GPU 崩溃：不要再做 GPU 诊断（浩洋已令停止排查），不要把软件渲染或 Headless 写成能玩证据；把代码改动与世界米制测量先交回，并如实写明实拍缺口。不要为了补图去改或占用 Mac 核验包。
- 结果先交父端转 Jarvis 看，不要直接交浩洋，不要出包或录屏。

谁能决定：超出已授权范围的数值（例如把墙改到 2.2–2.4，或改相机、缩小角色）必须停并交回，不默改。

## 当前一步与下一步
当前 MODIFY_V04：从 v0.3 zip 另开目录改比例并出对照。
下一步：Jarvis 先看对照，再决定是否给浩洋看；出包与录屏另开阶段。Mac 核验是并行的另一阶段，本会话不得收口或改写它。
阶段停止：90 分钟内尽力完成；未完成写实际结果/剩余，禁止伪 PASS；不在模型会话 wait/sleep 看守长活。真实策略拒绝或 HEADER 只读立即停。

## 已知软注
v0.3 与 v0.2 使用同一套 hero.glb / survivor.glb，加载器米制 1:1 贴地。问题是新建筑偏矮并缺少高参照，不是角色被放大。只把墙改回 1.80m 不够，必须加回牌楼/街屋级高参照，并把仓棚顶做到约 3.0m。
公司 PC 桌面 Chrome/Edge 曾因 GPU 在出画面前崩溃，正式 VERIFY 已 FAIL；浩洋已令停止继续排查。本阶段不要重开诊断。
Mac 核验继续跑，其 RUNNING.lock（stage=VERIFY_MAC，会话 01a21712-3dba-7711-8144-63918b931be0）由该趟自己持有。本阶段不得复用、接管或改写那把锁，也不得写入 Mac 核验目录。v0.4 另上自己的锁：`/workspace/tasks/WEB_GAME_AI_RESKIN/RUNNING_V04.lock`，以及公司 PC 工作目录内的对应锁，stage=MODIFY_V04 hop=1。核验与 v0.4 改包不是同一趟任务，可以并行（AGENTS.md §6.1 第 4 条：不同任务可并行，只禁止同一趟重复启动）。

## 截止时间
HEADER_OK 北京时间 +90 分钟，由 runner 写入 HEADER_MODIFY_V04.json 与本 BRIEF 运行栏；当前未实启，禁止造具体时刻。父端建唯一截止兜底，本岗不另建例程或周期轮询。

## 产物路径
STATUS_MODIFY_V04.md（中文 UTF-8）、evidence_v04/（对照图、测量 JSON、新公式、config 差）、EXIT_MODIFY_V04.json、HEADER_MODIFY_V04.json。
EXIT 字段：result（PASS|FAIL）、session、stage=MODIFY_V04、evidence[{check,path,sha256}]；未结 ASK 不可 PASS。runner 须校验本阶段 EXIT 路径+SHA。

## 当前一步/下一步/软注（Codex 收尾更新）
当前一步：尚未实启。下一步：改比例并出对照。软注：真实未测项如实写。

运行截止：2026-11-26T19:08:07+08:00（北京时间，HEADER_OK+90分钟）。
