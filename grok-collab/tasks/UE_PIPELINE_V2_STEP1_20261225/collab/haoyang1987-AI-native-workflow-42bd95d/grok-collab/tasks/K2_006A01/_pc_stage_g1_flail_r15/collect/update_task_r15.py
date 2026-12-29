#!/usr/bin/env python3
import json, hashlib, shutil, zipfile
from pathlib import Path

root = Path("/workspace/tasks/K2_006A01")
task = root / "TASK.md"
bak = root / "TASK.md.bak_before_r15_deadline_collect_20261123_1919"
assert task.exists()
shutil.copy2(task, bak)
text = task.read_text(encoding="utf-8")

old_open = "2026-11-23 15:20 r14截止核收为官方ASK，不得改口PASS（主墙迎球面已按批准改写且墙击接触时序通过，碎块贴合失门，静止迎球面相差216.253mm，无本轮成片/G5）；r10/r11/r12/r13/r14 ASK仍不得改口PASS；"
new_open = "2026-11-23 19:19 r15截止核收为官方ASK，不得改口PASS（已批30块主墙碎块静止迎球面已写入并重开核实，墙击接触时序/矩阵/胶囊通过，家具§4.7失门：CHAIR_OFFICE.004 在 F238 尚差 25.668 mm、F239 已释放；F270 至少四块在地板范围外；无本轮成片/G5）；r14截止核收为官方ASK，不得改口PASS（主墙迎球面已按批准改写且墙击接触时序通过，碎块贴合失门，静止迎球面相差216.253mm，无本轮成片/G5）；r10/r11/r12/r13/r14/r15 ASK仍不得改口PASS；"
if old_open not in text:
    raise SystemExit("OPENING CLAUSE NOT FOUND")
text = text.replace(old_open, new_open, 1)

old_state = "- 状态：running（G1_FLAIL r15 已 HEADER_OK。session=01a207cd-450c-7503-a83e-2d44f98ba8f9；HEADER_OK=2026-11-23 17:48:02 Asia/Shanghai；90分钟截止=2026-11-23 19:18:02 Asia/Shanghai。范围：仅新隔离副本把主墙30块碎块静止迎球面Y从7.006000米改到6.795747米，背面7.494000米不动，保留原接缝和轨迹，复核原门。r14官方ASK不得改口PASS。）"
new_state = "- 状态：waiting_ask（G1_FLAIL r15 截止核收为官方 ASK。session=01a207cd-450c-7503-a83e-2d44f98ba8f9；HEADER_OK=2026-11-23 17:48:02 Asia/Shanghai；EXIT/ASK 约 18:07–18:08 落盘，早于 19:18:02 截止。PC 活锁 state=waiting_ask，心跳 18:08:23，为心跳权威，未删。r10–r15 官方 ASK 不得改口 PASS。）"
if old_state not in text:
    raise SystemExit("STATE LINE NOT FOUND")
text = text.replace(old_state, new_state, 1)

old_owner = "- owner：Jarvis；hop=1。G1_FLAIL r15 已按 t1260u/15:41 批准进入真实启动。r14 官方 ASK 不得改口 PASS。r10/r11/r12/r13 ASK仍保留不得改口。r14 waiting_ask 锁仅可 rename-only 归档，字节不得改写。\n- 下一步：r15 已真实启动（HEADER_OK）。父端按 19:18:02 Asia/Shanghai 建唯一截止例程核收 EXIT/ASK；本岗不轮询长活、不发群飞书/用户消息、不自动下一轮。"
new_owner = "- owner：Jarvis；hop=1。G1_FLAIL r15 截止核收为官方 ASK，不得改口 PASS。r10/r11/r12/r13/r14 ASK仍保留不得改口。r15 waiting_ask 锁为心跳权威，未删。\n- 下一步：等浩洋批 r15 ASK（id=006-G1_FLAIL-r15-01）。不自动下一轮，不改家具或其它冻结值。007 RG5 环境已释放（无 blender、9876 无监听、r15 宿主 PID 54104 已正常退出），供父端按原授权接续，本岗不抢占。"
if old_owner not in text:
    raise SystemExit("OWNER/NEXT LINES NOT FOUND")
text = text.replace(old_owner, new_owner, 1)

w = "C:" + "/Users/Administrator/k2_replica/K2_006A01_greybox_g1_flail_r15"
section = """

## 2026-11-23 19:19 Asia/Shanghai · G1_FLAIL r15 截止核收（官方 ASK）

- 一次性截止例程于 19:19 起核（预定截止 19:18:02 Asia/Shanghai）。公司 PC BJQJPC-0853（HOST WIN-GBFB1H6D049，hostname 亦报 BJQJPC-0853）在线。W=`""" + w + """`。会话 01a207cd-450c-7503-a83e-2d44f98ba8f9。HEADER_OK 17:48:02，EXIT 18:07:40、ASK 18:08:20、validation/runner_gate/锁心跳 18:08:23 Asia/Shanghai。早于截止完成，本轮只读一次、不续期、不自动下一轮、不偷偷重启。核收时 runner PID 3800、宿主 PID 54104、Codex PID 53740 均已不在；无 blender 进程，9876 无监听。
- 官方结果为 ASK，不得改口 PASS。EXIT result=ASK，sha256=42d411364ce172c43ce96ab5eafd0c80b7f44d4a44c1a839397983ef6c7b2040；session 与阶段均匹配。validation sha256=afef286f42bca98ec6e1dd221c231fbc320121a77eeed7272cc9dc626726cf0b，verdict=ASK，fails 空，checked 126 项无 stale/mismatch。runner_gate sha256=62764ce7e46ad6aaaff198303b43e1f3c4b26a9f0b0460fe47c637ad3100ac1a，verdict=ASK，fails 空。STATUS sha256=4a88e20d684cfb0ebfec4f1a198d0d90f2820d49e43fb73d080ec9e87429c4c0，简体中文 UTF-8。ASK sha256=84d0617cd0868e23170906f0a6edd5a56e8134d0228d485152d44f0eec3a0270。父端在公司 PC 独立重算 EXIT 证据 42/42 SHA 一致、0 缺失；抽查 furniture_break / wall_shard_front_r15 / chair_contact_witness_r15 / prerequisite_verdict_r15 / host_cleanup_r15 与 EXIT 一致。不以自报成功当 PASS。未结 ASK 不得改口 PASS。
- 已批准的 30 块主墙碎块静止迎球面已写入隔离副本并保存重开核实：对象 GP_Shard_WALL_BREACH_3M_INST_000_00_00 至 _02_09，改前迎球面 7.00600004196167 m，重开后均为 6.79574728012085 m（批准源值 6.7957470658874515 m），背面仍为 7.49399995803833 m；静止接缝仍为 0.006000041961669922 m（与改前 old_seam 相等）。完整墙仍为迎球面 6.78974723815918 / 背面 7.5 m，未改。30 块 object matrix 未改，action 通道签名未改；其余 446 个网格与 530 个对象矩阵签名改前改后一致。工作复制件终态 sha256=d43e611edfe26617cb717e63e413328b7eb1314b901d76257b810c9e046c6ac7；r14 源工作副本仍为 2ca173ffe1cb24d26491506b4c0a71f3f46f1140547fbd8991d300c5ba0c01dc，未被覆盖。
- 墙击接触时序本轮通过：F104 间隙 0.860214 mm、0 对相交、碎块 0/30；F105 完整主墙与球相交 14 对、碎块 0/30；F106 主墙隐藏、碎块 30/30。contact_then_break_verified=true。可见性仍为既有恒值关键帧，运行时触发因果待验证。轨迹转换回归通过：171 对象 × F1–270，最大元素差 5.364418029785156e-07，上限 3.814697265625e-06，平移差 0，超限 0；无重仿真或手工打帧；pre 仍为 9e157bfa02d7c6dca4af9aebebffabd415d46ffcaedb97c2ee22ef8bc75b7ea0。原胶囊 hits=0，270 行全采样，最小净空 0.155296306 mm（F1，K2G1_Skeleton_06 对 DESK_WORK.002）；主角与未碎授权墙网格相交 0 帧。Skeleton06 坐标未变 (20.39299964904785, 6.599999904632568, 0)。母版 assembled 9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297 / modules 17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399 / 参考片 42b4b556de141650619f554216766f2009a2b0a81eb9759b12ba24e71797f671 前后等于锁值。
- 家具 §4.7 失门（本轮 failures=2，故停在出片前）：四件家具按原定义在 F23/32/47/67 接触并下一帧释放；CHAIR_OFFICE.004 在 F238 残留间隙 +0.0256683039665222 m（25.668304 mm），三角形相交 0 对，measured_contact_frame=null，F239 已释放 12/12。F270 可见碎块 54；掉出地板下方两块为 R6_Shard_DESK_WORK.001_201、R6_Shard_DESK_EXEC.001_001；在全部地板平面范围上方两块为 R6_Shard_CHAIR_OFFICE.004_011、R6_Shard_CHAIR_OFFICE.004_211。visual_verification_completed=false，all_fragments_landed_verified=false。54 块末帧包围盒与冻结 r14 相同。修改家具几何、释放配置或碎块轨迹超出本轮「只改主墙碎块静止迎球面」授权，已停并写 ASK，未自行改家具、未出片。
- 无 out 目录，无本轮 9 秒成片，无 G5。待验证：G5 回放脚本 r15 SHA=1ada70ced4cebb06a67fc28a71cd4939eff7db1b64e7b646b469144ff9469d78，逆向替换路径后与 r14 逐字节相同；legacy 校验器仍预期 r14 SHA=cfcacae108e0ad4aab64a8960fb6f549007a6e142f2515624da14b902d4029d8；因未出片未跑 G5，不改口径。
- ASK（id=006-G1_FLAIL-r15-01）待浩洋批：家具验收失败后如何收口。选项：1) 保留 r15 停片，另案拟定家具接触和落地的最小改值清单，提交后再审批；2) 保留 r15 停片，按当前 ASK 归档。推荐选项 1。未批准不得改家具或其它冻结值，不自动开 r16。
- Blender/MCP9876 已释放：宿主 PID 54104 于 18:07:06 经本 W STOP 正常退出（未强杀，host_cleanup sha256=db559a9b36ea1171c0925cf2632ab9ef71b34d764198b3939eaecb9657b0791f，listener_count=0）；19:20–19:22 现场复核仍无 blender、无本任务会话 PID、9876 无监听。007 RG5 仍等本轮环境释放：释放事实已核实，供父端按原授权接续，本岗不抢占、不启动 007。PC 活锁 state=waiting_ask，心跳 18:08:23，sha256=2dc05daa7deb5a0de344863fd37b36dc48eb1a6e4ddcf3fffca4cef3d61f0c8c，为心跳权威，未删。box 镜像改为同一 waiting_ask 锁。r14 waiting_ask 锁归档两侧 SHA 仍为 cdb5b10d8b77a305c1542882e0971095216241d9db3c967ad8eccc04b178598f，源副本 2ca173ff... 未改。历史 r10/r11/r12/r13/r14 ASK 不得改口。核收包 /workspace/tasks/K2_006A01/_review_r15_20261123_1919/。
- 不自动下一轮，不发群、不发飞书；本轮无新成片可附。一次性截止例程按指令删除，不续期。
"""

if "## 2026-11-23 19:19 Asia/Shanghai · G1_FLAIL r15 截止核收（官方 ASK）" in text:
    raise SystemExit("SECTION ALREADY PRESENT")
if not text.endswith("\n"):
    text += "\n"
text += section
task.write_text(text, encoding="utf-8")
print("TASK", hashlib.sha256(task.read_bytes()).hexdigest(), "bytes", task.stat().st_size)
print("BAK", hashlib.sha256(bak.read_bytes()).hexdigest())

fb = json.loads((root / "_pc_stage_g1_flail_r15/collect/furniture_break.json").read_text(encoding="utf-8-sig"))
want = {
    "R6_Shard_DESK_WORK.001_201",
    "R6_Shard_DESK_EXEC.001_001",
    "R6_Shard_CHAIR_OFFICE.004_011",
    "R6_Shard_CHAIR_OFFICE.004_211",
}
for o in fb["objects"]:
    for fr in o.get("end_fragments") or []:
        if fr.get("name") in want:
            print("OUTLIER", fr["name"], "bottom_z", fr.get("bottom_z_m"), "vel", fr.get("velocity_m_s"), "speed", fr.get("speed_last_frame_m_s"))

rev = root / "_review_r15_20261123_1919"
zpath = rev / "K2_006A01_r15_collect_20261123_1919.zip"
names = [
    "ASK_G1_FLAIL_r15.json",
    "EXIT_G1_FLAIL_r15.json",
    "EXIT_G1_FLAIL_r15.runner_gate.json",
    "EXIT_G1_FLAIL_r15.validation.json",
    "RUNNING.lock",
    "STATUS.md",
    "furniture_break.json",
    "wall_shard_front_r15.json",
    "host_cleanup_r15.json",
    "prerequisite_verdict_r15.json",
    "chair_contact_witness_r15.json",
]
with zipfile.ZipFile(zpath, "w", compression=zipfile.ZIP_DEFLATED) as z:
    for n in names:
        z.write(rev / n, arcname=n)
print("ZIP", hashlib.sha256(zpath.read_bytes()).hexdigest(), zpath.stat().st_size)
