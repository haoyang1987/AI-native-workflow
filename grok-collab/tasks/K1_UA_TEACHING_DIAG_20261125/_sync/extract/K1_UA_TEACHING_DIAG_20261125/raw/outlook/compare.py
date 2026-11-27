"""比对同 SQL 的完整响应，先检查返回状态和截断，再逐键逐列查差。"""
import csv
import json
from pathlib import Path

BASE=Path(__file__).resolve().parent
NAMES=["schema","global_recent","legion_recent","global_m360","legion_m360","legion_earlier"]

def read(name, source):
    content=(BASE / f"{name}.{source}.raw").read_text()
    response=json.loads(content[content.index("{"):])
    meta=json.loads((BASE / f"{name}.{source}.run.json").read_text())
    assert meta["ok"] and meta["exit_code"]==0, (name,source,"执行失败")
    if source=="AdClaw":
        payload=response["data"]["structuredContent"]
        assert response["ok"] and payload["success"]
        rows=payload["data"]; caps=payload["limit"]
        assert (not payload["truncated"] and not payload["has_more"]
                and payload["row_count"]==payload["total_row_count"]==len(rows)), (name,"AdClaw截断",len(rows),caps)
    else:
        payload=response
        rows=payload["rows"]; caps=10000
        assert payload["rowCount"]==len(rows)<caps, (name,"DataLens可能截断",len(rows),caps)
    assert len(rows)==meta["rows_returned"]
    return payload["columns"],rows,meta,caps

def compare():
    records=[]; data={}
    for name in NAMES:
        ac,ar,am,acap=read(name,"AdClaw"); dc,dr,dm,dcap=read(name,"DataLens")
        assert ac==dc, (name,"字段不一致")
        assert len(ar)==len(dr)
        assert ar==dr, (name,"逐字段冲突")
        if "day" in ac:
            assert len({(r["day"],r["source_group"]) for r in ar})==len(ar)
        data[name]=ar
        prefix=f"raw/outlook/{name}"
        records.append(dict(query=name,table="rs_dw.ad_tech.v_koa_agg_marketing_roi_test_geo",
                           status="双源一致",AdClaw_rows=len(ar),DataLens_rows=len(dr),columns=len(ac),
                           different_cells=0,AdClaw_limit=acap,DataLens_limit=dcap,
                           truncation="AdClaw 两标志为假，总数=返回数；DataLens rowCount=返回数，低于上限，双源行键一致",
                           start_AdClaw=am["start"],end_AdClaw=am["end"],start_DataLens=dm["start"],end_DataLens=dm["end"],
                           sql=prefix+".sql",AdClaw=prefix+".AdClaw.raw",DataLens=prefix+".DataLens.raw"))
    with (BASE/"crosscheck.csv").open("w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(records[0]));w.writeheader();w.writerows(records)
    return data

if __name__=="__main__": compare()
