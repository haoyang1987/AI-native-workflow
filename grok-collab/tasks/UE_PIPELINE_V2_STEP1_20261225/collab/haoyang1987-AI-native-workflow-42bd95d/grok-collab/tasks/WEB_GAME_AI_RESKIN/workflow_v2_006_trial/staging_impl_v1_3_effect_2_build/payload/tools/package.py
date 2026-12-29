"""Assemble the offline review zip from the workspace sources."""
import argparse
import base64
import hashlib
import json
import re
import subprocess
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parents[1]
PREFIX = '006_v1.3_playable/'
RAPIER = 'node_modules/@dimforge/rapier3d-compat/rapier.mjs'
STATIC_FILES = (
    'index.html', 'inputs/CONFIG_APPROVED_SNAPSHOT.json',
    'assets/k2/hero.glb', 'assets/k2/survivor.glb',
    'node_modules/three/build/three.module.js', 'node_modules/three/build/three.core.js',
    'node_modules/three/examples/jsm/loaders/GLTFLoader.js',
    'node_modules/three/examples/jsm/utils/BufferGeometryUtils.js',
    'node_modules/three/examples/jsm/utils/SkeletonUtils.js', 'node_modules/three/LICENSE',
    'node_modules/three/package.json',
    RAPIER, 'node_modules/@dimforge/rapier3d-compat/package.json'
)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def serialize(obj):
    return json.dumps(obj, separators=(',', ':'), ensure_ascii=False).encode('utf-8')


def build_identity(sources):
    paths = ['src/main.ts', 'src/boot.ts', 'src/audit.ts']
    paths += [path for path in sources if path.startswith(('src/data/', 'src/sim/'))]
    files = [{'path': path, 'sha256': sha(sources[path].encode('utf-8'))} for path in sorted(paths)]
    rapier = (ROOT / RAPIER).read_bytes()
    wasm, = re.findall(rb'\bAGFzbQE[A-Za-z0-9+/]+={0,2}', rapier)
    return {'build_sha': sha(serialize(files)), 'build_files': files,
            'rapier_wasm_sha': sha(base64.b64decode(wasm)), 'rapier_module_sha': sha(rapier)}


def main():
    args = argparse.ArgumentParser()
    args.add_argument('filename', nargs='?', default='006_v1.3_playable.zip')
    target = ROOT / args.parse_args().filename
    entries = {rel: ROOT / rel for rel in STATIC_FILES}
    paths = sorted(file.relative_to(ROOT).as_posix() for file in (ROOT / 'src').rglob('*.ts'))
    compile_sources = subprocess.check_output(['node', 'tools/package-sources.mjs', *paths], cwd=ROOT)
    sources = json.loads(compile_sources)
    for name in ('start.cmd', 'serve.py', 'README.txt'):
        entries[name] = ROOT / 'packaging' / name
    gap_list = ROOT / 'PACKAGE_GAPS_IMPLEMENT_v1_3.md'
    if gap_list.is_file():
        entries[gap_list.name] = gap_list
    identity = build_identity(sources)
    with ZipFile(target, 'x', ZIP_DEFLATED, compresslevel=7) as archive:
        for name, source in sorted(entries.items()):
            archive.write(source, PREFIX + name)
        for name, source in sources.items():
            archive.writestr(PREFIX + name, source.encode('utf-8'))
        archive.writestr(PREFIX + 'audit/build.json', serialize(identity))
    print(target, target.stat().st_size, sha(target.read_bytes()))


if __name__ == '__main__':
    main()
