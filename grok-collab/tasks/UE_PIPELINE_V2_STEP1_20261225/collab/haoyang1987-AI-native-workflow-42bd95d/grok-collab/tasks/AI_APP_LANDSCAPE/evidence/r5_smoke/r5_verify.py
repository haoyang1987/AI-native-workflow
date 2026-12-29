#!/usr/bin/env python3
from pathlib import Path
import hashlib, json, stat
home = Path.home()
env = home / ".dispatcher.env"
vals = {}
for line in env.read_text(encoding="utf-8").splitlines():
    if "=" in line and not line.startswith("#"):
        k, v = line.split("=", 1)
        vals[k.strip()] = v.strip()
print("openid_match", vals.get("FEISHU_OWNER_OPEN_ID") == "ou_8145d79426096fdcc0e374b4f5c33ac5")
print("mode", oct(stat.S_IMODE(env.stat().st_mode)))
print("keys", ",".join(sorted(vals.keys())))
for f in [
    home / "aal-dispatch/evidence_r5/r5_smoke_report.json",
    home / "aal-dispatch/evidence_r5/r5_write_openid_and_smoke.py",
    home / "aal-dispatch/rules.json",
]:
    print(f.name, hashlib.sha256(f.read_bytes()).hexdigest(), f.stat().st_size)
rules = json.loads((home / "aal-dispatch/rules.json").read_text(encoding="utf-8"))
print("enabled", rules["rules"][0]["enabled"])
ps1 = Path("/mnt/c/Users/Administrator/agent_autoloop_install/run_autoloop_install.ps1")
txt = ps1.read_text(encoding="utf-8", errors="replace")
print("runner_sha", hashlib.sha256(ps1.read_bytes()).hexdigest())
print("runner_workspace_write", "workspace-write" in txt)
print("runner_danger", "danger-full-access" in txt)
print(Path(home / "aal-dispatch/evidence_r5/r5_smoke_report.json").read_text(encoding="utf-8"))
