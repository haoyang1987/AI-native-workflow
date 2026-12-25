#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import os, json, uuid, urllib.request, urllib.error
from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo

CHAT = "oc_760b3871f16e21e7dd67592a5ebfa99c"
B = "https://open.feishu.cn/open-apis"
OUT = Path("/workspace/tasks/SLG_INTEL/push_20261222/feishu_send.json")
DAILY = "https://adclaw.funplus.com.cn/creativeplus/html_report/5ed8cb11-f150-49c8-9699-4ba3f471dcd2/v1.html"
LIB = "https://adclaw.funplus.com.cn/creativeplus/html_report/96329208-b516-4445-82cb-d0f5285c2b0e/v20.html"
DAILY_BODY = Path("/workspace/tasks/SLG_INTEL/push_20261222/card_body_daily.md").read_text(encoding="utf-8")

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
        "header": {"title": {"tag": "plain_text", "content": "SLG 灵感日报 12-22"}, "template": "blue"},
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
        "library_published": False,
        "library_fail_reason": "report update 96329208 --if-version 20 blocked by auto-review; approval card expired unanswered; online remains v20 / v8.3.25",
        "md_sha256": "23a1c8d34010728884433fbc9aa3ba2ced6ef5b3a0fd62519148d00839758c0e",
        "html_sha256": "913b2762f197d899d15fd56b91e2a61014f4eded22e14fd62e60b2c435931bad",
        "pushed_at": now,
    }
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(out, ensure_ascii=False, indent=2))
