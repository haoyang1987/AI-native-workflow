#!/usr/bin/env python3
"""Serve the read-only K2 catalogue, or build the double-click preview from SQLite."""
import argparse
from contextlib import closing
import hashlib
import json
import mimetypes
from pathlib import Path
import sqlite3
import sys
from tempfile import NamedTemporaryFile
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlsplit

OUT = Path(__file__).resolve().parents[1]
DB = OUT / "data" / "library.sqlite"
PREVIEW = OUT / "preview"
ASSETS = OUT / "app"
TYPES = {"video", "direction", "daily", "research"}

def read_catalog():
    # The mode flag also prevents a missing DB from being recreated as an empty file.
    with closing(sqlite3.connect(DB.as_uri() + "?mode=ro", uri=True)) as conn:
        items = [json.loads(row[0]) for row in conn.execute(
            "SELECT payload FROM items ORDER BY position, kind, id")]
        indexed = conn.execute("SELECT count(*) FROM export_index").fetchone()[0]
    counts = {kind: sum(item["kind"] == kind for item in items) for kind in sorted(TYPES)}
    return {"version": "v8.3.2", "counts": counts, "indexed": indexed, "items": items}

def catalog_bytes():
    return json.dumps(read_catalog(), ensure_ascii=False, separators=(",", ":")).encode("utf-8")

def get_resource(target):
    path = urlsplit(target).path
    if path == "/api/catalog":
        return 200, "application/json; charset=utf-8", catalog_bytes()
    if path in ("/", "/preview/", "/preview/index.html"):
        file = PREVIEW / "index.html"
    elif path in {"/app/" + n for n in ("library.js", "library.css", "player.js", "player.css", "icon.png")}:
        file = ASSETS / path.split("/")[-1]
    elif path.startswith("/app/covers/") and path.count("/") == 3 and path.endswith(".webp"):
        file = ASSETS / "covers" / path.split("/")[-1]
    else:
        return 404, "text/plain; charset=utf-8", "找不到这个页面".encode()
    if not file.is_file():
        return 404, "text/plain; charset=utf-8", "文件不存在".encode()
    content_type = mimetypes.guess_type(file.name)[0] or "application/octet-stream"
    if file.suffix in {".js", ".html", ".css"}:
        content_type += "; charset=utf-8"
    return 200, content_type, file.read_bytes()

class Preview(BaseHTTPRequestHandler):
    def do_GET(self):
        self.respond(send_body=True)

    def do_HEAD(self):
        self.respond(send_body=False)

    def respond(self, send_body):
        status, mime, body = get_resource(self.path)
        self.send_response(status)
        self.send_header("Content-Type", mime)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Referrer-Policy", "no-referrer")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Cache-Control", "no-cache")
        self.end_headers()
        if send_body:
            self.wfile.write(body)

class StdioConnection:
    """A single HTTP exchange on stdin/stdout for hosts without a listening socket."""
    def makefile(self, mode, buffering=None):
        return sys.stdin.buffer if "r" in mode else sys.stdout.buffer

    def sendall(self, data):
        sys.stdout.buffer.write(data)
        sys.stdout.buffer.flush()

def main():
    p = argparse.ArgumentParser(description="K2 创意参考库本地预览")
    p.add_argument("--bind", default="127.0.0.1")
    p.add_argument("--port", type=int, default=8788)
    choice = p.add_mutually_exclusive_group()
    choice.add_argument("--snapshot", action="store_true", help="用 SQLite 重建双击预览的数据文件")
    choice.add_argument("--stdio", action="store_true", help="通过标准输入/输出处理一次 HTTP 请求")
    args = p.parse_args()
    if args.snapshot:
        body = catalog_bytes()
        dest = PREVIEW / "catalog.js"
        with NamedTemporaryFile(dir=PREVIEW, delete=False) as stream:
            temp = Path(stream.name)
        try:
            temp.write_bytes(b"window.K2_CATALOG=" + body + b";\n")
            temp.replace(dest)
        finally:
            temp.unlink(missing_ok=True)
        print(f"{dest.name}  catalogue sha256={hashlib.sha256(body).hexdigest()}")
        return
    if args.stdio:
        Preview(StdioConnection(), ("127.0.0.1", 0), None)
        return
    # Fail visibly on a port conflict. Never take over or stop an existing service.
    if args.port == 8090:
        p.error("8090 为原工作台保留，请选择独立端口")
    try:
        with ThreadingHTTPServer((args.bind, args.port), Preview) as server:
            print(f"http://{args.bind}:{server.server_port}/preview/", flush=True)
            server.serve_forever()
    except KeyboardInterrupt:
        pass
    except (OSError, sqlite3.Error) as exc:
        p.exit(1, f"预览启动失败：{exc}\n")

if __name__ == "__main__":
    main()
