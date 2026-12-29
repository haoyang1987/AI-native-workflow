#!/usr/bin/env python3
"""Company total-workbench formal service: static page + SQLite API on :8789."""
from __future__ import annotations

import json
import os
import re
import sqlite3
import traceback
import uuid
from datetime import datetime, timedelta, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any
from urllib.parse import parse_qs, urlparse

ROOT = Path(__file__).resolve().parent
DATA_DIR = ROOT / "data"
DB_PATH = DATA_DIR / "workbench.sqlite"
INDEX_PATH = ROOT / "index.html"
HOST = os.environ.get("TWB_BIND", "10.83.30.27")
PORT = int(os.environ.get("TWB_PORT", "8789"))
TZ_SH = timezone(timedelta(hours=8))
JUDGMENTS = ("理解一致", "不一致", "换方向", "已用过")


def now_iso() -> str:
    return datetime.now(TZ_SH).strftime("%Y-%m-%d %H:%M:%S Asia/Shanghai")


def today_sh() -> str:
    return datetime.now(TZ_SH).strftime("%Y-%m-%d")


def connect() -> sqlite3.Connection:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA journal_mode=WAL")
    conn.execute("PRAGMA foreign_keys=ON")
    return conn


def init_schema(conn: sqlite3.Connection) -> None:
    conn.executescript(
        """
        CREATE TABLE IF NOT EXISTS meta (
          key TEXT PRIMARY KEY,
          value TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS items (
          id TEXT PRIMARY KEY,
          date TEXT NOT NULL,
          title TEXT NOT NULL,
          source TEXT,
          product TEXT,
          company TEXT,
          lane TEXT,
          tags_json TEXT NOT NULL DEFAULT '[]',
          source_key TEXT,
          links_json TEXT NOT NULL DEFAULT '[]',
          summary TEXT,
          detail TEXT,
          why TEXT,
          group_name TEXT,
          origin TEXT,
          time TEXT,
          media TEXT,
          score INTEGER,
          gap TEXT,
          verified INTEGER NOT NULL DEFAULT 1,
          is_test INTEGER NOT NULL DEFAULT 0,
          created_at TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS media (
          id TEXT PRIMARY KEY,
          data_url TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS events (
          id TEXT PRIMARY KEY,
          payload_json TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS runs (
          id TEXT PRIMARY KEY,
          payload_json TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS dates (
          date TEXT PRIMARY KEY
        );
        CREATE TABLE IF NOT EXISTS observations (
          id TEXT PRIMARY KEY,
          item_id TEXT NOT NULL,
          channel TEXT NOT NULL,
          observed_at TEXT NOT NULL,
          note TEXT,
          FOREIGN KEY(item_id) REFERENCES items(id) ON DELETE CASCADE
        );
        CREATE TABLE IF NOT EXISTS feedback (
          item_id TEXT PRIMARY KEY,
          judgment TEXT NOT NULL,
          updated_at TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS audit_log (
          id INTEGER PRIMARY KEY AUTOINCREMENT,
          at TEXT NOT NULL,
          message TEXT NOT NULL
        );
        CREATE INDEX IF NOT EXISTS idx_obs_item_time ON observations(item_id, observed_at);
        CREATE INDEX IF NOT EXISTS idx_items_date ON items(date);
        """
    )
    conn.commit()


def row_to_item(row: sqlite3.Row) -> dict[str, Any]:
    tags = json.loads(row["tags_json"] or "[]")
    links = json.loads(row["links_json"] or "[]")
    return {
        "id": row["id"],
        "date": row["date"],
        "title": row["title"],
        "source": row["source"] or "",
        "product": row["product"] or "",
        "company": row["company"] or "",
        "lane": row["lane"] or "",
        "tags": tags,
        "sourceKey": row["source_key"] or "",
        "links": links,
        "summary": row["summary"] or "",
        "detail": row["detail"] or row["summary"] or "",
        "why": row["why"] or "",
        "group": row["group_name"],
        "origin": row["origin"] or "",
        "time": row["time"] or "",
        "media": row["media"] or "",
        "score": row["score"],
        "gap": row["gap"] or "",
        "verified": bool(row["verified"]),
        "is_test": bool(row["is_test"]),
    }


def window_hours(period: str) -> int:
    return 48 if period == "d2" else 168


def parse_obs_time(value: str) -> datetime:
    value = value.strip()
    for fmt in (
        "%Y-%m-%d %H:%M:%S Asia/Shanghai",
        "%Y-%m-%dT%H:%M:%S%z",
        "%Y-%m-%d %H:%M:%S",
        "%Y-%m-%d",
    ):
        try:
            if fmt.endswith("%z"):
                return datetime.strptime(value.replace("Z", "+0000"), fmt)
            dt = datetime.strptime(value.replace(" Asia/Shanghai", ""), fmt.replace(" Asia/Shanghai", ""))
            return dt.replace(tzinfo=TZ_SH)
        except ValueError:
            continue
    return datetime.now(TZ_SH)


def compute_trends(conn: sqlite3.Connection, period: str = "d2") -> list[dict[str, Any]]:
    """Heat = distinct publishing channels in window; delta = channels new in second half."""
    hours = window_hours(period)
    end = datetime.now(TZ_SH)
    start = end - timedelta(hours=hours)
    mid = start + timedelta(hours=hours / 2)
    rows = conn.execute(
        "SELECT item_id, channel, observed_at FROM observations"
    ).fetchall()
    by_item: dict[str, list[tuple[str, datetime]]] = {}
    for row in rows:
        ts = parse_obs_time(row["observed_at"])
        if ts < start or ts > end:
            continue
        by_item.setdefault(row["item_id"], []).append((row["channel"], ts))
    out: list[dict[str, Any]] = []
    for item_id, entries in by_item.items():
        channels = {ch for ch, _ in entries}
        first_half = {ch for ch, ts in entries if ts < mid}
        second_half = {ch for ch, ts in entries if ts >= mid}
        new_in_second = second_half - first_half
        # spark: cumulative distinct channels over 8 buckets
        buckets = [0] * 8
        seen: set[str] = set()
        span = (end - start).total_seconds() or 1
        ordered = sorted(entries, key=lambda x: x[1])
        for ch, ts in ordered:
            seen.add(ch)
            idx = min(7, int((ts - start).total_seconds() / span * 8))
            for i in range(idx, 8):
                buckets[i] = max(buckets[i], len(seen))
        item = conn.execute("SELECT title, product FROM items WHERE id=?", (item_id,)).fetchone()
        if not item:
            continue
        short = (item["title"] or item["product"] or item_id)[:36]
        out.append(
            {
                "id": item_id,
                "short": short,
                "d2": buckets if period == "d2" else None,
                "d7": buckets if period == "d7" else None,
                "channel_count": len(channels),
                "delta_channels": len(new_in_second),
                "channels": sorted(channels),
                "metric": "independent_channels",
            }
        )
    # fill both windows for API consumers that expect both keys
    for row in out:
        if row["d2"] is None or row["d7"] is None:
            # recompute other window cheaply by calling again would be heavy; store both below
            pass
    # recompute properly for both periods
    result_map: dict[str, dict[str, Any]] = {}
    for p in ("d2", "d7"):
        hours = window_hours(p)
        end = datetime.now(TZ_SH)
        start = end - timedelta(hours=hours)
        mid = start + timedelta(hours=hours / 2)
        by_item = {}
        for row in rows:
            ts = parse_obs_time(row["observed_at"])
            if ts < start or ts > end:
                continue
            by_item.setdefault(row["item_id"], []).append((row["channel"], ts))
        for item_id, entries in by_item.items():
            channels = {ch for ch, _ in entries}
            first_half = {ch for ch, ts in entries if ts < mid}
            second_half = {ch for ch, ts in entries if ts >= mid}
            new_in_second = second_half - first_half
            buckets = [0] * 8
            seen = set()
            span = (end - start).total_seconds() or 1
            for ch, ts in sorted(entries, key=lambda x: x[1]):
                seen.add(ch)
                idx = min(7, int((ts - start).total_seconds() / span * 8))
                for i in range(idx, 8):
                    buckets[i] = max(buckets[i], len(seen))
            item = conn.execute("SELECT title, product FROM items WHERE id=?", (item_id,)).fetchone()
            if not item:
                continue
            slot = result_map.setdefault(
                item_id,
                {
                    "id": item_id,
                    "short": (item["title"] or item["product"] or item_id)[:36],
                    "d2": [0] * 8,
                    "d7": [0] * 8,
                    "channel_count_d2": 0,
                    "channel_count_d7": 0,
                    "delta_channels_d2": 0,
                    "delta_channels_d7": 0,
                    "metric": "independent_channels",
                },
            )
            slot[p] = buckets
            slot[f"channel_count_{p}"] = len(channels)
            slot[f"delta_channels_{p}"] = len(new_in_second)
    ranked = sorted(
        result_map.values(),
        key=lambda r: (-r.get("channel_count_d2", 0), -r.get("delta_channels_d2", 0), r["id"]),
    )
    return ranked


def build_snapshot(conn: sqlite3.Connection) -> dict[str, Any]:
    items = [row_to_item(r) for r in conn.execute("SELECT * FROM items ORDER BY date DESC, id")]
    media = {r["id"]: r["data_url"] for r in conn.execute("SELECT id, data_url FROM media")}
    events = [json.loads(r["payload_json"]) for r in conn.execute("SELECT payload_json FROM events")]
    runs = [json.loads(r["payload_json"]) for r in conn.execute("SELECT payload_json FROM runs")]
    dates = [r["date"] for r in conn.execute("SELECT date FROM dates ORDER BY date DESC")]
    meta_date = conn.execute("SELECT value FROM meta WHERE key='snapshot_date'").fetchone()
    obs_count = conn.execute("SELECT COUNT(*) AS c FROM observations").fetchone()["c"]
    trends = compute_trends(conn) if obs_count else []
    feedback = {
        r["item_id"]: r["judgment"]
        for r in conn.execute("SELECT item_id, judgment FROM feedback")
    }
    return {
        "date": meta_date["value"] if meta_date else today_sh(),
        "items": items,
        "media": media,
        "events": events,
        "runs": runs,
        "dates": dates,
        "trends": trends,
        "observation_count": obs_count,
        "heat_metric": "independent_channels",
        "heat_note": "主排序=窗口内独立发布频道数；涨跌=后半窗口新增独立频道数。无 0–100 综合指数。",
        "feedback": feedback,
        "learning": {
            "mode": "obsidian_only",
            "note": "每日学习原文只留在 Obsidian，不写入公司服务器数据库。",
            "items": [],
        },
    }


def safe_url(raw: str) -> str:
    try:
        from urllib.parse import urlparse as _u

        u = _u(raw.strip())
        if u.scheme not in ("http", "https") or u.username or u.password:
            <REDACTED> ""
        return u.geturl()
    except Exception:
        return ""


class Handler(BaseHTTPRequestHandler):
    server_version = "TotalWorkbench/1.0"

    def log_message(self, fmt: str, *args: Any) -> None:
        print(f"[{now_iso()}] {self.address_string()} {fmt % args}", flush=True)

    def _send(self, code: int, body: bytes, content_type: str, extra: dict[str, str] | None = None) -> None:
        self.send_response(code)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        if extra:
            for k, v in extra.items():
                self.send_header(k, v)
        self.end_headers()
        self.wfile.write(body)

    def _json(self, code: int, payload: Any) -> None:
        data = json.dumps(payload, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
        self._send(code, data, "application/json; charset=utf-8")

    def _read_json(self) -> dict[str, Any]:
        length = int(self.headers.get("Content-Length") or 0)
        raw = self.rfile.read(length) if length else b"{}"
        if not raw:
            return {}
        return json.loads(raw.decode("utf-8"))

    def do_GET(self) -> None:  # noqa: N802
        parsed = urlparse(self.path)
        path = parsed.path
        try:
            if path in ("/", "/index.html"):
                body = INDEX_PATH.read_bytes()
                self._send(200, body, "text/html; charset=utf-8")
                return
            if path == "/api/health":
                conn = connect()
                try:
                    init_schema(conn)
                    n_items = conn.execute("SELECT COUNT(*) AS c FROM items").fetchone()["c"]
                    n_obs = conn.execute("SELECT COUNT(*) AS c FROM observations").fetchone()["c"]
                finally:
                    conn.close()
                self._json(
                    200,
                    {
                        "ok": True,
                        "service": "total-workbench",
                        "db": str(DB_PATH),
                        "items": n_items,
                        "observations": n_obs,
                        "time": now_iso(),
                    },
                )
                return
            if path == "/api/snapshot":
                conn = connect()
                try:
                    init_schema(conn)
                    self._json(200, build_snapshot(conn))
                finally:
                    conn.close()
                return
            if path == "/api/trends":
                qs = parse_qs(parsed.query)
                period = qs.get("period", ["d2"])[0]
                if period not in ("d2", "d7"):
                    period = "d2"
                conn = connect()
                try:
                    init_schema(conn)
                    trends = compute_trends(conn)
                    self._json(
                        200,
                        {
                            "period": period,
                            "metric": "independent_channels",
                            "observation_count": conn.execute(
                                "SELECT COUNT(*) AS c FROM observations"
                            ).fetchone()["c"],
                            "trends": trends,
                        },
                    )
                finally:
                    conn.close()
                return
            if path == "/api/items":
                conn = connect()
                try:
                    init_schema(conn)
                    items = [row_to_item(r) for r in conn.execute("SELECT * FROM items ORDER BY date DESC, id")]
                    self._json(200, {"items": items})
                finally:
                    conn.close()
                return
            if path.startswith("/api/items/"):
                item_id = path[len("/api/items/") :]
                conn = connect()
                try:
                    init_schema(conn)
                    row = conn.execute("SELECT * FROM items WHERE id=?", (item_id,)).fetchone()
                    if not row:
                        self._json(404, {"error": "not_found"})
                        return
                    self._json(200, row_to_item(row))
                finally:
                    conn.close()
                return
            self._json(404, {"error": "not_found", "path": path})
        except Exception as exc:  # noqa: BLE001
            traceback.print_exc()
            self._json(500, {"error": "server_error", "detail": str(exc)})

    def do_POST(self) -> None:  # noqa: N802
        parsed = urlparse(self.path)
        path = parsed.path
        try:
            if path == "/api/ingest":
                payload = self._read_json()
                title = str(payload.get("title") or "").strip()[:120]
                url = safe_url(str(payload.get("url") or ""))
                channel = str(payload.get("channel") or "").strip()[:80]
                is_test = bool(payload.get("is_test"))
                mark = str(payload.get("mark") or "").strip()
                if not title or not url:
                    self._json(400, {"error": "title_and_url_required"})
                    return
                item_id = str(payload.get("id") or ("manual-" + uuid.uuid4().hex[:12]))
                if is_test and not item_id.startswith("test-"):
                    item_id = "test-" + item_id
                conn = connect()
                try:
                    init_schema(conn)
                    # dedupe by normalized url
                    existing = conn.execute("SELECT id, links_json FROM items").fetchall()
                    for row in existing:
                        for link in json.loads(row["links_json"] or "[]"):
                            if safe_url(link.get("url", "")) == url:
                                self._json(
                                    409,
                                    {"error": "duplicate_url", "id": row["id"]},
                                )
                                return
                    created = now_iso()
                    origin = "手动补录（正式服务）"
                    if is_test:
                        origin = "测试补录 · " + (mark or "formal-deploy-verify")
                    summary = str(payload.get("summary") or "人工补录的公开线索，内容与出处待核验。")
                    if is_test:
                        summary = "[TEST] " + summary
                    from urllib.parse import urlparse as _up

                    host = _up(url).hostname or ""
                    conn.execute(
                        """
                        INSERT INTO items(
                          id,date,title,source,product,company,lane,tags_json,source_key,
                          links_json,summary,detail,why,group_name,origin,time,media,score,gap,
                          verified,is_test,created_at
                        ) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
                        """,
                        (
                            item_id,
                            today_sh(),
                            title,
                            "人工补录",
                            host,
                            "",
                            str(payload.get("lane") or "行业资讯"),
                            json.dumps(["待核验"] + (["测试"] if is_test else []), ensure_ascii=False),
                            "manual",
                            json.dumps([{"label": "打开补录原链", "url": url}], ensure_ascii=False),
                            summary,
                            summary,
                            "核对原文后再决定是否选用。",
                            None,
                            origin,
                            "",
                            "",
                            None,
                            "",
                            0,
                            1 if is_test else 0,
                            created,
                        ),
                    )
                    if channel:
                        conn.execute(
                            "INSERT INTO observations(id,item_id,channel,observed_at,note) VALUES (?,?,?,?,?)",
                            (
                                "obs-" + uuid.uuid4().hex[:12],
                                item_id,
                                channel,
                                created,
                                "ingest",
                            ),
                        )
                    conn.execute(
                        "INSERT INTO audit_log(at, message) VALUES (?,?)",
                        (created, f"补录公开链接 · {title} · {item_id}"),
                    )
                    # placeholder hook for future scheduled collectors
                    conn.execute(
                        "INSERT INTO meta(key,value) VALUES('collector_placeholder','ready') ON CONFLICT(key) DO UPDATE SET value=excluded.value"
                    )
                    conn.commit()
                    row = conn.execute("SELECT * FROM items WHERE id=?", (item_id,)).fetchone()
                    self._json(201, {"ok": True, "item": row_to_item(row)})
                finally:
                    conn.close()
                return
            if path == "/api/feedback":
                payload = self._read_json()
                item_id = str(payload.get("item_id") or "").strip()
                judgment = str(payload.get("judgment") or "").strip()
                if not item_id or judgment not in JUDGMENTS:
                    self._json(400, {"error": "invalid_feedback", "allowed": list(JUDGMENTS)})
                    return
                conn = connect()
                try:
                    init_schema(conn)
                    exists = conn.execute("SELECT 1 FROM items WHERE id=?", (item_id,)).fetchone()
                    if not exists:
                        self._json(404, {"error": "item_not_found"})
                        return
                    conn.execute(
                        """
                        INSERT INTO feedback(item_id, judgment, updated_at) VALUES (?,?,?)
                        ON CONFLICT(item_id) DO UPDATE SET judgment=excluded.judgment, updated_at=excluded.updated_at
                        """,
                        (item_id, judgment, now_iso()),
                    )
                    conn.execute(
                        "INSERT INTO audit_log(at, message) VALUES (?,?)",
                        (now_iso(), f"浩洋反馈 · {item_id} · {judgment}"),
                    )
                    conn.commit()
                    self._json(200, {"ok": True, "item_id": item_id, "judgment": judgment})
                finally:
                    conn.close()
                return
            if path == "/api/observations":
                # reserved for future collectors; accept structured observations without scraping
                payload = self._read_json()
                item_id = str(payload.get("item_id") or "").strip()
                channel = str(payload.get("channel") or "").strip()
                observed_at = str(payload.get("observed_at") or now_iso())
                if not item_id or not channel:
                    self._json(400, {"error": "item_id_and_channel_required"})
                    return
                conn = connect()
                try:
                    init_schema(conn)
                    if not conn.execute("SELECT 1 FROM items WHERE id=?", (item_id,)).fetchone():
                        self._json(404, {"error": "item_not_found"})
                        return
                    oid = "obs-" + uuid.uuid4().hex[:12]
                    conn.execute(
                        "INSERT INTO observations(id,item_id,channel,observed_at,note) VALUES (?,?,?,?,?)",
                        (oid, item_id, channel, observed_at, str(payload.get("note") or "")),
                    )
                    conn.commit()
                    self._json(201, {"ok": True, "id": oid})
                finally:
                    conn.close()
                return
            self._json(404, {"error": "not_found"})
        except Exception as exc:  # noqa: BLE001
            traceback.print_exc()
            self._json(500, {"error": "server_error", "detail": str(exc)})

    def do_DELETE(self) -> None:  # noqa: N802
        parsed = urlparse(self.path)
        path = parsed.path
        try:
            if path.startswith("/api/items/"):
                item_id = path[len("/api/items/") :]
                # only allow deleting test / manual flagged rows via explicit test ids or is_test
                conn = connect()
                try:
                    init_schema(conn)
                    row = conn.execute("SELECT is_test, source_key FROM items WHERE id=?", (item_id,)).fetchone()
                    if not row:
                        self._json(404, {"error": "not_found"})
                        return
                    if not (row["is_test"] or item_id.startswith("test-")):
                        self._json(403, {"error": "only_test_items_deletable"})
                        return
                    conn.execute("DELETE FROM observations WHERE item_id=?", (item_id,))
                    conn.execute("DELETE FROM feedback WHERE item_id=?", (item_id,))
                    conn.execute("DELETE FROM items WHERE id=?", (item_id,))
                    conn.execute(
                        "INSERT INTO audit_log(at, message) VALUES (?,?)",
                        (now_iso(), f"删除测试补录 · {item_id}"),
                    )
                    conn.commit()
                    self._json(200, {"ok": True, "deleted": item_id})
                finally:
                    conn.close()
                return
            self._json(404, {"error": "not_found"})
        except Exception as exc:  # noqa: BLE001
            traceback.print_exc()
            self._json(500, {"error": "server_error", "detail": str(exc)})


def main() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    conn = connect()
    init_schema(conn)
    conn.close()
    if not INDEX_PATH.exists():
        raise SystemExit(f"missing {INDEX_PATH}")
    httpd = ThreadingHTTPServer((HOST, PORT), Handler)
    print(f"total-workbench listening on http://{HOST}:{PORT}/ db={DB_PATH}", flush=True)
    httpd.serve_forever()


if __name__ == "__main__":
    main()
