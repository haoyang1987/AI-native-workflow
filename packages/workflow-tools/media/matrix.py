"""Render 12 creative masters x two native rigs x two subtitle languages into staging."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from plan import build, options, DEFAULT
import json
import re
from pathlib import Path
import subprocess
from time import monotonic
import sys

from qa import FFMPEG, FFPROBE, SIZES, digest, inspect, run, vision_tool, write
from titles import HOOKS, STORIES, OCR_REGIONS, titles

HERE = Path(__file__).resolve().parent


def execute(job, out, external, palette=None, body_root=None, adjustments=None):
    adjustments=adjustments or {}
    hook, story, rig, lang = job
    group = f"H{hook+1}-{story}"
    name = f"{group}-{rig}-{lang}"
    media = out/"videos"/(name+".mp4")
    qa_dir = out/"checks"/name
    qa_dir.mkdir(parents=True)
    width, height = SIZES[rig]
    origin, offset, _ = HOOKS[hook]
    body_dir = body_root or out/"bodies"
    native = body_dir/origin/(rig+".mp4")
    cut = external[hook] if external else None
    hook_input = Path(cut["path"]).resolve() if cut else native
    # Local fallback cuts four distinct gameplay beats from native bodies.
    # The same native gameplay sound bed fills any silent external hook.
    hook_info=json.loads(run([FFPROBE,"-v","error","-show_streams","-of","json",hook_input]).stdout)
    use_hook_audio=any(s["codec_type"]=="audio" for s in hook_info["streams"])
    seg_start=0 if cut else offset
    target=body_dir/story/(rig+".mp4")
    # Keep the native camera composition and HUD throughout each local hook.
    # The four distinct source intervals already encode four different openings.
    crop = (f"scale={width}:{height}" if not cut else
            f"scale={width}:{height}:force_original_aspect_ratio=increase,crop={width}:{height}")
    samples=titles(qa_dir/"titles.ass",hook,story,rig,lang,palette,adjustments)
    idx=0 if use_hook_audio else 2
    video_filter=(f"[0:v]trim=duration=3,setpts=PTS-STARTPTS,fps=60,{crop},setsar=1,format=yuv420p[h];"
        "[1:v]setpts=PTS-STARTPTS,setsar=1,format=yuv420p[b];"
        "[h][b]concat=n=2:v=1:a=0,ass=titles.ass[v]")
    audio_filter=(f"[{idx}:a]atrim=duration=3,asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo[ha];"
        "[1:a]atrim=duration=17,asetpts=PTS-STARTPTS[ba];[ha][ba]concat=n=2:v=0:a=1")
    args=[FFMPEG,"-nostdin","-filter_complex_threads","1","-threads","2","-ss",seg_start,
          "-i",hook_input,"-threads","2","-i",target]
    if not use_hook_audio:
        args += ["-ss",offset,"-i",native]
    meter=run([*args,"-hide_banner","-nostats","-filter_complex",audio_filter+
        ",loudnorm=I=-16:print_format=json[a]","-map","[a]","-f","null","-"]).stderr
    input_i=float(json.loads(re.search(r'\{\s*"input_i"[^}]+\}',meter)[0])["input_i"])
    gain=-16-input_i+adjustments.get("audio_gain_delta",0)
    vf=video_filter+";"+audio_filter+f",volume={gain:.3f}dB[a]"
    if adjustments.get("actor_contrast"):
        vf=vf.replace("ass=titles.ass","eq=contrast=1.08:brightness=.015,ass=titles.ass")
    args += ["-v","error"]
    args += ["-filter_complex",vf,"-map","[v]","-map","[a]","-t","20","-c:v","h264_videotoolbox",
             "-allow_sw","0","-constant_bit_rate","1","-b:v","11M","-g","60","-bf","0","-profile:v","high",
             "-realtime","0","-prio_speed","1","-colorspace","bt709","-color_primaries","bt709",
             "-color_trc","iec61966-2-1","-color_range","tv","-c:a","aac","-ar","48000","-ac","2",
             "-b:a","192k","-movflags","+faststart","-n",media]
    start=monotonic()
    with (qa_dir/"encoder.log").open("w") as log:
        subprocess.run(list(map(str,args)), cwd=qa_dir, stdout=log, stderr=log, check=True)
    encode_s=monotonic()-start
    q=inspect(media,rig,qa_dir,samples,20,OCR_REGIONS)
    item={"id":name,"master":group,"story":story,"rig":rig,"lang":lang,"path":str(media),
          "qa":str(qa_dir/"qa.json"),"contact_sheet":q["contact_sheet"],"ok":q["ok"],
          "sha256":q["sha256"],"verify":str(body_dir/story/"verify.json"),
          "encode_seconds":round(encode_s,3),"qa_seconds":round(monotonic()-start-encode_s,3),
          "hook":{"source":cut["source"] if cut else "local-native-gameplay", "path":str(hook_input),
                  "offset":seg_start,"duration":3,"sha256":digest(hook_input)}}
    write(qa_dir/"item.json", item)
    print(json.dumps({"id":name,"ok":q["ok"],"failed":[k for k,v in q["checks"].items() if not v["pass"]]}),flush=True)
    return item


def main(root, hooks=None, creative=None, scope="full", masters=None, spec=None):
    plan=build(scope, masters, creative, spec)
    out=Path(root).resolve()
    out.mkdir(parents=True,exist_ok=True)
    for name in ["videos","checks","bodies","matrix.json","matrix-plan.json","input.spec.json"]:
        if (out/name).exists():
            raise ValueError(f"Existing production output {out/name}; use a new staging directory")
    external=json.loads(Path(hooks).read_text()) if hooks else []
    if hooks and (not isinstance(external,list) or len(external)!=4):
        raise ValueError("Expected four positions H1..H4; null selects the corresponding local hook")
    unique=set()
    for index,row in enumerate(external,1):
        if row is None:
            continue
        if not isinstance(row,dict) or row.get("id")!=f"H{index}":
            raise ValueError(f"Hook position {index} must contain H{index} or null")
        p=Path(row["path"]).resolve()
        if not p.is_file() or not row.get("source"):
            raise ValueError("Hook path and source required")
        info=json.loads(run([FFPROBE,"-v","error","-show_streams","-of","json",p]).stdout)
        video=next((s for s in info["streams"] if s["codec_type"]=="video"),None)
        if not video or float(video.get("duration",0))<3:
            raise ValueError(f"Hook shorter than 3 seconds: {row['id']}")
        sha=digest(p)
        if sha in unique: raise ValueError("Duplicate external hook bytes")
        unique.add(sha)
        row["path"]=str(p)
    hook_mode={0:"local-gameplay",4:"external"}.get(len(unique),"mixed")
    palette=plan["palette"]
    creative_status="PASS" if creative else "NO_RECEIPT"
    if palette:
        write(out/"creative-palette.json",palette)
    staged=out/"input.spec.json"
    staged.write_bytes(Path(spec or DEFAULT).read_bytes())
    if digest(staged)!=plan["spec_sha256"]:
        raise ValueError("Spec changed before staging")
    write(out/"matrix-plan.json",plan)
    start=monotonic()
    (out/"videos").mkdir()
    vision_tool()
    with (out/"bodies.log").open("w") as log:
        subprocess.run(["node",HERE/"bodies.mjs",out/"bodies","--plan",out/"matrix-plan.json"],stdout=log,stderr=log,check=True)
    body_time=monotonic()-start
    jobs=[job["args"] for job in plan["jobs"]]
    with ThreadPoolExecutor(4) as pool:
        items=list(pool.map(lambda j:execute(j,out,external,palette),jobs))
    passed=sum(i["ok"] for i in items)
    record={"ok":passed==len(jobs),"scope":scope,"plan_sha256":digest(out/"matrix-plan.json"),"items":items,"creative_masters":len({i["master"] for i in items}),
            "distribution_specs":len(items),"first_pass":passed,"first_pass_rate":passed/len(items),
            "composition_lanes":4,"body_seconds":round(body_time,3),"wall_seconds":round(monotonic()-start,3),
            "external_hooks":external,"creative_status":creative_status,"palette":palette,"hook_seconds":3,"gameplay_seconds":17,"hook_mode":hook_mode}
    write(out/"matrix-first-pass.json",record)
    write(out/"matrix.json",record)
    print(json.dumps({k:v for k,v in record.items() if k!="items"}))
    return record


if __name__=="__main__":
    cli=argparse.ArgumentParser(__doc__)
    cli.add_argument("--out",required=True)
    cli.add_argument("--hooks")
    options(cli)
    repairs=cli.add_mutually_exclusive_group()
    repairs.add_argument("--repair-failed",action="store_true")
    repairs.add_argument("--grade-edits",type=Path)
    args=cli.parse_args()
    if args.repair_failed or args.grade_edits:
        if args.creative or args.hooks or args.spec or args.scope!="full" or args.masters:
            cli.error("Repair only uses the existing matrix inputs")
        from repair import repair
        sys.exit(0 if repair(Path(args.out).resolve(),args.grade_edits)["ok"] else 1)
    sys.exit(0 if main(args.out,args.hooks,args.creative,args.scope,args.masters,args.spec)["ok"] else 1)
