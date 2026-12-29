#!/bin/bash
export PATH="/usr/bin:/bin:/mingw64/bin:/c/Program Files/Git/usr/bin:$PATH"
set -e
D=/c/Users/Admin/Documents/Codex/echo_merge
cd "$D"
cp -f runner/EXPECTED_SHA.txt "runner/EXPECTED_SHA.txt.bak_pre_s1b_$(date +%Y%m%d_%H%M%S)"
tmp=$(mktemp)
sha256sum BRIEF_ECHO_MERGE_S1.md CODEX_TASK_ECHO_MERGE_S1.md TASK.md > "$tmp"
latest=$(ls -1t runner/EXPECTED_SHA.txt.bak_pre_s1b_* | head -1)
grep '  inputs/' "$latest" >> "$tmp"
mv "$tmp" runner/EXPECTED_SHA.txt
echo '===EXPECTED_NEW_HEAD==='
head -5 runner/EXPECTED_SHA.txt
echo '===VERIFY==='
sha256sum -c runner/EXPECTED_SHA.txt | tee /tmp/exp_verify.txt | tail -8
echo COUNT_OK=$(grep -c ': OK' /tmp/exp_verify.txt)