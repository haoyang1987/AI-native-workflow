"""Read the existing side-topics Access app, account organization and attached policies."""
import json
import os
import re
import sys
from contextlib import closing
from http.client import HTTPException, HTTPSConnection

DOMAIN = "topics.haoyang-lab.org"
# Existing production Access application recorded in DEPLOY_STATUS.md.
APP_ID = "0976c36f-1e9a-400d-b6c6-8980131da3ee"
OWNER = "zhaohaoyang1987@gmail.com"


class PreflightError(Exception):
    pass


def access_get(path):
    account = os.environ["CLOUDFLARE_ACCOUNT_ID"]
    headers = {"Authorization": "Bearer " + os.environ["CLOUDFLARE_API_TOKEN"]}
    with closing(HTTPSConnection("api.cloudflare.com", timeout=20)) as conn:
        conn.request("GET", f"/client/v4/accounts/{account}/access/{path}", headers=headers)
        response = conn.getresponse()
        if response.status != 200:
            raise PreflightError(f"Access 元数据读取失败（HTTP {response.status}）。")
        payload = json.load(response)
    if payload.get("success") is not True or "result" not in payload:
        raise PreflightError("Access API 未确认成功。")
    return payload


def bound_policies():
    page = 1
    seen = 0
    while True:
        data = access_get(f"apps/{APP_ID}/policies?page={page}&per_page=50")
        rows = data["result"]
        if not isinstance(rows, list):
            raise PreflightError("无法核对已绑定策略。")
        info = data.get("result_info") or {}
        if info.get("page", page) != page:
            raise PreflightError("Access 返回了错误的策略页码。")
        yield from rows
        seen += len(rows)
        if "total_pages" in info or "total_count" in info:
            more = page < info.get("total_pages", page) or seen < info.get("total_count", seen)
        else:
            more = len(rows) >= info.get("per_page", 50)
        if not more:
            break
        if not rows:
            raise PreflightError("Access 策略分页结果不完整。")
        page += 1


def production_bindings():
    app = access_get(f"apps/{APP_ID}")["result"]
    if (app.get("id"), app.get("type"), app.get("domain")) != (APP_ID, "self_hosted", DOMAIN):
        raise PreflightError("Access 应用与个人选题台域名不匹配。")
    audience = app.get("aud") or ""
    team = access_get("organizations")["result"].get("auth_domain") or ""
    if not re.fullmatch(r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.cloudflareaccess\.com", team):
        raise PreflightError("账户未返回有效的 Access 团队域名。")
    if not re.fullmatch(r"[A-Za-z0-9_-]+", audience):
        raise PreflightError("应用未返回有效的 Access audience。")

    owner_email = None
    for policy in bound_policies():
        if policy.get("decision") == "deny":
            continue
        includes = policy.get("include")
        if policy.get("decision") != "allow" or includes != [{"email": {"email": OWNER}}]:
            raise PreflightError("绑定策略未能确认仅向指定个人邮箱授权。")
        owner_email = includes[0]["email"]["email"]
    if owner_email is None:
        raise PreflightError("缺少已绑定的个人邮箱放行策略。")
    return team, audience, owner_email


if __name__ == "__main__":
    try:
        print(*production_bindings(), sep="\t")
    except PreflightError as error:
        sys.exit(f"部署前核对未通过，未发起部署。{error}")
    except (HTTPException, OSError, ValueError, KeyError, TypeError, AttributeError):
        # Do not print Cloudflare response bodies, request headers, or credential values.
        sys.exit("无法读取完整 Access 元数据，未发起部署。")
