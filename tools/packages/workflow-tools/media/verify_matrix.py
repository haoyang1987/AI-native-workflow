"""Independent matrix audit: verify the 48 file identities and sample visuals without subtitles."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from collections import Counter
from itertools import combinations, product
import json
from pathlib import Path
import subprocess

from qa import FFMPEG,SIZES,digest,write

STORIES=("rush","close","rally")
CHECKS={"format","cadence","bitrate","picture","audio","ocr"}


def region_samples(video, timestamps):
    # Exclude the authored title at 17%, subtitle at 86% and native HUD bands.
    # Scale a central grayscale crop before comparing to suppress H.264 noise.
    stamps=[]
    for t in timestamps:
        args=[str(FFMPEG),"-nostdin","-v","error","-ss",str(t),"-i",str(video),
              "-frames:v","1","-an","-vf","crop=iw*0.80:ih*0.48:iw*.10:ih*.25,scale=32:48:flags=area",
              "-f","rawvideo","-pix_fmt","gray","pipe:1"]
        data=subprocess.run(args,capture_output=True,check=True).stdout
        if len(data)!=32*48: raise ValueError("Empty decoded video crop")
        stamps.append(data)
    return b"".join(stamps)


def visual_diff(rows):
    return {a+"/"+b:round(sum(abs(x-y) for x,y in zip(rows[a],rows[b]))/len(rows[a]),3)
            for a,b in combinations(rows,2)}


def audit(path, scope="full", masters=None):
    base=Path(path).resolve()
    matrix=json.loads((base/"matrix.json").read_text(encoding='utf-8'))
    items=matrix["items"]
    expected={(f"H{h}-{s}",r,l) for h,s,r,l in product(range(1,5),STORIES,SIZES,["EN","ZH"])}
    if matrix.get("scope","full") != scope or (scope == "selected") != bool(masters):
        raise ValueError("Incorrect scope or missing selected master IDs")
    if scope == "selected":
        if len(set(masters)) != len(masters) or not set(masters) <= {m for m,_,_ in expected}:
            raise ValueError("Invalid master selection")
        expected={e for e in expected if e[0] in masters}
    elif scope == "preview":
        expected={e for e in expected if e[1:] == ("4x5","EN")}
    elif scope != "full":
        raise ValueError("Unknown scope")
    actual={(i["master"],i["rig"],i["lang"]) for i in items}
    if (actual != expected or len(items) != len(expected) or
            len({str(Path(i["path"]).resolve()) for i in items}) != len(items) or
            any(i["id"] != "-".join([i["master"],i["rig"],i["lang"]]) or
                i["story"] != i["master"].split("-")[1] for i in items)):
        raise ValueError("Matrix identity mismatch")
    if "plan_sha256" in matrix:
        manifest = base/"matrix-plan.json"
        plan=json.loads(manifest.read_bytes())
        if (digest(manifest) != matrix["plan_sha256"] or plan["scope"] != scope or
                digest(base/"input.spec.json") != plan["spec_sha256"] or
                {j["id"] for j in plan["jobs"]} != {i["id"] for i in items}):
            raise ValueError("Plan or spec mismatch")
    elif scope != "full":
        raise ValueError("Partial output without plan")
    def valid(i):
        q=json.loads(Path(i["qa"]).read_text(encoding='utf-8'))
        v=json.loads(Path(i["verify"]).read_text(encoding='utf-8'))
        checks=q["checks"]
        if "file_size" in checks:
            if checks["file_size"].get("bytes") != Path(i["path"]).stat().st_size or checks["file_size"]["bytes"] > 100_000_000:
                return False
        return (i["ok"] is True and q["ok"] is True and set(checks) in (CHECKS, CHECKS | {"file_size"}) and all(j["pass"] is True for j in checks.values())
                and digest(i["path"])==q["sha256"]==i["sha256"] and digest(i["contact_sheet"])==q["contact_sheet_sha256"]
                and v["ok"] is True and v["project"]=="k2-007a01-"+i["story"] and len(v["replay"]["stateSha"])>=2
                and len(set(v["replay"]["stateSha"]))==1 and digest(i["hook"]["path"])==i["hook"]["sha256"]
                and checks["format"]["size"]==list(SIZES[i["rig"]]) and checks["cadence"]["frames"]==1200
                and len(checks["ocr"]["samples"])==5 and all(row["pass"] for row in checks["ocr"]["samples"]))
    with ThreadPoolExecutor(4) as pool: all_valid=list(pool.map(valid,items))
    if scope != "full":
        return dict(ok=all(all_valid),scope=scope,specs=len(items),hash_and_qa_passed=sum(all_valid),
                    full_matrix_audited=False, human_review="pending")
    canonical={i["master"]:i for i in items if i["rig"]=="4x5" and i["lang"]=="EN"}
    hooks={f"H{i}":region_samples(canonical[f"H{i}-rush"]["path"],[.5,1.5,2.5]) for i in range(1,5)}
    bodies={s:region_samples(canonical["H1-"+s]["path"],[14,15.5,17.5,18.5]) for s in STORIES}
    hook_proofs={};body_proofs={}
    for master,row in canonical.items():
        hook_proofs[master]=(row["hook"]["sha256"],row["hook"]["offset"])
        body_proofs[master]=digest(base/"bodies"/row["story"]/"4x5.mp4")
    traces={s:json.loads((base/"bodies"/s/"4x5.mp4.json").read_text(encoding='utf-8')) for s in STORIES}
    narrative={"rush": traces["rush"]["bossHP"]==0 and traces["rush"]["alive"]==30 and traces["rush"]["heroLoss"]==0,
               "close": traces["close"]["bossHP"]==8 and traces["close"]["alive"]==0,
               "rally": traces["rally"]["bossHP"]==0 and traces["rally"]["alive"]==14 and traces["rally"]["heroLoss"]==16
                        and traces["rally"]["mutatedAt"]<traces["rally"]["victoryAt"]}
    pairs=len({(hook_proofs[m],body_proofs[m]) for m in canonical})
    hook_diffs,body_diffs=visual_diff(hooks),visual_diff(bodies)
    result={"ok":actual==expected and len(items)==48 and all(all_valid) and pairs==12 and all(narrative.values())
                  and min(hook_diffs.values())>0 and min(body_diffs.values())>0,
            "hash_and_qa_passed":sum(all_valid),"specs":len(items),"unique_hook_story_inputs":pairs,
            "outcomes":narrative,"original_first_pass":matrix["first_pass"],
            "crop_8bit_mean_absolute_difference":{"hooks":hook_diffs,"bodies":body_diffs},
            "hook_source_identity":hook_proofs,"body_source_identity":body_proofs}
    if (base/"READY_FOR_REVIEW.json").is_file():
        review_path=base/"reviews.json"
        rows=json.loads(review_path.read_text(encoding='utf-8')).get("items",{}) if review_path.is_file() else {}
        expected_ids={item["id"] for item in items}
        status=Counter(r.get("status","MISSING") for r in rows.values())
        missing=sorted(expected_ids-set(rows))
        unexpected=sorted(set(rows)-expected_ids)
        good=set(status)<={"PASS","REVISE","AESTHETIC_GATE_SKIPPED"}
        result["review_coverage"]={"ok":not missing and not unexpected and good,"statuses":dict(status),
                                   "missing_ids":missing,"unexpected_ids":unexpected}
        result["ok"]=result["ok"] and result["review_coverage"]["ok"]
    return result


if __name__=="__main__":
    cli=argparse.ArgumentParser(__doc__)
    cli.add_argument("staging")
    cli.add_argument("--out",required=True,type=Path)
    cli.add_argument("--scope",choices=["full","selected","preview"],default="full")
    cli.add_argument("--masters",nargs="+")
    opt=cli.parse_args()
    result=audit(opt.staging,opt.scope,opt.masters)
    write(opt.out,result)
    print(json.dumps({k:result[k] for k in ("ok","hash_and_qa_passed","specs","unique_hook_story_inputs","outcomes","scope") if k in result}))
    raise SystemExit(0 if result["ok"] else 1)
