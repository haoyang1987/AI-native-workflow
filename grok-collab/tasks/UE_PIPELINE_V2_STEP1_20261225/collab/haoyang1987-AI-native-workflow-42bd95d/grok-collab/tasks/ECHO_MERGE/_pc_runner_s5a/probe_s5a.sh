#!/bin/bash
export PATH="/c/Users/Admin/AppData/Roaming/npm:/c/Program Files/nodejs:/c/Users/Admin/AppData/Local/Programs/Python/Python312:/usr/bin:/bin:/mingw64/bin:$PATH"
ls -la "/c/Program Files/Google/Chrome/Application/chrome.exe" "/c/Program Files (x86)/Microsoft/Edge/Application/msedge.exe" 2>&1
codex --version; python --version; python -c "import PIL;print('PIL',PIL.__version__)"; python -c "import playwright;print('playwright ok')" 2>&1|tail -1
grep -c '"slug": *"gpt-6-astra"' ~/.codex/models_cache.json; grep -i service_tier ~/.codex/config.toml || echo no_service_tier
ps -ef | grep -E "run_seg|codex" | grep -v grep
ls /c/Users/Admin/Documents/Codex/echo_merge/dist/ | head; 
