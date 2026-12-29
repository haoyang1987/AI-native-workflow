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
        CREATE TABLE IF NOT EXISTS metric_points (
          id TEXT PRIMARY KEY,
          subject_type TEXT NOT NULL,
          subject_key TEXT NOT NULL,
          metric TEXT NOT NULL,
          value REAL NOT NULL,
          observed_at TEXT NOT NULL,
          period_bucket TEXT,
          note TEXT,
          item_id TEXT
        );
        CREATE INDEX IF NOT EXISTS idx_metric_subject ON metric_points(subject_type, subject_key, metric, observed_at);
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
    return {"h48": 48, "d2": 48, "w1": 168, "d7": 168, "m1": 720}.get(period, 48)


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


def _period_bounds(period: str) -> tuple[datetime, datetime, datetime]:
    hours = window_hours(period)
    end = datetime.now(TZ_SH)
    start = end - timedelta(hours=hours)
    mid = start + timedelta(hours=hours / 2)
    return start, mid, end


def _spark_buckets(entries: list[tuple[float, datetime]], start: datetime, end: datetime) -> list[float]:
    buckets = [0.0] * 8
    span = (end - start).total_seconds() or 1
    ordered = sorted(entries, key=lambda x: x[1])
    last = 0.0
    for val, ts in ordered:
        last = float(val)
        idx = min(7, int((ts - start).total_seconds() / span * 8))
        for i in range(idx, 8):
            buckets[i] = last
    return buckets


# Implementation-default weights (not a user-frozen decision):
# when downloads/revenue exist they take the primary pool; otherwise remaining metrics share 100%.
PRIMARY_METRICS = ("downloads", "revenue")
SECONDARY_METRICS = ("ad_share", "ad_count", "creative_count")
PRIMARY_POOL = 0.8
SECONDARY_POOL = 0.2


def redistribute_weights(available: list[str]) -> dict[str, float]:
    present_primary = [m for m in PRIMARY_METRICS if m in available]
    present_secondary = [m for m in SECONDARY_METRICS if m in available]
    weights: dict[str, float] = {}
    if present_primary:
        share = PRIMARY_POOL / len(present_primary)
        for m in present_primary:
            weights[m] = share
        if present_secondary:
            share_s = SECONDARY_POOL / len(present_secondary)
            for m in present_secondary:
                weights[m] = share_s
        else:
            # bump primary to full if no secondary
            bump = SECONDARY_POOL / len(present_primary)
            for m in present_primary:
                weights[m] += bump
    elif present_secondary:
        share = 1.0 / len(present_secondary)
        for m in present_secondary:
            weights[m] = share
    return weights


def _latest_metric_map(
    conn: sqlite3.Connection,
    subject_type: str,
    start: datetime,
    end: datetime,
) -> dict[str, dict[str, float]]:
    rows = conn.execute(
        """
        SELECT subject_key, metric, value, observed_at
        FROM metric_points
        WHERE subject_type=?
        ORDER BY observed_at ASC
        """,
        (subject_type,),
    ).fetchall()
    # keep latest value per subject/metric inside window
    latest: dict[str, dict[str, tuple[float, datetime]]] = {}
    for row in rows:
        ts = parse_obs_time(row["observed_at"])
        if ts < start or ts > end:
            continue
        slot = latest.setdefault(row["subject_key"], {})
        slot[row["metric"]] = (float(row["value"]), ts)
    return {k: {m: v for m, (v, _) in mets.items()} for k, mets in latest.items()}


def _growth(curr: float | None, prev: float | None) -> float | None:
    if curr is None or prev is None:
        return None
    if prev == 0:
        return None if curr == 0 else 1.0
    return (curr - prev) / abs(prev)


def compute_product_rankings(conn: sqlite3.Connection, period: str = "w1") -> dict[str, Any]:
    """Head-product ranking by growth. Empty when no metric_points."""
    hours = window_hours(period)
    end = datetime.now(TZ_SH)
    curr_start = end - timedelta(hours=hours)
    prev_end = curr_start
    prev_start = prev_end - timedelta(hours=hours)
    n_points = conn.execute(
        "SELECT COUNT(*) AS c FROM metric_points WHERE subject_type='product'"
    ).fetchone()["c"]
    if not n_points:
        return {
            "period": period,
            "rows": [],
            "metric_point_count": 0,
            "note": "还没有产品下载量 / 收入 / 广告份额等正式观测，不生成演示排名。",
            "weight_policy": "有下载或收入时优先用它们；两者都缺时，把权重重新分到其余已有二级指标。权重数值为实现默认，不是冻结口径。",
        }
    curr = _latest_metric_map(conn, "product", curr_start, end)
    prev = _latest_metric_map(conn, "product", prev_start, prev_end)
    keys = sorted(set(curr) | set(prev))
    rows_out: list[dict[str, Any]] = []
    for key in keys:
        c_map = curr.get(key, {})
        p_map = prev.get(key, {})
        growths: dict[str, float] = {}
        gaps: list[str] = []
        for metric in PRIMARY_METRICS + SECONDARY_METRICS:
            g = _growth(c_map.get(metric), p_map.get(metric))
            if g is None:
                if metric in PRIMARY_METRICS:
                    gaps.append(metric)
                continue
            growths[metric] = g
        weights = redistribute_weights(list(growths))
        if not weights:
            rows_out.append(
                {
                    "product": key,
                    "score": None,
                    "gaps": gaps or list(PRIMARY_METRICS + SECONDARY_METRICS),
                    "growths": {},
                    "weights": {},
                    "skipped": True,
                }
            )
            continue
        score = sum(growths[m] * w for m, w in weights.items())
        rows_out.append(
            {
                "product": key,
                "score": round(score, 6),
                "gaps": gaps,
                "growths": {k: round(v, 6) for k, v in growths.items()},
                "weights": {k: round(v, 6) for k, v in weights.items()},
                "current": c_map,
                "previous": p_map,
                "skipped": False,
            }
        )
    ranked = sorted(
        [r for r in rows_out if not r.get("skipped") and r.get("score") is not None],
        key=lambda r: (-(r["score"] or 0), r["product"]),
    )
    return {
        "period": period,
        "rows": ranked,
        "metric_point_count": n_points,
        "note": "优先看下载量与收入增幅；广告曝光份额 / 广告量 / 素材量为二级。缺下载或收入时，用剩下指标重新分配权重。",
        "weight_policy": "有下载或收入时优先用它们；两者都缺时，把权重重新分到其余已有二级指标。权重数值为实现默认，不是冻结口径。",
        "empty_skipped": sum(1 for r in rows_out if r.get("skipped")),
    }


def compute_new_products(conn: sqlite3.Connection) -> dict[str, Any]:
    """New / recently-scaling products from metric_points flags or first_seen."""
    n = conn.execute(
        "SELECT COUNT(*) AS c FROM metric_points WHERE subject_type='product' AND metric IN ('first_seen','scale_flag','downloads')"
    ).fetchone()["c"]
    if not n:
        return {
            "rows": [],
            "metric_point_count": 0,
            "note": "还没有新品上线或近期放量的正式观测，不生成演示名单。",
        }
    # Prefer explicit scale_flag / first_seen within 30 days; else products whose downloads appeared only in latest 14d window
    end = datetime.now(TZ_SH)
    start = end - timedelta(days=30)
    rows = conn.execute(
        """
        SELECT subject_key, metric, value, observed_at, note
        FROM metric_points
        WHERE subject_type='product' AND metric IN ('first_seen','scale_flag')
        ORDER BY observed_at DESC
        """
    ).fetchall()
    out: list[dict[str, Any]] = []
    seen: set[str] = set()
    for row in rows:
        ts = parse_obs_time(row["observed_at"])
        if ts < start:
            continue
        key = row["subject_key"]
        if key in seen:
            continue
        seen.add(key)
        out.append(
            {
                "product": key,
                "signal": row["metric"],
                "observed_at": row["observed_at"],
                "note": row["note"] or "",
                "value": row["value"],
            }
        )
    return {
        "rows": out,
        "metric_point_count": n,
        "note": "新品追踪看新上线或近期开始放量的产品；当前仅展示有 first_seen / scale_flag 观测的条目。",
    }


def compute_material_trends(conn: sqlite3.Connection) -> list[dict[str, Any]]:
    """Material trends by estimated exposure when metric_points exist; else empty."""
    rows = conn.execute(
        """
        SELECT id, subject_key, metric, value, observed_at, item_id, note
        FROM metric_points
        WHERE subject_type='creative' AND metric='est_exposure'
        """
    ).fetchall()
    if not rows:
        return []
    result_map: dict[str, dict[str, Any]] = {}
    for period in ("h48", "w1"):
        start, mid, end = _period_bounds(period)
        by_key: dict[str, list[tuple[float, datetime]]] = {}
        item_for: dict[str, str] = {}
        for row in rows:
            ts = parse_obs_time(row["observed_at"])
            if ts < start or ts > end:
                continue
            key = row["subject_key"]
            by_key.setdefault(key, []).append((float(row["value"]), ts))
            if row["item_id"]:
                item_for[key] = row["item_id"]
        for key, entries in by_key.items():
            buckets = _spark_buckets(entries, start, end)
            first_half = [v for v, ts in entries if ts < mid]
            second_half = [v for v, ts in entries if ts >= mid]
            start_v = first_half[0] if first_half else (entries[0][0] if entries else 0)
            end_v = second_half[-1] if second_half else (entries[-1][0] if entries else 0)
            # trend-first score: relative change, with tiny absolute tie-break
            trend = 0.0 if start_v == 0 else (end_v - start_v) / abs(start_v)
            slot = result_map.setdefault(
                key,
                {
                    "id": item_for.get(key, key),
                    "subject_key": key,
                    "short": key[:36],
                    "h48": [0] * 8,
                    "w1": [0] * 8,
                    "est_exposure_h48": 0,
                    "est_exposure_w1": 0,
                    "trend_h48": 0,
                    "trend_w1": 0,
                    "metric": "est_exposure",
                },
            )
            slot[period] = buckets
            slot[f"est_exposure_{period}"] = end_v
            slot[f"trend_{period}"] = trend
            # resolve short title if item exists
            item_id = item_for.get(key)
            if item_id:
                item = conn.execute("SELECT title, product FROM items WHERE id=?", (item_id,)).fetchone()
                if item:
                    slot["id"] = item_id
                    slot["short"] = (item["title"] or item["product"] or item_id)[:36]
    ranked = sorted(
        result_map.values(),
        key=lambda r: (-r.get("trend_h48", 0), -r.get("est_exposure_h48", 0), r["id"]),
    )
    return ranked


def compute_trends(conn: sqlite3.Connection, period: str = "h48") -> list[dict[str, Any]]:
    """Backward-compatible name: material trends from est_exposure; empty if none."""
    return compute_material_trends(conn)


def build_snapshot(conn: sqlite3.Connection) -> dict[str, Any]:
    items = [row_to_item(r) for r in conn.execute("SELECT * FROM items ORDER BY date DESC, id")]
    media = {r["id"]: r["data_url"] for r in conn.execute("SELECT id, data_url FROM media")}
    events = [json.loads(r["payload_json"]) for r in conn.execute("SELECT payload_json FROM events")]
    runs = [json.loads(r["payload_json"]) for r in conn.execute("SELECT payload_json FROM runs")]
    dates = [r["date"] for r in conn.execute("SELECT date FROM dates ORDER BY date DESC")]
    meta_date = conn.execute("SELECT value FROM meta WHERE key='snapshot_date'").fetchone()
    obs_count = conn.execute("SELECT COUNT(*) AS c FROM observations").fetchone()["c"]
    metric_count = conn.execute("SELECT COUNT(*) AS c FROM metric_points").fetchone()["c"]
    exposure_count = conn.execute(
        "SELECT COUNT(*) AS c FROM metric_points WHERE subject_type='creative' AND metric='est_exposure'"
    ).fetchone()["c"]
    trends = compute_material_trends(conn) if exposure_count else []
    product_week = compute_product_rankings(conn, "w1")
    product_month = compute_product_rankings(conn, "m1")
    new_products = compute_new_products(conn)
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
        "metric_point_count": metric_count,
        "exposure_point_count": exposure_count,
        "heat_metric": "est_exposure_trend",
        "heat_note": "素材趋势优先看估算曝光的变化（48 小时 / 周），不是只看曝光总量。无估算曝光观测时不展示演示榜。",
        "product_rankings": {"w1": product_week, "m1": product_month},
        "new_products": new_products,
        "feedback": feedback,
        "learning": {
            "mode": "obsidian_only",
            "note": "每日学习原文只留在 Obsidian，不写入公司服务器数据库。",
            "items": [],
        },
        "split_nav": {
            "version": "2026-12-11",
            "entries": ["inspire", "trends", "head-products", "new-products"],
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
                period = qs.get("period", ["h48"])[0]
                if period not in ("h48", "w1", "d2", "d7"):
                    period = "h48"
                conn = connect()
                try:
                    init_schema(conn)
                    trends = compute_material_trends(conn)
                    self._json(
                        200,
                        {
                            "period": period,
                            "metric": "est_exposure_trend",
                            "observation_count": conn.execute(
                                "SELECT COUNT(*) AS c FROM observations"
                            ).fetchone()["c"],
                            "exposure_point_count": conn.execute(
                                "SELECT COUNT(*) AS c FROM metric_points WHERE subject_type='creative' AND metric='est_exposure'"
                            ).fetchone()["c"],
                            "trends": trends,
                        },
                    )
                finally:
                    conn.close()
                return
            if path == "/api/product-rankings":
                qs = parse_qs(parsed.query)
                period = qs.get("period", ["w1"])[0]
                if period not in ("w1", "m1"):
                    period = "w1"
                conn = connect()
                try:
                    init_schema(conn)
                    self._json(200, compute_product_rankings(conn, period))
                finally:
                    conn.close()
                return
            if path == "/api/new-products":
                conn = connect()
                try:
                    init_schema(conn)
                    self._json(200, compute_new_products(conn))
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
            if path == "/api/metrics":
                payload = self._read_json()
                subject_type = str(payload.get("subject_type") or "").strip()
                subject_key = str(payload.get("subject_key") or "").strip()
                metric = str(payload.get("metric") or "").strip()
                try:
                    value = float(payload.get("value"))
                except (TypeError, ValueError):
                    self._json(400, {"error": "value_must_be_number"})
                    return
                if subject_type not in ("product", "creative") or not subject_key or not metric:
                    self._json(400, {"error": "subject_type_subject_key_metric_required"})
                    return
                mid = str(payload.get("id") or ("metric-" + uuid.uuid4().hex[:12]))
                conn = connect()
                try:
                    init_schema(conn)
                    conn.execute(
                        """
                        INSERT INTO metric_points(
                          id, subject_type, subject_key, metric, value, observed_at, period_bucket, note, item_id
                        ) VALUES (?,?,?,?,?,?,?,?,?)
                        """,
                        (
                            mid,
                            subject_type,
                            subject_key,
                            metric,
                            value,
                            str(payload.get("observed_at") or now_iso()),
                            str(payload.get("period_bucket") or ""),
                            str(payload.get("note") or ""),
                            str(payload.get("item_id") or "") or None,
                        ),
                    )
                    conn.execute(
                        "INSERT INTO audit_log(at, message) VALUES (?,?)",
                        (now_iso(), f"metric · {subject_type}/{subject_key}/{metric}={value}"),
                    )
                    conn.commit()
                    self._json(201, {"ok": True, "id": mid})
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
