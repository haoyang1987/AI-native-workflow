#!/usr/bin/env python3
"""Apply 2026-12-11 nav/time-window split to formal workbench copy."""
from __future__ import annotations

import hashlib
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
INDEX = ROOT / "index.html"
SERVER = ROOT / "server.py"


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def patch_server(text: str) -> str:
    # 1) Extend schema with metric_points
    old_schema_tail = """        CREATE INDEX IF NOT EXISTS idx_obs_item_time ON observations(item_id, observed_at);
        CREATE INDEX IF NOT EXISTS idx_items_date ON items(date);
        \"\"\"
    )
    conn.commit()"""
    new_schema_tail = """        CREATE INDEX IF NOT EXISTS idx_obs_item_time ON observations(item_id, observed_at);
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
        \"\"\"
    )
    conn.commit()"""
    if old_schema_tail not in text:
        raise SystemExit("schema tail not found")
    text = text.replace(old_schema_tail, new_schema_tail, 1)

    # 2) Replace window_hours + compute_trends + build_snapshot block
    start = text.find("def window_hours(period: str) -> int:")
    end = text.find("def safe_url(raw: str) -> str:")
    if start < 0 or end < 0:
        raise SystemExit("window_hours/safe_url markers missing")

    new_block = r'''def window_hours(period: str) -> int:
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

'''
    # remove old parse_obs_time from original if present before window_hours replacement
    # The old file has parse_obs_time between window_hours and compute_trends - our block replaces from window_hours to safe_url
    text = text[:start] + new_block + text[end:]

    # 3) Update /api/trends period validation and response
    old_trends_api = '''            if path == "/api/trends":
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
                return'''
    new_trends_api = '''            if path == "/api/trends":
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
                return'''
    if old_trends_api not in text:
        raise SystemExit("old trends api block not found")
    text = text.replace(old_trends_api, new_trends_api, 1)

    # 4) Accept metric ingest on /api/observations optionally, and add /api/metrics
    old_obs_end = '''            if path == "/api/observations":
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
            self._json(404, {"error": "not_found"})'''
    new_obs_end = '''            if path == "/api/observations":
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
            self._json(404, {"error": "not_found"})'''
    if old_obs_end not in text:
        raise SystemExit("observations block not found")
    text = text.replace(old_obs_end, new_obs_end, 1)

    # Ensure Any is imported - already is
    # Duplicate parse_obs_time may exist earlier - check
    if text.count("def parse_obs_time") > 1:
        # remove the first leftover if any before window_hours was replaced incorrectly
        raise SystemExit(f"duplicate parse_obs_time count={text.count('def parse_obs_time')}")
    return text


NEW_PAGES = r'''
function inspirePage() {
  let list=allItems().filter(i=>allowed(i) && i.lane==="创意灵感");
  const term=query.trim().toLocaleLowerCase();
  const curr=selectedFacet.inspire||"全部";
  const inspireFacets=["全部","试玩原型","竞品新品","买量素材","AI 提效"];
  list=list.filter(i=>matches(i,curr)&&(!term||[i.title,i.product,i.source,i.company,i.summary,...(i.tags||[])].some(s=>String(s||"").toLocaleLowerCase().includes(term)))).sort(byTime);
  const per=14, pages=Math.max(1,Math.ceil(list.length/per));
  page=Math.max(1,Math.min(page,pages));
  return heading("创意灵感",'<p>从全部动态中拆出的创意灵感入口，与行业资讯分开浏览。</p>')+
    chipbar(curr,inspireFacets)+
    '<div class="list-heading"><strong>'+(term?'“'+esc(query.trim())+'” 的结果':'灵感条目')+'</strong><span>'+list.length+' 条</span></div>'+
    (list.length?'<section class="list-panel">'+list.slice((page-1)*per,page*per).map(listRow).join("")+'</section>':empty("没有匹配的创意灵感","可调整关键词或标签筛选。"))+
    (pages>1?'<div class="pager">'+action("page","上一页",page-1,"button",page===1?"disabled":"")+'<span>'+page+' / '+pages+'</span>'+action("page","下一页",page+1,"button",page===pages?"disabled":"")+'</div>':"")+
    note("行业资讯仍在「全部动态」；本页只收 lane = 创意灵感 的条目。");
}
function headProductsPage() {
  const pack=(db.product_rankings&&db.product_rankings[productPeriod])||{rows:[],note:"",metric_point_count:0};
  const head=heading("市场头部产品追踪",'<p>优先看增长，不优先看规模。增长主要看下载量与收入增幅；广告曝光份额、广告量、素材量是权重更小的二级指标。</p>')+
    '<div class="view-controls">'+segmented("product-period",[["w1","按周"],["m1","按月"]],productPeriod,"产品趋势窗口")+'</div>';
  const legend=note((pack.note||"")+ " " +(pack.weight_policy||"")+" 周：这一周和上一周比；月：这个月和上个月比。无正式观测时不生成演示排名。",true);
  if(!(pack.rows||[]).length){
    return head+empty("还没有产品增长观测","库中尚无下载量 / 收入 / 广告份额等 metric_points，因此不显示头部产品排名。")+legend;
  }
  const rows=pack.rows.map((r,i)=>'<article class="panel rank-row" style="display:grid;grid-template-columns:48px 1fr auto;gap:12px;align-items:center;padding:14px 16px">'+
    '<span class="rank-no">'+String(i+1).padStart(2,"0")+'</span><div><h3>'+esc(r.product)+'</h3><div class="source-row small muted">权重 '+esc(Object.entries(r.weights||{}).map(([k,v])=>k+':'+(Math.round(v*100))+'%').join(" · ")||"—")+
    ((r.gaps||[]).length?' · 缺口 '+esc(r.gaps.join("/")):'')+'</div></div><b class="heat">'+(r.score==null?'—':(r.score>0?'+':'')+((r.score*100).toFixed(1))+'%')+'</b></article>').join("");
  return head+'<div class="list-panel">'+rows+'</div>'+legend;
}
function newProductsPage() {
  const pack=db.new_products||{rows:[],note:"",metric_point_count:0};
  const head=heading("新品追踪",'<p>看新上线，或近期开始放量的产品。</p>');
  const legend=note(pack.note||"无正式观测时不生成演示名单。",true);
  if(!(pack.rows||[]).length){
    return head+empty("还没有新品 / 放量观测","库中尚无 first_seen 或 scale_flag 等正式观测，因此不展示演示新品名单。")+legend;
  }
  const rows=pack.rows.map((r,i)=>'<article class="panel rank-row" style="display:grid;grid-template-columns:48px 1fr auto;gap:12px;align-items:center;padding:14px 16px">'+
    '<span class="rank-no">'+String(i+1).padStart(2,"0")+'</span><div><h3>'+esc(r.product)+'</h3><div class="source-row small muted">'+esc(r.signal)+' · '+esc(r.observed_at)+'</div></div><span class="tag neutral">'+esc(r.signal)+'</span></article>').join("");
  return head+'<div class="list-panel">'+rows+'</div>'+legend;
}
'''


def patch_index(text: str) -> str:
    # SVG symbols
    needle = '<symbol id="i-trends" viewBox="0 0 24 24"><path d="M3 18 9 12l4 3 8-10M15 5h6v6"/></symbol>'
    insert = needle + (
        '<symbol id="i-inspire" viewBox="0 0 24 24"><path d="M9 18h6M10 21h4M12 3a6 6 0 0 1 3.5 10.7V16h-7v-2.3A6 6 0 0 1 12 3z"/></symbol>'
        '<symbol id="i-head-products" viewBox="0 0 24 24"><path d="M4 19h16M7 16V9m5 7V5m5 11v-6"/></symbol>'
        '<symbol id="i-new-products" viewBox="0 0 24 24"><path d="M12 5v14M5 12h14"/><circle cx="12" cy="12" r="9"/></symbol>'
    )
    if needle not in text:
        raise SystemExit("trends symbol missing")
    text = text.replace(needle, insert, 1)

    old_groups = (
        'const groups = [\n'
        '  ["业务主模块", [["featured","精选"],["stream","全部动态"],["trends","热点榜"],["editions","日报 / 周报"],["rivals","竞对与产品"],["saved","收藏"]]],\n'
        '  ["相对独立模块", [["learning","每日学习"]]],\n'
        '  ["运维与总控区", [["sources","信源与诊断"],["settings","设置 / 后台"]]]\n'
        '];'
    )
    new_groups = (
        'const groups = [\n'
        '  ["业务主模块", [["featured","精选"],["stream","全部动态"],["inspire","创意灵感"],["trends","热点榜"],["head-products","市场头部产品追踪"],["new-products","新品追踪"],["editions","日报 / 周报"],["rivals","竞对与产品"],["saved","收藏"]]],\n'
        '  ["相对独立模块", [["learning","每日学习"]]],\n'
        '  ["运维与总控区", [["sources","信源与诊断"],["settings","设置 / 后台"]]]\n'
        '];'
    )
    if old_groups not in text:
        raise SystemExit("groups block not found")
    text = text.replace(old_groups, new_groups, 1)

    old_facets = 'const facets = ["全部","创意灵感","行业资讯","竞品新品","买量素材","试玩原型","AI 提效"];'
    new_facets = 'const facets = ["全部","行业资讯","竞品新品","买量素材","试玩原型","AI 提效"];'
    if old_facets not in text:
        raise SystemExit("facets not found")
    text = text.replace(old_facets, new_facets, 1)

    text = text.replace(
        'const selectedFacet = {featured:"全部",stream:"全部",saved:"全部"};',
        'const selectedFacet = {featured:"全部",stream:"全部",saved:"全部",inspire:"全部"};',
        1,
    )
    text = text.replace(
        'let query = "", unread = false, page = 1, period = "d2", trendMode = "items", company = "全部";',
        'let query = "", unread = false, page = 1, period = "h48", trendMode = "items", productPeriod = "w1", company = "全部";',
        1,
    )

    old_ranking = '''function ranking(windowKey) {
  if (!db.trends || !db.trends.length || !(db.observation_count > 0)) {
    return [];
  }
  return db.trends.map(row => {
    const values = row[windowKey] || [];
    const heatKey = windowKey === "d7" ? "channel_count_d7" : "channel_count_d2";
    const deltaKey = windowKey === "d7" ? "delta_channels_d7" : "delta_channels_d2";
    const heat = row[heatKey] != null ? row[heatKey] : (values.length ? values.at(-1) : 0);
    const deltaVal = row[deltaKey] != null ? row[deltaKey] : (values.length ? values.at(-1) - values[0] : 0);
    return {row, item: base.get(row.id), values, heat, delta: deltaVal};
  }).filter(r => r.item).sort((a,b)=>b.heat-a.heat||a.item.id.localeCompare(b.item.id));
}
function delta(rank) {return '<span class="delta'+(rank.delta<0?' fall':'')+'" title="后半窗口新增独立发布频道数">'+(rank.delta>0?'↑ +':rank.delta<0?'↓ ':'±')+rank.delta+' 频道</span>';}'''

    new_ranking = '''function ranking(windowKey) {
  const key = windowKey === "d7" ? "w1" : (windowKey === "d2" ? "h48" : windowKey);
  if (!db.trends || !db.trends.length || !(db.exposure_point_count > 0)) {
    return [];
  }
  return db.trends.map(row => {
    const values = row[key] || [];
    const heat = row["trend_"+key] != null ? row["trend_"+key] : 0;
    const exposure = row["est_exposure_"+key] != null ? row["est_exposure_"+key] : (values.length ? values.at(-1) : 0);
    const deltaVal = values.length ? values.at(-1) - values[0] : 0;
    return {row, item: base.get(row.id), values, heat, exposure, delta: deltaVal};
  }).filter(r => r.item).sort((a,b)=>b.heat-a.heat||b.exposure-a.exposure||a.item.id.localeCompare(b.item.id));
}
function delta(rank) {
  const pct = (rank.heat||0)*100;
  return '<span class="delta'+(pct<0?' fall':'')+'" title="估算曝光趋势（相对窗口前段）">'+(pct>0?'↑ +':pct<0?'↓ ':'±')+pct.toFixed(1)+'%</span>';
}'''
    if old_ranking not in text:
        raise SystemExit("ranking block not found")
    text = text.replace(old_ranking, new_ranking, 1)

    old_top = '''function topPanel() {
  const list = ranking("d2").slice(0,5);
  if (!list.length) {
    return '<section class="panel hot-panel" aria-labelledby="hot-title"><div class="section-head hot-head"><h2 class="panel-title" id="hot-title">'+icon("focus")+'当前热点<span class="hot-caption">近 48 小时 · 正式观测</span></h2><a class="inline-link" href="#trends">完整榜单'+icon("arrow")+'</a></div>'+
      empty("还没有正式观测","热点主排序按窗口内独立发布频道数；涨跌看后半窗口新增独立频道数。库中尚无正式观测，不显示演示指数。")+
      note("旧归档素材仍可在精选与全部动态中阅读；演示用 0–100 指数已移除。")+'</section>';
  }
  const first=list[0], item=first.item;
  return '<section class="panel hot-panel" aria-labelledby="hot-title"><div class="section-head hot-head"><h2 class="panel-title" id="hot-title">'+icon("focus")+'当前热点<span class="hot-caption">近 48 小时 · 独立频道数</span></h2><a class="inline-link" href="#trends">完整榜单'+icon("arrow")+'</a></div><div class="hot-body">'+
    action("rank-detail",poster(item)+'<span class="cover-top"><span class="cover-rank">NO. 01</span><span class="frame">独立频道 <b>'+first.heat+'</b></span></span><span class="cover-copy"><span class="cover-kicker">'+esc(item.product)+'</span><strong>'+esc(item.title)+'</strong><small>'+icon("film")+'正式观测</small></span>',item.id,"cover-story")+
    '<div class="top-list">'+list.slice(1).map((r,i)=>action("rank-detail",'<span class="rank-no">'+String(i+2).padStart(2,"0")+'</span><span class="top-text"><strong>'+esc(r.row.short)+'</strong><small>'+esc(r.item.product)+' · '+esc((r.item.tags||[])[0]||"")+'</small></span>'+spark(r.values)+'<span class="heat">'+r.heat+'</span>',r.item.id,"top-row")).join("")+'</div></div></section>';
}'''
    new_top = '''function topPanel() {
  const list = ranking("h48").slice(0,5);
  if (!list.length) {
    return '<section class="panel hot-panel" aria-labelledby="hot-title"><div class="section-head hot-head"><h2 class="panel-title" id="hot-title">'+icon("focus")+'当前热点<span class="hot-caption">近 48 小时 · 素材趋势</span></h2><a class="inline-link" href="#trends">完整榜单'+icon("arrow")+'</a></div>'+
      empty("还没有估算曝光观测","素材趋势按估算曝光变化排序（48 小时 / 周）。库中尚无这类正式观测，不显示演示榜。")+
      note("旧归档素材仍可在精选、全部动态与创意灵感中阅读。市场头部产品与新品见左侧独立入口。")+'</section>';
  }
  const first=list[0], item=first.item;
  return '<section class="panel hot-panel" aria-labelledby="hot-title"><div class="section-head hot-head"><h2 class="panel-title" id="hot-title">'+icon("focus")+'当前热点<span class="hot-caption">近 48 小时 · 估算曝光趋势</span></h2><a class="inline-link" href="#trends">完整榜单'+icon("arrow")+'</a></div><div class="hot-body">'+
    action("rank-detail",poster(item)+'<span class="cover-top"><span class="cover-rank">NO. 01</span><span class="frame">趋势 <b>'+((first.heat||0)*100).toFixed(1)+'%</b></span></span><span class="cover-copy"><span class="cover-kicker">'+esc(item.product)+'</span><strong>'+esc(item.title)+'</strong><small>'+icon("film")+'估算曝光</small></span>',item.id,"cover-story")+
    '<div class="top-list">'+list.slice(1).map((r,i)=>action("rank-detail",'<span class="rank-no">'+String(i+2).padStart(2,"0")+'</span><span class="top-text"><strong>'+esc(r.row.short)+'</strong><small>'+esc(r.item.product)+' · '+esc((r.item.tags||[])[0]||"")+'</small></span>'+spark(r.values)+'<span class="heat">'+((r.heat||0)*100).toFixed(1)+'%</span>',r.item.id,"top-row")).join("")+'</div></div></section>';
}'''
    if old_top not in text:
        raise SystemExit("topPanel not found")
    text = text.replace(old_top, new_top, 1)

    # replace trendPage function body via markers
    tp_start = text.find("function trendPage() {")
    tp_end = text.find("\nconst weekMap=", tp_start)
    if tp_start < 0 or tp_end < 0:
        raise SystemExit("trendPage bounds missing")
    new_trend = '''function trendPage() {
  const list=ranking(period);
  const head=heading("热点榜",'<p>素材视角看估算曝光趋势；产品增长请用「市场头部产品追踪」，新品用「新品追踪」。</p>')+'<div class="view-controls">'+segmented("trend-mode",[["items","素材趋势"],["companies","按竞对公司"]],trendMode,"榜单维度")+segmented("period",[["h48","近 48 小时"],["w1","近 1 周"]],period,"素材时间窗口")+'</div>';
  const legend=note("素材曝光用<strong>估算值</strong>，排序优先看<strong>趋势</strong>，不只看曝光总量。窗口：48 小时 / 周。无估算曝光观测时不展示演示榜。",true);
  if(!list.length){return head+empty("还没有估算曝光观测","库中尚无 creative/est_exposure 正式观测，因此不显示演示热度。产品周/月增长见市场头部产品追踪。")+legend;}
  const first=list[0], item=first.item;
  if(trendMode==="companies") {
    const grouped=groupedBy(list,r=>r.item.company||"归属待核");
    const cards=Array.from(grouped,([name,rs])=>'<article class="company-card panel"><div class="rank-top"><h3>'+esc(name)+'</h3>'+tag(rs.length+" 个条目","neutral")+'</div><div class="signal-note"><span class="small muted">最高趋势</span><b class="heat">'+((rs[0].heat||0)*100).toFixed(1)+'%</b>'+delta(rs[0])+'</div>'+rs.map(r=>action("rank-detail",esc(r.item.product)+" · "+esc(r.row.short),r.item.id,"text-btn")).join("")+'</article>').join("");
    return head+'<div class="section-head"><span class="section-desc">按各公司最高估算曝光趋势排序</span></div><section class="company-grid">'+cards+'</section>'+legend;
  }
  const lead=action("rank-detail",poster(item)+'<span class="cover-top"><span class="cover-rank">NO. 01</span>'+delta(first)+'</span><span class="cover-kicker">'+esc(item.product)+' · '+esc(item.company||"归属待核")+'</span><h2>'+esc(item.title)+'</h2><span class="lead-summary">'+esc(item.summary)+'</span><span class="lead-foot"><small>估算曝光 · '+esc(metaSource(item))+'</small>'+spark(first.values,true)+'<b class="heat">'+((first.heat||0)*100).toFixed(1)+'%</b></span>',item.id,"leader");
  const runners=list.slice(1,3).map((r,i)=>action("rank-detail",'<span class="rank-top"><span class="rank-label">NO. 0'+(i+2)+'</span>'+delta(r)+'</span><div><span class="small muted">'+esc(r.item.product)+'</span><h3>'+esc(r.item.title)+'</h3><span class="runner-summary">'+esc(r.item.summary)+'</span></div><span class="rank-bottom">'+rankSource(r)+spark(r.values)+'<b class="heat">'+((r.heat||0)*100).toFixed(1)+'%</b></span>',r.item.id,"panel runner")).join("");
  const rest=list.slice(3).map((r,i)=>action("rank-detail",'<span class="rank-no">'+String(i+4).padStart(2,"0")+'</span><div><h3>'+esc(r.item.title)+'</h3><div class="source-row">'+esc(r.item.product)+' · '+esc(metaSource(r.item))+'</div></div>'+spark(r.values)+'<span class="heat">'+((r.heat||0)*100).toFixed(1)+'%</span>'+delta(r),r.item.id,"rank-row")).join("");
  return head+'<div class="section-head"><span class="section-desc">素材趋势 · 估算曝光</span><span class="section-desc">'+list.length+' 条</span></div><section class="trend-grid">'+lead+runners+'</section><div class="between"><h2>继续看</h2><span class="hint">走势 · 趋势优先 · 窗口变化</span></div><div class="list-panel">'+rest+'</div>'+legend;
}
'''
    text = text[:tp_start] + new_trend + text[tp_end:]

    # insert new page functions before function render
    render_at = text.find("function render() {")
    if render_at < 0:
        raise SystemExit("render not found")
    text = text[:render_at] + NEW_PAGES + "\n" + text[render_at:]

    old_pages = 'const pages={featured:home,stream:()=>archive(),saved:()=>archive(true),trends:trendPage,editions:reportPage,rivals:rivalPage,learning:learningPage,sources:diagnosticsPage,settings:settingsPage};'
    new_pages = 'const pages={featured:home,stream:()=>archive(),inspire:inspirePage,saved:()=>archive(true),trends:trendPage,"head-products":headProductsPage,"new-products":newProductsPage,editions:reportPage,rivals:rivalPage,learning:learningPage,sources:diagnosticsPage,settings:settingsPage};'
    if old_pages not in text:
        raise SystemExit("pages map not found")
    text = text.replace(old_pages, new_pages, 1)

    # click handlers for new period controls
    text = text.replace(
        'case "period":period=value;break;     case "trend-mode":trendMode=value;break;',
        'case "period":period=value;break;     case "product-period":productPeriod=value;break;     case "trend-mode":trendMode=value;break;',
        1,
    )

    # facet handler for inspire uses selectedFacet[view]
    # already does selectedFacet[view]=value - good

    # snapshot defaults if boot without fields
    # find where db is assigned from snapshot fetch / embedded
    if "exposure_point_count" not in text:
        # add normalization after db load - find `db =` patterns
        pass

    # Ensure boot normalizes new fields: search for assignment from API
    boot = re.search(r'(db\s*=\s*\{[^}]*observation_count[^}]*\})', text)
    # simpler: after successful snapshot parse
    marker = 'db.observation_count = db.observation_count || 0;'
    if marker not in text:
        # inject near ranking uses - add after base map
        anchor = 'const base = new Map(db.items.map(item => [item.id, item]));'
        if anchor not in text:
            raise SystemExit("base map anchor missing")
        text = text.replace(
            anchor,
            anchor
            + '\n'
            + 'db.observation_count = db.observation_count || 0;\n'
            + 'db.exposure_point_count = db.exposure_point_count || 0;\n'
            + 'db.metric_point_count = db.metric_point_count || 0;\n'
            + 'db.product_rankings = db.product_rankings || {w1:{rows:[],note:"还没有产品增长观测"},m1:{rows:[],note:"还没有产品增长观测"}};\n'
            + 'db.new_products = db.new_products || {rows:[],note:"还没有新品 / 放量观测"};\n',
            1,
        )

    # update embedded snapshot JSON heat fields if present
    text = text.replace('"heat_metric":"independent_channels"', '"heat_metric":"est_exposure_trend"', 1)
    if '"exposure_point_count"' not in text:
        text = text.replace('"observation_count":0', '"observation_count":0,"exposure_point_count":0,"metric_point_count":0,"product_rankings":{"w1":{"rows":[],"note":"还没有产品增长观测","metric_point_count":0},"m1":{"rows":[],"note":"还没有产品增长观测","metric_point_count":0}},"new_products":{"rows":[],"note":"还没有新品 / 放量观测","metric_point_count":0}', 1)

    return text


def main() -> None:
    before_i, before_s = sha(INDEX), sha(SERVER)
    print("before index", before_i)
    print("before server", before_s)
    server = patch_server(SERVER.read_text(encoding="utf-8"))
    # syntax check later
    SERVER.write_text(server, encoding="utf-8")
    index = patch_index(INDEX.read_text(encoding="utf-8"))
    INDEX.write_text(index, encoding="utf-8")
    print("after index", sha(INDEX))
    print("after server", sha(SERVER))
    # quick asserts
    html = INDEX.read_text(encoding="utf-8")
    for needle in [
        "市场头部产品追踪",
        "新品追踪",
        '["inspire","创意灵感"]',
        '["h48","近 48 小时"]',
        '["w1","近 1 周"]',
        "headProductsPage",
        "inspirePage",
        "还没有估算曝光观测",
        "还没有产品增长观测",
    ]:
        if needle not in html:
            raise SystemExit(f"missing in html: {needle}")
    py = SERVER.read_text(encoding="utf-8")
    for needle in ["metric_points", "redistribute_weights", "compute_product_rankings", "est_exposure_trend"]:
        if needle not in py:
            raise SystemExit(f"missing in server: {needle}")
    print("patch ok")


if __name__ == "__main__":
    main()
