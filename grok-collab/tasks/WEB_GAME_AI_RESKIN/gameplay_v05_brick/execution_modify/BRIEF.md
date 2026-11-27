# 006 v0.5 树 / MODIFY_V05_BRICK（hop=1）

## 目标一句话
在 v0.5 墙高已改的树上另开新会话，把墙体砌石、打碎后地上碎砖、拾取与背运砖收到同一可收集尺度（建议石高约 0.35–0.45 m），房间墙顶仍保持 2.40 m。改完出具同尺对照：立面砌法、打碎后地上碎砖、拾取/背运，先交 Jarvis 看。不要出包或录屏。不要把已 FAIL 的 v0.5 会话当成完成。

## 授权与执行机
浩洋原文（Jarvis 会话 5e70bd5f-a81f-454e-ae5d-468c4aafcecc，父端已 ReadTranscript 核见 position 7055）：
「就按照这版走吧，然后砖块的体积可以小一点，这样墙被打碎之后可以把砖收集起来作为建造材料就没那么突兀」。
前半句确认 v0.5 墙高按这版走（房间墙顶 2.40 m，仓棚和牌楼不动）。详见 APPROVAL.json。TASK.md 2026-11-27 14:16 节已记录同一范围。石高约 0.35–0.45 m 是该节建议，不是浩洋口头给出的精确数；落在此区间即可。

执行机：优先公司 PC BJQJPC-0853（machineId d812de87-cbd5-4df2-999c-d02ba6616ca1）。开跑前必须现场核：
1. 指挥台 BOARD_NEXT 会话 `01a21797-0ec4-73a0-86a4-cde27355f0a7` 是否还在跑（工作目录 `C:\Users\Administrator\codex-runs\board_next`）。盒上锁此前已由指挥台 owner 归档，公司 PC 上若仍有该锁文件：不要改写或删除，交给指挥台 owner。若该会话还在跑：不要碰该目录、不要占用其桌面 Chrome，改在 Mac 另开目录做（不得写入 `/Users/zhaohaoyang/Documents/Codex/2026-11-26/web_game_ai_reskin_006_demo_v03/app/` 或其 verify_mac 目录）。若进程已不在：用公司 PC，另开目录。
2. 不要 resume 或写入 `C:\Users\Administrator\codex-runs\006_gameplay_v05_wall`（v0.5 墙高工作区与证据只读复制）。不要覆盖 v0.4 工作区 `C:\Users\Administrator\codex-runs\006_gameplay_v04_scale`。不要改写旧正式 EXIT（含 EXIT_MODIFY_V05.json、EXIT_MODIFY_V04.json、EXIT_VERIFY_MAC.json 等）。
3. 盒上残留 `RUNNING_V05.lock` 已于 2026-11-27 14:18 北京时间备份后删除（`RUNNING_V05.lock.stale_v05_20261127_1418`，原 SHA `ea7d56f7f4f9154684cbeaa0fdcf175fd5009e024f15a51116c035ccfabf55ae`）。开跑前再确认盒上与公司 PC 均无活的 RUNNING_V05.lock；若仍有残留且进程已死，先归档再开，不要当活锁。本阶段另上 `RUNNING_V05_BRICK.lock`，不要复用 RUNNING_V05.lock 文件名。

本阶段新工作目录建议：公司 PC 用 `C:\Users\Administrator\codex-runs\006_gameplay_v05_brick\`；若改到 Mac，用 `/Users/zhaohaoyang/Documents/Codex/2026-11-27/web_game_ai_reskin_006_demo_v05_brick/`。从 v0.5 墙高工作区只读复制后再改，复制后先核下列 SHA 再动手（以公司 PC 工作区现场重算为准，须与下列一致才可改）：
- app/config.json `3a63348f0f91f6711afbb84f6272ee466ba98b9d49af8d5d81b7cc7e43c72342`（wall_height=2.4）
复制后还须记录 app/src/layout.js、app/src/art.js、app/src/sim.js 的 SHA，写入 SETUP 收据。盒上核收副本中 art.js SHA 为 `b3078815c2dc2fa54f9a2b3ea9ae6ba859393845ca602d841c19f6fadf8741fe`，现场须核对是否一致。

## 当前版本与冻结 SHA
v0.5 正式 EXIT_MODIFY_V05.json SHA `ae3ffcf6c685365701e21344f763ceba9af6e3f2a063913f593e1cccc372149b`，result=FAIL，reason=EXEC_REAL_POLICY_REJECTION（桌面实拍后清理临时目录的 powershell 被 exec 策略拒绝），evidence 为空。不得把该会话当成完成，也不得 resume。盘上墙高改动与对照图仍可用作本阶段只读底座：MEASUREMENTS_V05 SHA `f142d521cfa8069380433cad40b9e269259ac2eeaa81c07a496f496c2bd7ff9e`（12 段墙可见/碰撞顶均为 2.40，砌法 2 皮，石高 1.122 m，压顶 0.12 m），对照图 SHA `aed9aa9a0dd34042f625fddaa2ed1c84a68efa1f26cada4edc1388f41ac36422`。
已批运行键子集 SHA `6692bf2eeac58582bce9ae276c38056c47527b664e3a574d97722a8a1259a096`（37 键），本阶段仍不得改这些键，包括但不限于 `brick_per_wall_unit`、`warehouse_upgrade_brick_costs`、`brick_capacities`、`visible_brick_layers_max`、`unique_wall_units`、`effective_chain_length_m`、`ball_radii_m`、`ball_mass_kg_per_level`、`camera_width`、`wall_height`（保持 2.40）。
批准配置快照 CONFIG_APPROVED_SNAPSHOT.json SHA `90f61c67fe504c87a9a97a12175599a48a90c1f75df4ec43c38de57ec270862e`。
量法与 v0.4/v0.5 报告一致：世界 Y 向上、脚底到头顶含发、墙到可见顶面与碰撞顶、90 px/m 同尺立面。

本阶段只写新文件 EXIT_MODIFY_V05_BRICK.json、STATUS_MODIFY_V05_BRICK.md、HEADER_MODIFY_V05_BRICK.json 与 evidence_v05_brick/。

## 档位与启动
本阶段含视觉判断，目标 gpt-6.2-astra / ultra / default，禁止 priority，不能静默降档。新会话，不 resume 任何旧会话（尤其不是 01a21aff-7087-7380-9fbf-4281504ab329，也不是 01a21738、01a21712、01a21735、01a21746、01a21797、01a2132e、01a21690、01a21183）。
公司 PC 以现场核过的官方完整包为准，参考路径须加引号：`C:\Program Files\WindowsApps\OpenAI.Codex_26.1120.6357.0_x64__2p2nqsd0c76g0\app\resources\codex.exe`（若已升级，以实际仍存在的官方 exe 为准）。启动：`codex exec -m gpt-6.2-astra -c model_reasoning_effort="ultra" -c service_tier="default" -s workspace-write --ignore-user-config -c windows.sandbox="elevated" --skip-git-repo-check`。不要改全局 config.toml，不要 danger-full-access，不要 bypass，不要 priority。
若改到 Mac：以 `$HOME/.local/bin/codex` 或现场核过的路径为准，`codex exec -m gpt-6.2-astra -c model_reasoning_effort="ultra" -c service_tier="default" -s workspace-write --skip-git-repo-check`，不要套用 windows.sandbox，不要无故加 --ignore-user-config。
HEADER 须实核模型/推理/档位与 sandbox（workspace-write，工作目录可写）。若 HEADER 变成只读，或出现阻止本阶段改动/出对照的真实 exec 策略拒绝：立即停，不二次试探、不改权限。可选桌面实拍或其临时目录清理失败，不得单独作为本阶段 EXIT FAIL 的理由（见硬门）。满载则同档每 10 分钟重试，最多 6 轮，不降级。

## 冻结项与禁改项
不要改：`wall_height` 2.40（可见顶与碰撞顶、12 段墙全部保持 2.40 m）、仓棚公式（0 级屋顶主体上沿仍 3.00 m，升级 `3.00 + 0.42 × tier`）、牌楼 2.94 m、街屋、角色缩放、hero.glb / survivor.glb、`camera_width` 10.8、`effective_chain_length_m` 2.16、`ball_radii_m`、`ball_mass_kg_per_level`、`warehouse_upgrade_brick_costs`、`brick_capacities`、`unique_wall_units` 12、`brick_per_wall_unit`（当前为 3）、拾取/救援半径、`base_old_values`、`visible_brick_layers_max`。不要重开玩法制作，不要修 v0.3 核验里的砖地贴误扣，不要出包，不要录屏，不要启 T-2，不要外传公司资产，不要付费、发布、上传、提交。不要改全局 Codex 配置。不要改写或删除 RUNNING_BOARD_NEXT.lock（若仍存在）。范围保持 Three.js+Rapier。不要把软件渲染或 Headless 当能玩证据。

## 硬门与验收
本阶段要改的（已授权缩小砖块体积）：
1. 墙体砌石石高收到大约 0.35–0.45 m；墙顶仍为 2.40 m（可见顶与碰撞顶一致，12 段全部到位）。皮数随砌法增加，压顶可保留现有约 0.12 m 做法，但标高必须仍是 2.40 m。
2. 打碎后地上碎砖、拾取中的砖、背运砖须与墙体砌石同一尺度。当前 v0.5 墙石约 1.122 m，地上碎砖约 0.31×0.18×0.19 m、背运砖约 0.48×0.13×0.24 m，三者不一致，本阶段要收齐。
3. 每段墙掉砖计数默认不动。若视觉块数与 `brick_per_wall_unit` 对不齐，只在对照说明里写清，不要擅自改经济数值或已批键。

交付合格标准（宣称本阶段完成须同时成立）：
- 上述改动已落在本阶段新工作目录；已批键、墙高 2.40、仓棚公式、牌楼 2.94 m、街屋尺寸未变。
- 用与 v0.5 相同的世界米制量法，出具至少三张同尺对照（可拼于一图或多图）并附测量表：① 立面砌法（须能读出皮数与石高，并与 v0.5 的 2 皮/石高 1.122 m 对照）；② 打碎后地上碎砖；③ 拾取或背运中的砖。写清英雄身高、墙可见顶、墙碰撞顶、石高、皮数、碎砖尺寸、背运/拾取砖尺寸。本轮审阅可用同尺立面/情景量测图。
- 对照图优先桌面 Chrome 实拍；若公司 PC 再次出画面前崩溃：不要重开 GPU 排查，用同尺立面/情景量测图交回，并如实写明实拍缺口。不要因此改去占用 BOARD_NEXT 或其他正在用的桌面 Chrome。桌面实拍失败、0 帧、或实拍临时目录清理被策略拒绝，只要量测对照与测量表已按上面交出，不得把本阶段 EXIT 写成 FAIL。
- 结果先交父端转 Jarvis 看，不要直接交浩洋，不要出包或录屏。

谁能决定：超出已授权范围（改墙高/仓棚/牌楼/相机/缩小角色，或改掉砖计数等经济数值）必须停并交回，不默改。

## 当前一步与下一步
当前 MODIFY_V05_BRICK：从 v0.5 墙高工作区只读复制后只改砖块尺度并出对照。
下一步：Jarvis 先看对照，再决定是否给浩洋看；出包、录屏、以及 v0.3 路过砖地贴误扣的修复，都另开阶段。
阶段停止：90 分钟内尽力完成；未完成写实际结果/剩余，禁止伪 PASS；不在模型会话 wait/sleep 看守长活。阻止本阶段工作的真实策略拒绝或 HEADER 只读立即停。可选实拍清理失败不视为本阶段失败。

## 已知软注
v0.5 墙顶已是 2.40 m，砌法记录仍为 2 皮、石高 1.122 m（公式约为 `(wall_height-0.12)/2-0.018`），碎开后不像可收集的砖。浩洋已定墙高按这版走，并要求缩小砖块体积。v0.3 Mac 正式核验为 FAIL（路过砖地贴误扣并升仓棚），本阶段不修那一项。公司 PC 桌面 Chrome 曾在出画面前崩溃（退出码 -1073741790）；v0.5 正式 EXIT 因清理实拍临时目录被策略拒绝而 FAIL，本阶段不要重开 GPU 排查，也不要把同类清理失败写成阶段 FAIL。

只读 AGENTS §6 + 项目规则 + 本 BRIEF + codex-dispatch 流程，不读 TASK 历史（除本 BRIEF 已指定的 2026-11-27 14:16 节与授权核见）。不得真实上传/提交/发布。hop=1，不得超过 3 层。

## 截止时间
HEADER_OK 北京时间 +90 分钟，由 runner 写入 HEADER_MODIFY_V05_BRICK.json 与本 BRIEF 运行栏；当前未实启，禁止造具体时刻。截止例程由 Jarvis 在收到 HEADER 后单建，本岗不自建例程，不周期轮询。

## 产物路径
STATUS_MODIFY_V05_BRICK.md（中文 UTF-8）、evidence_v05_brick/（对照图、测量 JSON、config 差、砌法说明）、EXIT_MODIFY_V05_BRICK.json、HEADER_MODIFY_V05_BRICK.json。
EXIT 字段：result（PASS|FAIL）、session、stage=MODIFY_V05_BRICK、evidence[{check,path,sha256}]；未结 ASK 不可 PASS。对照图与测量表必须列入 evidence。runner 须校验本阶段 EXIT 路径+SHA。可选 desktop_capture 可不列入 PASS 硬门。

## 当前一步/下一步/软注（Codex 收尾更新）
当前一步：尚未实启。下一步：改砖块尺度并出对照。软注：真实未测项如实写。

运行截止：2026-11-27T16:09:58+08:00（北京时间，HEADER_OK+90分钟）。
