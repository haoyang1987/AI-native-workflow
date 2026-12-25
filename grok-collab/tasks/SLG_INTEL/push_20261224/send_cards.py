#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import os, json, uuid, urllib.request, urllib.error
from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo

CHAT = "oc_760b3871f16e21e7dd67592a5ebfa99c"
B = "https://open.feishu.cn/open-apis"
OUT = Path("/workspace/tasks/SLG_INTEL/push_20261224/feishu_send.json")
DAILY = "https://adclaw.funplus.com.cn/creativeplus/html_report/3682cdcf-1a95-46b1-aa6e-8748376c3dcb/v1.html"
LIB = "https://adclaw.funplus.com.cn/creativeplus/html_report/96329208-b516-4445-82cb-d0f5285c2b0e/v22.html"
DAILY_BODY = Path("/workspace/tasks/SLG_INTEL/push_20261224/card_body_daily.md").read_text(encoding="utf-8")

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
        raise SystemExit("token failed")
    return r["tenant_access_token"]

if __name__ == "__main__":
    if OUT.exists():
        raise SystemExit("REFUSE: feishu_send.json already exists")
    tok = token()
    elements = [
        {"tag": "markdown", "content": DAILY_BODY},
        {"tag": "button", "text": {"tag": "plain_text", "content": "打开完整报告"}, "type": "primary", "behaviors": [{"type": "open_url", "default_url": DAILY}]},
        {"tag": "button", "text": {"tag": "plain_text", "content": "打开创意库"}, "type": "default", "behaviors": [{"type": "open_url", "default_url": LIB}]},
    ]
    card = {
        "schema": "2.0",
        "header": {"title": {"tag": "plain_text", "content": "SLG 灵感日报 12-24"}, "template": "blue"},
        "body": {"elements": elements},
    }
    r = req("POST", "/im/v1/messages?receive_id_type=chat_id", {
        "receive_id": CHAT,
        "msg_type": "interactive",
        "content": json.dumps(card, ensure_ascii=False),
        "uuid": str(uuid.uuid4()),
    }, token=tok)
    print("card", r.get("code"), r.get("msg"), (r.get("data") or {}).get("message_id"))
    if r.get("code") != 0:
        print(json.dumps({k: r.get(k) for k in ("code", "msg")}, ensure_ascii=False))
        raise SystemExit(1)
    now = datetime.now(ZoneInfo("Asia/Shanghai")).strftime("%Y-%m-%d %H:%M Asia/Shanghai")
    out = {
        "daily_message_id": (r.get("data") or {}).get("message_id"),
        "daily_url": DAILY,
        "library_url": LIB,
        "library_published": True,
        "library_version": 22,
        "library_local_version": "v8.3.28",
        "md_sha256": "c78ed57f9933662efb9134d132b4fdeb37cc090c06b9eda4b8aa34a259042e5a",
        "html_sha256": "50dc8e4fd3bc6aefc8b9374a277e5a27cc29233ad2f454184bbc9c93f27675f9",
        "pushed_at": now,
    }
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(out, ensure_ascii=False, indent=2))
