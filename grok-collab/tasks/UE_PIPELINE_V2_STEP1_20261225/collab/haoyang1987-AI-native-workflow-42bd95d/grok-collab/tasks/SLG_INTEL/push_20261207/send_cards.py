#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import os, json, uuid, urllib.request, urllib.error
from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo

CHAT = "oc_760b3871f16e21e7dd67592a5ebfa99c"
B = "https://open.feishu.cn/open-apis"
OUT = Path("/workspace/tasks/SLG_INTEL/push_20261207/feishu_send.json")
DAILY = "https://adclaw.funplus.com.cn/creativeplus/html_report/95e9470b-f33b-4db4-a51d-91fea609906f/v1.html"
WEEKLY = "https://adclaw.funplus.com.cn/creativeplus/html_report/c5981f76-1902-41ac-94fc-71c5f08a15b8/v1.html"
LIB = "https://adclaw.funplus.com.cn/creativeplus/html_report/96329208-b516-4445-82cb-d0f5285c2b0e/v8.html"
DAILY_BODY = Path("/workspace/tasks/SLG_INTEL/push_20261207/card_body_daily.md").read_text(encoding="utf-8")
WEEKLY_BODY = Path("/workspace/tasks/SLG_INTEL/push_20261207/card_body_weekly.md").read_text(encoding="utf-8")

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
    daily_id = send_card(tok, "SLG 灵感日报 12-07", DAILY_BODY, [
        {"text": "打开完整报告", "url": DAILY},
        {"text": "打开创意库", "url": LIB},
    ])
    weekly_id = send_card(tok, "SLG 市场周报 12-07", WEEKLY_BODY, [
        {"text": "打开完整报告", "url": WEEKLY},
    ])
    out = {
        "daily_message_id": daily_id,
        "weekly_message_id": weekly_id,
        "daily_url": DAILY,
        "weekly_url": WEEKLY,
        "library_url": LIB,
        "daily_id": "95e9470b-f33b-4db4-a51d-91fea609906f",
        "daily_version": 1,
        "weekly_id": "c5981f76-1902-41ac-94fc-71c5f08a15b8",
        "weekly_version": 1,
        "upload_failed": False,
        "library_published": True,
        "library_id": "96329208-b516-4445-82cb-d0f5285c2b0e",
        "library_version": 8,
        "library_content_version": "v8.3.13",
        "md_sha256": "6b9e785c777f1ee03462b47777552d93a90ac0f402c10ff5ec6f3fc6c3dc2c70",
        "html_sha256": "58f135b09f9fca12de0b863d76a62456c0921c87a61ab7153ae7cf701a330a6d",
        "weekly_md_sha256": "d59738a1e7ad424bf06342ae6afc91bc2dd14df16f31416f437a26750af3c148",
        "weekly_html_sha256": "0afd136d7fcc2881c9de92747115be7c659c41900615792ba5b0509a9d355605",
        "library_local_sha256": "99502ada18d6478d2300f263f144f49f28d306eaf69509b5eb7b6dc703dc4bec",
        "library_local_bytes": 1443884,
        "library_deployed_sha256": "ce3d340e371f40496a18f10263c951307aa0773a1d46905666cb9fdde279168e",
        "library_deployed_bytes": 1444010,
        "library_sha_equal": False,
        "library_fffd": 63,
        "library_visible_daily": "99/99",
        "pushed_at": now,
    }
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(out, ensure_ascii=False, indent=2))
