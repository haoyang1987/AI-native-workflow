# CODEX_TASK — INC_B_P01 v0.2.5 r2 布局示意图（本会话唯一阶段 = 出图，不改包）

> 写于 2026-11-03 Asia/Shanghai。执行机：**浩洋 Mac**（不占公司 PC）。会话 `incb025_layout`；档位 **gpt-6.1-sol / reasoning max / default**（禁 priority / fast；满载同档每 10 分钟重试，不降级）；新会话，不 resume；单会话做完，**不写 runner、不轮询**。
> 工作目录：`~/Documents/Codex/incb025_layout/`（输入放 `in/`，产出放 `out/`）。
> 只读：本任务书 + `in/BRIEF_INC_B_v0.2.5.md` + `in/CREATIVE_r2_20261103.md`（r2 原文，规格以它为准）+ `in/layout-first_SKILL.md`。不读 TASK.md。
> 依据：AGENTS §2.2 / §6.3 C11（布局图先行）、C17（出图交 Codex）、C8（不编数据）、C15（坐标属 CONFIG，须浩洋批）。Jarvis 2026-11-03 确认：先出 r2 布局图给浩洋看，看过才能改包；改包所用坐标从这张图上取。

## 0. 开工前自查（任一不过 → 停，写 STATUS 退出）
1. `in/` 下文件 sha256 与 §6 清单一致（`shasum -a 256`）。不一致 → 停，STATUS 写「输入不符」。
2. `~/Documents/Codex/incb025_layout/RUNNING.lock` 若存在且 90 分钟内有更新 → 有别的会话在跑，停。否则写 `RUNNING.lock`（会话 id、PID、开始时间 Asia/Shanghai），结束删。
3. 中文字体可用：优先 `/System/Library/Fonts/PingFang.ttc`，退路 `/System/Library/Fonts/Hiragino Sans GB.ttc` / `STHeiti Medium.ttc`；在 STATUS 写实际用的字体。

## 1. 要出什么
画布 **720×1280 竖屏 PNG**，按 r2 原文三段各出一张（必做），另可加一张三段缩略合图（选做）：
| 文件 | 段 | 底图建议 |
|---|---|---|
| `out/INC_B_P01_v0.2.5_layout_A_0-3s.png` | 0–3s 示范单发车 | v0.2.4 `E1_kitchen_truck.png`（开局后机位；`E0` 是扫镜中途，r2 要去掉扫镜，只作参考） |
| `out/INC_B_P01_v0.2.5_layout_B_3-10s.png` | 3–7s 跟车到站 + 7–10s 金币飞回 | v0.2 `INC_B_P01_v0.2_layout_global.png` 的远景机位（能同时看到店、公路、路尽头） |
| `out/INC_B_P01_v0.2.5_layout_C_10s.png` | 10s 起玩家首单 + 第二趟截车 | v0.2.4 `V1_cam_follow_ambush.png` / `E2_load_pulse.png` |
| `out/INC_B_P01_v0.2.5_layout_ABC.png`（选做） | 三段合图 | 三张缩放拼合，仍 720×1280 |
底图压暗约 30% 后叠标注（同 v0.2 做法）。可参考 `in/draw_layout.py`（v0.2 出图脚本）的画法，新脚本存 `out/draw_layout_v025.py`。

## 2. 每张图必须标的 4 样（Jarvis 指定）
1. **发车地贴**（departPad）：位置 + 半径圈；绿色。
2. **目的地**（destination）：公路尽头，营地/城门图标 + $ 徽标；r2 要求**开局即可见**。
3. **手指引导路径**：A 图 = 英雄出生点 → 发车地贴；C 图 = 烤架 → 车旁绿区（装货区）。白/紫粗箭头，不与其它色撞。
4. **劫匪预告 + 截车点**：预告图标在**公路中段**（r2 原文）；截车点 = 现 CONFIG `ambushPoint [40.0, 0.7]`。红色。
各段另需：
- A：车上预装 2 箱、车头 `$60` 价签位置。
- B：镜头跟车动线（虚线，标「镜头」）；到站卸货→金币串；金币**沿公路**飞回 g1_cash 的路径（绿虚线）；右上现有钱 HUD 上的 `$0→$60` 跳字（金币飞回终点=该 HUD）；空车回停靠区路径。定论（Jarvis 11-03 17:09 定，显示层）：钱 HUD 保持右上不动，`$` 跳字出在右上钱 HUD 上，金币飞回终点也是它；r2 原文「左上」不改 HUD 位置；图上只标这一种，不出左上方案。
- C：车头 `📦 0/2` 计数位置（挂车头）；第二趟被截时车头 `$` 减少、箱子被扛走方向；打回补箱；到站→二选一投币地贴（护卫/车队，沿用现位置）。
- 每张图右上角时间角标（`0–3s` / `3–10s` / `10s 起`）；顶部标题含「INC_B_P01 v0.2.5 r2 布局示意（待浩洋看）」。

## 3. 坐标规则（关键）
- 世界坐标 (x, z) 与 v0.2 布局一致。已知**现值**（取自 v0.2.4 包 CONFIG，标「现值」，不得改）：deliveryZone `[32.0, 0.7]`；ambushPoint `[40.0, 0.7]`；g1_cash `[26.5, -4.6]`；grill_kaorouji `[27.5, 11.2]`；counter `[26.5, 0.7]`；hero spawn `[12, -0.4]`；roadCenterZ `0`；roadEastX `64`；v0.2 南路 road_lu1 `x=29.2→58.2`（车向屏幕下方）；劫匪逃跑线 from `[50.0,-6.3]` to `[50.0,-16.0]`；护卫/车队投币地贴 `[21.5,-4.2]` / `[21.5,-8.2]`。
- **新坐标只有两组**：`departPad.pos` + `radius`、`destination.pos`。由你按 r2 与画面可读性给**建议值**（x、z 保留 1 位小数），图上每个建议值旁写「**建议值，待浩洋看**」。劫匪预告图标位置、手指路径点属显示层，也给建议值并同样标注。
- 建议值约束：发车地贴在车旁、英雄出生点到地贴的自然走位 ≤3s 可达（写出估算距离与假设走速，标「假设」）；不压厨房设施、不压投币地贴；目的地在公路尽头且开局机位可见。
- **矛盾要摆出来，不替人拍板**：路尽头 roadEastX=64 与「开局即可见」可能冲突；预告「公路中段」与 ambushPoint 40.0 离 deliveryZone 32.0 很近。给 1–2 个方案（例：目的地放在开局可见的 x、或预告图标与截车点分离），写各自代价；若方案需改表外 CONFIG（ambushPoint、相机等）→ 标「需浩洋批（表外键）」。
- 屏幕坐标：按底图实标地标（货车/deliveryZone、g1_cash、counter、烤架）对每张底图拟合 world→screen 线性映射，写残差（px）；v0.2 映射仅参考（`in/layout_manifest.json`：far `sx=325-(z-0.7)*20.0; sy=825+(x-32.0)*14.14`，误差约 ±60px，机位与 v0.2.4 可能不同）。选做：本地 file:// 打开 `in/INC_B_P01_v0.2.4.html` 取真实相机投影（只读，不改包）；做了写方法，没做写「线性推算」。
- 查不到/算不出的写「待补」，不编（C8）。

## 4. 可读性（layout-first 第 4 步）
手机不放大能看清；图上只留编号/短标签，名称、尺寸、坐标进底部图例；箭头粗、虚实区分；颜色沿用 v0.2：绿=新增地贴/收入，红=劫匪/损失，蓝=货车/货物，黄=护卫，灰=现状；手指=白或紫；不切边；无乱码（中文回读）。

## 5. 产出（全部在 `out/`）
1. 3 张 PNG（+ 选做合图），720×1280。
2. `incb025_layout_coords.json`（UTF-8）：
   `{ "version":"INC_B_P01_v0.2.5_layout", "canvas":[720,1280], "status":"建议值，待浩洋看", "inputs":{文件:sha256}, "existing":{键:{"world":[x,z],"source":"v0.2.4 CONFIG"}}, "proposed":{ "departPad":{"pos":[x,z],"radius":r}, "destination":{"pos":[x,z]}, "raidPreviewIcon":{"pos":[x,z]}, "fingerPath":{"A":[[x,z],…],"C":[[x,z],…]}, "coinFlyPath":[[x,z],…], "cashJump":{"screen":[sx,sy],"note":"右上钱HUD（Jarvis 11-03 17:09 定）"} }, "images":{文件:{"base":底图,"projection":映射式,"residual_px":数,"points":{名:{"world":[x,z],"screen":[sx,sy]}}}}, "conflicts":[…], "options":[…] }`
3. `STATUS_incb025_layout.md`（简体中文 UTF-8）：产出路径 + 每个 PNG/JSON 的 sha256；建议坐标表（标「建议值，待浩洋看」）；矛盾与方案；事实/假设/待验证分开；字体；未做项。
4. `EXIT_incb025_layout.flag`（无 runner，由你在自检全过后最后写）：`PASS` 或 `FAIL:<原因>`，附会话 id、档位 `gpt-6.1-sol/max/default`、结束时间（Asia/Shanghai）、3 张 PNG 的 sha256。
自检（全过才写 PASS）：PNG 尺寸 720×1280；4 样在相应图上都有；每个新坐标旁有「建议值，待浩洋看」；JSON 可解析且与图上数值一致；STATUS 中文回读无 `?`/乱码；`in/` 文件未被改动（重算 sha256）。

## 6. 需从 box 拷到 Mac `in/` 的输入（sha256 全长；拷完先核）
| Mac `in/` 文件名 | box 源路径 | sha256 |
|---|---|---|
| `CREATIVE_r2_20261103.md` | `/workspace/tasks/INC_B_VID01/CREATIVE_r2_20261103.md` | `13e75e41677b57e0aa1ec6f65471ff738c835bfc88de31088697b3da98bcdae2` |
| `BRIEF_INC_B_v0.2.5.md` | `/workspace/tasks/INC_B_VID01/BRIEF_INC_B_v0.2.5.md` | `7caa140a5ff4e08bcbddfbdf7053d2bfbbcd2d43a8da3c19627be28141dbb3ef` |
| `layout-first_SKILL.md` | `/workspace/tasks/_rules/skills/layout-first/SKILL.md` | `2adaf927066d008bad347692ae51c4a7e97032feccbc90a48408e732d1773d11` |
| `INC_B_P01_v0.2_layout_global.png` | `/workspace/playable/wos1/inc_b_v0_2/INC_B_P01_v0.2_layout_global.png` | `f9044a46c0ae9cf8196245dcb8fa8f2898c4662a4afe76e2a086c0373a6bd09d` |
| `INC_B_P01_v0.2_beat_loop.png` | `/workspace/playable/wos1/inc_b_v0_2/INC_B_P01_v0.2_beat_loop.png` | `c8da5435f5d3ffc455b0d51bf094cbc51c3c3b3a1cd88db382221f0af1dea982` |
| `INC_B_P01_v0.2_beat_raid.png` | `/workspace/playable/wos1/inc_b_v0_2/INC_B_P01_v0.2_beat_raid.png` | `711389535647617591edefc7068d21ee0c166ae30937c78b1dbae9ed5bb0ca5c` |
| `layout_manifest.json` | `/workspace/playable/wos1/inc_b_v0_2/pc/final/layout_manifest.json` | `7c23b3b798377177faa3caa65bdd1f8aca4f818c951b5ceb2667ac2ac2958c45` |
| `REPORT_v0_2_layout.md` | `/workspace/playable/wos1/inc_b_v0_2/pc/final/REPORT_v0_2_layout.md` | `8fcc5a2c43b13079511be7e1f923fc09da4556bad7a8b6bd81a9ef459d348ece` |
| `draw_layout.py` | `/workspace/playable/wos1/inc_b_v0_2/pc/snap_r1/draw_layout.py` | `2bb48d63ceb2a65f30b0625a74ec6d43abd52699148f913a4032c8e5df6b7337` |
| `shots_v0.2.4/E0_open_truck.png` | `/workspace/playable/wos1/shots_INC_B_v0.2.4/E0_open_truck.png` | `c494eabf6111c024c3f79b12ebb97ab77e98259bca75efedc0f693e18a44e2a3` |
| `shots_v0.2.4/E1_kitchen_truck.png` | `/workspace/playable/wos1/shots_INC_B_v0.2.4/E1_kitchen_truck.png` | `73e8236052dc1924b74de801794aec760d502510455c74e8bf629920cb0906ce` |
| `shots_v0.2.4/E2_load_pulse.png` | `/workspace/playable/wos1/shots_INC_B_v0.2.4/E2_load_pulse.png` | `7ac592b4915c065361688f70bc725d700bbda3b9795c0d87343d5e742b64d2de` |
| `shots_v0.2.4/V1_cam_follow_ambush.png` | `/workspace/playable/wos1/shots_INC_B_v0.2.4/V1_cam_follow_ambush.png` | `9a1071e2c0778a8ec5de3b9b155528c5df58eadee4ad0bb26e3229b92912b83f` |
| `shots_v0.2.4/V2a_ambush_1.png` | `/workspace/playable/wos1/shots_INC_B_v0.2.4/V2a_ambush_1.png` | `0517d9436f8b63486a978262d14a30475976fc8f88debfd626382311c26537d4` |
| `shots_v0.2.4/V2b_ambush_2.png` | `/workspace/playable/wos1/shots_INC_B_v0.2.4/V2b_ambush_2.png` | `9cebd24ad41738fdeb2222784b9ec753a61f6595f729415fdbcabbdef9c7a2a5` |
| `shots_v0.2.4/V2c_ambush_3.png` | `/workspace/playable/wos1/shots_INC_B_v0.2.4/V2c_ambush_3.png` | `ae142730fd3f3f017387c76372ebe0d3b0184a9bd107dc991cb39d327a02e2d6` |
| `shots_v0.2.4/V3_defense_entry.png` | `/workspace/playable/wos1/shots_INC_B_v0.2.4/V3_defense_entry.png` | `9cf0ce9f768641a47d54aa0d0965d7cde50feda036706337185250660a9cb545` |
| `shots_v0.2.4/V4_cta.png` | `/workspace/playable/wos1/shots_INC_B_v0.2.4/V4_cta.png` | `53d821e615594b4b171a779f84216bcd740daacf813694bbc211676256637a7a` |
| `shots_v0.2.4/shots_log.json` | `/workspace/playable/wos1/shots_INC_B_v0.2.4/shots_log.json` | `ab8eef16ce51910edb42564948f1fdbad7a3fb0581cdeb9928b823904f6c368f` |
| `INC_B_P01_v0.2.4.html` | `/workspace/playable/wos1/INC_B_P01_v0.2.4.html` | `3db6901918f40ef1f99d11d832a822c8cff11e7ca17669599a5f4e8c526b915d` |
- 本任务书自身另拷到 `~/Documents/Codex/incb025_layout/CODEX_TASK_INC_B_v0.2.5_layout.md`（其 sha256 由派活岗在启动 prompt 里给出，不在本表）。
- box 已打包：`/workspace/tasks/INC_B_VID01/_push_incb025_layout.tgz`（解压即 `in/` 结构，内含 `SHA256SUMS`）。`INC_B_P01_v0.2.4.html` 只在做选做投影时需要。

## 7. 禁止 / 停止
- 只出图：不改任何游戏包、工程、CONFIG；不碰公司 PC；不 commit / push / 上传 / 发布 / 发消息（C14）。
- 不把建议值写成「已批」；不定表外键方案；$ 跳字已定右上钱 HUD（Jarvis 11-03 17:09 定），不出左上方案。
- 满载同档每 10 分钟重试，不降级；单会话约 1.5h / 150 次调用内收尾，超了写 STATUS 交接后退出。
- 结束删 `RUNNING.lock`。

## 8. 之后（不在本会话）
Web 岗拷回 `out/` 到 box `/workspace/playable/wos1/inc_b_v0_2_5_layout/` → 核 SHA → Jarvis 内审 → 浩洋看/批坐标 → 补 BRIEF §2/§6 与改包任务书 §3 → K2 v3.7 硬门 EXIT 后才开 `incb025_build`。
