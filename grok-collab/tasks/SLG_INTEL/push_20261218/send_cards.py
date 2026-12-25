#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import os, json, uuid, urllib.request, urllib.error
from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo

CHAT = "oc_760b3871f16e21e7dd67592a5ebfa99c"
B = "https://open.feishu.cn/open-apis"
OUT = Path("/workspace/tasks/SLG_INTEL/push_20261218/feishu_send.json")
DAILY = "https://adclaw.funplus.com.cn/creativeplus/html_report/81beb39c-2d10-4553-b26a-d6242f34e98a/v1.html"
LIB = "https://adclaw.funplus.com.cn/creativeplus/html_report/96329208-b516-4445-82cb-d0f5285c2b0e/v18.html"
DAILY_BODY = Path("/workspace/tasks/SLG_INTEL/push_20261218/card_body_daily.md").read_text(encoding="utf-8")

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
    daily_id = send_card(tok, "SLG 灵感日报 12-18", DAILY_BODY, [
        {"text": "打开完整报告", "url": DAILY},
        {"text": "打开创意库", "url": LIB},
    ])
    out = {
        "daily_message_id": daily_id,
        "daily_url": DAILY,
        "library_url": LIB,
        "daily_id": "81beb39c-2d10-4553-b26a-d6242f34e98a",
        "daily_version": 1,
        "upload_failed": False,
        "library_published": True,
        "library_id": "96329208-b516-4445-82cb-d0f5285c2b0e",
        "library_version": 18,
        "library_content_version": "v8.3.23",
        "md_sha256": "408fe67cf8e44d007f5620705aad2dd8fd01def8a15604b47644ba739e2ad9f6",
        "html_sha256": "b598cfe614c78898b538e363009d86ed1a6385d08db55a205c24528f5f523623",
        "library_local_sha256": "a18d8e691e34cb7588a13ef722e62c7bf70801df9932c6d74db8fffa7a00a4fa",
        "library_local_bytes": 1774170,
        "library_deployed_sha256": "a18d8e691e34cb7588a13ef722e62c7bf70801df9932c6d74db8fffa7a00a4fa",
        "library_deployed_bytes": 1774170,
        "library_sha_equal": True,
        "library_fffd": 0,
        "library_visible_daily": "146/146",
        "pushed_at": now,
        "feedback_scan": "无回流（自 12-17 09:22 起飞书私聊 6 条均为应用消息，无浩洋用户消息）",
        "attachments": "无（日报上传成功，部署副本 SHA 与 box 一致；未附 HTML；未发 md/PDF）",
    }
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(out, ensure_ascii=False, indent=2))
