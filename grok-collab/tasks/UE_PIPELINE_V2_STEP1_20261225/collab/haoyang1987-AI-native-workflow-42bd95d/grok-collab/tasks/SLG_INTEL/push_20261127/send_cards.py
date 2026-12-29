#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import os, json, uuid, urllib.request
from pathlib import Path

CHAT = "oc_760b3871f16e21e7dd67592a5ebfa99c"
B = "https://open.feishu.cn/open-apis"
OUT = Path("/workspace/tasks/SLG_INTEL/push_20261127/feishu_send.json")
DAILY = "https://adclaw.funplus.com.cn/creativeplus/html_report/d87c5c8f-896b-4cd4-ab45-1c86e00d976a/v1.html"
LIB = "https://adclaw.funplus.com.cn/creativeplus/html_report/96329208-b516-4445-82cb-d0f5285c2b0e/v1.html"
TITLE = "SLG 灵感日报 11-27"
BODY = Path("/workspace/tasks/SLG_INTEL/push_20261127/card_body.md").read_text(encoding="utf-8")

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

def send_card(tok):
    elements = [{"tag": "markdown", "content": BODY}]
    for i, b in enumerate([
        {"text": "打开完整报告", "url": DAILY},
        {"text": "打开创意库", "url": LIB},
    ]):
        elements.append({
            "tag": "button",
            "text": {"tag": "plain_text", "content": b["text"]},
            "type": "primary" if i == 0 else "default",
            "behaviors": [{"type": "open_url", "default_url": b["url"]}],
        })
    card = {
        "schema": "2.0",
        "header": {"title": {"tag": "plain_text", "content": TITLE}, "template": "blue"},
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
        print(json.dumps(r, ensure_ascii=False)[:2000])
        raise SystemExit(1)
    return (r.get("data") or {}).get("message_id")

if __name__ == "__main__":
    tok = token()
    card_id = send_card(tok)
    out = {
        "daily_message_id": card_id,
        "daily_url": DAILY,
        "library_url": LIB,
        "daily_id": "d87c5c8f-896b-4cd4-ab45-1c86e00d976a",
        "daily_version": 1,
        "upload_failed": False,
        "library_published": True,
        "library_id": "96329208-b516-4445-82cb-d0f5285c2b0e",
        "library_version": 1,
        "library_content_version": "v8.3.6",
        "md_sha256": "3088aecd6f9afbfb9384bb2f9364110632cd57df6603f36563f1018ab6a897c8",
        "html_sha256": "408ba6dacad857c855589620a8f816039689d0ebcadb01e413946833b629e054",
        "library_sha256": "6f93fce4004b3171a3121fedec639edc07071b6f81972d3ba68037c18fa8955d",
        "library_bytes": 1201728,
        "library_fffd": 0,
        "pushed_at": "2026-11-27 Asia/Shanghai",
    }
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(out, ensure_ascii=False, indent=2))
