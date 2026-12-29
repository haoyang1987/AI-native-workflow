#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"
export CLOUDFLARE_ACCOUNT_ID="${CLOUDFLARE_ACCOUNT_ID:-338929e0ba2670d38e2584731e156a63}"
export WRANGLER_CACHE_DIR="${WRANGLER_CACHE_DIR:-/tmp/wrangler-cache}"
mkdir -p "$WRANGLER_CACHE_DIR"
WR="${WR:-/workspace/side-tools/eng-echo/echo-type-cf/node_modules/.bin/wrangler}"
DOMAIN="${DOMAIN:-topics.haoyang-lab.org}"
DB_NAME="side-topics-db"
EMAIL="${ACCESS_EMAIL:-zhaohaoyang1987@gmail.com}"

echo "== create D1 if missing =="
if ! $WR d1 list 2>/dev/null | grep -q "$DB_NAME"; then
  $WR d1 create "$DB_NAME"
fi
DB_ID=$($WR d1 list --json | python3 -c 'import sys,json; rows=json.load(sys.stdin);
print(next(r["uuid"] for r in rows if r.get("name")==sys.argv[1]))' "$DB_NAME")
echo "DB_ID=$DB_ID"
python3 - <<PY
from pathlib import Path
p=Path("wrangler.jsonc")
t=p.read_text()
import re
t=re.sub(r'"database_id"\s*:\s*"[^"]*"', f'"database_id": "$DB_ID"', t)
if '"routes"' not in t:
    t=t.rstrip().rstrip('}').rstrip()+''',\n  "routes": [ { "pattern": "$DOMAIN", "custom_domain": true } ]\n}\n'''
    t=t.replace('$DOMAIN', '''$DOMAIN''')
p.write_text(t)
print(p.read_text())
PY

echo "== apply schema remote =="
$WR d1 execute "$DB_NAME" --remote --file=./schema.sql

echo "== deploy worker =="
$WR deploy

echo "== Access app (API) =="
TOKEN="FAKESECRET_u1v2w3x4y5z6a7b8c9d0"
ACCT="$CLOUDFLARE_ACCOUNT_ID"
# create app
APP=$(curl -sS -X POST -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" \
  "https://api.cloudflare.com/client/v4/accounts/$ACCT/access/apps" \
  -d "{\"name\":\"side-topics\",\"domain\":\"$DOMAIN\",\"type\":\"self_hosted\",\"session_duration\":\"720h\",\"auto_redirect_to_identity\":false,\"app_launcher_visible\":false}")
echo "$APP" | python3 -m json.tool | head -40
APP_ID=$(echo "$APP" | python3 -c 'import sys,json;d=json.load(sys.stdin);print((d.get("result") or {}).get("id") or "")')
if [[ -z "$APP_ID" ]]; then
  echo "Access app create failed; unbind custom domain to avoid public exposure"
  # strip routes and redeploy
  python3 - <<'PY'
from pathlib import Path
import re
p=Path("wrangler.jsonc")
t=p.read_text()
t=re.sub(r',?\s*"routes"\s*:\s*\[[^\]]*\]', '', t)
p.write_text(t)
PY
  $WR deploy
  exit 2
fi
# policy allow email
POL=$(curl -sS -X PUT -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" \
  "https://api.cloudflare.com/client/v4/accounts/$ACCT/access/apps/$APP_ID" \
  -d "{\"name\":\"side-topics\",\"domain\":\"$DOMAIN\",\"type\":\"self_hosted\",\"session_duration\":\"720h\",\"policies\":[{\"name\":\"allow-owner\",\"decision\":\"allow\",\"include\":[{\"email\":{\"email\":\"$EMAIL\"}}]}]}")
echo "$POL" | python3 -c 'import sys,json;d=json.load(sys.stdin);print(d.get("success"), d.get("errors"))'

echo "== anonymous check =="
curl -sS -D- -o /dev/null "https://$DOMAIN/" | head -20
echo DONE
