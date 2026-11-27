"""打包 v0.2，校验解压后的本机服务。唯一参数为同构建的完整救援输入日志。"""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
from urllib.request import urlopen
import os
from zipfile import ZipFile, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "out"
EVIDENCE = ROOT / "evidence"
ZIP = OUT / "WEB_GAME_AI_RESKIN_006_v0.2.zip"


def digest(data):
    return hashlib.sha256(data).hexdigest()


files = {name: OUT / name for name in ("index.html", "serve.mjs", "README.md")}
for folder in ("assets/k2", "licenses"):
    for p in sorted((OUT / folder).iterdir()):
        if p.is_file() and not p.name.startswith("."):
            files[str(p.relative_to(OUT))] = p
models = [name for name in files if name.endswith(".glb")]
assert len(models) == 2 and "assets/k2/SOURCES.json" in files
sample = Path(sys.argv[1]).resolve()
log = json.loads(sample.read_text())
assert log["build"].startswith("006-v0.2-") and log["build"].encode() in files["index.html"].read_bytes()
assert any(event["type"] == "rescue" for event in log["events"])
files["samples/rescue-inputs.json"] = sample

with ZipFile(ZIP, "w", compression=ZIP_DEFLATED, compresslevel=8) as bundle:
    for name, p in files.items():
        bundle.write(p, name)
contents = {name: {"bytes": p.stat().st_size, "sha256": digest(p.read_bytes())} for name, p in files.items()}

with tempfile.TemporaryDirectory() as tmp, ZipFile(ZIP) as archive:
    assert archive.testzip() is None and set(archive.namelist()) == set(contents)
    for name, item in contents.items():
        assert digest(archive.read(name)) == item["sha256"], name
    archive.extractall(tmp)
    server = subprocess.Popen(["node", "serve.mjs"], cwd=tmp, env={**os.environ, "PORT": "0"},
                              stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    try:
        line = server.stdout.readline().strip()
        address = line.removeprefix("本机试玩 ")
        assert address.startswith("http://127.0.0.1:"), line
        requests = []
        for name in ["index.html", *models]:
            target = "/" if name == "index.html" else "/" + name
            with urlopen(address + target, timeout=15) as r:
                payload = r.read()
                assert r.status == 200 and digest(payload) == contents[name]["sha256"], target
                if name.endswith(".glb"):
                    assert payload[:4] == b"glTF" and r.headers.get_content_type() == "model/gltf-binary"
                requests.append({"path": target, "status": r.status, "content_type": r.headers.get_content_type(), "bytes": len(payload)})
    finally:
        server.terminate()
        server.wait(timeout=10)

report = {"result": "PASS", "file": str(ZIP.relative_to(ROOT)), "bytes": ZIP.stat().st_size,
          "sha256": digest(ZIP.read_bytes()), "contents": contents, "fresh_extraction_http": requests}
(EVIDENCE / "package-check.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
print(report["file"], report["bytes"], report["sha256"])
