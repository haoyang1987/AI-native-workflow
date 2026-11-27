import json
from pathlib import Path
d = Path("/workspace/tasks/K2_006A01/_pc_stage_g1_flail_r15/collect")

fb = json.loads((d / "furniture_break.json").read_text(encoding="utf-8-sig"))
print("=== furniture_break keys ===")
print(list(fb.keys()))
for k, v in fb.items():
    if not isinstance(v, (dict, list)):
        print(f"FB {k}={v}")

def find_values(obj, needles, path=""):
    hits = []
    if isinstance(obj, dict):
        blob = path + " " + " ".join(map(str, obj.keys()))
        if any(n in blob or n in json.dumps(obj, ensure_ascii=False)[:500] for n in []):
            pass
        name = str(obj.get("name") or obj.get("object") or obj.get("id") or obj.get("item") or "")
        if any(n in name or n in path for n in needles):
            scalars = {k: obj[k] for k in obj if not isinstance(obj[k], (dict, list))}
            hits.append((path or name, scalars))
        for k, v in obj.items():
            hits.extend(find_values(v, needles, path + "/" + str(k)[:60]))
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            if i > 200:
                break
            hits.extend(find_values(v, needles, path + f"[{i}]"))
    return hits

needles = ["CHAIR_OFFICE.004", "visual_verification", "all_fragments_landed", "landing"]
# also print furniture list if present
for key in ["items", "furniture", "objects", "baselines", "results", "contacts", "failures", "landing", "summary"]:
    if key in fb:
        v = fb[key]
        print(f"--- {key} type={type(v).__name__} ---")
        if isinstance(v, list):
            print("len", len(v))
            if v and isinstance(v[0], dict):
                print("item0 keys", list(v[0].keys()))
        elif isinstance(v, dict):
            print("keys", list(v.keys())[:40])
            scalars = {k: v[k] for k in v if not isinstance(v[k], (dict, list))}
            print("scalars", json.dumps(scalars, ensure_ascii=False)[:1500])

# dump a short pretty of top-level structure sizes
for k, v in fb.items():
    if isinstance(v, list):
        print(f"len {k}={len(v)}")
    elif isinstance(v, dict):
        print(f"dict {k} keys={list(v.keys())[:20]}")

ws = json.loads((d / "wall_shard_front_r15.json").read_text(encoding="utf-8-sig"))
print("=== wall_shard_front keys ===")
print(list(ws.keys()))
for k, v in ws.items():
    if not isinstance(v, (dict, list)):
        print(f"WS {k}={v}")
    elif isinstance(v, dict):
        scalars = {kk: vv for kk, vv in v.items() if not isinstance(vv, (dict, list))}
        if scalars:
            print(f"WS.{k}", json.dumps(scalars, ensure_ascii=False)[:1500])

cw = json.loads((d / "chair_contact_witness_r15.json").read_text(encoding="utf-8-sig"))
print("=== chair_contact_witness ===")
print(json.dumps(cw, ensure_ascii=False, indent=2)[:4000])
