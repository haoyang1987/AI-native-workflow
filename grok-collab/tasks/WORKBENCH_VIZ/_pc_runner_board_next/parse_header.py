
import json, re, sys
from pathlib import Path
roll = Path(r"C:\Users\Administrator\.codex\sessions\2026\11\26\rollout-2026-11-26T19-21-46-01a21797-0ec4-73a0-86a4-cde27355f0a7.jsonl")
print("ROLL_EXISTS", roll.exists(), "SIZE", roll.stat().st_size if roll.exists() else 0)
model = effort = tier = session = cwd = None
hits = []
with roll.open("r", encoding="utf-8", errors="replace") as f:
    for i, line in enumerate(f, 1):
        if "thread_settings" in line or "reasoning_effort" in line or '"model"' in line:
            try:
                obj = json.loads(line)
            except Exception:
                obj = None
            if obj is not None:
                def walk(x, path=""):
                    global model, effort, tier, session, cwd
                    if isinstance(x, dict):
                        if "model" in x and isinstance(x["model"], str) and x["model"].startswith("gpt-"):
                            model = x["model"]
                            if "reasoning_effort" in x: effort = x["reasoning_effort"]
                            if "service_tier" in x: tier = x["service_tier"]
                            hits.append((i, path, {k:x.get(k) for k in ("model","reasoning_effort","service_tier","cwd","workdir")}))
                        for k,v in x.items():
                            if k in ("cwd","workdir","working_directory") and isinstance(v,str):
                                if cwd is None or "board_next" in v: cwd = v
                            if k in ("session_id","thread_id") and isinstance(v,str) and v.startswith("01"):
                                session = v
                            walk(v, path+"."+k)
                    elif isinstance(x, list):
                        for j,v in enumerate(x[:50]):
                            walk(v, path+f"[{j}]")
                walk(obj)
            if len(hits) >= 8:
                break
print("MODEL", model)
print("EFFORT", effort)
print("TIER", tier)
print("SESSION", session)
print("CWD", cwd)
print("HITS", len(hits))
for h in hits[:8]:
    print("HIT", h)
# also mention board_next
text_head = roll.read_text(encoding="utf-8", errors="replace")[:2000]
print("HAS_BOARD_NEXT", "board_next" in text_head or "board_next" in roll.read_text(encoding="utf-8", errors="replace"))
