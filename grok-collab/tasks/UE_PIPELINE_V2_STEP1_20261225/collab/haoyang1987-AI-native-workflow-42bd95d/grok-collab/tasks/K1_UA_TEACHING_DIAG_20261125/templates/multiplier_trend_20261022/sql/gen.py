import sys,datetime as dt
asof=dt.date.fromisoformat(sys.argv[1])
A={f'A{n}':(asof-dt.timedelta(days=n+1)).isoformat() for n in (3,7,15,30)}
M=open('tmpl_measures.txt').read(); T=open('tmpl_attr.txt').read()
def fill(s):
    for k,v in A.items(): s=s.replace('{'+k+'}',v)
    return s
BASE="""FROM rs_dw.ad_tech.v_koa_agg_marketing_roi_test_geo
WHERE GAMECODE = 'koa' AND APP_ID IN ('koa.global.prod','koa.legion_lof02.prod')
  AND INSTALL_DATE BETWEEN DATE('2025-10-01') AND DATE('2026-09-30')
  AND COALESCE(CAST(IS_PC AS INT), 0) = 0"""
MON="DATE_TRUNC('month', INSTALL_DATE)"
hdr=f"-- K1 koa multiplier trend; PC rows (IS_PC=1) excluded; window install_date 2025-10-01..2026-09-30\n-- as_of={asof} (UTC+0, latest INSTALL_DATE); maturity: D3<= {A['A3']}, D7<= {A['A7']}, D15<= {A['A15']}, D30<= {A['A30']}\n"
T1="('US','DE','CA','GB','FR','AU')"
q={}
q['q1_month_sg']=hdr+f"""-- q1: month x app x INSTALL_SOURCE_GROUP, maturity-masked sums (homologous cohorts per node)
SELECT APP_ID, {MON} AS mon, INSTALL_SOURCE_GROUP AS sg,
{M},
{T}
{BASE}
GROUP BY APP_ID, {MON}, INSTALL_SOURCE_GROUP
ORDER BY APP_ID, mon, sg"""
q['q2_month_geo_os']=hdr+f"""-- q2: month x app x paid/organic bucket x T1 vs other x OS (D30-mature cohorts)
SELECT APP_ID, {MON} AS mon,
  CASE WHEN INSTALL_SOURCE_GROUP IN ('Organic Install Source','Untracked Install Source') THEN 'org_untracked' ELSE 'non_org' END AS bk,
  CASE WHEN COUNTRY IN {T1} THEN 'T1' ELSE 'other' END AS geo,
  OS AS os,
{M},
{T}
{BASE}
GROUP BY APP_ID, {MON},
  CASE WHEN INSTALL_SOURCE_GROUP IN ('Organic Install Source','Untracked Install Source') THEN 'org_untracked' ELSE 'non_org' END,
  CASE WHEN COUNTRY IN {T1} THEN 'T1' ELSE 'other' END, OS
ORDER BY APP_ID, mon, bk, geo, os"""
q['q3_month_opt']=hdr+f"""-- q3: month x app x source group x OPTIMIZE_TARGET x UA_MODEL (BIDDING_METHOD all '--' in q0e), paid-cost rows only (COST>0 groups)
SELECT APP_ID, {MON} AS mon, INSTALL_SOURCE_GROUP AS sg, OPTIMIZE_TARGET AS opt, UA_MODEL AS uam,
{M}
{BASE}
  AND INSTALL_SOURCE_GROUP NOT IN ('Organic Install Source','Untracked Install Source')
GROUP BY APP_ID, {MON}, INSTALL_SOURCE_GROUP, OPTIMIZE_TARGET, UA_MODEL

ORDER BY APP_ID, mon, sg, opt"""
for app,tag in (('koa.global.prod','glb'),('koa.legion_lof02.prod','leg')):
    q[f'q4_daily_{tag}']=hdr+f"""-- q4: daily x bucket for {app} (weekly range / bootstrap)
SELECT APP_ID, INSTALL_DATE AS d,
  CASE WHEN INSTALL_SOURCE_GROUP IN ('Organic Install Source','Untracked Install Source') THEN 'org_untracked' ELSE 'non_org' END AS bk,
  SUM(COST) AS cost, SUM(NEW_INSTALLS_C) AS inst,
  SUM(D3_REVENUE_C) AS d3, SUM(D7_REVENUE_C) AS d7, SUM(D15_REVENUE_C) AS d15, SUM(D30_REVENUE_C) AS d30
FROM rs_dw.ad_tech.v_koa_agg_marketing_roi_test_geo
WHERE GAMECODE = 'koa' AND APP_ID = '{app}'
  AND INSTALL_DATE BETWEEN DATE('2025-10-01') AND DATE('2026-09-30')
  AND COALESCE(CAST(IS_PC AS INT), 0) = 0
GROUP BY APP_ID, INSTALL_DATE,
  CASE WHEN INSTALL_SOURCE_GROUP IN ('Organic Install Source','Untracked Install Source') THEN 'org_untracked' ELSE 'non_org' END
ORDER BY d, bk"""
for k,v in q.items(): open(k+'.sql','w').write(fill(v)+'\n')
print(A)
