#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import os, json, uuid, urllib.request
from pathlib import Path

CHAT = "oc_760b3871f16e21e7dd67592a5ebfa99c"
B = "https://open.feishu.cn/open-apis"
OUT = Path("/workspace/tasks/SLG_INTEL/push_20261130/feishu_send.json")
DAILY = "https://adclaw.funplus.com.cn/creativeplus/html_report/37f5ac69-5eab-4926-a37d-9aa509d195a5/v1.html"
WEEKLY = "https://adclaw.funplus.com.cn/creativeplus/html_report/916f5abf-c5e8-40f6-acbf-3bc8ac0d7345/v1.html"
LIB = "https://adclaw.funplus.com.cn/creativeplus/html_report/96329208-b516-4445-82cb-d0f5285c2b0e/v2.html"
DAILY_BODY = Path("/workspace/tasks/SLG_INTEL/push_20261130/card_body_daily.md").read_text(encoding="utf-8")
WEEKLY_BODY = Path("/workspace/tasks/SLG_INTEL/push_20261130/card_body_weekly.md").read_text(encoding="utf-8")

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
    daily_id = send_card(tok, "SLG 灵感日报 11-30", DAILY_BODY, [
        {"text": "打开完整报告", "url": DAILY},
        {"text": "打开创意库", "url": LIB},
    ])
    weekly_id = send_card(tok, "SLG 市场周报 11-30", WEEKLY_BODY, [
        {"text": "打开完整报告", "url": WEEKLY},
    ])
    out = {
        "daily_message_id": daily_id,
        "weekly_message_id": weekly_id,
        "daily_url": DAILY,
        "weekly_url": WEEKLY,
        "library_url": LIB,
        "daily_id": "37f5ac69-5eab-4926-a37d-9aa509d195a5",
        "daily_version": 1,
        "weekly_id": "916f5abf-c5e8-40f6-acbf-3bc8ac0d7345",
        "weekly_version": 1,
        "upload_failed": False,
        "library_published": True,
        "library_id": "96329208-b516-4445-82cb-d0f5285c2b0e",
        "library_version": 2,
        "library_content_version": "v8.3.7",
        "md_sha256": "63836033440e58ba0997f2faeeda3e73bf7c7b86b974a95fffbec83d9bcd38d5",
        "html_sha256": "c69c1295574187df9b26475a52f2c73c33fea979b7fb12a8755c95e58501e958",
        "weekly_md_sha256": "200d7db164f55ce1786e9598eea5cb6599f2b9ae79f565e316f066a88aacc967",
        "weekly_html_sha256": "f153e354d2f955532a0889041b9229fab96b1cecdf83756d9bba147430d8e585",
        "library_local_sha256": "17d3c2dee85dccaddb632c64436b21850cbe9eab1ad6682e83c0add0e3bd4b6d",
        "library_local_bytes": 1222708,
        "library_deployed_sha256": "a79e8ffdfd6414cd241e39f62b0503e1aee97f3f291a98a4aaf8d14e0a1200c4",
        "library_deployed_bytes": 1222852,
        "library_sha_equal": False,
        "library_fffd": 72,
        "pushed_at": "2026-11-30 Asia/Shanghai",
    }
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(out, ensure_ascii=False, indent=2))
