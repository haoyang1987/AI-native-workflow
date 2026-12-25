#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import os, json, uuid, urllib.request, urllib.error
from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo

CHAT = "oc_760b3871f16e21e7dd67592a5ebfa99c"
B = "https://open.feishu.cn/open-apis"
OUT = Path("/workspace/tasks/SLG_INTEL/push_20261214/feishu_send.json")
DAILY = "https://adclaw.funplus.com.cn/creativeplus/html_report/a58ae480-bde7-491b-91a0-80ed23bf2e47/v1.html"
WEEKLY = "https://adclaw.funplus.com.cn/creativeplus/html_report/c50540c6-f49a-4e55-800e-32610e5b397b/v1.html"
LIB = "https://adclaw.funplus.com.cn/creativeplus/html_report/96329208-b516-4445-82cb-d0f5285c2b0e/v14.html"
DAILY_BODY = Path("/workspace/tasks/SLG_INTEL/push_20261214/card_body_daily.md").read_text(encoding="utf-8")
WEEKLY_BODY = Path("/workspace/tasks/SLG_INTEL/push_20261214/card_body_weekly.md").read_text(encoding="utf-8")

def req(method, path, data=None, token=<REDACTED>
    h = {"Content-Type": "application/json; charset=utf-8"}
    if token:
        h["Authorization"] = "Bearer " + token
    r = urllib.request.Request(
        B + path,
        data=json.dumps(data, ensure_ascii=False).encode() if data is not None else None,
        headers=h,
        method=method,
    )
    try:
        return json.load(urllib.request.urlopen(r, timeout=60))
    except urllib.error.HTTPError as e:
        return json.loads(e.read() or b"{}")

def token():
    r = req("POST", "/auth/v3/tenant_access_token/internal", {
        "app_id": os.environ["FEISHU_APP_ID"],
        "app_secret": <REDACTED>"FEISHU_APP_SECRET"],
    })
    if "tenant_access_token" not in r:
        raise SystemExit("token failed: " + json.dumps(r, ensure_ascii=False)[:1000])
    return r["tenant_access_token"]

def send_card(tok, title, body, buttons):
    elements = [{"tag": "markdown", "content": body}]
    for i, b in enumerate(buttons):
        elements.append({
            "tag": "button",
            "text": {"tag": "plain_text", "content": b["text"]},
            "type": "primary" if i == 0 else "default",
            "behaviors": [{"type": "open_url", "default_url": b["url"]}],
        })
    card = {
        "schema": "2.0",
        "header": {"title": {"tag": "plain_text", "content": title}, "template": "blue"},
        "body": {"elements": elements},
    }
    r = req("POST", "/im/v1/messages?receive_id_type=chat_id", {
        "receive_id": CHAT,
        "msg_type": "interactive",
        "content": json.dumps(card, ensure_ascii=False),
        "uuid": str(uuid.uuid4()),
    }, token=tok)
    print("card", title, r.get("code"), r.get("msg"), (r.get("data") or {}).get("message_id"))
    if r.get("code") != 0:
        print(json.dumps(r, ensure_ascii=False)[:2000])
        raise SystemExit(1)
    return (r.get("data") or {}).get("message_id")

if __name__ == "__main__":
    if OUT.exists():
        raise SystemExit("REFUSE: feishu_send.json already exists")
    tok = token()
    now = datetime.now(ZoneInfo("Asia/Shanghai")).strftime("%Y-%m-%d %H:%M Asia/Shanghai")
    daily_id = send_card(tok, "SLG 灵感日报 12-14", DAILY_BODY, [
        {"text": "打开完整报告", "url": DAILY},
        {"text": "打开创意库", "url": LIB},
    ])
    weekly_id = send_card(tok, "SLG 市场周报 12-14", WEEKLY_BODY, [
        {"text": "打开完整报告", "url": WEEKLY},
    ])
    out = {
        "daily_message_id": daily_id,
        "weekly_message_id": weekly_id,
        "daily_url": DAILY,
        "weekly_url": WEEKLY,
        "library_url": LIB,
        "daily_id": "a58ae480-bde7-491b-91a0-80ed23bf2e47",
        "daily_version": 1,
        "weekly_id": "c50540c6-f49a-4e55-800e-32610e5b397b",
        "weekly_version": 1,
        "upload_failed": False,
        "library_published": True,
        "library_id": "96329208-b516-4445-82cb-d0f5285c2b0e",
        "library_version": 14,
        "library_content_version": "v8.3.19",
        "md_sha256": "c9ed702bc76f9100f9fbc184e90d83532ae857b04cb3d851487b98633964fe76",
        "html_sha256": "3b683f253e15f1971adf750326a6f2ba6134016315e4dd0b285cf01c2c138718",
        "weekly_md_sha256": "6d885fbcecec1da780a7757e9297f04c206495c53d5a1b136e535c87ddc7a3af",
        "weekly_html_sha256": "ca792b6a74a643df7dcc3afaa3a1014d5df41f818d6e5088fb1c1fde24fce907",
        "library_local_sha256": "a67f440066ad314932962b911038c0677def83e4ebfbd387f770416e8bf8397c",
        "library_local_bytes": 1659696,
        "library_deployed_sha256": "42181dbec450b0290c9b56c4611379770258ab051285b181975036e3f279d866",
        "library_deployed_bytes": 1660020,
        "library_sha_equal": False,
        "library_fffd": 162,
        "library_visible_daily": "120/120",
        "pushed_at": now,
    }
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(out, ensure_ascii=False, indent=2))
