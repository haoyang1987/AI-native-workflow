from pathlib import Path
import hashlib

task = Path("/workspace/tasks/K2_006A01/TASK.md")
lock = Path("/workspace/tasks/K2_006A01/RUNNING.lock")
bak = Path("/workspace/tasks/K2_006A01/TASK.md.bak_before_g1_flail_r7_deadline")
lock_bak = Path("/workspace/tasks/K2_006A01/RUNNING.lock.g1_flail_r7_collected.bak")

raw = task.read_bytes()
if bak.exists():
    raise SystemExit("backup already exists: " + str(bak))
bak.write_bytes(raw)
print("backed up", bak, "sha", hashlib.sha256(raw).hexdigest(), "bytes", len(raw))

text = raw.decode("utf-8")

old_ver = "r6 独立核收 FAIL（官方 5.2.4，磁盘缓存持久化与保存重开核验已留证，但砸墙未命中、穿插 hits=23、无成片与 G5，不得改口为 PASS）；浩洋17:03批开r7修碰撞与碎裂，17:19:21 HEADER_OK运行中；不开 Seedance）"
new_ver = "r6 独立核收 FAIL（官方 5.2.4，磁盘缓存持久化与保存重开核验已留证，但砸墙未命中、穿插 hits=23、无成片与 G5，不得改口为 PASS）；r7 独立核收 FAIL（官方 5.2.4 未崩，已有诊断成片与 G5，但墙未真实接触仍完整、胶囊穿插口径未复验且主角与未碎墙 F131–F153 网格相交、家具碎块落地视觉未过，不得改口为 PASS）；不开 Seedance）"
if old_ver not in text:
    raise SystemExit("version line not found")
text = text.replace(old_ver, new_ver, 1)

old_owner = """- 创意策划：拆解已交；素材制作：r6 FAIL 旗保留，按 BRIEF_G1_FLAIL_r7.md 启动 r7；Jarvis：已审定落笔，HEADER_OK 后设一次性截止。
- 下一步：新 r7 W 从 r6 已保存工程 c9e24c71…重拷，只继承缓存/手部修复，不把 r6 当 PASS。修墙真实接触触发、角色家具穿插、家具碎裂落地；不改链长/动线/墙位/球尺寸/物理数值/CONFIG。新session禁续r2–r6，无活锁才起一份，HEADER_OK起约1.5小时截止，不自动r8。未看过/未批前不开G2/G3甩击、007 L4、KOA r3、SCN01 MCP r2、再拼或Seedance。"""
new_owner = """- 创意策划：拆解已交；素材制作：r7 FAIL 旗保留，不自动开 r8；Jarvis：已独立核收 r7 为 FAIL，已告知浩洋，等他定下一步。
- 下一步：不续 session 01a1e3a6…，不自动开 r8，不开下游。r7 诊断成片不得当 PASS 验收片。未看过/未批前不开 G2/G3 甩击、007 L4、KOA r3、SCN01 MCP r2、再拼或 Seedance。"""
if old_owner not in text:
    raise SystemExit("owner/next block not found")
text = text.replace(old_owner, new_owner, 1)

if "Jarvis 独立核收 G1_FLAIL r7：FAIL" in text:
    raise SystemExit("closeout already present")

closeout = """
## 2026-11-16 19:05 Asia/Shanghai · Jarvis 独立核收 G1_FLAIL r7：FAIL
- 公司 PC BJQJPC-0853 runner 17:50:05 写出 RUNNER_G1_FLAIL_r7_DONE rc=0 exit=FAIL；PC 锁已在 runner 收口时清除；本轮锁内 PID（runner 31240、Codex 48640、wrapper 45036、宿主 51656、MCP 33348）截止核收时均已退出；9876 空闲。不杀无关进程，不偷偷重启，不自动 r8。
- EXIT /workspace/tasks/K2_006A01/greybox_g1_flail_r7/EXIT_G1_FLAIL_r7.json 磁盘 sha256=036c35438c79c9c103e92165cc126790d9cdace2c10231ac117a81fae3f60dce，result=FAIL，session=01a1e3a6-8014-73d2-b193-fc23f65291c8，stage=G1_FLAIL_r7。
- validation sha256=396f2bd3b2145cd3bcab308cd7a54ba7a1b972aba2cdc2041e9f13f6c5344044，verdict=FAIL；fails：codex result=FAIL；collision summary missing hits；visual_verification_completed=False；all_fragments_landed_verified=False。证据 23 项：公司 PC 与 box 两侧重算 SHA 均与 EXIT 一致且 validation 记 fresh。STATUS sha256=e8b5289388a3d1810dff4c25b2472e7ae2e05018a36c8b55c268a7bf6b9824f8（简体中文 UTF-8，CRLF 来自公司 PC，无 BOM、无 U+FFFD）。
- 失败原因（官方门，不得改口 PASS）：① 墙未取得真实表面接触。270 帧表面净空全部为正，最小 0.0029997634887695135 m（约 3.0 mm）于 F115 / 3.8s，目标 GP_Shard_WALL_BREACH_3M_INST_000_02_04；F106 / 3.5s 净空 0.0030002403259277166 m。旧 F106 自动碎已取消，trigger_frame=null，wall_remains_intact=true，contact_before_fracture_verified=false。未把约 3 mm 正净空改判为相交。qa/wall_impact.json sha256=627c5995e117f0934a6b6026b5e9be6cfbacf0ea6e8c1bb439d1be5bb2cf7eb7。② 原胶囊穿插口径未复验：collision_summary hits=null，revalidation_completed=false，270 行 CSV 标 unverified，不能认作 hits=0。proxy_shrunk=false，exemptions_added=false，actor_layout_changed=false。补充网格审计确认主角与未碎授权墙在 F131-F153 共 23 帧相交（新测，不是旧 Skeleton_06->DESK_WORK.002 的 23 帧）。qa/K2_006A01_g1_flail_collision_summary.json sha256=34f438147d0760a9deb25923e7f55e90bb8dabdcb6ee8a15bcd8459cd3c38328；qa/hero_wall_mesh_overlap.json sha256=ad10ca7635b5d053485f884b17264641e864b2c17778fdc970ed02e380544596。③ 家具五件为实际接触后下一帧释放（DESK_WORK.002 F23/F24、DESK_WORK.001 F32/F33、CHAIR_OFFICE.003 F47/F48、DESK_EXEC.001 F67/F68、CHAIR_OFFICE.004 F238/F239），但 visual_verification_completed=false、all_fragments_landed_verified=false（碎块飞出支撑范围或末帧悬空，DESK_EXEC.001 砸前桌体被画面裁切）。qa/furniture_break.json sha256=76a094719ba1a7dcdd4ece05a8177bc9c23f176e5982a63ea933af767dd9ca97。
- 与失败门同时存在、不能改口 PASS 的已核事实：官方 5.2.4 便携版未发生 EXCEPTION_ACCESS_VIOLATION / WinError 10054；qa/flail_bake.json sha256=3a5ef70c41a80125692a45b8654797f5ff14d6964ea413d645ee441aa7bc2093，persistent_disk_cache_verification_completed=true，saved_work_reopen_verified=true；qa/flail_setup.json sha256=6865817bd6aca6ee015103d378b63e56564e7bf5d8e3ceef6d84db331920c81b，hand_attachment=true，grip_parent=GP_HeroRig/Wrist_R，shot_length_changed=false，ball_location_keyframes=false。诊断成片 out/K2_006A01_g1_flail_L7.mp4 sha256=03b2c9edc7b7e36ae43975f221abe16e1c07356ca52d13a7b370e4f965380931，ffprobe 为 H.264 High、9.000s、270 帧、30fps、800x1000、无音轨；四张俯视图与三张并排图已出。G5 第二次回放墙钟 9.171688s，媒体钟到 9.31s，270 帧、零丢帧，静音 1.0x；冻结脚本 ref/run_live_playback.py 前后 SHA 仍为 e044c58fab514d34fcbe4f6d020d93edfc758444dfe2533bb0b3909bc3b9221c；qa/g5_playback.json 另记 source_script_sha256=11a1773f7b05982c9b6d35b106a781914898ac984c7b312de32e37de6e9b92fb（与冻结脚本不同，不作通过依据）。相机为 PERSP 斜俯视跟拍，非 ORTHO。工作副本 work/K2_006A01_greybox_g1_flail.blend sha256=78b11bea815866381f9209848211c01e75a4ff2ec270f745b5eef0581bd103ab。派活 BRIEF 仍为 8e132d823cdb7d67c67601e69478968c6a80a769d61ff7e11e98e466ba4c17b5。母版 assembled 9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297、modules 17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399；r1-r6 与 G1_PHYS 冻结 SHA 公司 PC 现场重算全部 OK。该成片只作本轮失败诊断，不得当作验收通过片发给浩洋审看，也不得把 r6/r5/r4/r3/r2 旧片当本轮成果。
- 不改 CONFIG。不续 session 01a1e3a6…，不自动开 r8。未看过/未批前不开 G2/G3 甩击、007 L4、KOA r3、SCN01 MCP r2、再拼或 Seedance。box RUNNING.lock 已改名为 RUNNING.lock.g1_flail_r7_collected.bak。一次性截止例程删除，不续期、不轮询。
"""
if not text.endswith("\n"):
    text += "\n"
text += closeout
if not text.endswith("\n"):
    text += "\n"

task.write_bytes(text.encode("utf-8"))
new_sha = hashlib.sha256(task.read_bytes()).hexdigest()
print("TASK written bytes", task.stat().st_size, "sha", new_sha)

if not lock.exists():
    raise SystemExit("RUNNING.lock missing")
if lock_bak.exists():
    raise SystemExit("lock bak exists")
lock.rename(lock_bak)
print("lock renamed", lock_bak, "exists_lock", lock.exists(), "exists_bak", lock_bak.exists())

t2 = task.read_text(encoding="utf-8")
assert "r7 独立核收 FAIL" in t2.splitlines()[1]
assert "17:19:21 HEADER_OK运行中" not in t2.splitlines()[1]
assert "不续 session 01a1e3a6" in t2
assert "Jarvis 独立核收 G1_FLAIL r7：FAIL" in t2
print("header_tail:", t2.splitlines()[1][-240:])
print("OK checks passed")
