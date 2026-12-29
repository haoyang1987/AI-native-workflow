# BRIEF · K2_006A01 灰模 G1 链球甩击修订（L7 0–9s，S01–S03）
- 日期：2026-11-13（Asia/Shanghai）；hop=1；派活：素材制作（Grok）；执行：公司 PC BJQJPC-0853 Codex
- 档位：gpt-6-astra，reasoning effort=ultra，speed=default（priority 禁开）——链球运动需视觉判断（AGENTS §6.1 第 3 条）
- 工程目录 W=`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail`
- 流程 skill：`codex-dispatch`、`blender-greybox-delivery`；本阶段止于 G5，不开 Seedance。
- **启动条件：STITCH_PHYS 已交 EXIT、证据已拷回、本任务 RUNNING.lock 已删除后才能开。不得抢仍在跑的 STITCH，不得另起第二份 Blender。MCP（127.0.0.1:9876）须空闲。007 L4、KOA r3、SCN01 MCP r2、G2/G3 甩击、Seedance、再拼 0–40s 不得自开。不杀外来进程。**
- 截止：2026-11-14 02:15 Asia/Shanghai（自本阶段 HEADER_OK 起若更早到达也按约 1.5 小时收尾，到期不续）

## 1. 目标一句话
浩洋 2026-11-13 23:12 Asia/Shanghai 定：「甩铁球的动作最好有物理引擎的效果，是甩动链子带动铁球去砸，现在这个铁球的运动轨迹很奇怪。」在已核 G1_PHYS 工作副本上只改 0–9s 单头链球：用手（或手柄）抡链子，由链子带着铁球走弧线砸墙，铁球须有惯性滞后，不得再沿直线捅向目标。成片相机、已批动线、S02 刚体碎墙保留。不改母版，不开 Seedance，本轮不改 G2/G3。

## 2. 版本与输入锁（SHA256 全长）
- 母版 M=`C:\Users\Administrator\k2_scn01\v3e_r9_build`（只读）：assembled = 9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297；modules = 17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399
- 起点（只读，禁止改旧 G1_PHYS 目录）：`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_phys\work\K2_006A01_greybox_g1_phys.blend` = 3ad2ac9b571f0cf181189b59293a002b5a73c6cf2080002a43cc7e7582387c23。拷到 `W\work\K2_006A01_greybox_g1_flail.blend`（含 C18 资产），拷后先核 SHA=3ad2ac9b… 再改，只改本目录。
- 已核 G1_PHYS 成片（只对照，禁止覆盖旧树）：`K2_006A01_g1_phys_L7.mp4` = 80e3d7eefd240f2b9fa8b24a11d86195be183ce3fe0f1e820a5a8bf39a0b8823；EXIT_G1_PHYS.json = db41eebb640054f05cb5fbf47adba8cb6e2fa798f39a41a3cd74fe0588f86f3c（PASS）；EXIT_G1_PHYS_G5.json = 58dc182cd86394d752f59f0e845a9a3d3cd40214b5067afde26e5c019688656c（PASS）
- 参考片 `W\ref\1614_3588154883786494088.mp4` = 42b4b556de141650619f554216766f2009a2b0a81eb9759b12ba24e71797f671（本段只用 0–9s）
- 规则：`W\_rules\AGENTS.md` 0b557dc3de500a39318b863997141d89a509b2423734806f58363bfa5723acfc（只读 §6）；`W\_rules\K2.md` 6e0eb753a21f6647ee2fbc77847f207b21dfcc562028434f976cd2dfc40c6505

## 3. 冻结项与禁改项
- 母版 M 只读；开工前、收尾后各核 SHA，写 `qa\base_sha_before.json` / `qa\base_sha_after.json`。
- 已批准动线不得改：S01 hero [21.8,4.2]→[18.2,4.2]；S02 [18.2,4.2]→[16.5,8.2]；S03 [16.5,8.2]→[18.5,10.5]。穿插=0 优先，局部微调写入 STATUS。
- 成片相机保持 G1_PHYS 的斜俯视透视跟拍，禁止改回正下方 ORTHO。
- S02 碎墙口径保留（砸前完整墙段，命中后刚体碎块崩开落地），不得改回隐藏/切开。
- 灰模无贴图灰阶，禁 ImageTexture；不调用 Seedance；不上传、不发布（C14）。
- 不改、不覆盖旧 G1 / G1_PHYS / G2_PHYS / G3_PHYS / g3_phys_g5 树及其 EXIT、STATUS、mp4；不渲 9s 之后；不拼 0–40s。
- Blender 只经已起 MCP（127.0.0.1:9876），`--background --factory-startup`，日志进 `W\logs`；不自起第二份；不杀进程；会话内不 sleep/轮询；不改 `~/.codex/config.toml`。

## 4. 硬门与验收（EXIT 机器门）
- 片段规格：9.0s、270 帧、30fps、800×1000；产物 `out\K2_006A01_g1_flail_L7.mp4`（H.264 High，无音轨）。
- **链球甩击（硬，本轮主改）：**
  1. 可见一条连续链子，连接英雄（或手柄）与单头铁球；禁止再用几颗断开的点充当链子。
  2. 铁球体量在成片里一眼能认出，接近参考片中铁球相对人物的大小；不得再用几乎看不见的小点。
  3. 本段内链长固定。禁止为够到目标中途拉长、缩短，或把铁球瞬移到目标上。
  4. 链节与铁球用 Bullet 刚体约束解算，手柄或手为运动学驱动；铁球须由被甩动的链子带动，能看出抡起、惯性滞后、绕身弧线、拉直砸击和命中后回弹或带随。禁止把球的位置关键帧直接对准墙。
  5. 对照参考 0–3.5s：边跑边抡长链，铁球绕身走弧，约 3.5s 砸墙。本段须在约 3.5s（约 F106）由甩出的铁球命中授权墙段，不得直线捅刺。
  6. 开场铁球须挂在链子上，不得单独搁在家具上与角色脱节。
  7. 解算后烘焙。写出 `qa\flail_setup.json`（约束类型、质量、固定链长米数、shot_length_changed=false、ball_location_keyframes=false）及 `qa\flail_bake.json`（已烘焙、重放误差）。
  8. 若固定链长在已批动线上够不到墙，不得拉长链或改动线，写入 STATUS 报 Jarvis，不得因此写 PASS。
- **物理碰撞（保持）：** S02 对象 `WALL_BREACH_3M_INST_000`、`WALL_BREACH_DEBRIS_INST_000`、`BREACH_FRAME_INST_000` 砸前完整，命中后刚体碎块可见落地。本段时间窗外不得砸其他对象。
- 穿插=0：`qa\K2_006A01_g1_flail_collision_summary.json` + 逐帧 CSV；hits=0。已砸墙退出静态固体；动态碎块与链球不进胶囊 BVH，仍与地面/未砸墙碰撞。
- 俯视验收：`out\K2_006A01_g1_flail_top_S01.png` / `_S02.png` / `_S03.png` 与 `out\K2_006A01_g1_flail_top_overview.png`。
- 镜头对照：`out\compare\K2_006A01_g1_flail_S0n_sidebyside.png`，两边须同为斜俯视。
- `qa\greybox_review.json`；`qa\camera_vs_ref.json`（成片相机须仍为斜俯视透视，不得写成 ORTHO）。
- G5：按 `blender-greybox-delivery` 静音实时回放。禁止 ffplay `-autoexit`；`end.png` 须为真实 PNG，在媒体钟到 9.0s、首截图后再过约 9s 墙钟才采。证据 `qa\g5_playback.json`（performed、墙钟间隔、argv/command 均无 `-autoexit`）。
- STATUS 简体中文 UTF-8，回读无 `?`；session 写真实会话 id，不要 unknown。
- EXIT：`W\EXIT_G1_FLAIL.json` = {result, session, stage:"G1_FLAIL", base_sha_before, base_sha_after, evidence:[{check,path,sha256}]}，须含 mp4、flail_setup、flail_bake、collision、俯视图、并排图、greybox_review、camera_vs_ref、g5_playback、end.png、工作复制件、base_sha_before/after、STATUS。合法 JSON 一次写成（UTF-8 无 BOM），覆写前先备份。校验：存在、SHA、mtime、母版前后 SHA=锁值、旧 G1_PHYS 锁值未变、hits=0、mp4 9.0s±0.08 / 270 帧 / 30fps / 800×1000、shot_length_changed 与 ball_location_keyframes 均为 false、成片相机非 ORTHO、G5 无 `-autoexit` 且 end.png 为真实 PNG；任一不符改写 FAIL。

## 5. 浩洋最新原话（仍生效）
- 2026-11-13 23:12：「甩铁球的动作最好有物理引擎的效果，是甩动链子带动铁球去砸，现在这个铁球的运动轨迹很奇怪。」
- 2026-11-12 09:28：「006要做出物理碰撞的效果，视角与参考保持一致」（碎墙与相机口径仍有效）
- 2026-11-12 09:24：Seedance 仍不开；当前 STITCH 只作审看，不作终版。

## 6. 当前一步 / 下一步
- 当前：STITCH 解锁后开 G1_FLAIL（单会话）：拷已核 G1_PHYS 工作副本并核 SHA → 重建可见单头链球并用刚体约束做甩击 → 保留碎墙与相机 → 渲 0–9s → 自检与 G5 → STATUS + EXIT。
- 下一步：EXIT 回传 `/workspace/tasks/K2_006A01/greybox_g1_flail/`（勿写入 greybox_g1/、greybox_g1_phys/ 及 G2/G3 树）→ 报 Jarvis。核收并交浩洋看过后再开 G2/G3 同口径甩击。不开 Seedance，不自拼新片。

## 7. 已知软注
- 现版勿再犯：铁球过小、链子是断点、直线捅刺、开场球搁在桌上与角色脱节。G2/G3 双头硬杠和中途拉长本轮不改，只作背景。
- C18 若无法完整抡臂，可用父接到手或身体的手柄驱动，但链和球必须由物理约束带动。
- 碎块以命中可读、崩开落地为准。MCP 超时 180s，重活分块；约 1.5 小时或 150 次调用须收尾，不续旧会话。优先同会话做完 G5；缺 G5 不得写 PASS。
