# -*- coding: utf-8 -*-
"""Read-only r10 deadline inspect + evidence collect. Does not modify W."""
import os, json, hashlib, datetime, subprocess, sys, zipfile
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
sys.stderr.reconfigure(encoding="utf-8", errors="replace")

root = Path(r"C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r10")
r6 = Path(r"C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r6")
r9 = Path(r"C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r9")
dump = Path(r"C:\Users\Administrator\AppData\Local\Temp\r10_deadline_collect")
dump.mkdir(parents=True, exist_ok=True)
zip_path = Path(r"C:\Users\Administrator\AppData\Local\Temp\r10_deadline_collect.zip")

LOCK_PIDS = {
    "runner": 47836,
    "codex": 46436,
    "wrapper": 52268,
    "mcp_host": 41732,
    "mcp_blender": 36552,
}
LEFTOVER = (20640, 36816)
EXP_START = "517e044d0979af35621e41b8b4980dc3ba70675a0924c631b1654d4ee50b6c10"
EXP_G5 = "80383522af79042d8f4c1fec4b000f80b01ed9ae7038df4bef2f982c88211fd3"
EXP_BRIEF = "b051e72116345c3686fef0cbd4f24ec8ffd3f2a2482dfc2555b20c389755daf7"
EXP_R6 = "3f7cf956ff03008ff4e001d887542241d52ce82b09d92c47feb24eb169596902"
EXP_SESSION = "01a1e788-b72c-7c91-8e29-47e7a2971d48"
EXP_ZIP = "bbd78f8931dc940444da4ff2983374930f9f5c092ae0e330588e9760bb9d967c"
EXP_AGENTS = "d2b1993858b8baf4b8aa4027d0868ae471ca7c3ef298b973931657bbc3aeca96"
EXP_K2 = "6e0eb753a21f6647ee2fbc77847f207b21dfcc562028434f976cd2dfc40c6505"
EXP_R9_EXIT = "baf6953d5b727ff729482ee56aadad9baa50e86a80ec04084c6de4c3553dd579"
EXP_ASSEMBLED = "9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297"
EXP_MODULES = "17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399"

def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def sha256_bytes(data):
    return hashlib.sha256(data).hexdigest()

print("HOST=", os.environ.get("COMPUTERNAME"))
print("NOW=", datetime.datetime.now().astimezone().strftime("%Y-%m-%dT%H:%M:%S%z"))
print("EXISTS=", root.exists())
if not root.exists():
    print("W_MISSING")
    sys.exit(2)

print("===== TOP =====")
for p in sorted(root.iterdir(), key=lambda x: x.name.lower()):
    try:
        st = p.stat()
        kind = "D" if p.is_dir() else "F"
        print(f"{kind} {st.st_size:12d} {datetime.datetime.fromtimestamp(st.st_mtime).strftime('%Y-%m-%d %H:%M:%S')} {p.name}")
    except Exception as e:
        print("ERR", p, e)

print("===== KEY FLAGS =====")
for rel in [
    "RUNNING.lock",
    "EXIT_G1_FLAIL_r10.json",
    "EXIT_G1_FLAIL_r10.validation.json",
    "STATUS.md",
    "ASK_G1_FLAIL_r10.json",
    "BRIEF.md",
    "TASK.md",
    "logs/HEADER_G1_FLAIL_r10.txt",
    "logs/SESSION_G1_FLAIL_r10_START.txt",
    "logs/RUNNER_G1_FLAIL_r10_DONE.flag",
    "logs/VALIDATE.out.log",
    "logs/VALIDATE.err.log",
    "logs/POST.out.log",
    "logs/POST.err.log",
    "logs/runner_stdout.log",
    "logs/runner_launch.txt",
    "qa/blender_version.json",
    "qa/K2_006A01_g1_flail_collision_summary.json",
    "qa/K2_006A01_g1_flail_collision_frames.csv",
    "qa/collision_validator_manifest.json",
    "qa/capsule_definition_provenance.json",
    "qa/flail_bake.json",
    "qa/flail_setup.json",
    "qa/wall_impact.json",
    "qa/hero_wall_mesh_overlap.json",
    "qa/skeleton06_offset.json",
    "qa/base_sha_before.json",
    "qa/base_sha_after.json",
    "qa/cache_immediate_save_probe.json",
    "qa/cache_reopen_probe.json",
    "qa/disk_cache_manifest.json",
    "qa/furniture_break.json",
    "qa/greybox_review.json",
    "qa/g5_playback.json",
    "qa/camera_vs_ref.json",
    "out/K2_006A01_g1_flail_L7.mp4",
    "ref/run_live_playback.py",
    r"ref\collision_validator\r6_collision.py",
    "work/K2_006A01_greybox_g1_flail.blend",
]:
    p = root / rel.replace("/", os.sep)
    print(f"KEY exists={p.exists()} {rel}")

print("===== LOCK / HEADER / RUNNER TEXT =====")
for rel in [
    "RUNNING.lock",
    "logs/HEADER_G1_FLAIL_r10.txt",
    "logs/SESSION_G1_FLAIL_r10_START.txt",
    "logs/RUNNER_G1_FLAIL_r10_DONE.flag",
    "logs/VALIDATE.out.log",
    "logs/VALIDATE.err.log",
    "logs/POST.out.log",
    "logs/POST.err.log",
    "logs/runner_stdout.log",
    "logs/runner_launch.txt",
]:
    p = root / rel.replace("/", os.sep)
    print(f"----- {rel} exists={p.exists()} size={p.stat().st_size if p.exists() else 0} -----")
    if p.exists() and p.stat().st_size <= 20000:
        print(p.read_text(encoding="utf-8", errors="replace"))
    elif p.exists():
        print(p.read_text(encoding="utf-8", errors="replace")[-8000:])

print("===== PROCESSES =====")
lock_pids = set(LOCK_PIDS.values())
live_rows = []
try:
    out = subprocess.check_output("tasklist /FO CSV /NH", shell=True, text=True, errors="replace")
    wanted_names = ("codex", "blender", "python", "powershell", "pwsh", "node", "mcp")
    for line in out.splitlines():
        parts = [p.strip().strip('"') for p in line.split(",")]
        if len(parts) < 2:
            continue
        name, pid = parts[0], parts[1]
        try:
            ipid = int(pid)
        except Exception:
            continue
        if ipid in lock_pids or ipid in LEFTOVER or any(w in name.lower() for w in wanted_names):
            live_rows.append((name, ipid, " ".join(parts[2:])))
    for row in live_rows:
        print("LIVE", row)
    for tag, pid in LOCK_PIDS.items():
        found = any(r[1] == pid for r in live_rows)
        print(f"LOCK_PID {tag}={pid} alive={found}")
    for pid in LEFTOVER:
        found = any(r[1] == pid for r in live_rows)
        print(f"LEFTOVER pid={pid} alive={found} (do not touch)")
except Exception as e:
    print("tasklist error", e)

print("===== SAME-TASK CMDLINE (wmic, no kill) =====")
try:
    wmic = subprocess.check_output(
        'wmic process get ProcessId,ParentProcessId,Name,CommandLine /FORMAT:CSV',
        shell=True, text=True, errors="replace",
    )
    hit = False
    for line in wmic.splitlines():
        low = line.lower()
        if "g1_flail_r10" in low or "greybox_g1_flail_r10" in low or "01a1e788-b72c-7c91-8e29-47e7a2971d48" in low:
            if "inspect_collect_r10" in low or "r10_deadline_collect" in low:
                continue
            print("TASK_PROC", line.strip())
            hit = True
    if not hit:
        print("NO_SAME_TASK_LIVE_PROC_IN_WMIC")
except Exception as e:
    print("wmic error", e)

print("===== PORT 9876 =====")
try:
    net = subprocess.check_output('netstat -ano | findstr ":9876"', shell=True, text=True, errors="replace")
    print(net.strip() or "PORT9876_FREE")
except Exception as e:
    print("netstat error", e)

print("===== FROZEN / SOURCE SHAs =====")
checks = [
    ("W_WORK_BLEND", root / r"work\K2_006A01_greybox_g1_flail.blend", None),
    ("R9_WORK_BLEND", r9 / r"work\K2_006A01_greybox_g1_flail.blend", EXP_START),
    ("W_G5", root / r"ref\run_live_playback.py", EXP_G5),
    ("W_BRIEF", root / "BRIEF.md", None),
    ("BOX_BRIEF_EXPECT_NOTE", None, EXP_BRIEF),
    ("R6_COLLISION", r6 / r"_mcp\r6_collision.py", EXP_R6),
    ("W_R6_COPY", root / r"ref\collision_validator\r6_collision.py", EXP_R6),
    ("W_AGENTS", root / r"_rules\AGENTS.md", EXP_AGENTS),
    ("W_K2", root / r"_rules\K2.md", EXP_K2),
    ("R9_EXIT", r9 / "EXIT_G1_FLAIL_r9.json", EXP_R9_EXIT),
]
# blender zip is large; only confirm exists unless already hashed elsewhere
blender_zip = Path(r"C:\Users\Administrator\blender\blender-5.2.4-windows-x64.zip")
blender_exe = Path(r"C:\Users\Administrator\blender\blender-5.2.4-windows-x64\blender.exe")
print("BLENDER_ZIP_EXISTS", blender_zip.exists(), "EXE_EXISTS", blender_exe.exists())
# assembled/modules on mother - if listed in base_sha json we will copy those files
mother_assembled = Path(r"C:\Users\Administrator\k2_scn01\v3e_r9_build")
print("MOTHER_DIR_EXISTS", mother_assembled.exists())

sha_recs = []
for tag, p, exp in checks:
    if p is None:
        print(f"SHA_NOTE {tag} expected={exp}")
        continue
    if not p.exists():
        print(f"SHA {tag} MISSING {p}")
        sha_recs.append({"tag": tag, "path": str(p), "exists": False})
        continue
    digest = sha256_file(p)
    ok = (digest == exp) if exp else None
    print(f"SHA {tag} sha={digest} exp_ok={ok} size={p.stat().st_size} {p}")
    sha_recs.append({"tag": tag, "path": str(p), "exists": True, "sha256": digest, "exp": exp, "exp_ok": ok, "size": p.stat().st_size})

print("===== LIST qa / logs / out / ref =====")
listing = []
for dname in [".", "qa", "logs", "out", "ref", "work", "_mcp", "_rules"]:
    d = root if dname == "." else root / dname
    if not d.exists():
        print("MISSING_DIR", dname)
        continue
    iterator = d.iterdir() if dname in {".", "work"} else d.rglob("*")
    if dname == "work":
        iterator = d.rglob("*")
    for p in sorted(iterator, key=lambda x: str(x).lower()):
        if not p.is_file():
            continue
        # skip huge caches in listing detail but note them
        st = p.stat()
        rec = {
            "rel": str(p.relative_to(root)),
            "size": st.st_size,
            "mtime": datetime.datetime.fromtimestamp(st.st_mtime).strftime("%Y-%m-%d %H:%M:%S"),
        }
        listing.append(rec)
        if st.st_size > 80_000_000 or "cache" in str(p).lower() and st.st_size > 2_000_000:
            print(f"LARGE {st.st_size:12d} {rec['mtime']} {rec['rel']}")
        else:
            if dname != "work" or p.suffix.lower() in {".blend", ".json", ".txt", ".md"}:
                print(f"F {st.st_size:12d} {rec['mtime']} {rec['rel']}")

# Copy key evidence (read-only copy to temp)
copy_rels = [
    "EXIT_G1_FLAIL_r10.json",
    "EXIT_G1_FLAIL_r10.validation.json",
    "STATUS.md",
    "ASK_G1_FLAIL_r10.json",
    "RUNNING.lock",
    "BRIEF.md",
    "TASK.md",
    "qa/K2_006A01_g1_flail_collision_summary.json",
    "qa/K2_006A01_g1_flail_collision_frames.csv",
    "qa/collision_validator_manifest.json",
    "qa/capsule_definition_provenance.json",
    "qa/wall_impact.json",
    "qa/skeleton06_offset.json",
    "qa/hero_wall_mesh_overlap.json",
    "qa/flail_bake.json",
    "qa/flail_setup.json",
    "qa/base_sha_before.json",
    "qa/base_sha_after.json",
    "qa/cache_immediate_save_probe.json",
    "qa/cache_reopen_probe.json",
    "qa/disk_cache_manifest.json",
    "qa/furniture_break.json",
    "qa/greybox_review.json",
    "qa/g5_playback.json",
    "qa/camera_vs_ref.json",
    "qa/blender_version.json",
    "logs/RUNNER_G1_FLAIL_r10_DONE.flag",
    "logs/VALIDATE.out.log",
    "logs/VALIDATE.err.log",
    "logs/POST.out.log",
    "logs/POST.err.log",
    "logs/runner_stdout.log",
    "logs/runner_launch.txt",
    "logs/HEADER_G1_FLAIL_r10.txt",
    "logs/SESSION_G1_FLAIL_r10_START.txt",
    "ref/run_live_playback.py",
]
# also copy any other small qa json / py / md / csv
if (root / "qa").exists():
    for p in (root / "qa").rglob("*"):
        if p.is_file() and p.stat().st_size <= 20_000_000 and p.suffix.lower() in {".json", ".csv", ".md", ".txt", ".py", ".log"}:
            rel = str(p.relative_to(root)).replace("\\", "/")
            if rel not in copy_rels:
                copy_rels.append(rel)
if (root / "logs").exists():
    for p in (root / "logs").iterdir():
        if p.is_file() and p.stat().st_size <= 5_000_000 and p.suffix.lower() in {".json", ".txt", ".log", ".flag"}:
            rel = str(p.relative_to(root)).replace("\\", "/")
            if rel not in copy_rels:
                copy_rels.append(rel)
# collision validator tree small files
cv = root / "ref" / "collision_validator"
if cv.exists():
    for p in cv.rglob("*"):
        if p.is_file() and p.stat().st_size <= 5_000_000:
            rel = str(p.relative_to(root)).replace("\\", "/")
            if rel not in copy_rels:
                copy_rels.append(rel)

print("===== COPY TO DUMP =====")
manifest = []
for rel in copy_rels:
    src = root / rel.replace("/", os.sep)
    dst = dump / rel.replace("/", "__")
    if not src.exists():
        manifest.append({"rel": rel, "exists": False})
        print("MISSING", rel)
        continue
    data = src.read_bytes()
    digest = sha256_bytes(data)
    dst.write_bytes(data)
    st = src.stat()
    rec = {
        "rel": rel,
        "exists": True,
        "size": len(data),
        "mtime": datetime.datetime.fromtimestamp(st.st_mtime).strftime("%Y-%m-%d %H:%M:%S"),
        "sha256": digest,
    }
    manifest.append(rec)
    print(f"COPIED {digest} {len(data):8d} {rec['mtime']} {rel}")

print("===== EXTRA HASHES (work blend / mp4 / png, skip huge cache) =====")
extra = []
for p in sorted(root.rglob("*")):
    if not p.is_file():
        continue
    st = p.stat()
    rel = str(p.relative_to(root)).replace("\\", "/")
    if st.st_size > 80_000_000:
        extra.append({"rel": rel, "size": st.st_size, "mtime": datetime.datetime.fromtimestamp(st.st_mtime).strftime("%Y-%m-%d %H:%M:%S"), "skipped": True})
        print("SKIP_LARGE", rel, st.st_size)
        continue
    if p.suffix.lower() in {".blend", ".mp4", ".png", ".jpg"} or rel.startswith("out/"):
        if "cache" in rel.lower() and st.st_size > 2_000_000:
            print("CACHE", rel, st.st_size)
            continue
        digest = sha256_file(p)
        rec = {"rel": rel, "size": st.st_size, "mtime": datetime.datetime.fromtimestamp(st.st_mtime).strftime("%Y-%m-%d %H:%M:%S"), "sha256": digest}
        extra.append(rec)
        print(f"HASH {digest} {st.st_size:12d} {rec['mtime']} {rel}")

meta = {
    "host": os.environ.get("COMPUTERNAME"),
    "now": datetime.datetime.now().astimezone().isoformat(),
    "root": str(root),
    "session_expected": EXP_SESSION,
    "lock_pids": LOCK_PIDS,
    "sha_checks": sha_recs,
    "manifest": manifest,
    "listing": listing,
    "extra": extra,
}
(dump / "manifest.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8")
print("MANIFEST_SHA", sha256_file(dump / "manifest.json"))

with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as z:
    for p in dump.rglob("*"):
        if p.is_file():
            z.write(p, p.relative_to(dump))
print("ZIP", zip_path, "size", zip_path.stat().st_size, "sha", sha256_file(zip_path))
print("DONE")
