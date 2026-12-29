export PATH="/c/Users/Admin/AppData/Roaming/npm:/c/Program Files/nodejs:$PATH"
cd /c/Users/Admin/Documents/Codex/echo_s5b2a/runner/logs
sed -n 2625,2660p codex_echo_S5b2a.err.log
echo ===; codex sandbox --help 2>&1 | head -20
