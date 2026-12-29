#!/usr/bin/env python3
import hashlib, pathlib, sys
app, logp = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
want = {
    "config.json": "82b5c6442a70a293a0fcddb06b057b99671802dfb9bf43f2ea4fd404e9c5d4ed",
    "serve.mjs": "092f9d10fe06afacc6a3ad10b3a3aaf15c2c57855f81af4e88fdcd5e7900dced",
    "index.html": "ac9b76d8777e070c35148f54793094b41714cd35c1370b3f7dd70bbdeb083e8d",
    "src/version.js": "11d775874f5febba103c782246e41dab3e54f58f1d779727035d7beb2daa00da",
    "src/main.js": "25e08924eb0562985087a5f4fc2f14931be3adf872b17b98a7ac0b03f460c028",
}
errs = []
lines = []

def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()

for rel, w in want.items():
    fp = app / rel
    if not fp.exists():
        errs.append("missing:" + rel)
        lines.append("MISSING " + rel)
        continue
    got = sha(fp)
    ok = got.lower() == w.lower()
    lines.append(("OK" if ok else "FAIL") + " " + rel + " " + got)
    if not ok:
        errs.append("sha_mismatch:" + rel)

zip_path = app.parent / "WEB_GAME_AI_RESKIN_006_v0.3_app.zip"
zw = "d848109d5b2b28067ea2520df80f72c63ac13071991c24f7e93381405f38b899"
if zip_path.exists():
    zg = sha(zip_path)
    ok = zg.lower() == zw
    lines.append(("OK" if ok else "FAIL") + " zip " + zg)
    if not ok:
        errs.append("zip_sha_mismatch")
else:
    lines.append("MISSING zip")
    errs.append("missing_zip")

logp.write_text("\n".join(lines) + "\n", encoding="utf-8")
sys.exit(1 if errs else 0)
