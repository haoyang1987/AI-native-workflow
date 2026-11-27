"""对已完成双源比对的“包×安装日×渠道组”可加分量汇总。"""
import csv
import datetime as dt
from collections import defaultdict
from decimal import Decimal as D
from pathlib import Path
from compare import compare, BASE

ROOT=BASE.parent.parent
AS_OF=dt.date.fromisoformat((BASE/"as_of.txt").read_text().strip())
DAY=dt.timedelta(days=1)
APPS={"global":"koa.global.prod","legion":"koa.legion_lof02.prod"}
NATURAL={"Organic Install Source","Untracked Install Source"}

def dates(age, span):
    end=AS_OF - DAY*age
    return str(end-DAY*(span-1)), str(end)

def subset(rows, span):
    return [r for r in rows if span[0]<=r["day"]<=span[1]]

def total(rows,key):
    values=[r[key] for r in rows if r[key] is not None]
    return sum(values,D(0)) if values else None

def divide(num,den):
    return num/den if den is not None and den>0 and num is not None else None

def product(a,b):
    return a*b if a is not None and b is not None else None

def eligible(rows):
    by=defaultdict(list)
    for r in rows:
        by[r["source_group"]].append(r)
    return sorted(s for s,rs in by.items() if s and s not in NATURAL and (total(rs,"cost") or 0)>0)

def members(rows,bucket,paid):
    if bucket=="全渠道": return rows
    if bucket=="付费桶": return [r for r in rows if r["source_group"] in paid]
    if bucket=="其余付费渠道": return [r for r in rows if r["source_group"] in paid and "Incent CPE" not in r["source_group"]]
    return [r for r in rows if r["source_group"]==bucket and bucket in paid]

def observed(rows):
    out={}
    for r in rows:
        out[r["day"]]=out.get(r["day"],D(0))+(r["cost"] or 0)
    pos=sorted(d for d,v in out.items() if v>0)
    return dict(observed_days=len(out),positive_cost_days=len(pos),
                first_spend=pos[0] if pos else None,last_spend=pos[-1] if pos else None)

def write_csv(name, rows):
    with (ROOT / name).open("w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]))
        w.writeheader();w.writerows(rows)

def compute():
    data=compare()
    for name,rows in data.items():
        if name=="legion_earlier": continue
        for r in rows:
            for k,v in r.items():
                if v is not None and k not in ("day","source_group"): r[k]=D(v)
    outcomes=[]; calibration=[]; samples=[]; cpe=[]; coverage=[]
    hist_period=dates(360,60)
    for tag,app in APPS.items():
        recent=data[tag+"_recent"]; hist=data[tag+"_m360"]
        assert total(hist,"present_r30")==total(hist,"present_r360")==total(hist,"fact_rows")
        hist_paid=eligible(hist)
        cohorts=[("经营近30天",dates(0,30)), ("经营近60天",dates(0,60)),
                 ("最近完整D30的30天",dates(30,30)), ("最近完整D30的60天",dates(30,60))]
        hist_buckets=set(hist_paid)
        for _,window in cohorts: hist_buckets.update(eligible(subset(recent,window)))
        buckets=["全渠道","付费桶","其余付费渠道"]+sorted(hist_buckets)
        factors={}
        for bucket in buckets:
            rows=members(hist,bucket,hist_paid)
            contrib=observed(rows)
            r30=total(rows,"r30");r360=total(rows,"r360")
            mult=divide(r360,r30)
            split = str(dt.date.fromisoformat(hist_period[0])+29*DAY)
            halves=([r for r in rows if r["day"]<=split],[r for r in rows if r["day"]>split])
            blocks=[divide(total(rr,"r360"),total(rr,"r30")) for rr in halves]
            calib=dict(app_id=app,bucket=bucket,from_date=hist_period[0],to_date=hist_period[1],
                       **contrib,installs=total(rows,"installs"),cost=total(rows,"cost"),
                       D30_payers_c=total(rows,"p30"),D30_revenue_c=r30,D360_revenue_c=r360,
                       D360_D30=mult,first30_multiplier=blocks[0],last30_multiplier=blocks[1],
                       same_window_paid_sources=" | ".join(hist_paid))
            calibration.append(calib);factors[bucket]=mult
        for window_id,span in cohorts:
            base=subset(recent,span)
            paid=eligible(base)
            base_paid_cost=total(members(base,"付费桶",paid),"cost")
            matched = [s for s in paid if factors.get(s) is not None]
            matched_rows = [r for r in base if r["source_group"] in matched]
            mature_paid_rows = [r for r in members(base,"付费桶",paid) if r["day"]<=str(AS_OF-30*DAY)]
            mix_revenue = None
            if matched==paid and mature_paid_rows:
                mix_revenue = sum((r["r30"] or 0)*factors[r["source_group"]] for r in mature_paid_rows)
            mix_cost = total(mature_paid_rows,"cost")
            coverage.append(dict(app_id=app,window=window_id,from_date=span[0],to_date=span[1],
                 matched_sources=" | ".join(matched),missing_sources=" | ".join(s for s in paid if s not in matched),
                 matched_cost=total(matched_rows,"cost"),paid_cost=base_paid_cost,
                 matched_share=divide(total(matched_rows,"cost"),base_paid_cost),
                 full_match_mature_paid_D360_est_revenue=mix_revenue,mature_paid_cost=mix_cost,
                 full_match_mature_paid_D360_est=divide(mix_revenue,mix_cost)))
            for bucket in ["全渠道","付费桶","其余付费渠道"]+paid:
                rows=members(base,bucket,paid)
                complete=[r for r in rows if r["day"]<=str(AS_OF-30*DAY)]
                cost=total(rows,"cost");service=total(complete,"cost");r30=total(complete,"r30")
                d30roi=divide(r30,service)
                scenario=product(d30roi,factors[bucket])
                info=observed(complete)
                o=dict(app_id=app,window_id=window_id,from_date=span[0],to_date=span[1],bucket=bucket,
                       window_cost=cost,paid_spend_share=divide(cost,base_paid_cost) if bucket!="全渠道" else None,
                       window_installs=total(rows,"installs"),
                       D30_observed_days=info["observed_days"],D30_spend_days=info["positive_cost_days"],
                       D30_cohort_from=min((r["day"] for r in complete),default=None),
                       D30_cohort_to=max((r["day"] for r in complete),default=None),
                       D30_mature_cost=service,D30_mature_installs=total(complete,"installs"),
                       D30_mature_payers=total(complete,"p30"),D30_revenue_c=r30,D30_ROI=d30roi,
                       D360_D30=factors[bucket],D360_est=scenario,window_paid_sources=" | ".join(paid))
                outcomes.append(o)
                if bucket in ("全渠道","付费桶") and window_id.startswith("经营"):
                    for dn in [3,7,30]:
                        cut=str(AS_OF-dn*DAY)
                        rr=[r for r in rows if r["day"]<=cut]
                        rr_cost=total(rr,"cost");rev=total(rr,"r"+str(dn))
                        samples.append(dict(app_id=app,window=window_id,from_date=span[0],to_date=span[1],
                             bucket=bucket,DN=dn,maturity_cutoff=cut,last_possible_mature_day=min(span[1],cut) if span[0]<=cut else None,
                             **observed(rr),cost=rr_cost,installs=total(rr,"installs"),revenue_c=rev,
                             ROI=divide(rev,rr_cost),share_cost_mature=divide(rr_cost if rr else D(0),cost)))
                if bucket=="Incent CPE Install Source" and window_id.startswith("经营"):
                    cpe.append(o)
            if not any("Incent CPE" in s for s in paid) and window_id.startswith("经营"):
                cpe.append(dict(app_id=app,window_id=window_id,bucket="Incent CPE Install Source",
                                window_cost=0,paid_spend_share=D(0),D360_D30=None,D360_est=None))
    write_csv("outlook_calibration.csv",calibration)
    write_csv("outlook_projection.csv",outcomes)
    write_csv("outlook_samples.csv",samples)
    write_csv("outlook_coverage.csv",coverage)
    return outcomes,calibration,samples,cpe

if __name__=="__main__": compute()
