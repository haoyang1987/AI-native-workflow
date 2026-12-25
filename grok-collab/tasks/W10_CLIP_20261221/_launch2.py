import subprocess, os, datetime, time
d = r'C:\Users\Administrator\Documents\Codex\W10_CLIP_20261221'
CREATE_NO_WINDOW = 0x08000000
CREATE_NEW_PROCESS_GROUP = 0x00000200
CREATE_BREAKAWAY_FROM_JOB = 0x01000000
flags = CREATE_NO_WINDOW | CREATE_NEW_PROCESS_GROUP | CREATE_BREAKAWAY_FROM_JOB
out = open(os.path.join(d, 'logs', 'launcher2.out.log'), 'ab')
cmd = ['powershell', '-NoProfile', '-ExecutionPolicy', 'Bypass', '-File', os.path.join(d, '_run_codex.ps1')]
try:
    p = subprocess.Popen(cmd, cwd=d, stdin=subprocess.DEVNULL, stdout=out, stderr=subprocess.STDOUT, creationflags=flags, close_fds=True)
    mode = 'breakaway'
except OSError as e:
    p = subprocess.Popen(cmd, cwd=d, stdin=subprocess.DEVNULL, stdout=out, stderr=subprocess.STDOUT, creationflags=CREATE_NO_WINDOW | CREATE_NEW_PROCESS_GROUP, close_fds=True)
    mode = 'nobreakaway:' + str(e)
time.sleep(8)
print('mode', mode, 'runner_pid', p.pid, 'alive', p.poll() is None, datetime.datetime.now().isoformat(timespec='seconds'))
