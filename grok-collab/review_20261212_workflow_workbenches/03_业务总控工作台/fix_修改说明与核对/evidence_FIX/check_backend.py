"""Offline FIX regression checks. SQLite fixtures live only in shared memory."""
import contextlib
import hashlib
import http.client
import io
import json
from datetime import datetime
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import sqlite3
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]
DB = ROOT / "data" / "workbench.sqlite"
EXPECTED_DB = "6dbd2eacc2af6c189944cd2dbfb8ef1db848078d9b1c2ddb1152a80414bfa96a"
spec = spec_from_file_location("workbench", ROOT / "app" / "server.py")
app = module_from_spec(spec)
spec.loader.exec_module(app)


class CalendarClock(datetime):
    @classmethod
    def now(cls, tz=None):
        local = cls(2027, 1, 5, 12, tzinfo=app.TZ_SH)
        return local.astimezone(tz) if tz else local.replace(tzinfo=None)


class ByteSocket:
    """Run the standard request handler over bytes without opening a socket."""
    def __init__(self, data):
        self.input = io.BytesIO(data)
        self.output = io.BytesIO()

    def makefile(self, *args):
        return self.input

    def sendall(self, data):
        self.output.write(data)


def request(method, path, body=b"", length=None):
    size = len(body) if length is None else length
    wire = (f"{method} {path} HTTP/1.0\r\nHost: localhost\r\n"
            f"Content-Type: application/json\r\nContent-Length: {size}\r\n\r\n")
    transport = ByteSocket(wire.encode("ascii") + body)
    with contextlib.redirect_stdout(io.StringIO()):
        app.Handler(transport, ("127.0.0.1", 1), None)
    response = http.client.HTTPResponse(ByteSocket(transport.output.getvalue()))
    response.begin()
    def invalid_constant(token):
        raise AssertionError(f"Invalid JSON response number: {token}")
    return response.status, json.loads(response.read(), parse_constant=invalid_constant)


def get(path):
    status, data = request("GET", path)
    assert status == 200, (path, status, data)
    return data


def connect_memory():
    conn = sqlite3.connect("file:fix_regression?mode=memory&cache=shared", uri=True)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys=ON")
    return conn


def frozen_counts(conn):
    return {name: conn.execute(f"SELECT COUNT(*) FROM {name}").fetchone()[0]
            for name in ("items", "observations", "metric_points")}


def check_empty(conn):
    counts = frozen_counts(conn)
    assert counts == {"items": 119, "observations": 0, "metric_points": 0}, counts
    snap = get("/api/snapshot")
    assert len(snap["items"]) == counts["items"]
    assert snap["trends"] == [] and snap["new_products"]["rows"] == []
    for period in ("w1", "m1"):
        assert snap["product_rankings"][period]["rows"] == []
    return dict(counts, snapshot_date=snap["date"])


def add_points(conn, subject_type, key, metric, points):
    rows = [(f"{key}.{metric}.{i}", subject_type, key, metric, value, when)
            for i, (when, value) in enumerate(points)]
    conn.executemany("INSERT INTO metric_points"
                     "(id,subject_type,subject_key,metric,value,observed_at)"
                     " VALUES (?,?,?,?,?,?)", rows)


def check_product_windows(conn):
    # Fixed clock crosses a year boundary. No member on the boundary may count twice.
    add_points(conn, "product", "month", "downloads", [
        ("2027-01-01", 150), ("2026-12-01", 100), ("2026-11-30", 999)])
    add_points(conn, "product", "week", "downloads", [
        ("2026-12-28", 80), ("2027-01-04", 120), ("2027-01-06", 999)])
    for name, date in (("monthStart", "2027-01-01"), ("weekStart", "2027-01-04")):
        add_points(conn, "product", name, "downloads", [(date, 4)])
    for name in ("noBasis", "partial"):
        add_points(conn, "product", name, "downloads", [("2026-12-30", 0), ("2027-01-04", 50)])
    for metric, previous, current in (("revenue", 100, 105), ("ad_count", 10, 20)):
        add_points(conn, "product", "partial", metric,
                   [("2026-12-30", previous), ("2027-01-04", current)])
    conn.commit()
    month = get("/api/product-rankings?period=m1")
    week = get("/api/product-rankings?period=w1")
    m = {r["product"]: r for r in month["rows"]}
    w = {r["product"]: r for r in week["rows"]}
    assert m["month"]["score"] == 0.5 and "month" not in w
    assert w["week"]["score"] == 0.5
    assert "monthStart" not in m and "weekStart" not in w
    assert "noBasis" not in w
    zero = next(r for r in week["unranked"] if r["product"] == "noBasis")
    assert zero["zero_base"] == ["downloads"]
    partial = w["partial"]
    assert partial["zero_base"] == ["downloads"]
    assert partial["weights"] == {"revenue": 0.8, "ad_count": 0.2}
    assert partial["score"] == 0.24
    return {"as_of": CalendarClock.now(app.TZ_SH).isoformat(),
            "month_previous_start": "2026-12-01", "month_current_start": "2027-01-01",
            "week_previous_start": "2026-12-28", "week_current_start": "2027-01-04",
            "month_score": m["month"]["score"], "week_score": w["week"]["score"],
            "zero_base_omitted_from_ranking": zero["zero_base"],
            "partial_product_weights": partial["weights"], "partial_product_score": partial["score"]}


def check_material_windows(conn):
    fixtures = {
        "weeklyOnly": [("2027-01-02 20:00:00", 50), ("2026-12-31", 25)],
        "decline48h": [("2027-01-05", 50), ("2026-12-30", 10), ("2027-01-04", 100)],
        "rise48h": [("2027-01-05", 20), ("2026-12-30", 90), ("2027-01-04", 10)],
        "steady": [("2027-01-04", 30), ("2027-01-05", 30)],
        "zeroStart": [("2027-01-03 15:00:00", 0), ("2027-01-05", 50)],
        "single": [("2027-01-04", 40)],
    }
    for key, points in fixtures.items():
        add_points(conn, "creative", key, "est_exposure", points)
    conn.commit()
    actual = {}
    for period in ("h48", "w1", "d2", "d7"):
        body = get("/api/trends?period=" + period)
        actual[period] = [row["subject_key"] for row in body["trends"]]
    assert actual["h48"] == ["rise48h", "steady", "decline48h"], actual
    assert actual["w1"] == ["decline48h", "weeklyOnly", "steady", "rise48h"], actual
    assert actual["d2"] == actual["h48"] and actual["d7"] == actual["w1"]
    union = {r["subject_key"]: r for r in get("/api/snapshot")["trends"]}
    assert union["weeklyOnly"]["trend_h48"] is None
    assert union["zeroStart"]["zero_base_h48"] and union["zeroStart"]["trend_h48"] is None
    return {"ranked": actual, "weekly_only_48h_percent": union["weeklyOnly"]["trend_h48"],
            "zero_start_48h_percent": union["zeroStart"]["trend_h48"]}


def check_input(conn):
    start = frozen_counts(conn)["metric_points"]
    statuses = {}
    for label, value in (("nan", "NaN"), ("positive_infinity", "Infinity"),
                         ("negative_infinity", "-Infinity"), ("overflow", "1e309"),
                         ("quoted_nonfinite", '"NaN"')):
        body = ('{"subject_type":"product","subject_key":"validation",'
                '"metric":"downloads","value":' + value + '}').encode()
        status, _ = request("POST", "/api/metrics", body)
        assert status == 400, (label, status)
        statuses[label] = status
    status, _ = request("POST", "/api/metrics", length=2**20 + 1)
    assert status == 413, status
    statuses["above_1_MiB"] = status
    assert frozen_counts(conn)["metric_points"] == start
    valid = {"subject_type":"product", "subject_key":"validation", "metric":"downloads", "value":12.5}
    at_limit = json.dumps(valid).encode().ljust(2**20, b" ")
    status, result = request("POST", "/api/metrics", at_limit)
    assert status == 201 and result["ok"] is True
    assert frozen_counts(conn)["metric_points"] == start + 1
    return {"rejected": statuses, "rejected_rows_written": 0, "finite_value_status": status,
            "accepted_body_bytes": len(at_limit)}


def main():
    if not __debug__:
        raise RuntimeError("Run the checks without Python -O")
    assert hashlib.sha256(DB.read_bytes()).hexdigest() == EXPECTED_DB
    with contextlib.closing(connect_memory()) as keeper:
        with contextlib.closing(sqlite3.connect(DB.as_uri() + "?mode=ro&immutable=1", uri=True)) as source:
            source.backup(keeper)
        with (patch.object(app, "connect", connect_memory),
              patch.object(app, "datetime", CalendarClock),
              patch.object(app, "DATA_DIR", ROOT / "evidence_FIX"),
              patch.object(app, "ThreadingHTTPServer") as listener,
              patch.object(app, "init_schema", wraps=app.init_schema) as init):
            with contextlib.redirect_stdout(io.StringIO()):
                app.main()
            listener.return_value.serve_forever.assert_called_once()
            assert init.call_count == 1
            evidence = {"frozen_snapshot": check_empty(keeper),
                        "product_windows": check_product_windows(keeper),
                        "material_windows": check_material_windows(keeper),
                        "input_validation": check_input(keeper)}
            assert init.call_count == 1
            evidence["init_schema_calls_through_startup_and_requests"] = init.call_count
    evidence["source_db_sha256_after"] = hashlib.sha256(DB.read_bytes()).hexdigest()
    assert evidence["source_db_sha256_after"] == EXPECTED_DB
    inputs = (ROOT / "app" / "server.py", DB, Path(__file__).resolve())
    evidence["inputs_sha256"] = {p.relative_to(ROOT).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
                                 for p in inputs}
    evidence["result"] = "PASS"
    report = Path(__file__).with_name("backend_results.json")
    report.write_text(json.dumps(evidence, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"PASS {report.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
