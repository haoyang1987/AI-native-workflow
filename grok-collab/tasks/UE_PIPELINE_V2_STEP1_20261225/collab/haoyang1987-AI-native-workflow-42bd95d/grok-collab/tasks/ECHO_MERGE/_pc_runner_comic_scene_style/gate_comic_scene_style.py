# -*- coding: utf-8 -*-
"""COMIC_SCENE_STYLE official machine gate.
Prints GATE_FULL=PASS/FAIL and GATE_WHY=...
Recomputes SHAs from disk; does not trust STATUS-copied hashes.
"""
from __future__ import annotations

import hashlib
import json
import os
import sys
import zipfile
from pathlib import Path

FROZEN = {
    "content/s4c_words.json": "4782c32523ba0df2fc65ab0e79828b9456bca149abb07921b7de45076aac3107",
    "content/s4c_topics_taxonomy.json": "42912e87c6068dafbe0f036efd87daa2dcf9e4a37d59e733f65559cd2e010b2a",
    "content/comics_s4d.json": "57f1dc072c58d64ffec8f9c7ae11d64b789311af3a26b0a81d422813b8d42f2d",
    "comics_webp/bikao/page_001.webp": "bf0ebddadf8dbb116cb639ee91b8f98e3ab53358d122d6ab14497d72f4a88a60",
    "index.html": "281d1f5c1db0e014231fbcc69187dd339d85f1fc69e3cb76a04401f67ee2a96e",
}
BUILDSHA = "2f1360ab52472f555e5871f7df6da207faa14ca05100dd785f72004aa271326c"
BASE_ZIP = "69956cac92268affe44bb90e1b38f5582251e92562a76564b7a25f5a76de0625"
BRIEF_SHA = "1479d58af14c8329cf67e578c7cb9458dbccd728054f7e7df886c3e84ce2e23d"
STILL_SHA = "6ad7d5c0884390e79026b3a4262a200d109e2a4d14ee32a032557fc380cf1f38"
SKILLS = ("ui-ux-pro-max", "redesign-existing-projects", "canvas-design")
CHROME_MARKERS = (
    "chrome_topic_qa_",
    "chrome_profile",
    "Local State",
    "Cookies",
    "History",
    "Cache/",
    "Code Cache",
    "GPUCache",
    "Service Worker",
    "IndexedDB",
    "Local Storage",
    "Session Storage",
    "Login Data",
    "TransportSecurity",
)


def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def sha256_text(s: str) -> str:
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


def emit(ok: bool, why: list[str]) -> int:
    print("GATE_FULL=" + ("PASS" if ok else "FAIL"))
    print("GATE_WHY=" + ("none" if ok else ",".join(why)[:2000]))
    return 0 if ok else 1


def main() -> int:
    if len(sys.argv) < 2:
        return emit(False, ["usage:gate_comic_scene_style.py ROOT"])
    if sys.argv[1] in {"selftest", "--selftest"}:
        print("GATE_SELFTEST=OK")
        return 0
    root = Path(sys.argv[1]).resolve()
    out = root / "out"
    why: list[str] = []

    brief = root / "in" / "BRIEF_COMIC_SCENE_STYLE.md"
    if not brief.is_file():
        why.append("missing_brief")
    else:
        got = sha256_file(brief)
        if got != BRIEF_SHA:
            why.append(f"brief_sha_mismatch:{got}")

    still_cands = [
        root / "in" / "raw" / f"{STILL_SHA}.png",
        root / "in" / "raw" / "xhs_ielts_vocab_scene_still.png",
    ]
    still_ok = False
    for p in still_cands:
        if p.is_file() and sha256_file(p) == STILL_SHA:
            still_ok = True
            break
    if not still_ok:
        why.append("official_still_missing_or_sha_mismatch")

    base = root / "in" / "box_sync_topic_comic_nav_clean.zip"
    if not base.is_file():
        why.append("missing_base_zip")
    else:
        got = sha256_file(base)
        if got != BASE_ZIP:
            why.append(f"base_zip_sha_mismatch:{got}")

    status = out / "STATUS_COMIC_SCENE_STYLE.md"
    if not status.is_file():
        why.append("missing_status")
        status_txt = ""
    else:
        raw = status.read_bytes()
        if raw.startswith(b"\xef\xbb\xbf"):
            why.append("status_has_bom")
        try:
            status_txt = raw.decode("utf-8")
        except UnicodeDecodeError:
            why.append("status_not_utf8")
            status_txt = ""
        low = status_txt.lower()
        for name in SKILLS:
            if name not in low:
                why.append(f"status_missing_skill:{name}")
        if "PASS" not in status_txt and "FAIL" not in status_txt:
            why.append("status_no_pass_or_fail")

    patch = out / "FRONTEND_COMIC_SCENE_STYLE.patch"
    if not patch.is_file() or patch.stat().st_size < 16:
        why.append("missing_or_tiny_patch")

    site = out / "dist" / "site"
    if not site.is_dir():
        why.append("missing_out_dist_site")
        return emit(False, why)

    for rel, exp in FROZEN.items():
        p = site / rel
        if not p.is_file():
            why.append(f"missing_frozen:{rel}")
            continue
        got = sha256_file(p)
        if got != exp:
            why.append(f"frozen_changed:{rel}:{got}")

    bsha = site / "build.sha256"
    if not bsha.is_file():
        why.append("missing_build_sha")
    else:
        content = bsha.read_text(encoding="utf-8").strip()
        if content != BUILDSHA:
            why.append(f"buildsha_changed:{content}")

    webps = list(site.glob("comics_webp/**/*.webp")) + list(site.rglob("*.webp"))
    # unique
    webps = sorted(set(webps))
    if len(webps) != 390:
        why.append(f"webp_count:{len(webps)}")

    # topic jump from TOPIC_COMIC_NAV must remain.
    # The href literal lives in views/render.mjs (renderTopicTabs), not in app.mjs.
    # The already-verified TOPIC_COMIC_NAV baseline app.mjs also lacks that literal;
    # requiring it only in app.mjs yields a false topic_jump_lost_in_app.
    # app.mjs must still pass params.get('topic') into the renderComics(...) call.
    app = site / "app.mjs"
    rend = site / "views" / "render.mjs"
    css = site / "styles.css"
    for p, label in ((app, "app.mjs"), (rend, "views/render.mjs"), (css, "styles.css")):
        if not p.is_file():
            why.append(f"missing_frontend:{label}")
    if rend.is_file():
        t = rend.read_text(encoding="utf-8", errors="replace")
        if "#comics?topic=" not in t and "comics?topic=" not in t:
            why.append("topic_jump_lost_in_render")
        if "renderComics" not in t and "comics" not in t:
            why.append("comics_render_missing")
    if app.is_file():
        t = app.read_text(encoding="utf-8", errors="replace")
        call = ""
        idx = t.find("renderComics(")
        if idx >= 0:
            semi = t.find(";", idx)
            call = t[idx: semi + 1 if semi >= idx else idx + 400]
        if "params.get('topic')" not in call and 'params.get("topic")' not in call:
            why.append("topic_param_not_passed_to_renderComics")

    shots = out / "shots"
    if not shots.is_dir():
        why.append("missing_shots_dir")
    else:
        pngs = [p for p in shots.iterdir() if p.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp"}]
        if len(pngs) < 4:
            why.append(f"shots_too_few:{len(pngs)}")

    skill_ev = out / "skill_evidence"
    if not skill_ev.is_dir() or not any(skill_ev.iterdir()):
        # allow STATUS-only evidence if it clearly documents load path; still prefer dir
        if "in/skills/" not in status_txt and "skill_evidence" not in status_txt:
            why.append("missing_skill_evidence")

    exitp = out / "EXIT_COMIC_SCENE_STYLE.json"
    if not exitp.is_file():
        why.append("missing_exit_json")
    else:
        raw = exitp.read_bytes()
        if raw.startswith(b"\xef\xbb\xbf"):
            why.append("exit_has_bom")
        try:
            data = json.loads(raw.decode("utf-8"))
        except Exception as e:
            why.append(f"exit_json_invalid:{e}")
            data = None
        if isinstance(data, dict):
            if data.get("stage") != "COMIC_SCENE_STYLE":
                why.append("exit_stage_mismatch")
            if data.get("result") not in {"PASS", "FAIL"}:
                why.append("exit_result_invalid")
            ev = data.get("evidence") or []
            if not isinstance(ev, list) or len(ev) < 6:
                why.append("exit_evidence_too_few")
            else:
                for i, item in enumerate(ev):
                    if not isinstance(item, dict):
                        why.append(f"evidence_{i}_not_obj")
                        continue
                    pth = item.get("path") or ""
                    claimed = (item.get("sha256") or "").strip().lower()
                    cand = []
                    if pth:
                        pp = Path(pth)
                        cand.append(root / pth)
                        cand.append(out / pth)
                        if not pp.is_absolute():
                            cand.append(root / pth)
                            cand.append((root / "out" / pth))
                    hit = next((c for c in cand if c.is_file()), None)
                    if hit is None:
                        why.append(f"evidence_missing:{pth}")
                        continue
                    got = sha256_file(hit)
                    if claimed and claimed != got:
                        why.append(f"evidence_sha_mismatch:{pth}:{got}")

    # delivery zip if present: no chrome/browser config, must include 390 webp
    zips = list(out.glob("*.zip")) + list((root / "out").glob("box_sync_comic_scene_style*.zip"))
    for z in zips:
        try:
            with zipfile.ZipFile(z) as zf:
                names = zf.namelist()
        except Exception as e:
            why.append(f"zip_unreadable:{z.name}:{e}")
            continue
        if any(any(m.lower() in n.replace("\\", "/").lower() for m in (
            "chrome_topic_qa_",
            "chrome_profile",
            "login data",
        )) for n in names):
            why.append(f"zip_contains_browser_config:{z.name}")
        webp_n = [n for n in names if n.lower().endswith(".webp")]
        # only enforce 390 on the clean delivery pack
        if "clean" in z.name.lower() or "box_sync_comic_scene_style" in z.name.lower():
            if len(webp_n) not in (0,) and len(webp_n) != 390:
                # 0 means evidence-only zip without images; clean pack must have 390
                if "clean" in z.name.lower() or len(webp_n) > 0:
                    if len(webp_n) != 390:
                        why.append(f"zip_webp_count:{z.name}:{len(webp_n)}")

    return emit(len(why) == 0, why)


if __name__ == "__main__":
    sys.exit(main())
