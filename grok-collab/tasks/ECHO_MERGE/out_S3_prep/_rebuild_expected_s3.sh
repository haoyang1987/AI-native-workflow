#!/bin/bash
export PATH="/usr/bin:/bin:/mingw64/bin:/c/Program Files/Git/usr/bin:$PATH"
set -e
D=/c/Users/Admin/Documents/Codex/echo_merge
cd "$D"
mkdir -p runner/logs
tmp=$(mktemp)
sha256sum BRIEF_ECHO_MERGE_S3.md > "$tmp"
sha256sum dist/ECHO_MERGE_S2_v0.1.html >> "$tmp"
sha256sum dist/site/build.sha256 >> "$tmp"
grep '  inputs/' runner/INPUTS_SHA256SUMS.txt >> "$tmp" || { echo 'INPUTS_SHA256SUMS missing inputs lines'; exit 1; }
if [ -f STATUS_ECHO_MERGE_S2.md ]; then
  sha256sum STATUS_ECHO_MERGE_S2.md >> "$tmp"
fi
mv "$tmp" runner/EXPECTED_SHA_S3.txt
echo '===EXPECTED_S3_HEAD==='
head -8 runner/EXPECTED_SHA_S3.txt
echo '===VERIFY==='
sha256sum -c runner/EXPECTED_SHA_S3.txt | tee runner/logs/expected_s3_verify.txt | tail -40
echo COUNT_OK=$(grep -c ': OK' runner/logs/expected_s3_verify.txt)
# freeze asserts
grep -q '06047e5cd63266590547bc04e599e4a38c556d3771c0df56f9eb2ff6465762fb' runner/EXPECTED_SHA_S3.txt || { echo 'BASE_HTML_SHA_MISSING'; exit 1; }
grep -q '89069ca73056af2d25c4aef8e3590ad92d3b784f094e7612f399c59b9492dda1' dist/site/build.sha256 || { echo 'SITE_BUILD_CONTENT_MISMATCH'; exit 1; }
echo BASE_FREEZE_OK
