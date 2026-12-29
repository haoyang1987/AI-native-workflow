#!/usr/bin/env python3
from pathlib import Path
import hashlib, shutil

task = Path("/workspace/tasks/K2_006A01/TASK.md")
lock = Path("/workspace/tasks/K2_006A01/RUNNING.lock")
bak_task = Path("/workspace/tasks/K2_006A01/TASK.md.bak_before_g1_flail_r6_deadline")
bak_lock = Path("/workspace/tasks/K2_006A01/RUNNING.lock.g1_flail_r6_collected.bak")

if bak_task.exists():
    raise SystemExit("bak_task already exists")
shutil.copy2(task, bak_task)
print("backed TASK", hashlib.sha256(bak_task.read_bytes()).hexdigest(), bak_task.stat().st_size)

text = task.read_text(encoding="utf-8")
if "\r\n" in text:
    raise SystemExit("unexpected CRLF in box TASK")

old_ver = "浩洋 2026-11-16 14:48 批开 r6，先查证缓存故障再改两点，15:16:35 HEADER_OK 运行中；不开 Seedance）"
new_ver = "r6 独立核收 FAIL（官方 5.2.4，磁盘缓存持久化与保存重开核验已留证，但砸墙未命中、穿插 hits=23、无成片与 G5，不得改口为 PASS）；不开 Seedance）"
if old_ver not in text:
    raise SystemExit("old version string not found")
text = text.replace(old_ver, new_ver, 1)

old_owner = "- 创意策划：拆解已交；素材制作：r5 FAIL 保留，r6 按新 BRIEF 启动；Jarvis：已审定落笔 r6，待 HEADER_OK 后设一次性截止核收。"
new_owner = "- 创意策划：拆解已交；素材制作：r5/r6 FAIL 旗与证据保留；Jarvis：r6 已独立核收 FAIL，等浩洋定是否再开。"
if old_owner not in text:
    raise SystemExit("old owner string not found")
text = text.replace(old_owner, new_owner, 1)

old_next = "- 下一步：按 BRIEF_G1_FLAIL_r6.md，从已核 r2 副本重拷新 r6 目录，先查证并最小修复缓存初始化/保存顺序，再做手握链与撞中家具碎裂。全新会话，禁续 r2–r5；无活锁才起一份。HEADER_OK 起约 1.5 小时截止。持久化和最终保存重开核验不删门。未看过/未批新成片前不开 G2/G3 甩击、007 L4、KOA r3、SCN01 MCP r2、再拼或 Seedance；不自动开 r7。"
new_next = "- 下一步：不续 session 01a1e336-31dd-75d0-8d4d-93a63d65a9ee，不自动开 r7。不得把 r6 诊断帧或 r2/r3 旧片当作核收通过。未看过/未批前不开 G2/G3 甩击、007 L4、KOA r3、SCN01 MCP r2、再拼或 Seedance。是否再开一轮等浩洋定。"
if old_next not in text:
    raise SystemExit("old next string not found")
text = text.replace(old_next, new_next, 1)

pc_w = r"C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r6"
b524 = r"C:\Users\Administrator\blender\blender-5.2.4-windows-x64\blender.exe"

section = f"""
## 2026-11-16 16:57 Asia/Shanghai · G1_FLAIL r6 独立核收 FAIL
- Jarvis 在截止例程到点后独立核收，不采信岗位或执行端自报。公司 PC 工程 `{pc_w}` 已于 16:50:44 写出 runner DONE（rc=0，exit=FAIL）；PC 侧 RUNNING.lock 已不在、MCP 9876 空闲、本轮锁内 PID（runner 49588、codex 50064、包装 46016、首个宿主 46996、mcp-for-blender 48828）均已退出。到点时 box 尚无 `greybox_g1_flail_r6/`，已将证据包拷至 `/workspace/tasks/K2_006A01/greybox_g1_flail_r6/`（zip sha256=42acc35cce1ffceddb03a101197e069f6039101d74437985fbf3cb6fce7da863），未写入 r5 / r4 / r3 / r2 / r1 / g1_phys。
- EXIT_G1_FLAIL_r6.json sha256=fde83189066359f536a37b08ce95fbe3984ca17e93cdae6feffaed5d0143c092（result=FAIL，session=01a1e336-31dd-75d0-8d4d-93a63d65a9ee，stage=G1_FLAIL_r6，hop=1，completed_at=2026-11-16T15:56:38.222539+08:00）。Codex 初版备份 EXIT_G1_FLAIL_r6.json.bak_20261116_155707 sha256=b82c700304811cff22e6b422da969ce176efc6e6f97fc9edcc7e71d569131e50；runner 备份 bak_20261116_165043 与最终 EXIT 相同。validation sha256=2d6a0248ef141c4dd06ae3502f4c5fcecaca8c8524c91cde5f72769809cc88a4（verdict=FAIL，validated_at=2026-11-16T16:50:43+08:00；fails 含缺失成片/俯视/并排/G5 截图、collision hits=23、G5 未做）。`logs/RUNNER_G1_FLAIL_r6_DONE.flag` 为 rc=0 exit=FAIL at=2026-11-16T16:50:44+08:00。官方旗与自报一致，均为 FAIL。HEADER_OK=2026-11-16T15:16:35+08:00，档位 gpt-6-astra ultra / default，session 未续 r5/r4。
- STATUS.md sha256=f36c905855dcc863137d8bfeb214f3bde6dd9ee6483a48c6585f69dde51d7fac（简体中文 UTF-8，CRLF 来自公司 PC，无 BOM、无 U+FFFD）。
- 证据 39 项：现存 29/29 在公司 PC 与 box 两侧重算 SHA 均与 EXIT 一致；成片、四张俯视图、三张并排图、G5 start.png/end.png 共 10 项按清单缺失（EXIT 未列 SHA，文件不存在）。无成片，未伪造。父端抽查穿插摘要 `qa/K2_006A01_g1_flail_collision_summary.json` sha256=6b4997de3fb6590f24a58b421e35befe87bdecc137a3e8f6d153837a6c07737e，与 EXIT 一致。
- 失败原因（官方门，不得改口 PASS）：① F106 / 3.5s 铁球距实际授权墙碎块表面仍为 0.252732675 m（`qa/wall_impact.json` sha256=728ed1748be8731b0572a0b1e7220616fc261ab17ca4aa4c48d40f8a0daeaa77），原有墙于 F106 已开始碎裂，不能认作由铁球命中触发；未改链长或路线。② 穿插 hits=23，270 帧均已抽样，最深净空 -0.004722254 m（约 4.722 mm），F1，K2G1_Skeleton_06 对 DESK_WORK.002；动态碎块与链球未进静态 BVH。③ 家具接触记录 hits=5，但 `visual_verification_completed=false`、`all_fragments_landed_verified=false`，家具门未过。④ 硬门未过后未生成最终 MP4、俯视验收图、并排图与 G5；`qa/g5_playback.json` sha256=cd7cc24d18315bf5bc5f2d6c45aa4daeaab7c636aed5726801dbee902a61708f，silent_playback.performed=false，wall_clock_sec=0，本会话未启动 ffplay。诊断关键帧 review_F001/F031/F049/F106/F151/F270 不能代替成片与 G5，也不得把 r2/r3 旧片当本轮成果。
- 与 r4/r5 不同、仍不能代替阶段 PASS 的事实：宿主为官方 5.2.4 便携版 `{b524}`（`qa/blender_version.json` sha256=58c181f2ec2807d6f9146036cd40c44446fbbd39ae1956f1fd2c637590b5beb7，version=Blender 5.2.4 LTS，zip sha256=bbd78f8931dc940444da4ff2983374930f9f5c092ae0e330588e9760bb9d967c）；validation 另核 `blender --version 5.2.4` 与 `bpy=5.2.4 LTS`。本轮未发生 EXCEPTION_ACCESS_VIOLATION / WinError 10054。`qa/flail_bake.json` sha256=59ca79d2704d294ca2c795aa2020aedc1c4233e70b8d4632474f537bd0923a72，persistent_disk_cache_verification_completed=true，saved_work_reopen_verified=true，但 final_engineering_verification_completed=false。工作副本 `work/K2_006A01_greybox_g1_flail.blend` 已保存，sha256=c9e24c716adb8532ce81b53b30a459a81d1221a39993697183efcc21e81de466，mtime=2026-11-16 15:49:44，已不同于开工所拷 r2 起点 d0c042943e6b75f41995e60ef2d16b1a6f2e351f26605e30d1b60bd03e7c1ab2。validation 记录 flail_setup hand_attachment=true、grip_parent=GP_HeroRig/Wrist_R、shot_length_changed=false、ball_location_keyframes=false。首个宿主 PID 46996 于 15:20:17 按 4.1 计划停后重开；后段宿主 PID 3788 于 16:50:41 因 max_minutes 退出。这些只作过程记录，不能改口 PASS。
- 冻结未改（公司 PC 截止核收时现场重算 + validation 字符串核对）：母版 assembled 9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297、modules 17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399；G1_PHYS blend 3ad2ac9b571f0cf181189b59293a002b5a73c6cf2080002a43cc7e7582387c23、成片 80e3d7eefd240f2b9fa8b24a11d86195be183ce3fe0f1e820a5a8bf39a0b8823、EXIT_G1_PHYS db41eebb640054f05cb5fbf47adba8cb6e2fa798f39a41a3cd74fe0588f86f3c；r2 成片 493ded7df5b940d10173a3c3bf37a8abd0ade8a12ab56bc16d86a551ccac7a50、EXIT e96af016f5339ab3bbdaef45019372c6097596a9e4074894611fd0c83f9ce748、工作副本 d0c042943e6b75f41995e60ef2d16b1a6f2e351f26605e30d1b60bd03e7c1ab2；r3 FAIL EXIT d84d805432b0cdc330b105ab4688addec7ac872b4878c8714e9f03a10eef5ce7、成片 d192e3b1aa9c76aed98bb450c32565a7d86458f3bec1122a84e0575fb23b5578、工作副本 c92de9eed1212011a131653e5346112c8ae8a9a18390e6a7656e56e180a6e93a；r4 FAIL EXIT 085c625445b778ab7fc7f712e9f326765284a941407f4f07de22a2987ed9ecf6；r5 FAIL EXIT fe624357adc61e5ef32c97c3d711c69f4786ba508a98ac5ae2178f33e38f7aec、validation 611ebb29c3ebde246dedceb4cf71007c59d6c8e156352577506822899ad79e02；r1 FAIL EXIT 24b4ae88e1277a0ee8250a9a86a36d168ddf00f2cad51b7dd8bbe46e40857c9d。派活 BRIEF 仍为 3996816ee6368b70cc36a03c472c886a1af4a076a1c808fca113442338ce5602（W 上 `BRIEF.md` 收尾未改三栏，与派活 SHA 一致）。G5 脚本 `ref/run_live_playback.py` 前后仍为 a4e8169d0bf89d9f1c459af693d6fb0ece24d4bc067b1cad43d226115fb63d63。K2.md 仍为 6e0eb753a21f6647ee2fbc77847f207b21dfcc562028434f976cd2dfc40c6505；W 内 AGENTS.md 仍为 d2b1993858b8baf4b8aa4027d0868ae471ca7c3ef298b973931657bbc3aeca96。
- 不改 CONFIG。无 r6 成片，不得把 r5/r4/r3/r2 成片或本轮诊断帧当作核收通过发给浩洋审看验收。不续 session 01a1e336…，不自动重开 r7。未看过/未批前不开 G2/G3 甩击、007 L4、KOA r3、SCN01 MCP r2、再拼或 Seedance。公司 PC 锁已在 runner 收口时清除；box RUNNING.lock 已改名为 RUNNING.lock.g1_flail_r6_collected.bak。一次性截止例程删除，不续期、不轮询。
"""

if not text.endswith("\n"):
    text += "\n"
text += section
if "G1_FLAIL r6 独立核收 FAIL" not in text:
    raise SystemExit("section not appended")
if "HEADER_OK 运行中" in text:
    raise SystemExit("old running phrase still present")

task.write_text(text, encoding="utf-8")
print("TASK written sha256=" + hashlib.sha256(task.read_bytes()).hexdigest(), "bytes", task.stat().st_size, "lines", text.count("\n")+1)

if not lock.exists():
    raise SystemExit("RUNNING.lock missing")
if bak_lock.exists():
    raise SystemExit("lock bak already exists")
shutil.move(str(lock), str(bak_lock))
print("lock moved", bak_lock, "exists_lock", lock.exists(), "bak_sha", hashlib.sha256(bak_lock.read_bytes()).hexdigest())
print("DONE")
