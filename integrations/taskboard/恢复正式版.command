#!/bin/zsh
set -eu
exec '/Applications/Codex Taskboard.app/Contents/MacOS/node' "${0:A:h}/trial-runtime.mjs" rollback
