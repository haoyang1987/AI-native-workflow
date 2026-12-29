# BRIEF · K2_006A01 灰模 G1 链球修订 r8（L7 0–9s）
- 2026-11-16（Asia/Shanghai）；hop=1；派活：素材制作；执行：公司 PC BJQJPC-0853；档位 gpt-6-astra ultra/default（priority 禁开）
- 工程 W=`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r8`（禁覆盖旧轮）。流程：`codex-dispatch`、`blender-greybox-delivery`；止于 G5。只读 AGENTS §6 + 项目规则 + 本 BRIEF，不读 TASK。
- **启动：无本任务活锁、MCP 9876 空闲、新开 W。禁续 r7 01a1e3a6-8014-73d2-b193-fc23f65291c8，亦禁续 r2–r6 旧会话。不得另起第二份。007 L4、KOA r3、SCN01 MCP r2、G2/G3 甩击、Seedance、再拼不得自开。不自动开 r9。**
- 截止：自 HEADER_OK 起约 1.5 小时，到期不续；HEADER_OK 后回 Jarvis 设一次性截止。
## 0. 为何重开与目标
浩洋 2026-11-16 19:05 Grok 选择卡：「再开一轮（r8）」。r7 独立核收 FAIL，不得改口 PASS；诊断成片不得当验收片。可继承 r7 已保存的缓存/手柄修复与已取消的 F106 自动碎（非 PASS）。拷新 r8 W，只修第4节碰撞与碎裂；不解冻链长/主角路线/墙位/球尺寸/物理数值，不改阈值、不缩代理、不豁免，不对根因作无证据断言。冻结条件内无法完成时须写 ASK，并允许在此停止。
## 1. 输入锁（SHA256 全长）
- 母版 M=`C:\Users\Administrator\k2_scn01\v3e_r9_build`（只读）：assembled=9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297；modules=17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399
- 起点（只读，禁改 r7 目录）：`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r7\work\K2_006A01_greybox_g1_flail.blend`=78b11bea815866381f9209848211c01e75a4ff2ec270f745b5eef0581bd103ab。拷到 `W\work\K2_006A01_greybox_g1_flail.blend`，核 SHA 后再改。r1–r7 与 G1_PHYS 只读，勿重绑。
- 对照（禁覆盖）：r7 FAIL EXIT 036c35438c79c9c103e92165cc126790d9cdace2c10231ac117a81fae3f60dce、validation 396f2bd3b2145cd3bcab308cd7a54ba7a1b972aba2cdc2041e9f13f6c5344044；r2 成片 493ded7df5b940d10173a3c3bf37a8abd0ade8a12ab56bc16d86a551ccac7a50
- 参考 `W\ref\1614_3588154883786494088.mp4`=42b4b556de141650619f554216766f2009a2b0a81eb9759b12ba24e71797f671
- 规则：拷 box 当前 `/workspace/tasks/_rules/AGENTS.md` 到 `W\_rules\AGENTS.md`，复制后须与当时正本 SHA 一致。本轮核验=d2b1993858b8baf4b8aa4027d0868ae471ca7c3ef298b973931657bbc3aeca96；落笔若正本又变须重核。`W\_rules\K2.md`=6e0eb753a21f6647ee2fbc77847f207b21dfcc562028434f976cd2dfc40c6505
## 2. Blender 5.2.4 与宿主（硬）
沿用已核官方便携版 `C:\Users\Administrator\blender\blender-5.2.4-windows-x64\`；包 sha256=`bbd78f8931dc940444da4ff2983374930f9f5c092ae0e330588e9760bb9d967c`。已核 5.2.4 则不必重下。写 `qa\blender_version.json`。不符立即 FAIL，不得改文件或渲染。现装 5.2.1 禁用，不换版本。先起全新 MCP（127.0.0.1:9876），宿主须为上述 5.2.4 `blender.exe --background --factory-startup`，日志进 `W\logs`。不得关持久化检查或磁盘缓存，不得回退 5.2.1。再遇 ACCESS_VIOLATION 或 WinError 10054：立即停并写 FAIL + 日志。
## 3. 冻结与禁改
母版只读；开工前与收尾后核 SHA，写 `qa\base_sha_before.json`、`qa\base_sha_after.json`。动线冻结：S01 [21.8,4.2]→[18.2,4.2]；S02 [18.2,4.2]→[16.5,8.2]；S03 [16.5,8.2]→[18.5,10.5]。成片相机保持 r2 / G1_PHYS 斜俯视透视跟拍，禁止改回 ORTHO。禁 ImageTexture；不上传、不发布（C14）。不改 CONFIG 与 G1 / G1_PHYS / G2_PHYS / G3_PHYS / r1–r7 树及其 EXIT/mp4。缓存与手部修复须保留（hand_attachment=true，grip_parent=GP_HeroRig/Wrist_R，shot_length_changed=false，ball_location_keyframes=false）。禁止改链长、主角既定路线、授权墙位置、球尺寸或物理数值。禁止还原旧 F106 自动碎裂。回放脚本冻结 sha256=bdd27e85c106d27ec3e324b6603f089cfd3cb3b43258f0e629c5e97f5c6281df（仅 W 路径 r7→r8，其余字节与计时阈值不变），禁改。
## 4. 本轮工作（硬；仅碰撞与碎裂）
### 4.1 墙须实际触碰后碎
记录：270 帧表面净空皆正，最小 0.0029997634887695135 m（约 3 mm）于 F115/3.8s，表面 GP_Shard_WALL_BREACH_3M_INST_000_02_04；F106/3.5s 为 0.0030002403259277166 m。trigger_frame=null，墙保持完整。约 3 mm 正净空是测量事实，不是已证根因。须先区分实际表面、碰撞代理/margin 与触发检测错误；不得擅自改物理值，不得把正净空改判为相交。旧 F106 自动碎已取消，不能还原；须实际触碰后才碎。若冻结条件内无法真接触，必须写 ASK（需解冻哪项及最小方案），允许在此停止；不重复盲渲，不凑 PASS。写 `qa\wall_impact.json`，须证明接触后才碎。
### 4.2 原胶囊门复验 + 角色穿墙
记录：hits=null，revalidation_completed=false，270 行 CSV 均 unverified；当时工程无明确胶囊代理或原半径/端点/阈值，未另建替代口径。null 不是 0。须从既有冻结证据恢复原胶囊口径，按 270 帧 BVH 复验且 hits=0；不得新造代理、改阈值、缩代理或豁免；找不到原定义则 ASK，不得宣称 hits=0。禁改已批布局。
补充（勿与 r6 的 Skeleton_06→DESK_WORK.002 F1–F23 共 23 帧混淆）：主角网格 K2G1_ASSET_hero_对象001 与未碎授权墙 WALL_BREACH_3M_INST_000 在 F131–F153 共 23 帧相交（部分帧兼及 BREACH_FRAME_INST_000 与 WALL_BREACH_DEBRIS_INST_000）。须消除并留证。若冻结条件内无法避免主角穿过未碎墙，必须写 ASK（需解冻哪项/最小方案），允许在此停止。已碎家具退出静态固体；动态碎块与链球不进胶囊 BVH。写 collision_summary、逐帧 CSV 与 `qa\hero_wall_mesh_overlap.json`。
### 4.3 家具碎裂视觉
记录：五件确实接触且下一帧释放（DESK_WORK.002 F23/F24、DESK_WORK.001 F32/F33、CHAIR_OFFICE.003 F47/F48、DESK_EXEC.001 F67/F68、CHAIR_OFFICE.004 F238/F239），但 visual_verification_completed=false、all_fragments_landed_verified=false。所见：CHAIR_OFFICE.004 末帧多块悬空；DESK_EXEC.001 碎块飞出支撑，且砸前桌体在成片下沿裁切；DESK_WORK.002 有碎块停在高处。须修浮空、飞出支撑与桌体裁切，完成真实命中碎裂、刚体落地与全片视觉证据；砸前完整，禁隐藏或缩小消失。不得改冻结物理数值或扩布局。只打碎铁球实际碰到的家具，不含角色，不另砸未授权墙。写 `qa\furniture_break.json`，两项视觉标志须为 true。
## 5. 其余硬门（EXIT 机器门）
手柄运动学 + Bullet 链节/球，禁球位置关键帧及以关键帧替代物理。最终修改后须重新烘焙、保存并重开；`qa\flail_bake.json` 两项持久化标志均须为 true；禁删门或伪造 true。G5 门不删。
规格：9.0s、270 帧、30fps、800×1000；`out\K2_006A01_g1_flail_L7.mp4`（H.264 High，无音轨）。链球硬门同 r2。穿插=0（hits=0；null 不是 0）。俯视 top_S01/S02/S03 与 top_overview；并排 S0n_sidebyside，两边须斜俯视。`qa\greybox_review.json`；`qa\camera_vs_ref.json`（不得写成 ORTHO）。
G5 同 r2 与 `blender-greybox-delivery`：禁 `-autoexit`；`end.png` 须为真 PNG；媒体钟到 9.0s，首截后再过约 9s 墙钟。`qa\g5_playback.json` 须含 performed、墙钟、argv/command，以本轮冻结脚本自身 SHA 为准。缺 G5 不得 PASS。STATUS 简体中文 UTF-8。EXIT：`W\EXIT_G1_FLAIL_r8.json`={result,session,stage:"G1_FLAIL_r8",base_sha_before,base_sha_after,evidence:[{check,path,sha256}]}。UTF-8 无 BOM，覆写前先备份；不符即 FAIL。
## 6. 当前 / 下一步
核 5.2.4 → 拷 r7 工作副本并核 SHA → 起 MCP → 先查 4.1 约 3 mm 正净空来源，再按第4节修或 ASK 停止 → 有改则重烘焙/保存/重开 → 渲 0–9s 并完成 G5 → EXIT_G1_FLAIL_r8.json。证据回传 `/workspace/tasks/K2_006A01/greybox_g1_flail_r8/`（勿写入旧轮/G2/G3 树）→ 报 Jarvis 核收。
## 7. 软注
冲突以 r8 为准。
