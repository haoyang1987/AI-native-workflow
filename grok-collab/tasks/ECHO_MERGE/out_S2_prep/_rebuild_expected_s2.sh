#!/bin/bash
export PATH="/usr/bin:/bin:/mingw64/bin:/c/Program Files/Git/usr/bin:$PATH"
set -e
D=/c/Users/Admin/Documents/Codex/echo_merge
cd "$D"
mkdir -p runner/logs
tmp=$(mktemp)
sha256sum BRIEF_ECHO_MERGE_S2.md > "$tmp"
sha256sum dist/ECHO_MERGE_S1_v0.1.html >> "$tmp"
sha256sum dist/site/build.sha256 >> "$tmp"
grep '  inputs/' runner/INPUTS_SHA256SUMS.txt >> "$tmp" || { echo 'INPUTS_SHA256SUMS missing inputs lines'; exit 1; }
if [ -f RESEARCH_math_logic_oss_20261103.md ]; then
  sha256sum RESEARCH_math_logic_oss_20261103.md >> "$tmp"
fi
if [ -f refs/xhs_comic_vocab_ref_unit31.png ]; then
  sha256sum refs/xhs_comic_vocab_ref_unit31.png >> "$tmp"
fi
mv "$tmp" runner/EXPECTED_SHA_S2.txt
echo '===EXPECTED_S2_HEAD==='
head -8 runner/EXPECTED_SHA_S2.txt
echo '===VERIFY==='
sha256sum -c runner/EXPECTED_SHA_S2.txt | tee runner/logs/expected_s2_verify.txt | tail -30
echo COUNT_OK=$(grep -c ': OK' runner/logs/expected_s2_verify.txt)
