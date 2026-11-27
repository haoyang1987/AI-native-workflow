#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import os, json, uuid, urllib.request
from pathlib import Path

CHAT = "oc_760b3871f16e21e7dd67592a5ebfa99c"
B = "https://open.feishu.cn/open-apis"
OUT = Path("/workspace/tasks/SLG_INTEL/push_20261126/feishu_send.json")
DAILY = "https://adclaw.funplus.com.cn/creativeplus/html_report/df3e8c01-b6d1-4680-8c9a-18deccd40c5c/v1.html"
LIB = "https://adclaw.funplus.com.cn/creativeplus/html_report/7cb15bca-102d-4bb7-9bac-bd558eceaf01/v1.html"
TITLE = "SLG 灵感日报 11-26"
BODY = Path("/workspace/tasks/SLG_INTEL/push_20261126/card_body.md").read_text(encoding="utf-8")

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
        "daily_id": "df3e8c01-b6d1-4680-8c9a-18deccd40c5c",
        "daily_version": 1,
        "upload_failed": False,
        "library_published": False,
        "library_fail_reason": "adclaw-cli report update --if-version 1 返回 REQUEST_TIMEOUT。随后官方 list 仍为 version 1 / v8.3.4 / v1.html（updated_at 仍 2026-11-25 11:09:43.111 +08）。OSS 出现 /v2.html（Last-Modified 2026-11-26 09:22:22 +08，1169931 字节，sha256 f4c7f9530c866d981fd1b2f21f22ff6d7e510cee227d9803d5b06650db4003a3），含今日 7 条，但与源 SHA 不一致（39 处汉字被替换成各 3 个 U+FFFD，共 117 个），官方版本指针未切过去。未再试、未改用其他 --if-version、未新建报告。",
        "md_sha256": "846a33119cedf2d977c9512a9861815fd5e6cbf7ee5e9e043aadf7713d814956",
        "html_sha256": "e82bbf24f4af09b89163a443c2405b7438b75067d1cc1a3591dbf198d2ae47f8",
        "library_local_version": "v8.3.5",
        "library_local_sha256": "126cb1a8864a03c986e1217aff9759b3b732071eda6102fab249975b546a77ee",
        "library_local_bytes": 1169697,
        "library_v2_url": "https://adclaw.funplus.com.cn/creativeplus/html_report/7cb15bca-102d-4bb7-9bac-bd558eceaf01/v2.html",
        "library_v2_sha256": "f4c7f9530c866d981fd1b2f21f22ff6d7e510cee227d9803d5b06650db4003a3",
        "library_v2_bytes": 1169931,
        "library_v2_fffd": 117,
    }
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(out, ensure_ascii=False, indent=2))
