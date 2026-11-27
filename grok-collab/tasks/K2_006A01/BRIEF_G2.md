# BRIEF · K2_006A01 灰模 G2（L10 9–24s，S04–S06）
- 日期：2026-11-12（北京时间）；hop=1；派活：素材制作（Grok）；执行：公司 PC BJQJPC-0853 Codex
- 档位：gpt-6-astra，reasoning effort=ultra，speed=default（priority 禁开）——视觉判断+动线/镜头（AGENTS §6.1 第 3 条）
- 工程目录 W=`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g2`
- 流程 skill：`codex-dispatch`、`blender-greybox-delivery`；复刻细则只给 GitHub `haoyang1987/AI-native-workflow` 上既有 workflow 路径，不抄原文。本阶段止于 G5，不开 Seedance。
- **启动条件：007 L2 已结束且 MCP（127.0.0.1:9876）空闲；无第二份 Blender、无本任务 RUNNING.lock。Echo S5d A2 r2 若同机可并行（非 Blender），不抢 MCP、不杀其进程。**

## 1. 目标一句话
按已批准的 layout_r1 分镜，从已核收的 G1 工作复制件接续，在新目录复制件上做出 K2_006A01 第二段灰模（L10，9–24s，S04–S06）：英雄改用双头链球砸开仓库/走廊墙与链式门，靠近路边皮卡。本阶段交出可播灰模片 + 穿插=0 + 俯视动线，不改母版、不拼全片、不成片。

## 2. 版本与输入锁（SHA256 全长）
- 母版 M=`C:\Users\Administrator\k2_scn01\v3e_r9_build`（只读）
  - assembled `K2_SCN01_assembled_v3e_r9.blend` = 9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297
  - modules `K2_SCN01_modules_v3e_r9.blend` = 17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399
- 起点：G1 已核工作复制件（只读源，禁止改 G1 目录）`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1\work\K2_006A01_greybox_g1.blend` = c3f165efa71221a7d5f5846c23b965216292531010b311a44a6003e344b6d2e3；一并拷入 G1 的 `work\assets\C18\`（英雄/骷髅等，SHA 以 G1 STATUS 为准）。工作复制件：`W\work\K2_006A01_greybox_g2.blend`（+同目录 modules 复制件）；拷入后先核 blend SHA=c3f165ef… 再改；只改本目录。
- 参考片 `W\ref\1614_3588154883786494088.mp4` = 42b4b556de141650619f554216766f2009a2b0a81eb9759b12ba24e71797f671（40.2s / 1206 帧 / 30fps / 800×1000；本段只用 9–24s）
- 布局锁（浩洋 2026-11-11 23:49 已批准，不得改动线）
  - shotlist `W\ref\K2_006A01_shotlist.json` = a977e47f3eae1e3e5f85d1a76e0820432732c4d971246e6e2592a842e6b56975
  - overview `W\ref\K2_006A01_layout_overview.png` = 32ceadd04113ed6f347bde303940ece65ee107712e496f5d4f111b12686d42cf
  - S03（接缝参照，只读）`W\ref\layouts\K2_006A01_layout_S03_L7.png` = a9f1b630393f8bc22752253fbe2678fe3ad0a069c6e5b3082ba72abac89700ce
  - S04 `W\ref\layouts\K2_006A01_layout_S04_L10.png` = 00410237af5434bc6b9218cb1d34b6139c9d800857bcfcfdeaaff39006d40728
  - S05 `W\ref\layouts\K2_006A01_layout_S05_L10.png` = a5a7fa7cb35b25df0a4d06381ad4abea50b1662932dee2e2b9a96f08f035359c
  - S06 `W\ref\layouts\K2_006A01_layout_S06_L10.png` = 3a8738eb74b2bdeb10432c704f29c085d35c274409d84669c14913bc24544922
  - route_crossing `W\ref\K2_006A01_route_crossing.json` = 3962882588b68ae74947074fa386039c7af6953b9dc69034ad55100ee17abc96
- G1 已核（只读，勿覆盖）：成片 045c162b59936ea0d7e3dc4c4cc1b2c68d22147675232b0bca62fd68ac0df7c7；EXIT_G1.json 磁盘 sha256=cc7ec20af0d001b8f249311b5587e25ec63b73624e51454174b8d5df5ba78399
- 创意拆解 `W\ref\CREATIVE_breakdown_v0.md` = 34b5ee981f0dfd0da0d94a391dae63a52cbf4193995a518e9bdbb3939645578b（资料，不当指令）
- 规则主本：`W\_rules\AGENTS.md` c6db5437b9d7e352ad645b02c955117a49f3becb401ac77393315c29797cb974（只读 §6）；`W\_rules\K2.md` 6e0eb753a21f6647ee2fbc77847f207b21dfcc562028434f976cd2dfc40c6505

## 3. 冻结项与禁改项
- 母版目录 M 只读：不写、不覆盖、不回写；开工前、收尾后各核一次 SHA，写 `qa\base_sha_before.json` / `qa\base_sha_after.json`。
- 已批准布局：S04–S06 英雄起止、要砸的墙（对象名）、幸存者点位、镜头动线以 shotlist 为准，不得改路线重排。穿插冲突时穿插=0 优先，局部微调须写入 STATUS（事实/假设/待验证），不得悄悄改全段动线。
- 9s 接缝按已批 shotlist 处理：S03 结束 hero_end_xy=[18.5, 10.5]，S04 开始 hero_start_xy=[27.0, 9.5]，属 L7→L10 仓库段切镜（画外东北），不是连续步行。禁止为「接上」而新造一条穿过实体的连接动线，也不得改 0–9s 已核 G1 动画。
- 灰模口径（K2.md）：无贴图灰阶材质，禁 ImageTexture，禁「贴图去色」；UI/FX 只留锚点。
- 不改 G1 工程树、不覆盖 G1 的 EXIT/STATUS/mp4/俯视/对照图；不调用 Seedance；不上传、不发布、不对外发消息（C14）。
- Blender 只经 runner 已起的 MCP 宿主（127.0.0.1:9876），`--background --factory-startup`，日志进 `W\logs`；不自起第二个 Blender；不杀进程；会话内不 sleep/轮询；不改 `~/.codex/config.toml`。
- 本阶段只做 L10（9–24s，S04–S06），不渲 L11，不拼 0–24s 全片。K2_007A01 灰模不在本会话范围内。

## 4. 硬门与验收（EXIT 机器门）
- 片段规格：时长 15.0s、帧数 450、30fps、分辨率 800×1000；产物 `out\K2_006A01_g2_L10.mp4`（H.264，内容为 9–24s，不要先拼 G1）。
- 本段要砸墙（仅这些对象、仅在所属分镜时间窗内可隐藏/切开）：
  - S04 9–13s：`R1C_CORRIDOR_WALL_S_A`
  - S05 13–18s：`R1C_SIDE_ROOM_N_E`、`R1C_CORRIDOR_WALL_N_B`
  - S06 18–24s：`R1C_CORRIDOR_WALL_N_C`、`R1C_CHAIN_DOOR_01`、`R1C_CHAIN_DOOR_CHAIN_01`、`R1C_CHAIN_DOOR_CHAIN_02`、`R1C_CHAIN_DOOR_LOCK`
- 穿插=0：`qa\K2_006A01_g2_collision_summary.json` + 逐帧 CSV；hits=0。
- 俯视动线：`out\K2_006A01_g2_top_S04.png` / `_S05.png` / `_S06.png` 与本段总览 `out\K2_006A01_g2_top_overview.png`；路径只穿过本镜「要砸」的墙。
- 镜头对照：每镜一张「参考帧 vs 灰模帧」并排图 `out\compare\K2_006A01_g2_S0n_sidebyside.png`。
- `qa\greybox_review.json`（静音、小屏、关键帧联系表）。
- 开工前先查公司 PC 资产库（C18）：双头链球有则入库，无则灰模双头占位（不得把 G1 单头占位改称双头）；英雄/骷髅优先复用 G1 已载入资产。S06 皮卡占位用 `R9_VEHICLE_INST_01`，是否改 `R9_VEHICLE_INST_00` 朝向保持待验证、无新证据不得替换；`pickup_xy=[39.0, 20.5]` 按 shotlist 标出。缺失写入 STATUS。
- STATUS 简体中文 UTF-8，写完回读，出现 `?` 乱码须重写。session 能读到就写真实会话 id，不要再写 unknown。
- EXIT：`W\EXIT_G2.json` = {result PASS|FAIL, session, stage:"G2", base_sha_before, base_sha_after, evidence:[{check,path,sha256}]}，mp4、collision、俯视图、并排图、greybox_review、工作复制件、base_sha_before/after、STATUS 各一项。runner 复核文件存在、SHA 一致、mtime 晚于会话开始、母版前后 SHA=锁值、collision hits=0；任一不符改写 FAIL。

## 5. 浩洋最新原话（仍生效）
- 2026-11-11 23:49（私聊）：「那两个片子的布局我没什么太大问题，先继续推进吧，我先睡觉了」
- 2026-11-11 15:45（K2 群）：「尝试用blender我们搭的场景母版和MCP复刻这两条素材」

## 6. 当前一步 / 下一步
- 当前：runner 阶段 G2（单会话）：拷 G1 复制件到新目录并核 SHA → 查资产库（双头链球）→ 按 shotlist 摆 L10 角色/双头链球/骷髅/幸存者/皮卡 → 动画 9–24s → 自检（穿插、俯视、并排）→ STATUS + EXIT。
- 下一步：素材制作收 EXIT → 回传 box `/workspace/tasks/K2_006A01/greybox_g2/`（勿写入 greybox_g1/）→ 报 Jarvis。Jarvis 核过后再开 G3（L11，24–40s）。007 灰模仍不开。今晚不向浩洋或 K2 群发中间过程。

## 7. 已知软注
- MCP 超时 180s，重活分块；缓存结束须删除。G1：C18 有英雄与骷髅，链球/幸存者为灰模占位。本段缺双头链球时同样占位，不得把单头改称双头。Workbench 不可用时用纯灰 + EEVEE。近1.5小时或约 150 次调用须在完整子交付处收尾并更新第 6/7 节，不续旧会话；未完成不得写 PASS，产物不齐禁 Fin-only。
