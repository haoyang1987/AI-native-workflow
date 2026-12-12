#!/usr/bin/env bash
set +x
set -euo pipefail
cd "$(dirname "$0")/.."

: "${CLOUDFLARE_API_TOKEN:?需要现有 Cloudflare API 令牌}"
export CLOUDFLARE_ACCOUNT_ID="338929e0ba2670d38e2584731e156a63"
DOMAIN=topics.haoyang-lab.org
WR="${WR:-wrangler}"

# 只读核对现有登录保护。取不到配置时，此处退出，域名和当前版本都不会被改动。
bindings="$(python3 scripts/access_preflight.py)"
IFS=$'\t' read -r team_domain audience owner_email <<< "$bindings"
"$WR" deploy --config wrangler.jsonc \
  --var "CF_ACCESS_TEAM_DOMAIN:$team_domain" \
  --var "CF_ACCESS_AUD:$audience" \
  --var "CF_ACCESS_EMAIL:$owner_email"

# 保持现有绑定，即使验收失败也不发起第二次部署。仅检查状态和目的地，不输出响应头。
redirect="$(curl -q -sS --max-time 20 --output /dev/null \
  --write-out '%{http_code} %{redirect_url}' "https://$DOMAIN/")"
case "$redirect" in
  "302 https://$team_domain/cdn-cgi/access/login/"*) echo "匿名请求已跳转至现有 Access 登录页。" ;;
  *) echo "匿名登录跳转核验失败，请核对当前部署与 Access。域名绑定已保留。" >&2; exit 1 ;;
esac
