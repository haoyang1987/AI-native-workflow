"""以包和连续30天分片，确保双端无截断；现有 ID 优先，缺失时保留名称。"""
from pathlib import Path
dest=Path(__file__).resolve().parent/'sql'
for app,short in [('koa.global.prod','global'),('koa.legion_lof02.prod','legion')]:
    for period,start,end in [('p1','2026-09-26','2026-10-25'),('p2','2026-10-26','2026-11-24')]:
        identity="""CASE WHEN lower(trim(coalesce(CAMPAIGN_ID,''))) IN ('','--','unknown','(not set)','null','n/a','-') THEN NULL ELSE CAMPAIGN_ID END"""
        query=f"""WITH scoped AS (
 SELECT APP_ID,INSTALL_DATE,INSTALL_SOURCE_GROUP,ACCOUNT_ID,{identity} AS cid,CAMPAIGN,
 COST,NEW_INSTALLS_C,D3_REVENUE_C,D7_REVENUE_C,D30_REVENUE_C
 FROM rs_dw.ad_tech.v_koa_agg_marketing_roi_test_geo
 WHERE GAMECODE='koa' AND APP_ID='{app}' AND COALESCE(CAST(IS_PC AS INT),0)=0
 AND INSTALL_DATE BETWEEN DATE '{start}' AND DATE '{end}'
)
SELECT APP_ID, CAST(INSTALL_DATE AS STRING) AS day, INSTALL_SOURCE_GROUP AS source_group,
 ACCOUNT_ID AS account_id, cid, IF(cid IS NULL,CAMPAIGN,NULL) AS fallback_name,
 MAX(CAMPAIGN) AS display_name, COUNT(DISTINCT CAMPAIGN) AS name_variants,
 SUM(COST) AS cost, SUM(NEW_INSTALLS_C) AS installs,
 SUM(D3_REVENUE_C) AS r3, SUM(D7_REVENUE_C) AS r7, SUM(D30_REVENUE_C) AS r30
FROM scoped
GROUP BY APP_ID,INSTALL_DATE,INSTALL_SOURCE_GROUP,ACCOUNT_ID,cid,IF(cid IS NULL,CAMPAIGN,NULL)
ORDER BY APP_ID,day,source_group,account_id,cid,fallback_name
"""
        (dest/f'campaign_{short}_{period}.sql').write_text(query)
