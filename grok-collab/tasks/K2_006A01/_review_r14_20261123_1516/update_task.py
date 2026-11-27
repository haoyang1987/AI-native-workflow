from pathlib import Path
import shutil, hashlib

task = Path("/workspace/tasks/K2_006A01/TASK.md")
lock = Path("/workspace/tasks/K2_006A01/RUNNING.lock")
review_lock = Path("/workspace/tasks/K2_006A01/_review_r14_20261123_1516/RUNNING.lock")
section_path = Path("/workspace/tasks/K2_006A01/_review_r14_20261123_1516/TASK_COLLECT_SECTION.md")
task_bak = Path("/workspace/tasks/K2_006A01/TASK.md.bak_before_r14_deadline_collect_20261123_1520")
lock_bak = Path("/workspace/tasks/K2_006A01/RUNNING.lock.bak_before_r14_waiting_ask_mirror_20261123_1520")

raw = task.read_bytes()
print("TASK before sha", hashlib.sha256(raw).hexdigest(), "bytes", len(raw))
shutil.copy2(task, task_bak)
print("TASK bak sha", hashlib.sha256(task_bak.read_bytes()).hexdigest())
text = raw.decode("utf-8")

old_status = "状态：running（G1_FLAIL r14已HEADER_OK，非完成/PASS。用户已批准仅在隔离副本改主墙迎球面Y并复核原门。r13官方ASK及r10/r11/r12 ASK保留不得改口PASS；不续r13 session）"
new_status = "状态：waiting_ask（G1_FLAIL r14截止核收为官方ASK，不得改口PASS。主墙迎球面已按批准改写且墙击接触时序通过，碎块贴合失门、未出片/未做G5；矩阵与原胶囊本轮实测通过。r10/r11/r12/r13 ASK仍不得改口PASS。不自动r15）"
print("status replaced" if old_status in text else "WARN status line not exact")
text = text.replace(old_status, new_status, 1) if old_status in text else text

old_next = "下一步：r14 已 HEADER_OK 并在跑。父端于 2026-11-23 15:08:05 Asia/Shanghai 做一次截止核收 EXIT/ASK；不轮询、不建 routine、不自动 r15。"
new_next = "下一步：r14已截止核收为ASK，锁为waiting_ask，等浩洋批是否仅在新隔离副本把主墙30块碎块静止迎球面补齐新增墙厚。不自动r15、不自行改冻结碎块。"
print("next replaced" if old_next in text else "WARN next line not exact")
text = text.replace(old_next, new_next, 1) if old_next in text else text

old_owner = "owner：Jarvis；hop=1。用户已批准 G1_FLAIL r14 范围（仅隔离副本改主墙迎球面Y并复核原门）。r13官方ASK及r10/r11/r12 ASK保留，不得改口PASS。r13 waiting_ask 锁保持原样，本轮不改。"
new_owner = "owner：Jarvis；hop=1。G1_FLAIL r14 已截止核收为官方ASK，不得改口PASS。r10/r11/r12/r13 ASK仍保留不得改口。PC 锁 waiting_ask 为心跳权威；r13 归档锁仅核查保留。"
print("owner replaced" if old_owner in text else "WARN owner line not exact")
text = text.replace(old_owner, new_owner, 1) if old_owner in text else text

old_ver_prefix = "2026-11-23用户选择卡已批准r14仅在隔离副本改主墙迎球面Y 7.000000→6.789747m、背面7.500000m不动、墙厚增至0.710253m并复核原门，待007 RG4释放后再由父端派单；r13截止核收为官方ASK，不得改口PASS；r10/r11/r12/r13 ASK仍不得改口PASS；"
new_ver_prefix = "2026-11-23 15:20 r14截止核收为官方ASK，不得改口PASS（主墙迎球面已按批准改写且墙击接触时序通过，碎块贴合失门，静止迎球面相差216.253mm，无本轮成片/G5）；r10/r11/r12/r13/r14 ASK仍不得改口PASS；用户选择卡已批准的r14迎球面改动已在隔离副本落地；"
print("version prefix replaced" if old_ver_prefix in text else "WARN version prefix not exact")
text = text.replace(old_ver_prefix, new_ver_prefix, 1) if old_ver_prefix in text else text

marker = "2026-11-23 15:20 Asia/Shanghai · G1_FLAIL r14 截止核收"
section = section_path.read_text(encoding="utf-8")
if marker not in text:
    if not text.endswith("\n"):
        text += "\n"
    text += section
    print("appended collect section")
else:
    print("section already present")

newb = text.encode("utf-8")
assert len(newb) > len(raw)
assert "e031c8dcd57661bf719f82c9db38b26e0d87bda81dd118ec7b5cb3efe5619d40" in text
assert "7e057e6c38bb278f413bf5aac079d09616aff737c018db6050a6d2f65d9d00b0" in text
assert "waiting_ask（G1_FLAIL r14截止核收为官方ASK" in text
task.write_bytes(newb)
print("TASK after sha", hashlib.sha256(newb).hexdigest(), "bytes", len(newb))

if lock.exists():
    shutil.copy2(lock, lock_bak)
    print("lock bak sha", hashlib.sha256(lock_bak.read_bytes()).hexdigest())
shutil.copy2(review_lock, lock)
print("lock now sha", hashlib.sha256(lock.read_bytes()).hexdigest())
print(lock.read_text(encoding="utf-8"))
expected_lock = "cdb5b10d8b77a305c1542882e0971095216241d9db3c967ad8eccc04b178598f"
got = hashlib.sha256(lock.read_bytes()).hexdigest()
assert got == expected_lock, got
