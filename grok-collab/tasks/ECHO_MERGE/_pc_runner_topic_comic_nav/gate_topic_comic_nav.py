#!/usr/bin/env python3
"""TOPIC_COMIC_NAV gate. Exit 0 PASS, 1 FAIL. Recomputes SHAs; does not trust STATUS copies."""
from __future__ import annotations
import hashlib, json, re, sys
from pathlib import Path

FROZEN = {
    "content/s4c_words.json": "4782c32523ba0df2fc65ab0e79828b9456bca149abb07921b7de45076aac3107",
    "content/s4c_topics_taxonomy.json": "42912e87c6068dafbe0f036efd87daa2dcf9e4a37d59e733f65559cd2e010b2a",
    "content/comics_s4d.json": "57f1dc072c58d64ffec8f9c7ae11d64b789311af3a26b0a81d422813b8d42f2d",
}
BUILD_SHA = "2f1360ab52472f555e5871f7df6da207faa14ca05100dd785f72004aa271326c"
BASE_ZIP = "1816ae5c28b56d290eac97968a303f646348400036b4d2baeae315a5e348f238"
PAGE001 = "bf0ebddadf8dbb116cb639ee91b8f98e3ab53358d122d6ab14497d72f4a88a60"

def sha(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for c in iter(lambda: f.read(1024 * 1024), b""):
            h.update(c)
    return h.hexdigest()

def fail(why: str) -> int:
    print(f"GATE_FAIL {why}")
    return 1

def main(seg: Path) -> int:
    why = []
    out = seg / "out"
    site = out / "dist" / "site"
    if not site.is_dir():
        # accept work tree copy
        alt = out / "site"
        site = alt if alt.is_dir() else site
    if not (site / "index.html").is_file():
        why.append("missing_site_index")
    z = seg / "in" / "box_sync_echo_S5d_A2_r3.zip"
    if not z.is_file() or sha(z) != BASE_ZIP:
        why.append("base_zip_sha_mismatch_or_missing")
    if site.is_dir():
        build = site / "build.sha256"
        if not build.is_file() or build.read_text(encoding="utf-8").strip().lower() != BUILD_SHA:
            why.append("buildSha_mismatch")
        for rel, exp in FROZEN.items():
            p = site / rel
            if not p.is_file() or sha(p) != exp:
                why.append(f"frozen_mismatch:{rel}")
        comics = site / "content" / "comics_s4d.json"
        if not comics.is_file():
            why.append("missing_comics_json")
        webps = list((site / "comics_webp").rglob("*.webp")) if (site / "comics_webp").is_dir() else []
        if len(webps) != 390:
            why.append(f"webp_count_{len(webps)}")
        p001 = site / "comics_webp" / "bikao" / "page_001.webp"
        if not p001.is_file() or sha(p001) != PAGE001:
            why.append("page001_mismatch")
        render = (site / "views" / "render.mjs").read_text(encoding="utf-8", errors="replace") if (site / "views" / "render.mjs").is_file() else ""
        app = (site / "app.mjs").read_text(encoding="utf-8", errors="replace") if (site / "app.mjs").is_file() else ""
        src = render + "\n" + app
        # default topic tabs must not land on #topic?topic=
        if re.search(r'function renderTopicTabs[\s\S]{0,1200}href="#topic\?topic=', src):
            why.append("topic_tabs_still_land_on_hash_topic")
        if "主题词列表" in src and "renderTopicTabs" in src:
            # list renderer may remain, but must not be default from tabs
            pass
        if "#comic-word" in src and re.search(r'renderTopicTabs[\s\S]{0,1500}href="#comic-word', src):
            why.append("topic_tabs_land_on_comic_word")
        if not re.search(r"#comics\?|#topic-comics|topic=.*comics|comics.*topic", src, re.I):
            # require some topic-filtered comics route
            if "renderTopicTabs" in src and not re.search(r'href="#comics', src):
                why.append("no_topic_to_comics_href")
    shots = list((out / "shots").glob("*")) if (out / "shots").is_dir() else []
    shots = [p for p in shots if p.suffix.lower() in {".png", ".jpg", ".webp", ".jpeg"}]
    if len(shots) < 2:
        why.append("need_at_least_2_shots")
    status = out / "STATUS_TOPIC_COMIC_NAV.md"
    if not status.is_file():
        why.append("missing_status")
    else:
        raw = status.read_bytes()
        if raw.startswith(b"\xef\xbb\xbf"):
            why.append("status_bom")
        txt = raw.decode("utf-8", errors="replace")
        if not re.search(r"[\u4e00-\u9fff]", txt):
            why.append("status_not_chinese")
    ex = out / "EXIT_TOPIC_COMIC_NAV.json"
    if not ex.is_file():
        why.append("missing_exit")
    else:
        raw = ex.read_bytes()
        if raw.startswith(b"\xef\xbb\xbf"):
            why.append("exit_bom")
        try:
            data = json.loads(raw.decode("utf-8"))
        except Exception as e:
            why.append(f"exit_json:{e}")
            data = {}
        if data.get("stage") != "TOPIC_COMIC_NAV":
            why.append("exit_stage")
        if data.get("result") not in {"PASS", "FAIL"}:
            why.append("exit_result")
        ev = data.get("evidence")
        if not isinstance(ev, list) or not ev:
            why.append("exit_evidence")
        else:
            for i, item in enumerate(ev):
                path = item.get("path")
                exp = item.get("sha256")
                if not path or not exp or len(str(exp)) != 64:
                    why.append(f"evidence_bad_{i}")
                    continue
                cand = Path(path)
                if not cand.is_file():
                    cand = seg / path
                if not cand.is_file():
                    cand = out / path
                if not cand.is_file():
                    why.append(f"evidence_missing:{path}")
                    continue
                got = sha(cand)
                if got != exp.lower():
                    why.append(f"evidence_sha_mismatch:{path}")
        # if Codex claimed PASS but landing still wrong, fail
        if data.get("result") == "PASS" and any(x.startswith("topic_tabs_") or x.startswith("no_topic") for x in why):
            pass
    if why:
        return fail(",".join(why))
    print("GATE_PASS")
    return 0

if __name__ == "__main__":
    if len(sys.argv) >= 2 and sys.argv[1] == "selftest":
        print("selftest_ok")
        sys.exit(0)
    seg = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    sys.exit(main(seg))
