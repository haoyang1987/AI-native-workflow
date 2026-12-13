"""Re-encode only affected variants. Preserve all prior films, checks and measurements."""
from concurrent.futures import ThreadPoolExecutor
import fcntl
import json
from pathlib import Path
from time import monotonic

from qa import digest,inspect,write
from titles import OCR_REGIONS


def repair(out, aesthetic):
    from matrix import execute
    with (out/".repair.lock").open("a+") as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        summary=json.loads((out/"matrix.json").read_text())
        if "plan_sha256" in summary:
            manifest=out/"matrix-plan.json"
            if (digest(manifest)!=summary["plan_sha256"] or
                    digest(out/"input.spec.json")!=json.loads(manifest.read_bytes())["spec_sha256"]):
                raise ValueError("Frozen inputs changed")
            for row in summary["items"]:
                if digest(row["hook"]["path"])!=row["hook"]["sha256"]:
                    raise ValueError("Hook content changed")
        if not (out/"matrix-first-pass.json").exists():
            write(out/"matrix-first-pass.json",summary)
        history=summary.get("revisions",[])
        if len(history)>=2:
            raise ValueError("Two remediation passes exhausted; human review required")
        scores={}
        if aesthetic:
            decision=json.loads(aesthetic.read_text())
            if decision["status"]!="REVISE":
                raise ValueError("Aesthetic remediation requires a REVISE receipt")
            scores={r["id"]:r for r in decision["result"]["reviews"]}
            current={i["id"]:i for i in summary["items"]}
            pairs=list(zip(decision["media_ids"],decision["sheet_sha256"]))
            if set(scores)!={k for k,_ in pairs} or any(k not in current or digest(current[k]["contact_sheet"])!=h for k,h in pairs):
                raise ValueError("Aesthetic correction must match the reviewed contact sheets")
            ids={row["id"] for row in summary["items"]}
            if not scores or not set(scores)<=ids:
                raise ValueError("Review references media outside this staging batch")
        work=[]
        manual=[]
        for item in summary["items"]:
            adjustments={}
            if aesthetic:
                review=scores.get(item["id"])
                if not review: continue
                low={k for k,v in review["scores"].items() if v<7}
                if not low: continue
                if not review.get("edits") or low-{"hook","cta_hud","separation"}:
                    manual.append(item["id"])
                    continue
                adjustments={"larger_titles":bool(low & {"hook","cta_hud"}),
                             "actor_contrast":"separation" in low}
            elif not item["ok"]:
                checks=json.loads(Path(item["qa"]).read_text())["checks"]
                failed={k for k,v in checks.items() if not v["pass"]}
                if failed-{"audio","ocr"}:
                    manual.append(item["id"])
                    continue
                if "ocr" in failed: adjustments["larger_titles"]=True
                if "audio" in failed: adjustments["audio_gain_delta"]=-16-checks["audio"]["lufs"]
            if adjustments: work.append((item,adjustments))
        if not work:
            return {"ok":not manual,"manual":manual,"changed":0}
        dest=out/"revisions"/f"r{len(history)+1}"
        (dest/"videos").mkdir(parents=True)
        start=monotonic()
        def rerender(entry):
            old,adjust=entry
            hook=int(old["master"].split("-")[0][1:])-1
            job=hook,old["story"],old["rig"],old["lang"]
            if not aesthetic and set(adjust)=={"larger_titles"}:
                # Vision can miss an entire line in a crowded frame. Re-decode
                # the unchanged film and read its authored caption region first.
                prior=json.loads(Path(old["qa"]).read_text())
                if digest(old["path"])!=prior["sha256"]:
                    raise ValueError("Previous film no longer matches its QA")
                expected={s["time"]:s["expected"] for s in prior["checks"]["ocr"]["samples"]}
                target=dest/"verify-original"/old["id"]
                checked=inspect(old["path"],old["rig"],target,expected,20,OCR_REGIONS)
                if checked["ok"]:
                    result=dict(old,qa=str(target/"qa.json"),contact_sheet=checked["contact_sheet"],
                                remediation="reverified identical film; Vision caption region",ok=True)
                    write(target/"item.json",result)
                    return result
            return execute(job,dest,summary.get("external_hooks",[]),summary.get("palette"),out/"bodies",adjust)
        with ThreadPoolExecutor(4) as pool:
            updated={item["id"]:item for item in pool.map(rerender,work)}
        summary["items"]=[updated.get(item["id"],item) for item in summary["items"]]
        summary["ok"]=all(i["ok"] for i in summary["items"])
        history.append({"receipt":str(aesthetic) if aesthetic else "technical QA",
                        "items":list(updated),"manual":manual,"seconds":round(monotonic()-start,3),
                        "adjustments":{i["id"]:a for i,a in work}})
        summary["revisions"]=history
        write(out/"matrix.json",summary)
        return {"ok":summary["ok"] and not manual,"updated":list(updated),"manual":manual}
