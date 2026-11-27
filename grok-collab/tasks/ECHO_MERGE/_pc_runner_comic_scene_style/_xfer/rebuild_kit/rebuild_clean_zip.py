# -*- coding: utf-8 -*-
"""Rebuild official box_sync_topic_comic_nav_clean.zip bitwise (sha256=69956cac...).
Sources: S5d zip (unchanged dist/site files) + extras/ (3 overlays, reports, shots).
"""
from __future__ import annotations
import hashlib, json, sys, zipfile
from pathlib import Path

EXPECT = "69956cac92268affe44bb90e1b38f5582251e92562a76564b7a25f5a76de0625"
S5D_SHA = "1816ae5c28b56d290eac97968a303f646348400036b4d2baeae315a5e348f238"

def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for c in iter(lambda: f.read(1024 * 1024), b""):
            h.update(c)
    return h.hexdigest()

def sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()

def main() -> int:
    kit = Path(sys.argv[1]).resolve()
    s5d_path = Path(sys.argv[2]).resolve()
    out = Path(sys.argv[3]).resolve()
    man = json.loads((kit / "manifest.json").read_text(encoding="utf-8"))
    extras = kit / "extras"
    if sha256_file(s5d_path) != S5D_SHA:
        print("S5D_SHA_MISMATCH", sha256_file(s5d_path))
        return 2
    s5d = zipfile.ZipFile(s5d_path)
    if out.exists():
        out.unlink()
    with zipfile.ZipFile(out, "w") as z:
        for m in man["members"]:
            name = m["name"]
            if m["source"] == "s5d":
                data = s5d.read(name)
            else:
                p = extras / name
                if not p.is_file():
                    print("MISSING_EXTRA", name)
                    return 3
                data = p.read_bytes()
            got = sha256_bytes(data)
            if got != m["sha256"]:
                print("MEMBER_SHA_MISMATCH", name, got)
                return 4
            info = zipfile.ZipInfo(filename=name, date_time=tuple(m["date_time"]))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.create_system = m["create_system"]
            info.create_version = m["create_version"]
            info.extract_version = m["extract_version"]
            info.flag_bits = m["flag_bits"]
            info.external_attr = m["external_attr"]
            info.internal_attr = m["internal_attr"]
            z.writestr(info, data, compress_type=zipfile.ZIP_DEFLATED, compresslevel=6)
    got = sha256_file(out)
    print("WROTE", out, "size", out.stat().st_size, "sha256", got)
    if got != EXPECT:
        print("CLEAN_ZIP_SHA_MISMATCH")
        return 5
    print("CLEAN_ZIP_SHA_OK")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
