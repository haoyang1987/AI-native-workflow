"""Verify and extract the zip, then start its actual loopback HTTP handler for runtime checks."""
import argparse
import hashlib
import importlib.util
import json
import subprocess
import sys
import threading
from http.client import HTTPConnection
from pathlib import Path, PurePosixPath
from tempfile import mkdtemp
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
PREFIX = '006_v1.3_playable'


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def main():
    cli = argparse.ArgumentParser()
    cli.add_argument('zip')
    cli.add_argument('evidence')
    cli.add_argument('--http-only', action='store_true')
    args = cli.parse_args()
    archive = (ROOT / args.zip).resolve()
    output = (ROOT / args.evidence).resolve()
    output.mkdir(parents=True, exist_ok=True)
    extract = Path(mkdtemp(prefix='unpacked-v1_3-', dir=ROOT))
    with ZipFile(archive) as package:
        assert not package.testzip(), 'CRC error'
        names = package.namelist()
        for name in names:
            path = PurePosixPath(name)
            assert path.parts[0] == PREFIX and '..' not in path.parts and '\\' not in name, name
        package.extractall(extract)
    unpacked = extract / PREFIX
    assert (unpacked / 'start.cmd').is_file() and (unpacked / 'index.html').is_file()
    identity = json.loads((unpacked / 'audit/build.json').read_bytes())
    for entry in identity['build_files']:
        assert sha256((unpacked / entry['path']).read_bytes()) == entry['sha256'], entry
    assert sha256(json.dumps(identity['build_files'], separators=(',', ':')).encode('utf-8')) == identity['build_sha']

    spec = importlib.util.spec_from_file_location('packaged_server', unpacked / 'serve.py')
    launcher = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(launcher)
    with launcher.LocalServer(('127.0.0.1', 0), launcher.Handler) as server:
        thread = threading.Thread(target=server.serve_forever)
        thread.start()
        try:
            conn = HTTPConnection('127.0.0.1', server.server_port, timeout=15)
            http = []
            for url, path in sorted(launcher.STATIC.items()):
                conn.request('GET', url)
                response = conn.getresponse()
                data = response.read()
                assert response.status == 200, url
                assert data == path.read_bytes(), url
                mime = response.getheader('Content-Type')
                if path.suffix in ('.ts', '.js', '.mjs'):
                    assert mime.startswith('text/javascript'), (url, mime)
                if path.suffix == '.glb':
                    assert mime == 'model/gltf-binary' and data[:4] == b'glTF', url
                http.append({'url': url, 'status': response.status, 'type': mime, 'bytes': len(data),
                             'sha256': sha256(data)})
            conn.request('GET', '/README.txt')
            response = conn.getresponse()
            response.read()
            assert response.status == 404
            conn.close()
            for path in (unpacked / 'src').rglob('*.ts'):
                subprocess.run(['node', '--input-type=module', '--check'],
                               input=path.read_bytes(), check=True, cwd=ROOT)
            summary = {'archive': archive.name, 'zip_sha256': sha256(archive.read_bytes()),
                       'zip_size': archive.stat().st_size, 'zip_entries': names, 'unpacked': str(unpacked),
                       'identity': identity, 'http': http}
            (output / 'package-http.json').write_text(json.dumps(summary, indent=2) + '\n', encoding='utf-8')
            print('Package and loopback HTTP:', archive.name, len(http), 'routes checked', flush=True)
            if not args.http_only:
                url = f'http://127.0.0.1:{server.server_port}'
                subprocess.run(['node', 'tools/verify-packed-runtime.mjs', str(unpacked), url, str(output)],
                               check=True, cwd=ROOT)
        finally:
            server.shutdown()
            thread.join()


if __name__ == '__main__':
    sys.exit(main())
