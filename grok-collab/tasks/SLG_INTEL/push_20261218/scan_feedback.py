#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import os, json, re, urllib.request, urllib.error, urllib.parse
from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo

CHAT = "oc_760b3871f16e21e7dd67592a5ebfa99c"
B = "https://open.feishu.cn/open-apis"
OUT = Path("/workspace/tasks/SLG_INTEL/push_20261218/feishu_feedback_scan.json")
START = datetime(2026, 12, 17, 9, 22, tzinfo=ZoneInfo("Asia/Shanghai"))
HIT_RE = re.compile(r"(做|不做|改)")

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

def preview_text(item):
    body = item.get("body") or {}
    content = body.get("content") or ""
    msg_type = item.get("msg_type") or ""
    try:
        parsed = json.loads(content) if content else {}
    except Exception:
        parsed = {"raw": content[:500]}
    text = json.dumps(parsed, ensure_ascii=False)
    return msg_type, text

def sender_info(item):
    s = item.get("sender") or {}
    return s.get("id") or "", s.get("sender_type") or s.get("id_type") or ""

if __name__ == "__main__":
    tok = token()
    start_ts = int(START.timestamp())
    items = []
    page_token = None
    tried = []
    has_more = True
    while has_more:
        q = {
            "container_id_type": "chat",
            "container_id": CHAT,
            "start_time": str(start_ts),
            "page_size": 50,
            "sort_type": "ByCreateTimeAsc",
        }
        if page_token:
            q["page_token"] = page_token
        path = "/im/v1/messages?" + urllib.parse.urlencode(q)
        r = req("GET", path, token=tok)
        tried.append({"code": r.get("code"), "msg": r.get("msg")})
        if r.get("code") != 0:
            break
        data = r.get("data") or {}
        items.extend(data.get("items") or [])
        has_more = bool(data.get("has_more"))
        page_token = data.get("page_token")
        if not page_token:
            has_more = False
    hits = []
    previews = []
    for it in items:
        mid = it.get("message_id")
        msg_type, text = preview_text(it)
        sid, stype = sender_info(it)
        # only treat human replies, not our own app cards, as decision feedback
        hit = bool(HIT_RE.search(text)) and stype in ("user", "human")
        previews.append({
            "message_id": mid,
            "msg_type": msg_type,
            "sender": sid,
            "sender_type": stype,
            "create_time": it.get("create_time"),
            "hit": hit,
            "text": text[:1500],
        })
        if hit:
            hits.append(previews[-1])
    out = {
        "start_time": start_ts,
        "start_iso": START.strftime("%Y-%m-%d %H:%M:%S %Z"),
        "count": len(items),
        "has_more": has_more,
        "code": tried[-1]["code"] if tried else None,
        "msg": tried[-1]["msg"] if tried else None,
        "tried": tried,
        "message_ids": [it.get("message_id") for it in items],
        "hits": hits,
        "previews": previews,
    }
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({
        "count": out["count"],
        "code": out["code"],
        "msg": out["msg"],
        "hits": len(hits),
        "hit_summaries": [{"id": h["message_id"], "sender_type": h["sender_type"], "text": h["text"][:200]} for h in hits],
        "non_app": [p for p in previews if p["sender_type"] != "app"][:10],
    }, ensure_ascii=False, indent=2))
