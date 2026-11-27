#!/bin/bash
set -e
export PATH="/c/Users/Admin/AppData/Roaming/npm:/c/Program Files/nodejs:/c/Users/Admin/AppData/Local/Programs/Python/Python312:/usr/bin:/bin:/usr/bin/core_perl:/mingw64/bin:$PATH"
cd /c/Users/Admin/Documents/Codex/echo_merge
echo "CODEX=$(command -v codex)"
echo "PY=$(command -v python)"
echo "SHASUM=$(command -v shasum || command -v sha256sum)"
codex --version
python --version
if command -v shasum >/dev/null; then
  shasum -a 256 -c runner/EXPECTED_SHA.txt
else
  sha256sum -c runner/EXPECTED_SHA.txt
fi
echo PREFLIGHT_OK
