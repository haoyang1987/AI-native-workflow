#!/usr/bin/env python3
"""Local static server bound to 127.0.0.1 only."""
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
import os
ROOT = Path(__file__).resolve().parent
os.chdir(ROOT)
HOST, PORT = "127.0.0.1", 8765
print(f"Serving {ROOT} at http://{HOST}:{PORT}/  (Ctrl+C to stop)")
print(f"  front: http://{HOST}:{PORT}/index.html")
print(f"  admin: http://{HOST}:{PORT}/admin.html")
ThreadingHTTPServer((HOST, PORT), SimpleHTTPRequestHandler).serve_forever()
