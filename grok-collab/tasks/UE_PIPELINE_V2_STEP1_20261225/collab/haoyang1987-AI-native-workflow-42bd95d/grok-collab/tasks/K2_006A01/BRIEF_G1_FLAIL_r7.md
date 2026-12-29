# BRIEF · K2_006A01 灰模 G1 链球修订 r7（L7 0–9s）
- 2026-11-16（Asia/Shanghai）；hop=1；派活：素材制作；执行：公司 PC BJQJPC-0853；档位 gpt-6-astra ultra/default（priority 禁开）
- 工程 W=`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r7`（禁覆盖旧轮）。流程：`codex-dispatch`、`blender-greybox-delivery`；止于 G5。只读 AGENTS §6 + 项目规则 + 本 BRIEF，不读 TASK。
- **启动：无本任务活锁、MCP 9876 空闲、新开 W。禁续 r6 01a1e336-31dd-75d0-8d4d-93a63d65a9ee、r5 01a1ddee-e34e-7273-bcce-13f4c35cb4dc、r4 01a1dd77-909c-7e80-86d5-d4fd4776feae、r3 01a1d8f4-b7e5-7a20-a735-2dbf6d04e946、r2 01a1d5f0-f940-7b82-bba3-521837043812。不得另起第二份。007 L4、KOA r3、SCN01 MCP r2、G2/G3 甩击、Seedance、再拼不得自开。不自动开 r8。**
- 截止：自 HEADER_OK 起约 1.5 小时，到期不续。HEADER_OK 后回 Jarvis 再设一次性截止例程。
## 0. 为何重开与目标
浩洋 2026-11-16 17:03 Grok 选择卡：「开 r7，继续修碰撞与碎裂」。r6 独立核收 FAIL，无成片与 G5，不得改口 PASS。与 r4/r5 不同：官方 5.2.4 未崩，磁盘缓存持久化与保存重开已留证，GP_HeroRig/Wrist_R 握持通过。本轮不以 r6 为 PASS，只继承已保存修复，拷新 r7 W，只修第4节三项，不扩动作/布局/参数，不对根因作无证据断言。
## 1. 输入锁（SHA256 全长）
- 母版 M=`C:\Users\Administrator\k2_scn01\v3e_r9_build`（只读）：assembled=9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297；modules=17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399
- 起点（只读，禁改 r6 目录）：`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r6\work\K2_006A01_greybox_g1_flail.blend`=c9e24c716adb8532ce81b53b30a459a81d1221a39993697183efcc21e81de466。拷到 `W\work\K2_006A01_greybox_g1_flail.blend`，核 SHA 后再改。勿从 G1_PHYS、r1–r5 重绑。r1–r6 均只读。
- 对照（禁覆盖）：r6 FAIL EXIT fde83189066359f536a37b08ce95fbe3984ca17e93cdae6feffaed5d0143c092、validation 2d6a0248ef141c4dd06ae3502f4c5fcecaca8c8524c91cde5f72769809cc88a4；r2 成片 493ded7df5b940d10173a3c3bf37a8abd0ade8a12ab56bc16d86a551ccac7a50、EXIT e96af016f5339ab3bbdaef45019372c6097596a9e4074894611fd0c83f9ce748、工作副本 d0c042943e6b75f41995e60ef2d16b1a6f2e351f26605e30d1b60bd03e7c1ab2；r5 FAIL EXIT fe624357adc61e5ef32c97c3d711c69f4786ba508a98ac5ae2178f33e38f7aec；r4 FAIL EXIT 085c625445b778ab7fc7f712e9f326765284a941407f4f07de22a2987ed9ecf6；r3 FAIL EXIT d84d805432b0cdc330b105ab4688addec7ac872b4878c8714e9f03a10eef5ce7、成片 d192e3b1aa9c76aed98bb450c32565a7d86458f3bec1122a84e0575fb23b5578；G1_PHYS blend 3ad2ac9b571f0cf181189b59293a002b5a73c6cf2080002a43cc7e7582387c23、成片 80e3d7eefd240f2b9fa8b24a11d86195be183ce3fe0f1e820a5a8bf39a0b8823
- 参考 `W\ref\1614_3588154883786494088.mp4`=42b4b556de141650619f554216766f2009a2b0a81eb9759b12ba24e71797f671（0–9s）
- 规则：拷 box 当前 `/workspace/tasks/_rules/AGENTS.md` 到 `W\_rules\AGENTS.md`，复制后须与当时正本 SHA 一致。本轮核验=d2b1993858b8baf4b8aa4027d0868ae471ca7c3ef298b973931657bbc3aeca96；落笔时若正本又变须重核。`W\_rules\K2.md`=6e0eb753a21f6647ee2fbc77847f207b21dfcc562028434f976cd2dfc40c6505
## 2. Blender 5.2.4 与宿主（硬）
沿用已核官方便携版 `C:\Users\Administrator\blender\blender-5.2.4-windows-x64\`；包 sha256=`bbd78f8931dc940444da4ff2983374930f9f5c092ae0e330588e9760bb9d967c`。已核 SHA 且 `--version` 与 `bpy.app.version_string` 均为 5.2.4 则不必重下。写 `qa\blender_version.json`。不符立即 FAIL，不得改文件或渲染。现装 5.2.1 禁用，不得覆盖或卸载。不换版本、不装 5.3。先起全新 MCP（127.0.0.1:9876），宿主须为上述 5.2.4 `blender.exe --background --factory-startup`，日志进 `W\logs`；不自起第二份、不杀进程、不轮询。不得关持久化检查或磁盘缓存，不得回退 5.2.1。再遇 ACCESS_VIOLATION 或 WinError 10054：立即停、写 FAIL + 日志。
## 3. 冻结与禁改
母版只读；开工前/收尾后核 SHA，写 `qa\base_sha_before.json`、`qa\base_sha_after.json`。动线冻结：S01 [21.8,4.2]→[18.2,4.2]；S02 [18.2,4.2]→[16.5,8.2]；S03 [16.5,8.2]→[18.5,10.5]。成片相机保持 r2 / G1_PHYS 斜俯视透视跟拍，禁止改回正下方 ORTHO。灰模无贴图，禁 ImageTexture；不上传、不发布（C14）。不改 CONFIG、不改 G1 / G1_PHYS / G2_PHYS / G3_PHYS / r1–r6 树及其 EXIT/mp4。不渲 9s 之后，不拼全片。缓存与手部修复须保留（hand_attachment=true，grip_parent=GP_HeroRig/Wrist_R，shot_length_changed=false，ball_location_keyframes=false）。禁止改链长、主角既定路线、授权墙位置、球尺寸或物理数值。回放脚本冻结 sha256=e044c58fab514d34fcbe4f6d020d93edfc758444dfe2533bb0b3909bc3b9221c（仅 W 路径 r6→r7，计时阈值不变，源在 `_pc_stage_g1_flail_r7/`），禁改。
## 4. 本轮三项（硬；仅碰撞与碎裂）
### 4.1 墙须真实接触后碎
记录：F106 / 3.5s 铁球距实际授权墙碎块表面仍为 0.252732675 m，原有墙已开始碎裂，不能认作由铁球命中触发。旧 F106/3.5s 仅为旧版参考，不再是强制自动碎裂触发。须改为真实接触后再碎。只能修接触检测/触发逻辑。够不到则本轮 FAIL，不要凑 PASS。写 `qa\wall_impact.json`（接触帧/秒、表面净空、触发帧；须证明接触后才碎）。
### 4.2 穿插 hits=23
记录：270 帧逐帧 hits=23，唯一对为 K2G1_Skeleton_06 对 DESK_WORK.002，出现于 F1–F23，最深约 4.722 mm 于 F1。须查初始重叠/网格或碰撞代理错误，仅最小局部修复。禁止缩小代理、禁止豁免、禁止改阈值或已批布局。若必须大挪位置或改冻结值，先 ASK，不得擅自改。穿插须回到 hits=0。已砸墙与已碎家具退出静态固体；动态碎块与链球不进胶囊 BVH。写 collision_summary + 逐帧 CSV。
### 4.3 家具碎裂视觉
记录：接触 5 件（DESK_WORK.002 F23、DESK_WORK.001 F27、CHAIR_OFFICE.003 F48、DESK_EXEC.001 F66、CHAIR_OFFICE.004 F239），但 visual_verification_completed=false、all_fragments_landed_verified=false。须完成真实命中碎裂、刚体碎块落地、全片视觉证据；砸前完整，禁只隐藏或缩小消失，不假造。只打碎铁球实际碰到的家具，不含角色，也不另砸未授权墙。写 `qa\furniture_break.json`，上述两项视觉标志均须为 true。
## 5. 其余硬门（EXIT 机器门）
手柄运动学 + Bullet 链节/球，禁球位置关键帧及以关键帧轨迹替代物理。最终修改后须重新烘焙、保存并重开核验；`qa\flail_bake.json` 两项持久化标志均须为 true；禁删门或伪造 true。
规格：9.0s、270 帧、30fps、800×1000；`out\K2_006A01_g1_flail_L7.mp4`（H.264 High，无音轨）。链球硬门同 r2。穿插=0（collision_summary + 逐帧 CSV，hits=0）。俯视 top_S01/S02/S03 与 top_overview；并排 S0n_sidebyside，两边须斜俯视。`qa\greybox_review.json`；`qa\camera_vs_ref.json`（不得写成 ORTHO）。
G5 同 r2 与 `blender-greybox-delivery`：禁 `-autoexit`；`end.png` 须为真 PNG；媒体钟到 9.0s，首截后再过约 9s 墙钟。`qa\g5_playback.json` 须含 performed、墙钟、argv/command。缺 G5 不得 PASS。STATUS 简体中文 UTF-8。EXIT：`W\EXIT_G1_FLAIL_r7.json`={result,session,stage:"G1_FLAIL_r7",base_sha_before,base_sha_after,evidence:[{check,path,sha256}]}。UTF-8 无 BOM，覆写前先备份；不符即 FAIL。
## 6. 当前 / 下一步
核 5.2.4 → 从 r6 保存工作副本重拷并核 SHA → 用 5.2.4 起 MCP → 按第4节三项修 → 重新烘焙/保存/重开核验 → 渲 0–9s 并完成 G5 → EXIT_G1_FLAIL_r7.json。证据回传 `/workspace/tasks/K2_006A01/greybox_g1_flail_r7/`（勿写入旧轮/G2/G3 树）→ 报 Jarvis 核收。浩洋看过前不开下游。
## 7. 软注
11-13 23:12 甩链带球砸；11-12 09:28 物理碰撞、视角与参考一致。MCP 超时 180s。冲突以 r7 为准。
