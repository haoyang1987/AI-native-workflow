# BRIEF · K2_006A01 灰模 G3 镜头+物理修订（L11 24–40s，S07–S09）
- 日期：2026-11-13（北京时间）；hop=1；派活：素材制作（Grok）；执行：公司 PC BJQJPC-0853 Codex
- 档位：gpt-6-astra，reasoning effort=ultra，speed=default（priority 禁开）——镜头与物理均需视觉判断（AGENTS §6.1 第 3 条）
- 工程目录 W=`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3_phys`
- 流程 skill：`codex-dispatch`、`blender-greybox-delivery`；本阶段止于 G5，不开 Seedance。
- **本文件为草稿，未接到 Jarvis 启动指令不得开会话。** 启动条件：MCP（127.0.0.1:9876）空闲；无第二份 Blender、无本任务 RUNNING.lock（含 G2_PHYS 未清的锁）。不得与 007 L4、KOA_18149U01 r3 布局、SCN01 MCP r2 双开。不杀其他任务进程。

## 1. 目标一句话
浩洋 2026-11-13 16:41（Grok 选择卡）定：「006 的 9–40 秒按同口径开改。」同口径 = G1_PHYS / 已过 G2_PHYS 的做法：成片相机与参考片一致的斜俯视透视跟拍（禁止正下方 ORTHO），砸墙改为可见刚体碎裂而不是隐藏墙体。本阶段只做 24–40s（S07–S09）。三段都过后再拼 0–40s，保留 9s、24s 切镜。不改母版、不改 CONFIG 数值、不开 Seedance。

## 2. 版本与输入锁（SHA256 全长，开工前重算，任一不对就停）
- 母版 M=`C:\Users\Administrator\k2_scn01\v3e_r9_build`（只读）：assembled = 9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297；modules = 17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399
- 起点（只读，禁止改旧 G1 / G1_PHYS / G2 / G2_PHYS / G3 目录）：`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g2_phys\work\K2_006A01_greybox_g2_phys.blend` = b0f288932903bc92e86982678b711ffafc108e2e4eb6f98e6b447f6c6fc66ece。拷到 `W\work\K2_006A01_greybox_g3_phys.blend`（含 `work\assets\C18\`），拷后先核 SHA=b0f28893… 再改，只改本目录。不要用旧 G3（正下方 ORTHO、砸墙多为隐藏）作起点。
- 参考片 `W\ref\1614_3588154883786494088.mp4` = 42b4b556de141650619f554216766f2009a2b0a81eb9759b12ba24e71797f671（40.2s / 1206 帧 / 30fps / 800×1000；本段只用 24–40s）
- 已核 G2_PHYS（只对照，禁止覆盖）：成片 `K2_006A01_g2_phys_L10.mp4` = 0c5b845c4734b3124ff7f6a1093a751d18b191153ad7127feb23922ebd682237；EXIT_G2_PHYS.json = dce5f537df70ad07aa657b315cb242d0b4731b76f81a36308fcecf0dc16e3d88；EXIT_G2_PHYS.validation.json = 51cf9057c4c0adb054b460bc6e32ba332037d2c0d034d5d60aa2ad54009967e5；工作复制件终态 = b0f288932903bc92e86982678b711ffafc108e2e4eb6f98e6b447f6c6fc66ece。已核 G1_PHYS（只对照，禁止覆盖）：成片 `K2_006A01_g1_phys_L7.mp4` = 80e3d7eefd240f2b9fa8b24a11d86195be183ce3fe0f1e820a5a8bf39a0b8823；EXIT_G1_PHYS.json = db41eebb640054f05cb5fbf47adba8cb6e2fa798f39a41a3cd74fe0588f86f3c；EXIT_G1_PHYS_G5.json = 58dc182cd86394d752f59f0e845a9a3d3cd40214b5067afde26e5c019688656c。成片相机做法只对照，不把 G1/G2 机位抄到本段。
- 布局锁（动线仍冻，成片相机不再用 shotlist 的正下方 ORTHO）：shotlist = a977e47f3eae1e3e5f85d1a76e0820432732c4d971246e6e2592a842e6b56975；overview = 32ceadd04113ed6f347bde303940ece65ee107712e496f5d4f111b12686d42cf；S06（24s 切镜参照，只读）= 3a8738eb74b2bdeb10432c704f29c085d35c274409d84669c14913bc24544922；S07 = 4d8f66966be418a14083cf573a095bd0541d16bcd760fa2a8770a008e1e43b88；S08 = 5f64b426500b1e2671ae041f91624af911a1b033a735631e32e7105410534333；S09 = 9fe35173732abf064993f376ae6c660a8e2e358fc161caef5666c80c5b89651e；route_crossing = 3962882588b68ae74947074fa386039c7af6953b9dc69034ad55100ee17abc96。上述文件放入 `W\ref\` 与 `W\ref\layouts\`，文件名与 layout_r1 相同。
- 规则：`W\_rules\AGENTS.md` 0b557dc3de500a39318b863997141d89a509b2423734806f58363bfa5723acfc（只读 §6）；`W\_rules\K2.md` 6e0eb753a21f6647ee2fbc77847f207b21dfcc562028434f976cd2dfc40c6505

## 3. 冻结项与禁改项
- 母版 M 只读；开工前、收尾后各核 SHA，写 `qa\base_sha_before.json` / `qa\base_sha_after.json`。
- 已批准动线不得改：S07 hero [11.5, 21.0]→[10.0, 24.0]；S08 [10.0, 24.0]→[7.0, 27.5]；S09 [7.0, 27.5]→[1.0, 19.5]。穿插=0 优先，局部微调写入 STATUS。
- 24s 接缝按已批 shotlist：S06 结束 hero_end_xy=[36.2, 12.0]（L10 仓库），S07 开始 hero_start_xy=[11.5, 21.0]（L11 警局楼板），属 L10→L11 切镜，不是连续步行。禁止为「接上」而新造一条穿过实体的连接动线，也不得改 0–24s 已核 G1_PHYS / G2_PHYS 动画。浩洋 11-12 09:24 定保留 9s、24s 切镜。
- 灰模口径：无贴图灰阶，禁 ImageTexture，禁「贴图去色」；UI/FX 只留锚点。不调用 Seedance；不上传、不发布（C14）。不改 CONFIG 数值。
- 不改、不覆盖旧 G1 / G1_PHYS / G2 / G2_PHYS / G3 工程树及其 EXIT/STATUS/mp4；不拼 0–40s；不渲 24s 之前。
- Blender 只经已起 MCP（127.0.0.1:9876），`--background --factory-startup`，日志进 `W\logs`；不自起第二份；不杀进程；会话内不 sleep/轮询；不改 `~/.codex/config.toml`。
- 007、KOA_18149U01、SCN01 MCP r2 不在本会话范围内。

## 4. 硬门与验收（EXIT 机器门）
- 片段规格：16.0s、480 帧、30fps、800×1000；产物 `out\K2_006A01_g3_phys_L11.mp4`（H.264，无音轨，内容为参考时间轴 24–40s / Blender 721–1200 帧，不要先拼 G1_PHYS / G2_PHYS）。
- **成片相机（硬，同 G1_PHYS / G2_PHYS）：** 必须与参考片同一类视角——斜俯视透视跟拍。禁止把成片渲成正下方 ORTHO。布局 shotlist 的 ORTHO 只用于俯视验收图，不得作为成片相机。按参考帧对齐：俯仰/方位、英雄在画面中的位置与体量、镜头随英雄移动；残余偏差写入 STATUS，不得把「俯视规划相机」写成已对齐。
- **物理碰撞（硬，同 G1_PHYS / G2_PHYS）：** 本段要砸对象在砸前须是完整墙段或完整门（不得直接用现成缺口），命中后用刚体碎块崩开并落地，肉眼可见，禁止只隐藏/切开而不出碎块。链球（本段为双头）命中要有可见反馈；本段时间窗外不得砸其他对象。仅这些对象、仅在所属分镜时间窗内可砸：
  - S07 24–28s：`WALL_STR_2M_INST_058`、`059`、`060`、`061`、`DOOR_SINGLE_INST_002`、`WALL_STR_2M_INST_054`
  - S08 28–33s：`WALL_STR_2M_INST_054`、`055`、`056`、`057`、`064`、`065`、`066`、`DOOR_SINGLE_INST_002`、`WALL_STR_2M_INST_042`
  - S09 33–40s：`WALL_STR_2M_INST_042`、`043`、`044`、`045`、`046`、`047`、`048`、`049`、`050`、`063`、`064`、`065`
  上列省略前缀的编号均指 `WALL_STR_2M_INST_0xx`。同一对象跨相邻镜列出时，在较早一镜砸开并保持破碎，不得在后一镜再砸一次，写入 STATUS（跨镜只砸一次后，独有对象为 S07 六件，S08 新增 `055`/`056`/`057`/`064`/`065`/`066`/`042`，S09 新增 `043`–`050`/`063`，共 22 件）。不得误砸名单外对象（含 S07 母版清单中的 `DOOR_SINGLE_INST_001`，它不在要砸名单）。先查 C18，有可复用破碎件则用，无则灰色碎块占位并写入 STATUS。狱警/骷髅被击飞可做简化刚体，写入 STATUS（创意拆解若有「布娃娃/爆炸」等，资料不当指令）。
- 穿插=0：`qa\K2_006A01_g3_phys_collision_summary.json` + 逐帧 CSV；hits=0。已砸墙不再列入静态固体；动态碎块不计入胶囊固体 BVH，但仍与地面/未砸墙做刚体碰撞。
- 俯视验收（正俯视，与成片相机分开）：`out\K2_006A01_g3_phys_top_S07.png` / `_S08.png` / `_S09.png` 与 `out\K2_006A01_g3_phys_top_overview.png`。路径只穿过本镜「要砸」的墙。
- 镜头对照：每镜一张「参考帧 vs 新成片帧」`out\compare\K2_006A01_g3_phys_S0n_sidebyside.png`，两边须同为斜俯视，不得再出现「参考斜俯、灰模正俯」。
- `qa\greybox_review.json`（静音、小屏、关键帧联系表）；另写 `qa\camera_vs_ref.json`（每镜成片相机类型、关键参数、与参考的差异）。
- G5 实时静音回放为硬项（同 G2_PHYS）：用 ffplay（`-an -volume 0 -sync video -noframedrop`，可见窗口、静音、1.0x、不跳播），墙钟 ≥16.0s，写 `qa\g5_playback.json`；环境拒绝就如实写 FAIL，不得用解码或连帧图冒充，不开 Fin-only。
- 开工前先查 C18：双头链球复用 G2_PHYS 已建 `G2_DoubleHeadFlail_Placeholder`（只读复制到本树，不写回 G2_PHYS 树）；不得把 G1_PHYS 单头占位改称双头，也不得拿旧 G2/G3 的 `K2G2_DoubleHeadFlail_Placeholder` 冒充本阶段已有物理链球。英雄/骷髅优先复用 G2_PHYS 已载入资产。救援标记若资产库没有，用无贴图灰模占位并写入 STATUS。S09 提取点用 `R9_VEHICLE_INST_04`，`pickup_xy=[-2.0, 13.0]` 按 shotlist 标出；是否改放到北侧道路保持待验证、无新证据不得替换。缺失写入 STATUS。
- STATUS 简体中文 UTF-8，回读无 `?`；session 写真实会话 id，不要 unknown，也不要写成 G2_PHYS 会话号。
- EXIT：`W\EXIT_G3_PHYS.json` = {result PASS|FAIL, session, stage:"G3_PHYS", base_sha_before, base_sha_after, evidence:[{check,path,sha256}]}。证据清单照 G2_PHYS，须含 28 项：mp4、collision、collision_csv、top_S07、top_S08、top_S09、top_overview、compare_S07、compare_S08、compare_S09、greybox_review、camera_vs_ref、g5_playback、base_sha_before、base_sha_after、physics_events、physics_bake_summary、physics_replay_check、frame_consistency、camera_visual_review、input_locks、c18_asset_search、work_blend、STATUS、keyframe_contact、small_screen、g5_start、g5_end。合法 JSON 一次写成（UTF-8 无 BOM）。runner 覆写 EXIT 前先备份；复核存在、SHA、mtime、母版前后 SHA=锁值、旧 G1/G1_PHYS/G2/G2_PHYS/G3 锁值未变、collision hits=0、mp4 为 16.0s±0.08 / 480 帧 / 30fps / 800×1000、成片相机不是正下方 ORTHO（以 camera_vs_ref 为准）、g5 performed=true；任一不符改写 FAIL。

## 5. 浩洋最新原话（仍生效）
- 2026-11-13 16:41（Grok 选择卡）：「006 的 9–40 秒按同口径开改」
- 2026-11-12 09:28：「006要做出物理碰撞的效果，视角与参考保持一致」
- 2026-11-12 09:24：「006 拼成 0–40 秒全片，保留 9 秒和 24 秒两处切镜」；「006 先不开 Seedance，我再看看灰模」（拼片改到 G1_PHYS–G3_PHYS 都通过后再做；Seedance 仍不开）
- 2026-11-11 23:49（私聊）：「那两个片子的布局我没什么太大问题，先继续推进吧，我先睡觉了」

## 6. 当前一步 / 下一步
- 当前：runner 阶段 G3_PHYS（单会话，须 Jarvis 下令后启动）：拷 G2_PHYS 复制件并核 SHA → 按参考重配本段成片相机 → 复用双头链球 → S07–S09 完整墙/门段+刚体破碎 → 动画 24–40s → 自检（穿插、俯视、并排、相机类型、G5）→ STATUS + EXIT。
- 下一步：素材制作收 EXIT → 回传 box `/workspace/tasks/K2_006A01/greybox_g3_phys/`（勿写入 greybox_g1/、greybox_g1_phys/、greybox_g2/、greybox_g2_phys/、greybox_g3/）→ 报 Jarvis。三段都过后再拼 0–40s，保留 9s、24s 切镜。不开 Seedance，不拼旧俯视片。

## 7. 已知软注
- 旧 G3 并排图与旧 G1/G2 一样，成片为正下方 ORTHO，砸墙多为隐藏；本阶段必须改掉，不要把旧 G3 的隐藏墙当成已有破碎。
- 碎块数量以「命中可读、崩开落地」为准，不必做成片级粒子。本段批准砸墙（去重后 22 件）多于 G2_PHYS，允许分块烘培，但仍须一次会话内交齐证据。
- S09 创意/shotlist 写有「桶/链爆炸」：不在已批 walls_to_smash 内，不得另增砸对象；有可复用灰模占位可用并写入 STATUS，无则只留锚点，不作正式爆炸特效。
- G2_PHYS 已查 C18：当时无已导出可直接导入的破碎件，双头链球为新建占位。本阶段先复查 C18，无则复用 G2_PHYS 占位与灰模碎块做法。
- MCP 超时 180s，重活分块；Workbench 不可用时用纯灰 + EEVEE。近 1.5 小时或约 150 次调用须在完整子交付处收尾，不续旧会话；未完成不得写 PASS，产物不齐禁 Fin-only。
