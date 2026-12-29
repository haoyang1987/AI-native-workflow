#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import os, json, uuid, urllib.request, urllib.error
from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo

CHAT = "oc_760b3871f16e21e7dd67592a5ebfa99c"
B = "https://open.feishu.cn/open-apis"
OUT = Path("/workspace/tasks/SLG_INTEL/push_20261228/feishu_send.json")
DAILY = "https://adclaw.funplus.com.cn/creativeplus/html_report/dc1f69ab-4e93-41af-bf25-a709fb8e4286/v1.html"
WEEKLY = "https://adclaw.funplus.com.cn/creativeplus/html_report/48fba999-3a30-4911-8a5f-b0bbc66083f4/v1.html"
LIB = "https://adclaw.funplus.com.cn/creativeplus/html_report/96329208-b516-4445-82cb-d0f5285c2b0e/v24.html"
DAILY_BODY = Path("/workspace/tasks/SLG_INTEL/push_20261228/card_body_daily.md").read_text(encoding="utf-8")
WEEKLY_BODY = Path("/workspace/tasks/SLG_INTEL/push_20261228/card_body_weekly.md").read_text(encoding="utf-8")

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
    partial = OUT.with_name("feishu_send.partial.json")
    if partial.exists():
        raise SystemExit("REFUSE: partial send record exists")
    tok = token()
    now = datetime.now(ZoneInfo("Asia/Shanghai")).strftime("%Y-%m-%d %H:%M Asia/Shanghai")
    daily_id = send_card(tok, "SLG 灵感日报 12-28", DAILY_BODY, [
        {"text": "打开完整报告", "url": DAILY},
        {"text": "打开创意库", "url": LIB},
    ])
    partial.write_text(json.dumps({"daily_message_id": daily_id}, ensure_ascii=False) + "\n", encoding="utf-8")
    weekly_id = send_card(tok, "SLG 市场周报 12-28", WEEKLY_BODY, [
        {"text": "打开完整报告", "url": WEEKLY},
    ])
    out = {
        "daily_message_id": daily_id,
        "weekly_message_id": weekly_id,
        "daily_url": DAILY,
        "weekly_url": WEEKLY,
        "library_url": LIB,
        "daily_id": "dc1f69ab-4e93-41af-bf25-a709fb8e4286",
        "daily_version": 1,
        "weekly_id": "48fba999-3a30-4911-8a5f-b0bbc66083f4",
        "weekly_version": 1,
        "upload_failed": False,
        "library_published": True,
        "library_id": "96329208-b516-4445-82cb-d0f5285c2b0e",
        "library_version": 24,
        "library_content_version": "v8.3.31",
        "md_sha256": "cce8d1f246746ab64579b0a00f371bb56db230b7b788ee362f873efaa9ac30d6",
        "html_sha256": "f574c134cdd6321314f03ae4284027291592624ab05c7152ee67f888bf5aa8fc",
        "weekly_md_sha256": "3986f5fca0b06624b6257855d063f6cbd9250018637f7268de4aeb80fbbc5578",
        "weekly_html_sha256": "08ec959de54788c13e2326b0e6dd531efeccdb9e685f1c44aadacaaf84abb05b",
        "library_local_sha256": "ff41baae5b663e7397bbdd40633cc10dc852d3e63527b13a4a6e35834e464203",
        "library_local_bytes": 2145975,
        "library_deployed_sha256": "ff41baae5b663e7397bbdd40633cc10dc852d3e63527b13a4a6e35834e464203",
        "library_deployed_bytes": 2145975,
        "library_sha_equal": True,
        "library_fffd": 0,
        "library_visible_daily": "183/183",
        "pushed_at": now,
    }
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(out, ensure_ascii=False, indent=2))
