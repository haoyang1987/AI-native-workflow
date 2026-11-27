cd /c/Users/Admin/Documents/Codex/echo_s5b2a/runner/logs
grep -n -i -B2 -A4 'python.exe' codex_echo_S5b2a.err.log | grep -iE 'denied|拒绝|找不到|not found|exited|exec' | head -20
echo ===; ls -la /c/Users/Admin/AppData/Local/Programs/Python/Python312/python.exe
which -a python python3 py 2>&1; ls -la /c/Windows/py.exe 2>&1
ls /c/Users/Admin/AppData/Local/Microsoft/WindowsApps/ | grep -i python
