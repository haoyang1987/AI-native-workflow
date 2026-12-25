"""Rehearse a real TCP reset and controls against a disposable, isolated worker.

No production job, model, account or approval token participates in this test.
"""
import argparse
import concurrent.futures
import json
import os
from pathlib import Path
import pty
import select
import shutil
import socket
import sqlite3
import struct
import subprocess
import tempfile
import time
from lanes import birth

HERE = Path(__file__).resolve().parent
FIXTURE = '''
import argparse, hashlib, json, os, subprocess, sys, time
from pathlib import Path
p=argparse.ArgumentParser()
p.add_argument("--contract",type=Path)
p.add_argument("--job-dir",type=Path)
args=p.parse_args()
job=args.job_dir
goal=json.loads(args.contract.read_text())["goal"]
if goal=="retry":
    counter=job/"fixture-attempts"
    attempts=int(counter.read_text()) if counter.exists() else 0
    counter.write_text(str(attempts+1))
    if attempts<2:
        sys.exit(75)
if goal=="cancel":
    child=subprocess.Popen([sys.executable, "-c", "import time;time.sleep(45)"])
    (job/"fixture-child").write_text(str(child.pid))
    child.wait()
time.sleep(2.7 if goal=="lane" else 0.1)
staging=job/"staging"
gallery=staging/"staging_contact_sheet.html"
detail=staging/"detail.json"
gallery.write_text("<h1>control test fixture</h1>")
detail.write_text('{"fixture":true}')
index=[dict(path=str(p),bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest())
       for p in (gallery,detail)]
(staging/"READY_FOR_REVIEW.json").write_text(json.dumps(dict(job_id=job.name,batch_id=job.name,
    staging_only=True,gallery=gallery.name,detail=detail.name,index=index)))
'''


def run(out, retry):
    results = {}
    with tempfile.TemporaryDirectory(prefix="factoryctl-drill-") as temp:
        work = Path(temp).resolve()
        runner = work/"controller"
        runner.mkdir()
        for name in ("control.py", "lanes.py", "factoryctl", "identity.py", "validation.py", "admission.py", "process_identity.py", "task_contract.schema.json"):
            try:
                os.link(HERE/name, runner/name)
            except OSError:
                shutil.copy(HERE/name, runner/name)
        (runner/"pipelines").mkdir()
        (work/"preflight").mkdir()
        shutil.copy(HERE.parent/"preflight/preflight-check", work/"preflight/preflight-check")
        (runner/"pipelines/run.py").write_text(FIXTURE)
        cli = runner/"factoryctl"
        db = work/"data/factoryctl.sqlite"
        env = {**os.environ,"FACTORYCTL_DB":str(db)}
        calls = []

        def command(*args, expect=0, environment=env):
            t = time.monotonic()
            p = subprocess.run([str(cli),*map(str,args)],capture_output=True,env=environment,timeout=5)
            ms = round((time.monotonic()-t)*1000,2)
            calls.append(dict(command=args[0], wall_ms=ms, exit=p.returncode, bytes=len(p.stdout)))
            if p.returncode != expect:
                raise AssertionError((args[0],p.returncode,p.stdout[:400],p.stderr[:300]))
            return json.loads(p.stdout)

        def spec(goal):
            path = work/(goal+".json")
            path.write_text(json.dumps(dict(kind="playable", inputs={"variant":"ember"},goal=goal)))
            return path

        def submit(goal,key,**kw):
            return command("submit","--contract",spec(goal),"--key",key,**kw)["job_id"]

        def wait(job, terminal, limit=24):
            until=time.monotonic()+limit
            while time.monotonic()<until:
                row=con.execute("SELECT status,stage FROM jobs WHERE id=?", (job,)).fetchone()
                if row and row[0] in terminal:
                    return row
                time.sleep(.12)
            raise AssertionError(("job did not reach terminal state",job,row))

        # Drop the peer after dispatch, before the client can see the first response.
        listener=socket.socket()
        listener.bind(("127.0.0.1",0))
        listener.listen(1)
        def gateway():
            peer,_=listener.accept()
            with peer:
                key=peer.recv(100).decode()
                result=submit("disconnect",key)
                try:
                    peer.sendall(result.encode())
                except (ConnectionResetError,BrokenPipeError) as err:
                    return result,type(err).__name__
                raise AssertionError("gateway unexpectedly returned the original receipt")
        with concurrent.futures.ThreadPoolExecutor(1) as pool:
            daemon=pool.submit(gateway)
            with socket.create_connection(listener.getsockname()) as client:
                client.sendall(b"disconnect")
                client.setsockopt(socket.SOL_SOCKET,socket.SO_LINGER,struct.pack("ii",1,0))
            job,error=daemon.result()
        listener.close()
        con=sqlite3.connect(db)
        con.execute("PRAGMA query_only=ON")
        replay=[submit("disconnect","disconnect") for _ in range(3)]
        wait(job,{"ready_for_review"})
        starts=con.execute("SELECT count(*) FROM events WHERE job=? AND event='pipeline_started'",(job,)).fetchone()[0]
        assert replay==[job]*3 and starts==1
        results["reset"]={"transport_error":error,"job_id":job,"replay":replay,"pipeline_starts":starts,
                          "jobs_lost":0,"duplicate_starts":starts-1}
        command("status",job)
        artifacts=command("artifacts",job)
        assert artifacts["manifest_bytes"]<10000
        command("submit","--contract",spec("mismatch"),"--key","disconnect",expect=1)
        invalid=work/"invalid.json"
        invalid.write_text('{"kind":"playable","inputs":{"variant":"invalid"}}')
        command("submit","--contract",invalid,"--key","bad-schema",expect=1)
        fail=submit("preflight","no-tools",expect=1,environment={**env,"PATH":"/usr/bin:/bin"})
        assert command("status",fail)["status"]=="failed_preflight"
        # Child process tree, workspace cleanup and cancellation replay.
        cancelling=submit("cancel","cancel")
        marker=db.parent/"jobs"/cancelling/"fixture-child"
        until=time.monotonic()+8
        while not marker.is_file() and time.monotonic()<until:
            time.sleep(.05)
        child=int(marker.read_text())
        identity=birth(child)
        assert identity
        command("cancel",cancelling)
        command("cancel",cancelling)
        while (birth(child)==identity or (marker.parent/"work").exists()) and time.monotonic()<until:
            time.sleep(.05)
        assert birth(child)!=identity and not (marker.parent/"work").exists()
        results["cancel"]={"descendant_terminated":True,"work_removed":True}
        # Human issuance is simulated solely for this fixture through a local PTY.
        command("issue-token",job,expect=1)
        command("approve",job,"--token","invalid",expect=1)
        master,slave=pty.openpty()
        try:
            t=time.monotonic()
            proc=subprocess.Popen([cli,"issue-token",job,"--simulate"],stdin=slave,stdout=slave,stderr=slave,env=env)
            buf=b""
            while b"staging approval token" not in buf:
                if not select.select([master],[],[],3)[0]:
                    raise TimeoutError("interactive token prompt missing")
                buf+=os.read(master,4096)
            os.write(master,(job+"\n").encode())
            proc.wait(timeout=3)
            while select.select([master],[],[],.1)[0]:
                try:
                    chunk=os.read(master,4096)
                except OSError:
                    break
                if not chunk:
                    break
                buf+=chunk
            lines=[line for line in buf.splitlines() if line.startswith(b"{")]
            if not lines:
                import re
                sanitized=re.sub(rb'("token"\s*:\s*")[^"]+',rb'\1[redacted]',buf)
                raise ValueError(("fixture PTY",proc.returncode,repr(sanitized)[:350]))
            issued=json.loads(lines[-1])
            assert proc.returncode==0 and issued["scope"]=="staging-only"
            calls.append(dict(command="issue-token (fixture PTY)",wall_ms=round((time.monotonic()-t)*1000,2),
                              exit=0,bytes=len(lines[-1])+1))
        finally:
            os.close(slave)
            os.close(master)
        token=<REDACTED>"token")
        gallery=Path(artifacts["gallery"])
        before=gallery.read_bytes()
        gallery.write_bytes(b"X"*len(before))
        command("approve",job,"--token",token,expect=1)
        gallery.write_bytes(before)
        assert command("approve",job,"--token",token)["status"]=="approved"
        command("approve",job,"--token",token,expect=1)
        results["approval"]={"interactive_issuance":True,"noninteractive_rejected":True,
                             "bad_token_rejected":True,"replay_rejected":True,
                             "changed_gallery_rejected":True,"scope":"staging-only"}
        background=submit("retry","retry") if retry else None
        lane_contract=spec("lane")
        with concurrent.futures.ThreadPoolExecutor(4) as batch:
            jobs=list(batch.map(lambda i: command("submit","--contract",lane_contract,
                            "--key","lane-"+str(i))["job_id"], range(6)))
        for active in jobs:
            wait(active,{"ready_for_review"})
        events=con.execute("SELECT event FROM events WHERE job IN (?,?,?,?,?,?) AND event IN ('claimed','ready_for_review') ORDER BY rowid",jobs)
        n=peak=0
        for (label,) in events:
            n+=1 if label=="claimed" else -1
            peak=max(peak,n)
        assert n==0 and peak==4
        results["lanes"]={"jobs":len(jobs),"peak_concurrent":peak}
        if background:
            wait(background,{"ready_for_review"},limit=100)
            backoffs=con.execute("SELECT time,detail FROM events WHERE job=? AND event='queued' ORDER BY rowid",(background,)).fetchall()
            launches=con.execute("SELECT time FROM events WHERE job=? AND event='pipeline_started' ORDER BY rowid",(background,)).fetchall()
            assert len(launches)==3 and [r[1] for r in backoffs]==["backoff_30s","backoff_60s"]
            delays=[round(launches[i+1][0]-r[0],3) for i,r in enumerate(backoffs)]
            assert delays[0]>=30 and delays[1]>=60
            results["backoff"]={"observed_s":delays,"pipeline_attempts":len(launches)}
        results["wal"]=con.execute("PRAGMA journal_mode").fetchone()[0]
        results["calls"]=calls
        results["bounds"]={name:max(row["wall_ms"] for row in calls if row["command"]==name)
                           for name in {row["command"] for row in calls}}
        out.parent.mkdir(parents=True,exist_ok=True)
        out.write_text(json.dumps(results,indent=2)+"\n")
        print(json.dumps({k:v for k,v in results.items() if k!="calls"}))
        assert results["wal"]=="wal"
        assert all(row["wall_ms"]<500 for row in calls)
        assert all(row["wall_ms"]<100 for row in calls if row["command"] in ("status","artifacts"))
        assert all(row["bytes"]<500 for row in calls if row["command"]=="status")


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--backoff",action="store_true")
    a=p.parse_args()
    run(a.out,a.backoff)
