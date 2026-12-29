"""生成按包、队列日、来源汇总的 SQL。as_of 取 SCOPE 固定的源日期。"""
from datetime import date, timedelta
from pathlib import Path
import sys
base = Path(__file__).resolve().parent
as_of = date.fromisoformat(sys.argv[1])
(base / "as_of.txt").write_text(str(as_of)+"\n")
for app, tag in [("koa.global.prod","global"),("koa.legion_lof02.prod","legion")]:
    for cohort, start, end in [
        ("recent", as_of-timedelta(days=89), as_of),
        ("m360", as_of-timedelta(days=419), as_of-timedelta(days=360)),
    ]:
        measures = [
            "COUNT(*) AS fact_rows",
            "SUM(COST) AS cost",
            "SUM(NEW_INSTALLS_C) AS installs",
            "SUM(D30_REVENUE_C) AS r30",
            "SUM(D30_PAYERS_C) AS p30",
        ]
        if cohort=="m360":
            measures += [
                "SUM(D360_REVENUE_C) AS r360",
                "SUM(CASE WHEN D360_REVENUE_C IS NULL THEN D30_REVENUE_C END) AS r30_on_missing_r360",
                "SUM(CASE WHEN D30_REVENUE_C IS NULL THEN D360_REVENUE_C END) AS r360_on_missing_r30",
                "COUNT(D360_REVENUE_C) AS present_r360",
                "COUNT(D30_REVENUE_C) AS present_r30",
            ]
        else:
            measures += ["SUM(D3_REVENUE_C) AS r3","SUM(D7_REVENUE_C) AS r7"]
        measure_sql=",\n  ".join(measures)
        sql=f"""SELECT INSTALL_DATE AS day, INSTALL_SOURCE_GROUP AS source_group,
  {measure_sql}
FROM rs_dw.ad_tech.v_koa_agg_marketing_roi_test_geo
WHERE GAMECODE='koa' AND APP_ID='{app}'
  AND COALESCE(CAST(IS_PC AS INT),0)=0
  AND INSTALL_DATE BETWEEN DATE('{start}') AND DATE('{end}')
GROUP BY INSTALL_DATE, INSTALL_SOURCE_GROUP
ORDER BY INSTALL_DATE, INSTALL_SOURCE_GROUP
"""
        (base / f"{tag}_{cohort}.sql").write_text(sql)
