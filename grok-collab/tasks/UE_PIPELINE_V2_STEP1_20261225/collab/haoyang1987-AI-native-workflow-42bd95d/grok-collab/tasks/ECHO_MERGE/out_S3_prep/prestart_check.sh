#!/bin/bash
export PATH="/c/Users/Admin/AppData/Roaming/npm:/c/Program Files/nodejs:/c/Users/Admin/AppData/Local/Programs/Python/Python312:/usr/bin:/bin:$PATH"
D=/c/Users/Admin/Documents/Codex/echo_merge
cd "$D"
echo CODEX=$(command -v codex)
codex --version || true
python - <<'PY'
from pathlib import Path
t = Path(r'C:/Users/Admin/.codex/models_cache.json').read_text(encoding='utf-8')
print('HAS_ASTRA', 'gpt-6-astra' in t)
print('HAS_SOL', 'gpt-6.1-sol' in t)
PY
for f in EXIT_ECHO_MERGE_S3.flag runner/EXIT_runner_echo_S3.flag; do
  if [ -f "$f" ]; then
    mv "$f" "${f%.flag}_prev_$(date +%Y%m%d_%H%M%S).flag"
    echo RENAMED_$f
  else
    echo NO_$f
  fi
done
if [ -f RUNNING.lock ]; then echo HAS_LOCK; cat RUNNING.lock; else echo NO_PC_LOCK; fi
ps -ef | grep -iE 'echo_S3|run_s3|run_seg_home' | grep -v grep || echo NO_S3_PROCS
echo PRESTART_OK
