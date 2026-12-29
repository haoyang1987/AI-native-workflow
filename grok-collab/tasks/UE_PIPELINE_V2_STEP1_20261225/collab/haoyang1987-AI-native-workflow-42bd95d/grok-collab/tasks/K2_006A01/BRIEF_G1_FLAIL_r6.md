# BRIEF · K2_006A01 灰模 G1 链球修订 r6（L7 0–9s）
- 2026-11-16（Asia/Shanghai）；hop=1；派活：素材制作；执行：公司 PC BJQJPC-0853；档位 gpt-6-astra ultra/default（priority 禁开）
- W=`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r6`（禁覆盖旧轮）。流程：`codex-dispatch`、`blender-greybox-delivery`；止于 G5。只读 AGENTS §6 + 项目规则 + 本 BRIEF，不读 TASK。
- **启动：无本任务活锁、MCP 9876 空闲、新开 W。禁续 r5 01a1ddee-e34e-7273-bcce-13f4c35cb4dc、r4 01a1dd77-909c-7e80-86d5-d4fd4776feae、r3 01a1d8f4-b7e5-7a20-a735-2dbf6d04e946、r2 01a1d5f0-f940-7b82-bba3-521837043812。不得另起第二份。007 L4、KOA r3、SCN01 MCP r2、G2/G3 甩击、Seedance、再拼不得自开。不自动开 r7。**
- 截止：自 HEADER_OK 起约 1.5 小时，到期不续。HEADER_OK 后回 Jarvis 再设一次性截止例程。
## 0. 为何重开与目标
浩洋 2026-11-16 Grok 选择卡：「再开一轮（r6）」。改点仍是 11-14 15:18 两点，见 4.2。r4（5.2.1）与 r5（5.2.4）均在磁盘缓存切换时崩溃，不可原样盲重跑。须先查证并最小修复缓存初始化/保存顺序，再做原两点。不得编造根因或声称已修好。持久化与重开核验须全部通过，不能删门或伪造 bool。
## 1. 输入锁（SHA256 全长）
- 母版 M=`C:\Users\Administrator\k2_scn01\v3e_r9_build`（只读）：assembled=9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297；modules=17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399
- 起点（只读，禁改 r2 目录）：`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r2\work\K2_006A01_greybox_g1_flail.blend`=d0c042943e6b75f41995e60ef2d16b1a6f2e351f26605e30d1b60bd03e7c1ab2。拷到 `W\work\K2_006A01_greybox_g1_flail.blend`，核 SHA 后再改。勿从 G1_PHYS、r1、r3、r4 或 r5 重绑。r1–r5 均只读。
- 对照（禁覆盖）：r2 成片 493ded7df5b940d10173a3c3bf37a8abd0ade8a12ab56bc16d86a551ccac7a50、EXIT e96af016f5339ab3bbdaef45019372c6097596a9e4074894611fd0c83f9ce748；r5 FAIL EXIT fe624357adc61e5ef32c97c3d711c69f4786ba508a98ac5ae2178f33e38f7aec、validation 611ebb29c3ebde246dedceb4cf71007c59d6c8e156352577506822899ad79e02、crash 5b8685f0adc904396e29986ff0c9cd5e63c605d38296aa260267b2785d538ca9；r4 FAIL EXIT 085c625445b778ab7fc7f712e9f326765284a941407f4f07de22a2987ed9ecf6；r3 FAIL EXIT d84d805432b0cdc330b105ab4688addec7ac872b4878c8714e9f03a10eef5ce7、成片 d192e3b1aa9c76aed98bb450c32565a7d86458f3bec1122a84e0575fb23b5578、工作副本 c92de9eed1212011a131653e5346112c8ae8a9a18390e6a7656e56e180a6e93a；G1_PHYS blend 3ad2ac9b571f0cf181189b59293a002b5a73c6cf2080002a43cc7e7582387c23、成片 80e3d7eefd240f2b9fa8b24a11d86195be183ce3fe0f1e820a5a8bf39a0b8823
- 参考 `W\ref\1614_3588154883786494088.mp4`=42b4b556de141650619f554216766f2009a2b0a81eb9759b12ba24e71797f671（0–9s）
- 规则：拷 box 当前 `/workspace/tasks/_rules/AGENTS.md` 到 `W\_rules\AGENTS.md`，复制后须与当时正本 SHA 一致。本轮核验=d2b1993858b8baf4b8aa4027d0868ae471ca7c3ef298b973931657bbc3aeca96；禁沿用 r5 旧值 0b557dc3de500a39318b863997141d89a509b2423734806f58363bfa5723acfc。正本变更须先报 Jarvis。`W\_rules\K2.md`=6e0eb753a21f6647ee2fbc77847f207b21dfcc562028434f976cd2dfc40c6505
## 2. Blender 5.2.4 与宿主（硬）
沿用 r5 已核官方便携版 `C:\Users\Administrator\blender\blender-5.2.4-windows-x64\`；包 sha256=`bbd78f8931dc940444da4ff2983374930f9f5c092ae0e330588e9760bb9d967c`。已核 SHA 且 `--version` 与 `bpy.app.version_string` 均为 5.2.4 则不必重下。写 `qa\blender_version.json`。不符立即 FAIL，不得改文件或渲染。现装 5.2.1（`C:\Program Files\Blender Foundation\Blender 5.2\`）禁用，不得覆盖或卸载。不换版本、不装 5.3。先起全新 MCP（127.0.0.1:9876），宿主须为上述 5.2.4 `blender.exe --background --factory-startup`，日志进 `W\logs`；不自起第二份、不杀进程、不轮询、不改 `~/.codex/config.toml`。不得关持久化检查或磁盘缓存，不得回退 5.2.1。再遇 ACCESS_VIOLATION 或 WinError 10054：立即停、写 FAIL + 日志，本轮结束。
## 3. 冻结与禁改
母版只读；开工前/收尾后核 SHA，写 `qa\base_sha_before.json`、`qa\base_sha_after.json`。动线冻结：S01 [21.8,4.2]→[18.2,4.2]；S02 [18.2,4.2]→[16.5,8.2]；S03 [16.5,8.2]→[18.5,10.5]。穿插=0。成片相机保持 r2 / G1_PHYS 斜俯视透视跟拍，禁止改回正下方 ORTHO。S02 授权墙碎裂口径同 r2。不渲 9s 之后，不拼全片。灰模无贴图，禁 ImageTexture；不上传、不发布（C14）。不改 G1 / G1_PHYS / G2_PHYS / G3_PHYS / r1–r5 树及其 EXIT/mp4。回放脚本冻结 SHA（W=r6）=a4e8169d0bf89d9f1c459af693d6fb0ece24d4bc067b1cad43d226115fb63d63，禁改。
## 4. 本轮工作（硬；先 4.1 后 4.2）
### 4.1 先查证并最小修复缓存初始化/保存顺序
已知事实（非根因）：r5 起始缓存 outdated，`free_bake()` 后 is_baked=false，随即 `use_disk_cache=True` 崩溃；栈 ptcache_filepath → BKE_ptcache_id_clear → BKE_ptcache_toggle_disk_cache → rna_Cache_toggle_disk_cache；读地址 0x2A。r4 为保存前同切换、同栈。候选（非已证实）：①先保存新工作副本、退宿主再重开，查看 point_cache 路径/名称/既有状态后再决定是否 free_bake 或切换；②先核验缓存路径有效再切换。禁把 r5 顺序当第一动作。每步写 `qa\cache_probe.json`。两项核验未过不得 PASS；崩溃即本轮 FAIL 留证，停 4.2 与渲染，不自动开 r7。`qa\flail_bake.json` 的 persistent_disk_cache_verification_completed、saved_work_reopen_verified 均须为 true；禁删门或伪造 true。
### 4.2 原两点（仅 4.1 两项核验通过后）
手：握持在手上；R2_FlailHandle / R2_GripShaft 只接手或手骨骼，禁父接头/颈/肩或身体中心；链近端从手读出，改掉 r2 z=0.9 近头高；手柄运动学 + Bullet 链节/球；禁球位置关键帧及以关键帧轨迹替代物理；链长与动线冻结。够不到墙则停。写 `qa\flail_setup.json`（grip_parent、grip_world_height_m、hand_attachment=true、shot_length_changed=false、ball_location_keyframes=false）。
家具：只碎铁球碰到的桌椅/显示器/箱子等，不含角色与未授权墙；砸前完整、命中后可见刚体碎块落地，禁只隐藏或缩小。写 `qa\furniture_break.json`；未碰到则 hits=0 并说明，不得假造。授权墙约 F106=3.5s 保留。
## 5. 其余硬门（EXIT 机器门）
规格：9.0s、270 帧、30fps、800×1000；`out\K2_006A01_g1_flail_L7.mp4`（H.264 High，无音轨）。链球硬门同 r2。穿插=0（collision_summary + 逐帧 CSV，hits=0）；已砸墙与已碎家具退出静态固体；动态碎块与链球不进胶囊 BVH。俯视 top_S01/S02/S03 与 top_overview；并排 S0n_sidebyside，两边须斜俯视。`qa\greybox_review.json`；`qa\camera_vs_ref.json`（不得写成 ORTHO）。
G5 同 r2 与 `blender-greybox-delivery`：禁 `-autoexit`；`end.png` 须为真 PNG；媒体钟到 9.0s，首截后再过约 9s 墙钟。`qa\g5_playback.json` 须含 performed、墙钟、argv/command。缺 G5 不得 PASS。STATUS 简体中文 UTF-8。EXIT：`W\EXIT_G1_FLAIL_r6.json`={result,session,stage:"G1_FLAIL_r6",base_sha_before,base_sha_after,evidence:[{check,path,sha256}]}。须 5.2.4 核验通过；4.2 改后须重新烘焙、保存并重开核验最终工程，两项持久化标志均为 true。UTF-8 无 BOM，覆写前先备份；不符即 FAIL。
## 6. 当前 / 下一步
核 5.2.4 → 从 r2 重拷并核 SHA → 用 5.2.4 起 MCP → 4.1 查证/最小修复（不可盲重跑）→ 两项核验通过后再 4.2 → 渲 0–9s 并完成 G5/持久化/重开核验 → EXIT_G1_FLAIL_r6.json。证据回传 `/workspace/tasks/K2_006A01/greybox_g1_flail_r6/`（勿写入旧轮/G2/G3 树）→ 报 Jarvis 核收。浩洋看过前不开下游。
## 7. 软注
11-13 23:12 甩链带球砸；11-12 09:28 物理碰撞、视角与参考一致。MCP 超时 180s；约 1.5 小时或 150 次调用须收尾。冲突以 r6 为准。
