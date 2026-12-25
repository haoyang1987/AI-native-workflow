#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import os, json, uuid, urllib.request, urllib.error
from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo

CHAT = "oc_760b3871f16e21e7dd67592a5ebfa99c"
B = "https://open.feishu.cn/open-apis"
OUT = Path("/workspace/tasks/SLG_INTEL/push_20261208/feishu_send.json")
DAILY = "https://adclaw.funplus.com.cn/creativeplus/html_report/efccbbd3-083d-4ee8-b0ef-4aa0b0ec0cd5/v1.html"
LIB = "https://adclaw.funplus.com.cn/creativeplus/html_report/96329208-b516-4445-82cb-d0f5285c2b0e/v9.html"
DAILY_BODY = Path("/workspace/tasks/SLG_INTEL/push_20261208/card_body_daily.md").read_text(encoding="utf-8")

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
    daily_id = send_card(tok, "SLG 灵感日报 12-08", DAILY_BODY, [
        {"text": "打开完整报告", "url": DAILY},
        {"text": "打开创意库", "url": LIB},
    ])
    out = {
        "daily_message_id": daily_id,
        "daily_url": DAILY,
        "library_url": LIB,
        "daily_id": "efccbbd3-083d-4ee8-b0ef-4aa0b0ec0cd5",
        "daily_version": 1,
        "upload_failed": False,
        "library_published": True,
        "library_id": "96329208-b516-4445-82cb-d0f5285c2b0e",
        "library_version": 9,
        "library_content_version": "v8.3.14",
        "md_sha256": "e478a59f1439afca3ddbf747abfe9b30ea34642de4b0b03a34171ecc36a0ee18",
        "html_sha256": "6628059bc7f489e58e14a35791903e02ec70296cf722c87659d0910aa98e2eef",
        "library_local_sha256": "3e62fe9e4358739fae995e87812d6b8f9825883b62aa7964e6fa52fefb860798",
        "library_local_bytes": 1465595,
        "library_deployed_sha256": "9e0ade4422813f14cf8dc59a2d3197453034b084ddafcb5c2e3b055da4ac619c",
        "library_deployed_bytes": 1465781,
        "library_sha_equal": False,
        "library_fffd": 93,
        "library_visible_daily": "94/103",
        "pushed_at": now,
    }
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(out, ensure_ascii=False, indent=2))
