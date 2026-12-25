"""Drop a real loopback reply while the installed aggregate pipeline keeps running."""
from concurrent.futures import ThreadPoolExecutor
import argparse
import json
from pathlib import Path
import socket
import sqlite3
import struct
import subprocess
import time
import uuid


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out",type=Path,required=True)
    a=p.parse_args()
    a.out.parent.mkdir(parents=True,exist_ok=True)
    cli=Path.home()/".local/bin/factoryctl"
    contract=a.out.with_suffix(".contract.json")
    contract.write_text(json.dumps({"kind":"aggregate","inputs":{"files":[
        str(Path(__file__).resolve().with_name("task_contract.schema.json"))]}}))
    key="reset-"+uuid.uuid4().hex
    calls=[]
    def call(*args):
        start=time.monotonic()
        result=subprocess.run([cli,*args],check=True,capture_output=True)
        calls.append(dict(command=args[0],wall_ms=round((time.monotonic()-start)*1000,2),
                          output_bytes=len(result.stdout)))
        return json.loads(result.stdout)
    submit=("submit","--contract",str(contract),"--key",key)
    with socket.socket() as listener, ThreadPoolExecutor(1) as pool:
        listener.bind(("127.0.0.1",0))
        listener.listen(1)
        def gateway():
            conn,_=listener.accept()
            with conn:
                assert conn.recv(128).decode()==key
                job=call(*submit)["job_id"]
                try:
                    conn.sendall(job.encode())
                except (ConnectionResetError,BrokenPipeError) as exc:
                    return job,type(exc).__name__
                raise ValueError("TCP reset did not occur")
        future=pool.submit(gateway)
        with socket.create_connection(listener.getsockname()) as peer:
            peer.sendall(key.encode())
            peer.setsockopt(socket.SOL_SOCKET,socket.SO_LINGER,struct.pack("ii",1,0))
        job,reason=future.result()
    replays=[call(*submit) for _ in range(3)]
    until=time.monotonic()+30
    while time.monotonic()<until:
        status=call("status",job)
        if status["status"]=="ready_for_review":
            break
        if status["status"].startswith("failed"):
            raise ValueError(str(status))
        time.sleep(.25)
    else:
        raise TimeoutError("aggregate did not reach staging")
    artifacts=call("artifacts",job)
    assert all(r["job_id"]==job and r["replay"] for r in replays)
    con=sqlite3.connect("file:"+str(Path.home()/".local/share/ainw-factory/factoryctl.sqlite")+"?mode=ro",uri=True)
    started=con.execute("SELECT count(*) FROM events WHERE event='pipeline_started' AND job=?",(job,)).fetchone()[0]
    jobs=con.execute("SELECT count(*) FROM jobs WHERE idem=?",(key,)).fetchone()[0]
    assert jobs==started==1
    result=dict(job_id=job,status=status["status"],transport=reason,replays=replays,rows=jobs,
                starts=started,lost=0,duplicates=0,calls=calls,artifacts=artifacts)
    a.out.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result))
    assert all(c["wall_ms"]<500 for c in calls)
    assert all(c["wall_ms"]<100 for c in calls if c["command"] in ("status","artifacts"))
    assert all(c["output_bytes"]<500 for c in calls if c["command"]=="status")


if __name__=="__main__":
    main()
