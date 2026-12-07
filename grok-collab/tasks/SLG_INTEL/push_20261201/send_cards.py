#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import os, json, uuid, urllib.request
from pathlib import Path

CHAT = "oc_760b3871f16e21e7dd67592a5ebfa99c"
B = "https://open.feishu.cn/open-apis"
OUT = Path("/workspace/tasks/SLG_INTEL/push_20261201/feishu_send.json")
DAILY = "https://adclaw.funplus.com.cn/creativeplus/html_report/6ada0761-d6dd-47ff-a1c5-f06f790ca228/v1.html"
LIB = "https://adclaw.funplus.com.cn/creativeplus/html_report/96329208-b516-4445-82cb-d0f5285c2b0e/v3.html"
DAILY_BODY = Path("/workspace/tasks/SLG_INTEL/push_20261201/card_body_daily.md").read_text(encoding="utf-8")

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
    tok = token()
    daily_id = send_card(tok, "SLG 灵感日报 12-01", DAILY_BODY, [
        {"text": "打开完整报告", "url": DAILY},
        {"text": "打开创意库", "url": LIB},
    ])
    out = {
        "daily_message_id": daily_id,
        "daily_url": DAILY,
        "library_url": LIB,
        "daily_id": "6ada0761-d6dd-47ff-a1c5-f06f790ca228",
        "daily_version": 1,
        "upload_failed": False,
        "library_published": True,
        "library_id": "96329208-b516-4445-82cb-d0f5285c2b0e",
        "library_version": 3,
        "library_content_version": "v8.3.8",
        "md_sha256": "91b62b98f83a63d8d6b066a2921e1a8c870a14a2e3d7ae037b2c33ad466a6bdd",
        "html_sha256": "a0f399f396668b2ff3e42082d02d5622bb23a632626512e8e6cd96fd3387948d",
        "library_local_sha256": "55a09c87aad3fd76dd470bd717ed9ed8cd2b2138a20de48e74281ea13db798a8",
        "library_local_bytes": 1240926,
        "library_deployed_sha256": "b22309aba8ca26a342cea561464312852b5a0153838fe8f237480860956e84e0",
        "library_deployed_bytes": 1241178,
        "library_sha_equal": False,
        "library_fffd": 126,
        "pushed_at": "2026-12-01 09:25 Asia/Shanghai",
    }
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(out, ensure_ascii=False, indent=2))
