# BRIEF · K2_006A01 灰模 G2 镜头+物理修订（L10 9–24s，S04–S06）
- 日期：2026-11-13（北京时间）；hop=1；派活：素材制作（Grok）；执行：公司 PC BJQJPC-0853 Codex
- 档位：gpt-6-astra，reasoning effort=ultra，speed=default（priority 禁开）——镜头与物理均需视觉判断（AGENTS §6.1 第 3 条）
- 工程目录 W=`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g2_phys`
- 流程 skill：`codex-dispatch`、`blender-greybox-delivery`；本阶段止于 G5，不开 Seedance。
- **本文件为草稿，未接到 Jarvis 启动指令不得开会话。** 启动条件：MCP（127.0.0.1:9876）空闲；无第二份 Blender、无本任务 RUNNING.lock。不得与 007 L4、KOA_18149U01 r3 布局、SCN01 MCP r2 双开。不杀其他任务进程。

## 1. 目标一句话
浩洋 2026-11-13 16:41（Grok 选择卡）定：「006 的 9–40 秒按同口径开改。」同口径 = G1_PHYS 已过的做法：成片相机与参考片一致的斜俯视透视跟拍（禁止正下方 ORTHO），砸墙改为可见刚体碎裂而不是隐藏墙体。本阶段只做 9–24s（S04–S06）。G3_PHYS（24–40s）在本阶段过门后再开；三段都过后再拼 0–40s，保留 9s、24s 切镜。不改母版、不开 Seedance。

## 2. 版本与输入锁（SHA256 全长，开工前重算，任一不对就停）
- 母版 M=`C:\Users\Administrator\k2_scn01\v3e_r9_build`（只读）：assembled = 9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297；modules = 17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399
- 起点（只读，禁止改旧 G1 / G1_PHYS / G2 / G3 目录）：`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_phys\work\K2_006A01_greybox_g1_phys.blend` = 3ad2ac9b571f0cf181189b59293a002b5a73c6cf2080002a43cc7e7582387c23。拷到 `W\work\K2_006A01_greybox_g2_phys.blend`（含 `work\assets\C18\`），拷后先核 SHA=3ad2ac9b… 再改，只改本目录。不要用旧 G2（正下方 ORTHO、砸墙多为隐藏）作起点。
- 参考片 `W\ref\1614_3588154883786494088.mp4` = 42b4b556de141650619f554216766f2009a2b0a81eb9759b12ba24e71797f671（40.2s / 1206 帧 / 30fps / 800×1000；本段只用 9–24s）
- 已核 G1_PHYS（只对照，禁止覆盖）：成片 `K2_006A01_g1_phys_L7.mp4` = 80e3d7eefd240f2b9fa8b24a11d86195be183ce3fe0f1e820a5a8bf39a0b8823；EXIT_G1_PHYS.json = db41eebb640054f05cb5fbf47adba8cb6e2fa798f39a41a3cd74fe0588f86f3c；EXIT_G1_PHYS_G5.json = 58dc182cd86394d752f59f0e845a9a3d3cd40214b5067afde26e5c019688656c；camera_vs_ref = a487f6ebeaa0a58a5ad52d0a2c6f6db67d847c5c83c6189daf4109a4e084f2ca（成片相机做法只对照，不把 G1 机位抄到本段）
- 布局锁（动线仍冻，成片相机不再用 shotlist 的正下方 ORTHO）：shotlist = a977e47f3eae1e3e5f85d1a76e0820432732c4d971246e6e2592a842e6b56975；overview = 32ceadd04113ed6f347bde303940ece65ee107712e496f5d4f111b12686d42cf；S03（9s 切镜参照，只读）= a9f1b630393f8bc22752253fbe2678fe3ad0a069c6e5b3082ba72abac89700ce；S04 = 00410237af5434bc6b9218cb1d34b6139c9d800857bcfcfdeaaff39006d40728；S05 = a5a7fa7cb35b25df0a4d06381ad4abea50b1662932dee2e2b9a96f08f035359c；S06 = 3a8738eb74b2bdeb10432c704f29c085d35c274409d84669c14913bc24544922；route_crossing = 3962882588b68ae74947074fa386039c7af6953b9dc69034ad55100ee17abc96。上述文件放入 `W\ref\` 与 `W\ref\layouts\`，文件名与 layout_r1 相同。
- 规则：`W\_rules\AGENTS.md` 0b557dc3de500a39318b863997141d89a509b2423734806f58363bfa5723acfc（只读 §6）；`W\_rules\K2.md` 6e0eb753a21f6647ee2fbc77847f207b21dfcc562028434f976cd2dfc40c6505

## 3. 冻结项与禁改项
- 母版 M 只读；开工前、收尾后各核 SHA，写 `qa\base_sha_before.json` / `qa\base_sha_after.json`。
- 已批准动线不得改：S04 hero [27.0, 9.5]→[29.0, 11.2]；S05 [29.0, 11.2]→[30.8, 15.0]；S06 [30.8, 15.0]→[36.2, 12.0]。穿插=0 优先，局部微调写入 STATUS。
- 9s 接缝按已批 shotlist：S03 结束 hero_end_xy=[18.5, 10.5]，S04 开始 hero_start_xy=[27.0, 9.5]，属 L7→L10 仓库段切镜（画外东北），不是连续步行。禁止为「接上」而新造一条穿过实体的连接动线，也不得改 0–9s 已核 G1_PHYS 动画。浩洋 11-12 09:24 定保留 9s、24s 切镜。
- 灰模口径：无贴图灰阶，禁 ImageTexture，禁「贴图去色」；UI/FX 只留锚点。不调用 Seedance；不上传、不发布（C14）。
- 不改、不覆盖旧 G1 / G1_PHYS / G2 / G3 工程树及其 EXIT/STATUS/mp4；不拼 0–40s；不渲 9s 之前或 24s 之后；不开 G3_PHYS。
- Blender 只经已起 MCP（127.0.0.1:9876），`--background --factory-startup`，日志进 `W\logs`；不自起第二份；不杀进程；会话内不 sleep/轮询；不改 `~/.codex/config.toml`。
- 007、KOA_18149U01、SCN01 MCP r2 不在本会话范围内。

## 4. 硬门与验收（EXIT 机器门）
- 片段规格：15.0s、450 帧、30fps、800×1000；产物 `out\K2_006A01_g2_phys_L10.mp4`（H.264，无音轨，内容为参考时间轴 9–24s，不要先拼 G1_PHYS）。
- **成片相机（硬，同 G1_PHYS）：** 必须与参考片同一类视角——斜俯视透视跟拍。禁止把成片渲成正下方 ORTHO。布局 shotlist 的 ORTHO 只用于俯视验收图，不得作为成片相机。按参考帧对齐：俯仰/方位、英雄在画面中的位置与体量、镜头随英雄移动；残余偏差写入 STATUS，不得把「俯视规划相机」写成已对齐。
- **物理碰撞（硬，同 G1_PHYS）：** 本段要砸对象在砸前须是完整墙段或完整门/链（不得直接用现成缺口），命中后用刚体碎块崩开并落地，肉眼可见，禁止只隐藏/切开而不出碎块。链球（本段为双头）命中要有可见反馈；本段时间窗外不得砸其他对象。仅这些对象、仅在所属分镜时间窗内可砸：
  - S04 9–13s：`R1C_CORRIDOR_WALL_S_A`
  - S05 13–18s：`R1C_SIDE_ROOM_N_E`、`R1C_CORRIDOR_WALL_N_B`
  - S06 18–24s：`R1C_CORRIDOR_WALL_N_C`、`R1C_CHAIN_DOOR_01`、`R1C_CHAIN_DOOR_CHAIN_01`、`R1C_CHAIN_DOOR_CHAIN_02`、`R1C_CHAIN_DOOR_LOCK`
  先查 C18，有可复用破碎件则用，无则灰色碎块占位并写入 STATUS。狱警/骷髅被击飞可做简化刚体，写入 STATUS（创意拆解 L10 有「狱警布娃娃击飞」，资料不当指令）。
- 穿插=0：`qa\K2_006A01_g2_phys_collision_summary.json` + 逐帧 CSV；hits=0。已砸墙不再列入静态固体；动态碎块不计入胶囊固体 BVH，但仍与地面/未砸墙做刚体碰撞。
- 俯视验收（正俯视，与成片相机分开）：`out\K2_006A01_g2_phys_top_S04.png` / `_S05.png` / `_S06.png` 与 `out\K2_006A01_g2_phys_top_overview.png`。路径只穿过本镜「要砸」的墙。
- 镜头对照：每镜一张「参考帧 vs 新成片帧」`out\compare\K2_006A01_g2_phys_S0n_sidebyside.png`，两边须同为斜俯视，不得再出现「参考斜俯、灰模正俯」。
- `qa\greybox_review.json`（静音、小屏、关键帧联系表）；另写 `qa\camera_vs_ref.json`（每镜成片相机类型、关键参数、与参考的差异）。
- G5 实时静音回放为硬项（吸取 G1_PHYS 当时只记 PARTIAL 的教训）：用 ffplay（`-an -volume 0 -sync video -noframedrop`，可见窗口、静音、1.0x、不跳播），墙钟 ≥15.0s，写 `qa\g5_playback.json`；环境拒绝就如实写 FAIL，不得用解码或连帧图冒充，不开 Fin-only。
- 开工前先查 C18：双头链球有则入库；旧 G2 已建占位 `K2G2_DoubleHeadFlail_Placeholder` 可只读复制，不写回旧 G2 树；无则灰模双头占位，不得把 G1_PHYS 单头占位改称双头。英雄/骷髅优先复用 G1_PHYS 已载入资产。S06 皮卡占位用 `R9_VEHICLE_INST_01`，`pickup_xy=[39.0, 20.5]` 按 shotlist 标出；是否改 `R9_VEHICLE_INST_00` 朝向保持待验证、无新证据不得替换。缺失写入 STATUS。
- STATUS 简体中文 UTF-8，回读无 `?`；session 写真实会话 id，不要 unknown。
- EXIT：`W\EXIT_G2_PHYS.json` = {result PASS|FAIL, session, stage:"G2_PHYS", base_sha_before, base_sha_after, evidence:[{check,path,sha256}]}，须含 mp4、collision、俯视图、并排图、greybox_review、camera_vs_ref、g5_playback、工作复制件、base_sha_before/after、STATUS 各一项。合法 JSON 一次写成（UTF-8 无 BOM）。runner 覆写 EXIT 前先备份；复核存在、SHA、mtime、母版前后 SHA=锁值、旧 G1/G1_PHYS/G2/G3 锁值未变、collision hits=0、mp4 为 15.0s±0.08 / 450 帧 / 30fps / 800×1000、成片相机不是正下方 ORTHO（以 camera_vs_ref 为准）、g5 performed=true；任一不符改写 FAIL。

## 5. 浩洋最新原话（仍生效）
- 2026-11-13 16:41（Grok 选择卡）：「006 的 9–40 秒按同口径开改」
- 2026-11-12 09:28：「006要做出物理碰撞的效果，视角与参考保持一致」
- 2026-11-12 09:24：「006 拼成 0–40 秒全片，保留 9 秒和 24 秒两处切镜」；「006 先不开 Seedance，我再看看灰模」（拼片改到 G1_PHYS–G3_PHYS 都通过后再做；Seedance 仍不开）
- 2026-11-11 23:49（私聊）：「那两个片子的布局我没什么太大问题，先继续推进吧，我先睡觉了」

## 6. 当前一步 / 下一步
- 当前：runner 阶段 G2_PHYS（单会话，须 Jarvis 下令后启动）：拷 G1_PHYS 复制件并核 SHA → 按参考重配本段成片相机 → 双头链球 → S04–S06 完整墙/门段+刚体破碎 → 动画 9–24s → 自检（穿插、俯视、并排、相机类型、G5）→ STATUS + EXIT。
- 下一步：素材制作收 EXIT → 回传 box `/workspace/tasks/K2_006A01/greybox_g2_phys/`（勿写入 greybox_g1/、greybox_g1_phys/、greybox_g2/、greybox_g3/）→ 报 Jarvis。通过后再开 G3_PHYS（24–40s，另写 BRIEF，同口径）。三段都过后再拼 0–40s，保留 9s、24s 切镜。不开 Seedance，不拼旧俯视片。

## 7. 已知软注
- 旧 G2 并排图与旧 G1 一样，成片为正下方 ORTHO，砸墙多为隐藏；本阶段必须改掉，不要把旧 G2 的隐藏墙当成已有破碎。
- 碎块数量以「命中可读、崩开落地」为准，不必做成片级粒子。
- MCP 超时 180s，重活分块；Workbench 不可用时用纯灰 + EEVEE。近 1.5 小时或约 150 次调用须在完整子交付处收尾，不续旧会话；未完成不得写 PASS，产物不齐禁 Fin-only。
