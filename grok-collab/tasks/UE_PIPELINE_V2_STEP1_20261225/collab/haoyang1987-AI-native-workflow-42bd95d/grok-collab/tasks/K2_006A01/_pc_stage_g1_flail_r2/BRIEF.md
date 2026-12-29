# BRIEF · K2_006A01 灰模 G1 链球甩击修订 r2（L7 0–9s，S01–S03）
- 日期：2026-11-14（Asia/Shanghai）；hop=2；派活：素材制作；执行：公司 PC BJQJPC-0853 Codex
- 档位：gpt-6-astra ultra，speed=default（priority 禁开）
- 工程 W=`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r2`（新建；不得覆盖 r1 `K2_006A01_greybox_g1_flail` 与 `greybox_g1_phys`）
- 流程：`codex-dispatch`、`blender-greybox-delivery`；止于 G5。只读 AGENTS §6 + 项目规则 + 本 BRIEF，不读 TASK 历史。
- **启动：无本任务活锁、MCP 9876 空闲、新开 W。不得续 r1 会话 01a1d58c-2245-7892-9d0c-7973c65159f5，不得另起第二份 Blender，不杀外来进程。007 L4、KOA r3、SCN01 MCP r2、G2/G3 甩击、Seedance、再拼 0–40s 不得自开。**
- 截止：自 HEADER_OK 起约 1.5 小时，最晚 2026-11-14 04:30 Asia/Shanghai；到期不续。

## 0. 为何重开
Jarvis 已独立核收 r1 为 FAIL：EXIT sha256=24b4ae88e1277a0ee8250a9a86a36d168ddf00f2cad51b7dd8bbe46e40857c9d；validation b5515af803fb53ed71ccc349c867c955c3d370044ee55f102a88975c537a0998；STATUS 8618c0663c93e9908ffcaaf1fb3642fa61abbbb9c94801e10dd684289108fd3e。证据 13/13 SHA 一致，11 项成片/图/G5 图按清单缺失，无成片。首次调用 `work/build_flail.py` 时 Blender 5.2.1 宿主 PID 38808 报 EXCEPTION_ACCESS_VIOLATION（blender.exe 0x00007FF7D581B72B），MCP 为 WinError 10054；工作副本未保存，仍为 3ad2ac9b…。推断与释放原刚体点缓存有关（未定位到原生行号）。r1 草稿脚本不得照跑。r1 官方 FAIL EXIT 不得覆写。本轮校验脚本须 UTF-8（r1 第二次 validate 曾因编码失败另写 VALIDATE.err.log）。

## 1. 目标
浩洋 2026-11-13 23:12：「甩铁球的动作最好有物理引擎的效果，是甩动链子带动铁球去砸，现在这个铁球的运动轨迹很奇怪。」只改 0–9s 单头链球：手或手柄抡链，由链带着铁球走弧线砸墙，须有惯性滞后，不得直线捅刺。相机、已批动线、S02 刚体碎墙保留。不改母版，不开 Seedance，不改 G2/G3。

## 2. 输入锁（SHA256 全长）
- 母版 M=`C:\Users\Administrator\k2_scn01\v3e_r9_build`（只读）：assembled=9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297；modules=17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399
- 起点（只读，禁止改 G1_PHYS 目录）：`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_phys\work\K2_006A01_greybox_g1_phys.blend`=3ad2ac9b571f0cf181189b59293a002b5a73c6cf2080002a43cc7e7582387c23。拷到 `W\work\K2_006A01_greybox_g1_flail.blend`（含 C18），核 SHA=3ad2ac9b… 后再改。不要从 r1 工作树续改。
- 对照（禁止覆盖）：G1_PHYS 成片 80e3d7eefd240f2b9fa8b24a11d86195be183ce3fe0f1e820a5a8bf39a0b8823；EXIT_G1_PHYS db41eebb640054f05cb5fbf47adba8cb6e2fa798f39a41a3cd74fe0588f86f3c；EXIT_G1_PHYS_G5 58dc182cd86394d752f59f0e845a9a3d3cd40214b5067afde26e5c019688656c
- 参考 `W\ref\1614_3588154883786494088.mp4`=42b4b556de141650619f554216766f2009a2b0a81eb9759b12ba24e71797f671（只用 0–9s）
- 规则：`W\_rules\AGENTS.md` 0b557dc3de500a39318b863997141d89a509b2423734806f58363bfa5723acfc（只读 §6）；`W\_rules\K2.md` 6e0eb753a21f6647ee2fbc77847f207b21dfcc562028434f976cd2dfc40c6505

## 3. 冻结、禁改与宿主
- 母版只读；开工前/收尾后核 SHA，写 `qa\base_sha_before.json`、`qa\base_sha_after.json`。
- 动线冻结：S01 [21.8,4.2]→[18.2,4.2]；S02 [18.2,4.2]→[16.5,8.2]；S03 [16.5,8.2]→[18.5,10.5]。穿插=0 优先。
- 成片相机保持 G1_PHYS 斜俯视透视跟拍，禁止改回正下方 ORTHO。S02 碎墙口径保留（砸前完整，命中后刚体碎块崩开落地）。
- 灰模无贴图，禁 ImageTexture；不上传、不发布（C14）。不改旧 G1 / G1_PHYS / G2_PHYS / G3_PHYS / g3_phys_g5 / r1 greybox_g1_flail 及其 EXIT/mp4；不渲 9s 之后；不拼全片。
- **先起全新 MCP 宿主再改文件。** 只经已起 MCP（127.0.0.1:9876），`--background --factory-startup`，日志进 `W\logs`；不自起第二份；不杀进程；不 sleep/轮询；不改 `~/.codex/config.toml`。
- 清理原父级旋转链和刚体点缓存须分步、可回退，每步确认宿主仍活。若再遇 ACCESS_VIOLATION 或 WinError 10054，立即停、不得再开第二份 Blender，写 FAIL + 宿主日志后报 Jarvis。不要把 r1 草稿当修复脚本直接再跑。

## 4. 硬门（EXIT 机器门）
- 规格：9.0s、270 帧、30fps、800×1000；`out\K2_006A01_g1_flail_L7.mp4`（H.264 High，无音轨）。
- **链球甩击（硬）：** ①可见连续链，连接英雄/手柄与单头铁球，禁止断点链；②铁球体量一眼能认出，接近参考相对人物大小；③本段链长固定，禁止中途拉长/缩短或把球瞬移到目标；④链节与球用 Bullet 刚体约束，手/手柄为运动学驱动，球由链带动，须能看出抡起、惯性滞后、绕身弧线、拉直砸击和命中后回弹或带随，禁止把球的位置关键帧对准墙；⑤约 3.5s（约 F106）由甩出的球命中授权墙段，不得直线捅刺；⑥开场球须挂在链上，不得搁在家具上与角色脱节；⑦解算后烘焙，写 `qa\flail_setup.json`（约束、质量、固定链长米、shot_length_changed=false、ball_location_keyframes=false）和 `qa\flail_bake.json`；⑧固定链长在已批动线上够不到墙则停、报 Jarvis，不得拉长链或改动线凑 PASS。
- 碰撞保持：S02 `WALL_BREACH_3M_INST_000`、`WALL_BREACH_DEBRIS_INST_000`、`BREACH_FRAME_INST_000` 砸前完整、命中后碎块落地；本段窗外不得砸其他对象。
- 穿插=0：`qa\K2_006A01_g1_flail_collision_summary.json` + 逐帧 CSV；hits=0。已砸墙退出静态固体；动态碎块与链球不进胶囊 BVH。
- 俯视：`out\K2_006A01_g1_flail_top_S01.png` / `_S02.png` / `_S03.png`、`_top_overview.png`。并排：`out\compare\K2_006A01_g1_flail_S0n_sidebyside.png`，两边须同为斜俯视。`qa\greybox_review.json`；`qa\camera_vs_ref.json`（不得写成 ORTHO）。
- G5：按 `blender-greybox-delivery` 静音实时回放。禁止 ffplay `-autoexit`；`end.png` 须为真实 PNG，媒体钟到 9.0s、首截图后再过约 9s 墙钟才采。`qa\g5_playback.json` 须含 performed、墙钟、argv/command 且无 `-autoexit`。缺 G5 不得写 PASS。
- STATUS 简体中文 UTF-8；session 写真实 id。
- EXIT：`W\EXIT_G1_FLAIL_r2.json`={result,session,stage:"G1_FLAIL_r2",base_sha_before,base_sha_after,evidence:[{check,path,sha256}]}，须含 mp4、flail_setup/bake、collision、俯视、并排、greybox_review、camera_vs_ref、g5_playback、end.png、工作复制件、base_sha_before/after、STATUS。UTF-8 无 BOM，覆写前先备份。校验：存在、SHA、mtime、母版前后 SHA=锁值、旧 G1_PHYS 与 r1 FAIL EXIT 未变、hits=0、mp4 规格、shot_length_changed 与 ball_location_keyframes 均为 false、相机非 ORTHO、G5 无 `-autoexit` 且 end.png 为真 PNG；任一不符改写 FAIL。

## 5. 仍生效原话
- 2026-11-13 23:12：甩链带动铁球砸，轨迹不要奇怪。
- 2026-11-12 09:28：物理碰撞，视角与参考一致。Seedance 仍不开；STITCH 只作审看。

## 6. 当前 / 下一步
- 当前：新开 W，从 G1_PHYS 重拷并核 SHA → 起全新 MCP → 小步重建链球甩击 → 保留碎墙与相机 → 渲 0–9s → 自检与 G5 → STATUS + EXIT_G1_FLAIL_r2.json。
- 下一步：证据回传 `/workspace/tasks/K2_006A01/greybox_g1_flail_r2/`（勿写入 r1 / g1_phys / G2/G3 树）→ 报 Jarvis 核收。浩洋看过后再开 G2/G3 同口径甩击。不开 Seedance，不自拼。

## 7. 软注
- 勿再犯：铁球过小、断点链、直线捅刺、开场球与角色脱节。C18 抡臂不够时可用父接手/身体的手柄，但链和球必须由物理约束带动。MCP 超时 180s，重活分块；约 1.5 小时或 150 次调用须收尾，不续旧会话。
- r1 口径 BRIEF_G1_FLAIL.md sha256=4c48ed043ec027e88d6c390fafd7916cef475e6322f0563e4c6f69c63b9f7b14；冲突以本 r2 为准。
