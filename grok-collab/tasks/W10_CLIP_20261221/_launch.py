import subprocess, os, datetime
d = r'C:\Users\Administrator\Documents\Codex\W10_CLIP_20261221'
flags = 0x00000008 | 0x00000200 | 0x08000000  # DETACHED_PROCESS | CREATE_NEW_PROCESS_GROUP | CREATE_NO_WINDOW
out = open(os.path.join(d, 'logs', 'launcher.out.log'), 'ab')
p = subprocess.Popen(['powershell', '-NoProfile', '-ExecutionPolicy', 'Bypass', '-File', os.path.join(d, '_run_codex.ps1')],
    cwd=d, stdin=subprocess.DEVNULL, stdout=out, stderr=subprocess.STDOUT, creationflags=flags, close_fds=True)
print('launcher_pid', p.pid, datetime.datetime.now().isoformat(timespec='seconds'))
