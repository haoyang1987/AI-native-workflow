import json
import traceback
from pathlib import Path
from dispatch import run

manifest = Path(__file__).resolve().parents[1] / "source_manifest.json"
names = json.loads(manifest.read_text(encoding="utf-8"))["sources"]
results = []
for name in names:
    print("BEGIN", name, flush=True)
    try:
        st = run(name)
        results.append({"source": name, "ok": True, "status": st})
    except Exception as ex:
        traceback.print_exc()
        results.append({"source": name, "ok": False, "error": str(ex)})
        print("FAIL", name, ex, flush=True)
print("ALL_SOURCES_DONE", flush=True)
out = Path(__file__).resolve().parents[1] / "admin_fetch_results.json"
out.write_text(json.dumps(results, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
