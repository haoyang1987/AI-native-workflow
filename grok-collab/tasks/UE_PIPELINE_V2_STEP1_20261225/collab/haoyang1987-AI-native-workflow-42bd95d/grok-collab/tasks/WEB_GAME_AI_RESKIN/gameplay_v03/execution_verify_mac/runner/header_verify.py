#!/usr/bin/env python3
import json, sys, pathlib, os

(
    out,
    flag,
    mm,
    me,
    want_tier,
    htier,
    sid,
    cpid,
    rpid,
    hok,
    ddl,
    wd,
    mid,
    sbx,
    hwd,
    appr,
    cli_ver,
    cver,
    exe,
    forbidden,
    rawp,
) = sys.argv[1:]

errs = []
if mm != "gpt-6.2-astra":
    errs.append("model=" + mm)
if me != "ultra":
    errs.append("effort=" + me)
forbidden_ids = forbidden.split()
if sid in forbidden_ids:
    errs.append("forbidden_resume_session=" + sid)
if not sid or sid.lower() in ("", "none", "pending"):
    errs.append("missing_session")

sbx_l = (sbx or "").lower()
if "danger-full-access" in sbx_l or "danger_full_access" in sbx_l:
    errs.append("sandbox_danger_full_access")
if "read-only" in sbx_l or "read_only" in sbx_l or sbx_l.startswith("read only"):
    errs.append("sandbox_readonly")
if "workspace-write" not in sbx_l:
    errs.append("sandbox_not_workspace_write:" + sbx)
if hwd and os.path.realpath(hwd) != os.path.realpath(wd):
    errs.append("workdir_mismatch:" + hwd)

tier_found = htier.strip() if htier.strip() else ""
tier_source = "header" if htier.strip() else ""
resume_flag = False
rollout_path = ""
home = pathlib.Path.home()
sess_root = home / ".codex" / "sessions"
cands = []
if sess_root.exists() and sid:
    cands = list(sess_root.rglob("*" + sid + "*.jsonl")) + list(sess_root.rglob("*" + sid + "*"))

def walk(o, acc):
    if isinstance(o, dict):
        for k, v in o.items():
            lk = str(k).lower()
            if lk in ("service_tier", "service-tier", "servicetier") and not acc.get("tier"):
                acc["tier"] = str(v)
            if lk in ("resumed", "resume_from", "parent_session", "resumed_from"):
                acc["resume"] = True
            walk(v, acc)
    elif isinstance(o, list):
        for i in o[:80]:
            walk(i, acc)

for p in cands:
    if not p.is_file():
        continue
    rollout_path = str(p)
    try:
        data = p.read_text(encoding="utf-8", errors="replace")[:400000]
        for line in data.splitlines()[:120]:
            try:
                obj = json.loads(line)
            except Exception:
                continue
            acc = {}
            walk(obj, acc)
            if acc.get("tier") and not tier_found:
                tier_found = str(acc["tier"])
                if not tier_source:
                    tier_source = "rollout"
            if acc.get("resume"):
                resume_flag = True
    except Exception:
        pass
    break

raw = ""
if rawp and pathlib.Path(rawp).exists():
    raw = pathlib.Path(rawp).read_text(encoding="utf-8", errors="replace")

for line in raw.splitlines():
    low = line.lower()
    if "service" in low and ("priority" in low or low.endswith("fast") or ": fast" in low):
        errs.append("priority_or_fast_in_header_line:" + line.strip())

if not tier_found:
    tier_found = want_tier
    if not tier_source:
        tier_source = "cli_flag_default_header_silent"
elif tier_found.strip().lower() not in ("default", want_tier.lower()):
    errs.append("tier=" + tier_found)

if resume_flag:
    errs.append("rollout_resume_hint")

doc = {
    "stage": "VERIFY_MAC",
    "header_ok_time": hok,
    "deadline_time": ddl,
    "timezone": "Asia/Shanghai",
    "model": mm,
    "reasoning_effort": me,
    "service_tier": tier_found or want_tier,
    "service_tier_source": tier_source or "cli_flag_default_header_silent",
    "session_id": sid,
    "new_session_not_resume": (not resume_flag) and (sid not in forbidden_ids),
    "not_resume_of": forbidden_ids,
    "codex_pid": int(cpid),
    "runner_pid": int(rpid),
    "workdir": wd,
    "header_workdir": hwd,
    "machine": "HaoyangMacBook Pro",
    "machineId": mid,
    "sandbox": sbx,
    "approval": appr,
    "cli_version_header": cli_ver,
    "codex_version": cver,
    "codex_exe": exe,
    "rollout_path": rollout_path,
    "header_ok": (len(errs) == 0),
    "header_errors": errs,
}

with open(out, "w", encoding="utf-8") as f:
    json.dump(doc, f, ensure_ascii=False, indent=2)
    f.write("\n")

flagp = pathlib.Path(flag)
if errs:
    flagp.write_text("HEADER_FAIL " + ",".join(errs) + "\n", encoding="utf-8")
    sys.exit(1)
flagp.write_text("HEADER_OK " + hok + " session=" + sid + " deadline=" + ddl + "\n", encoding="utf-8")
print("HEADER_OK")
