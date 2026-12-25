#!/bin/zsh -f
set -eu
cd -- "$(dirname -- "$0")"
exec /usr/local/bin/node './worker.mjs' login
