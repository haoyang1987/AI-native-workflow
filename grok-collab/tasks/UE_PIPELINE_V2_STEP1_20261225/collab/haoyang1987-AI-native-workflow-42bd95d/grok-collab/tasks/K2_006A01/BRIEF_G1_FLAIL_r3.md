# BRIEF · K2_006A01 灰模 G1 链球甩击修订 r3（L7 0–9s，S01–S03）
- 日期：2026-11-14（Asia/Shanghai）；hop=1；派活：素材制作；执行：公司 PC BJQJPC-0853 Codex
- 档位：gpt-6-astra ultra，speed=default（priority 禁开）
- 工程 W=`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r3`（新建；不得覆盖 r2/r1/`greybox_g1_phys`）
- 流程：`codex-dispatch`、`blender-greybox-delivery`；止于 G5。只读 AGENTS §6 + 项目规则 + 本 BRIEF，不读 TASK 历史。
- **启动：无本任务活锁、MCP 9876 空闲、新开 W。不得续 r2 会话 01a1d5f0-f940-7b82-bba3-521837043812，不得另起第二份 Blender。007 L4、KOA r3、SCN01 MCP r2、G2/G3 甩击、Seedance、再拼不得自开。**
- 截止：自 HEADER_OK 起约 1.5 小时，到期不续。HEADER_OK 后回 Jarvis，再设一次性截止例程。

## 0. 为何重开
浩洋 2026-11-14 15:18 原话：「角色手抡铁链，现在好像是在头上长出来的铁链，然后，铁球撞到的家具也应该被打碎。」Jarvis 对照 r2 成片：链的可见起点偏在头肩附近；铁球扫过的桌椅仍完整。r2 已独立核收 PASS（成片 493ded7d…、EXIT e96af016…、工作副本 d0c04294…，全长见第 2 节）。本轮只改上述两点，保留 r2 链球物理、相机、已批动线和授权墙碎裂。r2 成片与 EXIT 不得覆写。

## 1. 目标
只改 0–9s：①铁链从手里抡出，握持点在手（或手中可见手柄），第一链节接手/手柄，禁止像从头、颈或肩长出；②铁球实际撞到的家具须打碎，砸前完整、命中后刚体碎块崩开落地，口径与授权墙相同。不改母版与 G2/G3，不开 Seedance。

## 2. 输入锁（SHA256 全长）
- 母版 M=`C:\Users\Administrator\k2_scn01\v3e_r9_build`（只读）：assembled=9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297；modules=17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399
- 起点（只读，禁止改 r2 目录）：`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r2\work\K2_006A01_greybox_g1_flail.blend`=d0c042943e6b75f41995e60ef2d16b1a6f2e351f26605e30d1b60bd03e7c1ab2。拷到 `W\work\K2_006A01_greybox_g1_flail.blend`，核 SHA 后再改。勿从 G1_PHYS 或 r1 重绑。
- 对照（禁止覆盖）：r2 成片 493ded7df5b940d10173a3c3bf37a8abd0ade8a12ab56bc16d86a551ccac7a50；EXIT_G1_FLAIL_r2 e96af016f5339ab3bbdaef45019372c6097596a9e4074894611fd0c83f9ce748；r1 FAIL EXIT 24b4ae88e1277a0ee8250a9a86a36d168ddf00f2cad51b7dd8bbe46e40857c9d；G1_PHYS blend 3ad2ac9b571f0cf181189b59293a002b5a73c6cf2080002a43cc7e7582387c23、成片 80e3d7eefd240f2b9fa8b24a11d86195be183ce3fe0f1e820a5a8bf39a0b8823
- 参考 `W\ref\1614_3588154883786494088.mp4`=42b4b556de141650619f554216766f2009a2b0a81eb9759b12ba24e71797f671（只用 0–9s）
- 规则：`W\_rules\AGENTS.md` 0b557dc3de500a39318b863997141d89a509b2423734806f58363bfa5723acfc（只读 §6）；`W\_rules\K2.md` 6e0eb753a21f6647ee2fbc77847f207b21dfcc562028434f976cd2dfc40c6505

## 3. 冻结、禁改与宿主
- 母版只读；开工前/收尾后核 SHA，写 `qa\base_sha_before.json`、`qa\base_sha_after.json`。动线冻结：S01 [21.8,4.2]→[18.2,4.2]；S02 [18.2,4.2]→[16.5,8.2]；S03 [16.5,8.2]→[18.5,10.5]。穿插=0 优先。
- 成片相机保持 r2 / G1_PHYS 斜俯视透视跟拍，禁止改回正下方 ORTHO。S02 授权墙碎裂口径保留（`WALL_BREACH_3M_INST_000`、`WALL_BREACH_DEBRIS_INST_000`、`BREACH_FRAME_INST_000`：砸前完整，命中后刚体碎块落地）。
- 灰模无贴图，禁 ImageTexture；不上传、不发布（C14）。不改 G1 / G1_PHYS / G2_PHYS / G3_PHYS / r1 / r2 树及其 EXIT/mp4；不渲 9s 之后；不拼全片。
- **先起全新 MCP 宿主再改文件。** 只经已起 MCP（127.0.0.1:9876），`--background --factory-startup`，日志进 `W\logs`；不自起第二份、不杀进程、不 sleep/轮询、不改 `~/.codex/config.toml`。若再遇 ACCESS_VIOLATION 或 WinError 10054，立即停并写 FAIL + 宿主日志，报 Jarvis。

## 4. 本轮改点（硬）
### 4.1 手抡铁链
- 可见握持点必须在英雄手上；手柄（如 R2_FlailHandle / R2_GripShaft）父级只能接手或手骨骼，禁止父接头、颈、肩或身体中心。开场到命中前，链的近端都要从手读出，不能像从头顶长出。r2 运动参数 z=0.9（接近头高），本轮须改到手部高度，让抡臂/抡手可读。不得再用「父接身体」凑驱动。
- 仍为手柄运动学驱动，链节与球用 Bullet 约束，球由链带动；禁止球位置关键帧；本段链长固定，禁止中途拉长或改动线凑 PASS。够不到墙则停、报 Jarvis。
- 写 `qa\flail_setup.json`：须含 grip_parent、grip_world_height_m、hand_attachment=true、shot_length_changed=false、ball_location_keyframes=false；并写 `qa\flail_bake.json`。

### 4.2 铁球撞到的家具打碎
- 「家具」指桌、椅、显示器、箱子等室内摆件，不含角色/幸存者，也不另砸未授权墙段。仅打碎铁球实际碰到的对象，禁止改动线、拉长链或把未碰到的家具整屋砸碎。被砸家具须砸前完整、命中后可见刚体碎块崩开落地，不得只隐藏或缩小消失。
- 写 `qa\furniture_break.json`：列出被砸对象名、首次接触帧/秒、碎裂是否可见；若未碰到任何家具，写 hits=0 并说明，不得假造碎裂，同时在 STATUS 报 Jarvis。授权墙约 3.5s（约 F106）碎裂时序仍保留。

## 5. 其余硬门（EXIT 机器门）
- 规格：9.0s、270 帧、30fps、800×1000；`out\K2_006A01_g1_flail_L7.mp4`（H.264 High，无音轨）。链球其余硬门同 r2：可见连续链接手/手柄与单头铁球，体量可辨；能看出从手里抡起、惯性滞后、绕身弧线、拉直砸击和命中后回弹或带随；开场球挂在链上。
- 穿插=0：`qa\K2_006A01_g1_flail_collision_summary.json` + 逐帧 CSV；hits=0。已砸墙与已碎家具退出静态固体；动态碎块与链球不进胶囊 BVH。
- 俯视：`out\K2_006A01_g1_flail_top_S01.png` / `_S02.png` / `_S03.png`、`_top_overview.png`。并排：`out\compare\K2_006A01_g1_flail_S0n_sidebyside.png`，两边须同为斜俯视。`qa\greybox_review.json`；`qa\camera_vs_ref.json`（不得写成 ORTHO）。
- G5：同 r2 与 `blender-greybox-delivery`。禁止 ffplay `-autoexit`；`end.png` 须为真 PNG，媒体钟到 9.0s、首截后再过约 9s 墙钟才采。`qa\g5_playback.json` 须含 performed、墙钟、argv/command 且无 `-autoexit`。缺 G5 不得写 PASS。
- STATUS 简体中文 UTF-8；session 写真实 id。EXIT：`W\EXIT_G1_FLAIL_r3.json`={result,session,stage:"G1_FLAIL_r3",base_sha_before,base_sha_after,evidence:[{check,path,sha256}]}，须含 mp4、flail_setup/bake、furniture_break、collision、俯视、并排、greybox_review、camera_vs_ref、g5_playback、end.png、工作复制件、base_sha_*、STATUS。UTF-8 无 BOM，覆写前先备份。校验：存在、SHA、mtime、母版前后 SHA=锁值、r2 成片/EXIT 与 r1 FAIL EXIT 及 G1_PHYS 未变、hits=0、mp4 规格、hand_attachment=true、shot_length_changed 与 ball_location_keyframes 均为 false、相机非 ORTHO、G5 无 `-autoexit` 且 end.png 为真 PNG；不符则 FAIL。校验脚本须 UTF-8。

## 6. 当前 / 下一步
- 当前：新开 W，从 r2 工作副本重拷并核 SHA → 起全新 MCP → 把握持改到手上 → 给铁球实际碰到的家具加刚体碎裂 → 保留授权墙与相机 → 渲 0–9s → 自检与 G5 → EXIT_G1_FLAIL_r3.json。
- 下一步：证据回传 `/workspace/tasks/K2_006A01/greybox_g1_flail_r3/`（勿写入 r2 / r1 / g1_phys / G2/G3 树）→ 报 Jarvis 核收。浩洋再看过前不开 G2/G3 甩击、Seedance 或再拼。

## 7. 软注
- 仍生效：11-13 23:12 甩链带球砸；11-12 09:28 物理碰撞、视角与参考一致。勿再把链起点抬到头高。家具碎裂用刚体碎块，勿只删物体。MCP 超时 180s，重活分块；约 1.5 小时或 150 次调用须收尾，不续旧会话。r2 BRIEF sha256=ecbb5f78a366fc7d5f98764864aab89fa259e43f361adadf7a75060cff505f71；冲突以 r3 为准。
