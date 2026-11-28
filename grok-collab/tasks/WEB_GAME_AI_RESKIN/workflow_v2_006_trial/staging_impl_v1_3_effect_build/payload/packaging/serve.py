"""Offline, loopback-only launcher for the 006 review package."""
import argparse
import os
import socket
import webbrowser
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent
STATIC = {'/': ROOT / 'index.html', '/index.html': ROOT / 'index.html',
          '/audit/build': ROOT / 'audit/build.json',
          '/inputs/CONFIG_APPROVED_SNAPSHOT.json': ROOT / 'inputs/CONFIG_APPROVED_SNAPSHOT.json'}
for directory in ('src', 'node_modules', 'assets'):
    for file in (ROOT / directory).rglob('*'):
        if file.is_file():
            STATIC['/' + file.relative_to(ROOT).as_posix()] = file


class Handler(SimpleHTTPRequestHandler):
    extensions_map = {**SimpleHTTPRequestHandler.extensions_map,
                      '.ts': 'text/javascript; charset=utf-8',
                      '.js': 'text/javascript; charset=utf-8',
                      '.mjs': 'text/javascript; charset=utf-8',
                      '.json': 'application/json; charset=utf-8',
                      '.glb': 'model/gltf-binary'}

    def send_head(self):
        path = STATIC.get(urlsplit(self.path).path)
        if path is None:
            self.send_error(404)
            return None
        file = path.open('rb')
        self.send_response(200)
        self.send_header('Content-Type', self.guess_type(str(path)))
        self.send_header('Content-Length', str(path.stat().st_size))
        self.send_header('Cache-Control', 'no-store')
        self.end_headers()
        return file


class LocalServer(ThreadingHTTPServer):
    allow_reuse_address = False

    def server_bind(self):
        if hasattr(socket, 'SO_EXCLUSIVEADDRUSE'):
            self.socket.setsockopt(socket.SOL_SOCKET, socket.SO_EXCLUSIVEADDRUSE, 1)
        super().server_bind()


def main():
    cli = argparse.ArgumentParser()
    cli.add_argument('--port', type=int, default=8066)
    cli.add_argument('--no-open', action='store_true')
    args = cli.parse_args()
    try:
        server = LocalServer(('127.0.0.1', args.port), Handler)
    except OSError as error:
        if args.port != 8066 or error.errno not in (48, 98, 10013, 10048):
            raise
        server = LocalServer(('127.0.0.1', 0), Handler)
    with server:
        url = f'http://127.0.0.1:{server.server_port}/'
        print('Open in Chrome or Edge:', url, flush=True)
        if not args.no_open:
            try:
                if os.name == 'nt':
                    os.startfile(url)
                else:
                    webbrowser.open(url)
            except OSError:
                print('Open the address above in Chrome or Edge.', flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == '__main__':
    main()
