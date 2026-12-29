from pathlib import Path
import shutil, hashlib
task = Path('/workspace/tasks/K2_006A01/TASK.md')
lock = Path('/workspace/tasks/K2_006A01/RUNNING.lock')
review_lock = Path('/workspace/tasks/K2_006A01/_review_r13_20261123_1138/RUNNING.lock')
task_bak = Path('/workspace/tasks/K2_006A01/TASK.md.bak_before_r13_deadline_collect_20261123_1148')
lock_bak = Path('/workspace/tasks/K2_006A01/RUNNING.lock.bak_before_r13_waiting_ask_mirror_20261123_1148')
raw = task.read_bytes()
print('TASK before sha', hashlib.sha256(raw).hexdigest(), 'bytes', len(raw))
shutil.copy2(task, task_bak)
print('TASK bak sha', hashlib.sha256(task_bak.read_bytes()).hexdigest())
text = raw.decode('utf-8')
old_status = '状态：running（G1_FLAIL r13已HEADER_OK，非完成/PASS。浩洋2026-11-23 10:01 t1233u授权恢复执行；不覆盖冻结工程/缓存，不改门阈值/母版/任意数值。r12官方ASK及r10/r11 ASK保留，不得改口PASS；不续r12 session）'
new_status = '状态：waiting_ask（G1_FLAIL r13截止核收为官方ASK，不得改口PASS。墙击因果未过，未出片/未做G5；轨迹转换与原胶囊本轮实测通过。r10/r11/r12 ASK仍不得改口PASS。不自动r14）'
print('status replaced' if old_status in text else 'WARN status line not exact')
text = text.replace(old_status, new_status, 1) if old_status in text else text
old_next = '下一步：会话已HEADER_OK并在跑。父端于2026-11-23 11:37:58 Asia/Shanghai做一次截止核收EXIT/ASK；不轮询、不建routine、不自动r14。不动007副本或宿主。'
new_next = '下一步：r13已截止核收为ASK，锁为waiting_ask，等浩洋批是否解冻主墙迎球面Y。不自动r14、不自行改冻结值。007 BRIEF已备好，本机Blender/MCP9876已释放，由父端按既有授权接续，不在核收例程内另开。'
print('next replaced' if old_next in text else 'WARN next line not exact')
text = text.replace(old_next, new_next, 1) if old_next in text else text
section_path = Path('/workspace/tasks/K2_006A01/_review_r13_20261123_1138/TASK_COLLECT_SECTION.md')
section = section_path.read_text(encoding='utf-8')
marker = '2026-11-23 11:48 Asia/Shanghai · G1_FLAIL r13 截止核收'
if marker not in text:
    if not text.endswith('\n'):
        text += '\n'
    text += section
    print('appended collect section')
else:
    print('section already present')
newb = text.encode('utf-8')
assert len(newb) > len(raw)
assert '1f5a1f65a83372a6eca8b468e53d063c3df67d4e9afb5085e6975565ceb6f0da' in text
task.write_bytes(newb)
print('TASK after sha', hashlib.sha256(newb).hexdigest(), 'bytes', len(newb))
if lock.exists():
    shutil.copy2(lock, lock_bak)
    print('lock bak sha', hashlib.sha256(lock_bak.read_bytes()).hexdigest())
shutil.copy2(review_lock, lock)
print('lock now sha', hashlib.sha256(lock.read_bytes()).hexdigest())
print(lock.read_text(encoding='utf-8'))
