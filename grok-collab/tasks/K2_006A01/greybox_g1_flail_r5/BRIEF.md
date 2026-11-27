# BRIEF · K2_006A01 灰模 G1 链球甩击修订 r5（L7 0–9s，S01–S03）
- 日期：2026-11-15（Asia/Shanghai）；hop=1；派活：素材制作；执行：公司 PC BJQJPC-0853
- 档位：gpt-6-astra ultra/default（priority 禁开）
- 工程 W=`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r5`（新建，禁覆盖旧轮目录）
- 流程：`codex-dispatch`、`blender-greybox-delivery`；止于 G5。只读 AGENTS §6 + 项目规则 + 本 BRIEF，不读 TASK。
- **启动：无本任务活锁、MCP 9876 空闲、新开 W。禁续会话 r4 01a1dd77-909c-7e80-86d5-d4fd4776feae、r3 01a1d8f4-b7e5-7a20-a735-2dbf6d04e946、r2 01a1d5f0-f940-7b82-bba3-521837043812。不得另起第二份。007 L4、KOA r3、SCN01 MCP r2、G2/G3 甩击、Seedance、再拼不得自开。**
- 截止：自 HEADER_OK 起约 1.5 小时，到期不续。HEADER_OK 后回 Jarvis 再设截止例程。
## 0. 为何重开与目标
浩洋 2026-11-15 14:21：「更新一下blender版本再试试？」。改点仍是 11-14 15:18 两点，见第4节。r4 独立核收 FAIL：Blender 5.2.1 在 `point_cache.use_disk_cache=True` 时 EXCEPTION_ACCESS_VIOLATION，保存未执行，无成片。本轮先装官方 5.2.4 便携版，再从已核 r2 工作副本重开；禁用 r3 工作副本 c92de9ee…及 r4 目录。保留 r2 链球物理、相机、已批动线和授权墙碎裂。不改母版与 G2/G3，不开 Seedance。旧轮成片与 EXIT 不得覆写。

## 1. 输入锁（SHA256 全长）
- 母版 M=`C:\Users\Administrator\k2_scn01\v3e_r9_build`（只读）：assembled=9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297；modules=17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399
- 起点（只读，禁改 r2 目录）：`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r2\work\K2_006A01_greybox_g1_flail.blend`=d0c042943e6b75f41995e60ef2d16b1a6f2e351f26605e30d1b60bd03e7c1ab2。拷到 `W\work\K2_006A01_greybox_g1_flail.blend`，核 SHA 后再改。勿从 G1_PHYS、r1、r3 或 r4 重绑。
- 对照（禁覆盖）：r2 成片 493ded7df5b940d10173a3c3bf37a8abd0ade8a12ab56bc16d86a551ccac7a50、EXIT e96af016f5339ab3bbdaef45019372c6097596a9e4074894611fd0c83f9ce748；r4 FAIL EXIT 085c625445b778ab7fc7f712e9f326765284a941407f4f07de22a2987ed9ecf6；r3 FAIL EXIT d84d805432b0cdc330b105ab4688addec7ac872b4878c8714e9f03a10eef5ce7、成片 d192e3b1aa9c76aed98bb450c32565a7d86458f3bec1122a84e0575fb23b5578；r1 FAIL EXIT 24b4ae88e1277a0ee8250a9a86a36d168ddf00f2cad51b7dd8bbe46e40857c9d；G1_PHYS blend 3ad2ac9b571f0cf181189b59293a002b5a73c6cf2080002a43cc7e7582387c23、成片 80e3d7eefd240f2b9fa8b24a11d86195be183ce3fe0f1e820a5a8bf39a0b8823
- 参考 `W\ref\1614_3588154883786494088.mp4`=42b4b556de141650619f554216766f2009a2b0a81eb9759b12ba24e71797f671（0–9s）
- 规则：`W\_rules\AGENTS.md` 0b557dc3de500a39318b863997141d89a509b2423734806f58363bfa5723acfc（只读 §6）；`W\_rules\K2.md` 6e0eb753a21f6647ee2fbc77847f207b21dfcc562028434f976cd2dfc40c6505

## 2. Blender 5.2.4 与宿主（硬，先于改文件）
- 现装 `C:\Program Files\Blender Foundation\Blender 5.2\`（5.2.1）本轮禁用，不得覆盖或卸载。不装 5.3，不用商店或 Steam 包。官网包 `https://download.blender.org/release/Blender5.2/blender-5.2.4-windows-x64.zip` sha256=`bbd78f8931dc940444da4ff2983374930f9f5c092ae0e330588e9760bb9d967c`，解到 `C:\Users\Administrator\blender\blender-5.2.4-windows-x64\`；已核 SHA 且 `--version`=5.2.4 则不必重下。写 `qa\blender_version.json`（path、version、zip_sha256、zip_url）。`--version` 与宿主 `bpy.app.version_string` 均须为 5.2.4，否则立即 FAIL，不得改文件或渲染。
- 先起全新 MCP（127.0.0.1:9876）再改文件，宿主必须是上述 5.2.4 的 `blender.exe`，`--background --factory-startup`，日志进 `W\logs`；不自起第二份、不杀进程、不轮询、不改 `~/.codex/config.toml`。保存后须完成磁盘缓存持久化检查并可重开核验，未完成不得写 PASS；建议保存后先退宿主再重开核验。再遇 ACCESS_VIOLATION 或 WinError 10054：立即停、写 FAIL + 宿主日志、报 Jarvis。不得关持久化检查，也不得回退 5.2.1 续跑本轮。

## 3. 冻结与禁改
- 母版只读；开工前/收尾后核 SHA，写 `qa\base_sha_before.json`、`qa\base_sha_after.json`。动线冻结：S01 [21.8,4.2]→[18.2,4.2]；S02 [18.2,4.2]→[16.5,8.2]；S03 [16.5,8.2]→[18.5,10.5]。穿插=0。成片相机保持 r2 / G1_PHYS 斜俯视透视跟拍，禁止改回正下方 ORTHO。S02 授权墙碎裂口径保留（`WALL_BREACH_3M_INST_000`、`WALL_BREACH_DEBRIS_INST_000`、`BREACH_FRAME_INST_000`）。灰模无贴图，禁 ImageTexture；不上传、不发布（C14）。不改 G1 / G1_PHYS / G2_PHYS / G3_PHYS / r1–r4 树及其 EXIT/mp4；不渲 9s 之后；不拼全片。

## 4. 本轮改点（硬）
### 4.1 手抡铁链
- 握持点须在手上；手柄（R2_FlailHandle / R2_GripShaft）父级只能接手或手骨骼，禁止父接头、颈、肩或身体中心。开场到命中前链近端须从手读出，不能像从头顶长出。r2 的 z=0.9（近头高）须改到手部高度。不得用父接身体凑驱动。
- 手柄运动学驱动，链节与球用 Bullet 约束，球由链带动；禁球位置关键帧；本段链长固定，禁止中途拉长或改动线凑 PASS。够不到墙则停、报 Jarvis。
- 写 `qa\flail_setup.json`（grip_parent、grip_world_height_m、hand_attachment=true、shot_length_changed=false、ball_location_keyframes=false）和 `qa\flail_bake.json`（persistent_disk_cache_verification_completed、saved_work_reopen_verified 均为 true 才能 PASS）。

### 4.2 铁球撞到的家具打碎
- 「家具」指桌椅、显示器、箱子等室内摆件，不含角色/幸存者，也不另砸未授权墙段。只打碎铁球实际碰到的对象，禁改动线、拉长链或整屋砸。被砸家具须砸前完整、命中后可见刚体碎块落地，不得只隐藏或缩小消失。
- 写 `qa\furniture_break.json`（对象名、首次接触帧/秒、碎裂是否可见）；未碰到任何家具则 hits=0 并说明，不得假造碎裂，并报 Jarvis。授权墙约 3.5s（约 F106）碎裂时序仍保留。

## 5. 其余硬门（EXIT 机器门）
- 规格：9.0s、270 帧、30fps、800×1000；`out\K2_006A01_g1_flail_L7.mp4`（H.264 High，无音轨）。链球硬门同 r2：连续链接手/手柄与单头铁球，能看出从手里抡起至命中回弹；开场球挂在链上。
- 穿插=0：`qa\K2_006A01_g1_flail_collision_summary.json` + 逐帧 CSV；hits=0。已砸墙与已碎家具退出静态固体；动态碎块与链球不进胶囊 BVH。俯视 `out\K2_006A01_g1_flail_top_S01.png` / `_S02.png` / `_S03.png`、`_top_overview.png`；并排 `out\compare\K2_006A01_g1_flail_S0n_sidebyside.png`，两边须同为斜俯视。`qa\greybox_review.json`；`qa\camera_vs_ref.json`（不得写成 ORTHO）。
- G5 同 r2 与 `blender-greybox-delivery`：禁 ffplay `-autoexit`；`end.png` 须为真 PNG，媒体钟到 9.0s、首截后再过约 9s 墙钟才采。`qa\g5_playback.json` 须含 performed、墙钟、argv/command 且无 `-autoexit`。缺 G5 不得写 PASS。
- STATUS 简体中文 UTF-8；session 写真实 id。EXIT：`W\EXIT_G1_FLAIL_r5.json`={result,session,stage:"G1_FLAIL_r5",base_sha_before,base_sha_after,evidence:[{check,path,sha256}]}。证据与校验同 r4，并须 5.2.4 核验通过，且两项持久化标志均为 true。UTF-8 无 BOM，覆写前先备份；不符即 FAIL。

## 6. 当前 / 下一步
- 当前：G1_FLAIL_r5 已按停机边界收尾为 FAIL。官方 5.2.4 便携版及 r2 起点 SHA 均核实；2026-11-15 14:43:59 释放旧 bake 后启用磁盘缓存再次崩溃，MCP WinError 10054，原生 EXCEPTION_ACCESS_VIOLATION。未保存、未完成两项修订、无 r5 成片与 G5。证据见 qa/host_failure.json、STATUS.md、EXIT_G1_FLAIL_r5.json。
- 下一步：由派活 runner / Jarvis 收取本轮 FAIL 与原生崩溃栈后决定后续阶段；本会话不重开宿主、不续旧会话、不进入下游。RUNNING.lock 由当前 runner 持有，Codex 未编辑或删除。

## 7. 软注
- 仍生效：11-13 23:12 甩链带球砸；11-12 09:28 物理碰撞、视角与参考一致。勿把头高当握持点。MCP 超时 180s；约 1.5 小时或 150 次调用须收尾。5.2.4 说明未点名本次崩溃，不保证修好。冲突以 r5 为准。

- 本轮补充事实：5.2.4 的 BKE_ptcache_toggle_disk_cache 路径仍出现访问异常；更新版本未排除故障，根因待确认。r5 磁盘工作副本仍为 d0c042943e6b75f41995e60ef2d16b1a6f2e351f26605e30d1b60bd03e7c1ab2。
