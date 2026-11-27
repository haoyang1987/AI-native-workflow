export PATH="/c/Users/Admin/AppData/Roaming/npm:/c/Program Files/nodejs:/usr/bin:$PATH"
T=/c/Users/Admin/Documents/Codex/_tools/python312
du -sh /c/Users/Admin/AppData/Local/Programs/Python/Python312 | tail -1
if [ ! -x $T/python.exe ]; then mkdir -p /c/Users/Admin/Documents/Codex/_tools && cp -r /c/Users/Admin/AppData/Local/Programs/Python/Python312 $T; fi
$T/python.exe -c "import sys,zipfile,hashlib;print('DIRECT',sys.version.split()[0])"
cd /c/Users/Admin/Documents/Codex/echo_s5b2a
for P in 'C:\Users\Admin\Documents\Codex\_tools\python312\python.exe' 'C:\Users\Admin\AppData\Local\Programs\Python\Python312\python.exe' 'C:\Users\Admin\AppData\Local\Microsoft\WindowsApps\python.exe'; do
 echo "== $P"; codex sandbox -c sandbox_mode=workspace-write -- "$P" -c "import sys,json,zipfile,hashlib,struct;print('SANDBOX_OK',sys.version.split()[0])" 2>&1 | tail -3
done
echo "== gate selftest in sandbox"; codex sandbox -c sandbox_mode=workspace-write -- 'C:\Users\Admin\Documents\Codex\_tools\python312\python.exe' runner/gate_s5b_2b.py selftest 2>&1 | tail -2
