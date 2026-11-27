from pathlib import Path
from datetime import date,timedelta
D=Path(__file__).resolve().parent
asof=date.fromisoformat('2026-11-24')
start=(asof-timedelta(days=59)).isoformat()
recent=(asof-timedelta(days=29)).isoformat()
end=asof.isoformat()
apps="APP_ID IN ('koa.global.prod','koa.legion_lof02.prod')"
def write(name,sql):
    (D/f'{name}.sql').write_text(sql.strip()+'\n')
def column_totals():
    terms=[]
    for period,pred in [('p',f"dt<DATE('{recent}')"),('r',f"dt>=DATE('{recent}')")]:
        for col in ['cost','inst']:
            terms.append(f"SUM(CASE WHEN {pred} THEN {col} END) AS {col}_{period}")
        terms.append(f"COUNT(DISTINCT CASE WHEN {pred} AND cost>0 THEN dt END) AS spend_days_{period}")
        terms.append(f"MIN(CASE WHEN {pred} AND cost>0 THEN dt END) AS first_spend_{period}")
        terms.append(f"MAX(CASE WHEN {pred} AND cost>0 THEN dt END) AS last_spend_{period}")
        for day in [3,7,30]:
            maturity=(asof-timedelta(days=day)).isoformat()
            for col in ['cost',f'd{day}']:
                terms.append(f"SUM(CASE WHEN {pred} AND dt<=DATE('{maturity}') THEN {col} END) AS m{day}_{col}_{period}")
    return ',\n      '.join(terms)
def gen(name,table,channel,idcol,inst,revenue,condition):
    t=f"""WITH base AS (
    SELECT APP_ID AS app,{channel} AS channel,
      CASE WHEN {idcol} IS NULL OR LOWER(TRIM(CAST({idcol} AS STRING))) IN ('','-','--','unknown','null','none','n/a','0') THEN '__无编号__' ELSE TRIM(CAST({idcol} AS STRING)) END AS asset_id,
      INSTALL_DATE AS dt,COST AS cost,{inst} AS inst,
      {revenue.format(day=3)} AS d3,{revenue.format(day=7)} AS d7,{revenue.format(day=30)} AS d30
    FROM {table}
    WHERE {condition} AND {apps} AND lower(OS) IN ('ios','android')
      AND INSTALL_DATE BETWEEN DATE('{start}') AND DATE('{end}')
), agg AS (
    SELECT app,channel,asset_id,GROUPING(asset_id) AS is_total,
      {column_totals()}
    FROM base GROUP BY GROUPING SETS ((app,channel,asset_id),(app,channel))
), ranked AS (
    SELECT *,
      ROW_NUMBER() OVER(PARTITION BY app,channel,is_total,CASE WHEN asset_id='__无编号__' THEN 1 ELSE 0 END ORDER BY cost_r DESC NULLS LAST,asset_id) AS rank_r,
      ROW_NUMBER() OVER(PARTITION BY app,channel,is_total,CASE WHEN asset_id='__无编号__' THEN 1 ELSE 0 END ORDER BY cost_p DESC NULLS LAST,asset_id) AS rank_p,
      ROW_NUMBER() OVER(PARTITION BY app,channel,is_total,CASE WHEN asset_id='__无编号__' THEN 1 ELSE 0 END ORDER BY COALESCE(cost_r,0)+COALESCE(cost_p,0) DESC NULLS LAST,asset_id) AS rank_60
    FROM agg
)
SELECT * FROM ranked
WHERE (is_total=1 OR asset_id='__无编号__' OR (rank_r<=10 AND cost_r>0) OR (rank_p<=10 AND cost_p>0) OR (rank_60<=10 AND COALESCE(cost_r,0)+COALESCE(cost_p,0)>0))
ORDER BY app,channel,is_total DESC,asset_id"""
    write(name,t)
gen('material','rs_dw.ad_tech.v_koa_agg_material_roi_view_v2','SOURCE_GROUP','MATERIAL_ID','NEW_INSTALLS_C','D{day}_REVENUE_C',"""GAMECODE='koa' AND SOURCE_GROUP IS NOT NULL
    AND LOWER(SOURCE_GROUP) NOT LIKE '%organic%' AND LOWER(SOURCE_GROUP) NOT LIKE '%untracked%'
    AND SOURCE_GROUP NOT IN ('Google Install Source','AppLovin SourceGroup')""")
gen('google','rs_dw.ad_tech.v_koa_google_bq_asset_report',"'Google Install Source'",'METIRIAL_ID','INSTALLS_C','CONVERSION_VALUE_DAY_{day}_C',"GAME='koa'")
write('main_denominator',f"""SELECT APP_ID AS app,INSTALL_SOURCE_GROUP AS channel,
    CASE WHEN INSTALL_DATE<DATE('{recent}') THEN 'P' ELSE 'R' END AS period,
    SUM(COST) AS cost,SUM(NEW_INSTALLS_C) AS installs_c
FROM rs_dw.ad_tech.v_koa_agg_marketing_roi_test_geo
WHERE GAMECODE='koa' AND {apps} AND COALESCE(CAST(IS_PC AS INT),0)=0
  AND INSTALL_SOURCE_GROUP IS NOT NULL AND lower(INSTALL_SOURCE_GROUP) NOT LIKE '%organic%' AND lower(INSTALL_SOURCE_GROUP) NOT LIKE '%untracked%'
  AND INSTALL_DATE BETWEEN DATE('{start}') AND DATE('{end}')
GROUP BY 1,2,3 ORDER BY 1,2,3""")
