#!/usr/bin/env python3
"""One-shot: write FEISHU_OWNER_OPEN_ID + Feishu DM smoke + webhook dry_run.
Never print secret values. Does not enable dispatch rules or live send skeleton."""
from __future__ import annotations
import json, os, stat, sys, time, uuid, urllib.error, urllib.request
from pathlib import Path

ENV_PATH = Path.home() / ".dispatcher.env"
OPEN_ID = "ou_8145d79426096fdcc0e374b4f5c33ac5"
CHAT_ID = "oc_760b3871f16e21e7dd67592a5ebfa99c"
FEISHU_BASE = "https://open.feishu.cn/open-apis"
OUT = Path.home() / "aal-dispatch" / "evidence_r5"
OUT.mkdir(parents=True, exist_ok=True)
TS = time.strftime("%Y-%m-%dT%H:%M:%S%z")


def load_env(path: Path) -> dict[str, str]:
    vals: dict[str, str] = {}
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        vals[k.strip()] = v.strip()
    return vals


def write_openid(path: Path, open_id: str) -> dict:
    before = load_env(path)
    other_keys = ["FEISHU_APP_ID", "FEISHU_APP_SECRET", "JARVIS_WEBHOOK_URL", "JARVIS_WEBHOOK_KEY"]
    order = other_keys + ["FEISHU_OWNER_OPEN_ID"]
    extras = [k for k in before if k not in order]
    lines = []
    for k in order:
        if k == "FEISHU_OWNER_OPEN_ID":
            lines.append(f"{k}={open_id}")
        else:
            lines.append(f"{k}={before.get(k, '')}")
    for k in extras:
        lines.append(f"{k}={before[k]}")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    os.chmod(path, 0o600)
    after = load_env(path)
    mode = stat.S_IMODE(path.stat().st_mode)
    return {
        "openid_match": after.get("FEISHU_OWNER_OPEN_ID") == open_id,
        "openid_len": len(after.get("FEISHU_OWNER_OPEN_ID") or ""),
        "mode_600": mode == 0o600,
        "other_keys_still_nonempty": all((after.get(k) or "") != "" for k in other_keys),
        "other_values_unchanged": all(before.get(k) == after.get(k) for k in other_keys),
        "mode_oct": oct(mode),
    }


def http_json(method: str, url: str, body=None, headers=None, timeout=30):
    h = {"Content-Type": "application/json; charset=utf-8"}
    if headers:
        h.update(headers)
    data = None if body is None else json.dumps(body, ensure_ascii=False).encode("utf-8")
    req = urllib.request.Request(url, data=data, headers=h, method=method)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw = resp.read()
            code = resp.getcode()
            try:
                parsed = json.loads(raw.decode("utf-8") or "{}")
            except Exception:
                parsed = {"_raw_len": len(raw)}
            return code, parsed, None
    except urllib.error.HTTPError as e:
        raw = e.read() or b"{}"
        try:
            parsed = json.loads(raw.decode("utf-8") or "{}")
        except Exception:
            parsed = {"_raw_len": len(raw)}
        return e.code, parsed, str(e)
    except Exception as e:
        return 0, {}, str(e)


def main() -> int:
    report = {"ts": TS, "stage": "autoloop_openid_feishu_webhook_smoke", "steps": {}}

    w = write_openid(ENV_PATH, OPEN_ID)
    report["steps"]["write_openid"] = w
    env = load_env(ENV_PATH)

    app_id = env.get("FEISHU_APP_ID") or ""
    app_secret = <REDACTED>"FEISHU_APP_SECRET") or ""
    code, tok, err = http_json(
        "POST",
        FEISHU_BASE + "/auth/v3/tenant_access_token/internal",
        {"app_id": app_id, "app_secret": <REDACTED>,
    )
    token_ok = bool(tok.get("tenant_access_token")) and code == 200
    report["steps"]["feishu_token"] = {
        "http_code": code,
        "ok": token_ok,
        "feishu_code": tok.get("code"),
        "feishu_msg": tok.get("msg"),
        "error": err,
    }
    message_id = None
    feishu_send = {"skipped": True}
    if token_ok:
        token = tok["tenant_access_token"]
        text = (
            "【联调测试】autoloop_install open_id 写入后冒烟\n"
            "本条仅验证飞书私聊可达，不触发任何任务/派单/审批。\n"
            f"ts={TS} open_id_set=true"
        )
        payload = {
            "receive_id": CHAT_ID,
            "msg_type": "text",
            "content": json.dumps({"text": text}, ensure_ascii=False),
            "uuid": str(uuid.uuid4()),
        }
        sc, sr, serr = http_json(
            "POST",
            FEISHU_BASE + "/im/v1/messages?receive_id_type=chat_id",
            payload,
            headers={"Authorization": "Bearer " + token},
        )
        message_id = (sr.get("data") or {}).get("message_id")
        feishu_send = {
            "skipped": False,
            "http_code": sc,
            "feishu_code": sr.get("code"),
            "feishu_msg": sr.get("msg"),
            "message_id": message_id,
            "error": serr,
            "receive_id_type": "chat_id",
            "receive_id_prefix": CHAT_ID[:3],
        }
    report["steps"]["feishu_dm"] = feishu_send

    wh_url = env.get("JARVIS_WEBHOOK_URL") or ""
    wh_key = env.get("JARVIS_WEBHOOK_KEY") or ""
    body = {
        "task": "AUTOLOOP_INSTALL_SMOKE",
        "raw_path": "/home/haoyang/aal-dispatch/evidence_r5/dry_run_only.marker",
        "summary": "【联调测试】dry_run 无任务执行",
        "dry_run": True,
        "test": True,
        "no_dispatch": True,
        "no_approval": True,
        "note": "openid+feishu+webhook smoke only; ignore for task execution",
        "ts": TS,
        "feishu_message_id": message_id,
    }
    Path(body["raw_path"]).write_text("dry_run_only\n", encoding="utf-8")
    wc, wr, werr = http_json(
        "POST",
        wh_url,
        body,
        headers={"Authorization": "Bearer " + wh_key},
        timeout=45,
    )
    safe_wr = {k: wr.get(k) for k in ("success", "runUuid", "error", "code", "message") if k in wr}
    if not safe_wr and isinstance(wr, dict):
        safe_wr = {
            k: wr[k]
            for k in list(wr.keys())[:6]
            if k.lower() not in ("key", "token", "authorization")
        }
    report["steps"]["webhook_dry_run"] = {
        "http_code": wc,
        "ok_2xx": 200 <= int(wc or 0) < 300,
        "response_safe": safe_wr,
        "error": werr,
        "payload_flags": {"dry_run": True, "test": True, "no_dispatch": True},
    }

    rules_path = Path.home() / "aal-dispatch" / "rules.json"
    rules = json.loads(rules_path.read_text(encoding="utf-8"))
    k2 = rules["rules"][0]
    report["steps"]["rules"] = {
        "id": k2.get("id"),
        "enabled": k2.get("enabled"),
        "enabled_false": k2.get("enabled") is False,
    }

    out_path = OUT / "r5_smoke_report.json"
    out_path.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False))
    ok = (
        w.get("openid_match")
        and w.get("mode_600")
        and w.get("other_values_unchanged")
        and token_ok
        and feishu_send.get("feishu_code") == 0
        and bool(message_id)
        and report["steps"]["webhook_dry_run"]["ok_2xx"]
        and report["steps"]["rules"]["enabled_false"]
    )
    return 0 if ok else 2


if __name__ == "__main__":
    raise SystemExit(main())
