# K1（koa）D3/D7/D15/D30 倍率趋势 —— 2026-10-22

- 安装窗口：2025-10-01 ~ 2026-09-30（按安装月看 cohort，另有周 cohort）；as_of = 2026-10-21（表内最新 INSTALL_DATE，UTC+0，USD）
- 成熟截止：D3 ≤ 10-17，D7 ≤ 10-13，D15 ≤ 10-05，D30 ≤ 09-20（2026-09 的 D30 只覆盖 09-01~09-20）
- 主视图：`rs_dw.ad_tech.v_koa_agg_marketing_roi_test_geo`（_C 校准）；同语义表 `fpdw.koa_share.agg_marketing_roi_test_geo` 逐月一致
- 包体：Global=`koa.global.prod`、军团=`koa.legion_lof02.prod`，分开算；PC（IS_PC=1）、ROM、历史军团不纳入
- 付费桶：「包体 × 安装月」内 COST>0 的渠道，排除 Organic/Untracked/零消耗渠道；全渠道 = 全部收入 ÷ 付费消耗
- 双源：q0–q5 在 AdClaw（PC 和 Mac）与 DataLens（Mac）上逐字段一致，差异 0 → 双源一致
- 只读：所有命令都是 SELECT，没有发群、改投放或上传

## 文件
| 路径 | 内容 |
|---|---|
| report.html | 主报告（先给结论；趋势表 + SVG 图；原因分析；对账；口径和 SQL 附录） |
| csv/00_cross_check.csv, 00b_* | 双源逐字段对账 / 月度对账 |
| csv/01_monthly_multipliers.csv | 月度：各节点 ROI、5 个倍率、90% 区间、7 天分块极差、分子分母、标记 |
| csv/02_period_multipliers.csv | 按季度合并的倍率 |
| csv/03_decomposition_summary.csv / 03b_decomposition_groups.csv | 结构/组内拆分（渠道、渠道×UA_MODEL、付费/自然、国家×OS、FB 内 UA_MODEL） |
| csv/04_monetization_structure.csv | D3 付费率、ARPPU、D30/D3 付费人数、ARPPU30/3、留存、IAA 占比 |
| csv/05_channel_uamodel_mix.csv | 付费渠道 × UA_MODEL 的月度占比与倍率 |
| csv/06_weekly_multipliers.csv | 周 cohort 倍率 |
| csv/07_data_hygiene.csv | 数据卫生说明 |
| sql/ | 全部 SQL、gen.py（按 as_of 生成）、run.sh（Mac 双源执行） |
| raw/ | AdClaw（PC）原始返回；raw/mac/ 是 Mac 上的 AdClaw 和 DataLens 原始返回 |
| load.py / compute_core.py / decomp.py / compute.py / crosscheck.py / build_report.py | 复算脚本：`python3 compute.py && python3 crosscheck.py && python3 build_report.py` |
| theory_checklist_selfcheck.md | 理论清单逐条自查（已追加到 /workspace/theory/数据分析_theory_checklist.md） |

## 复跑
1. `python3 sql/gen.py <as_of>` 重新生成 q1–q4（q5 和 q0 是固定日期，需要手动改）
2. 在 Mac 上运行 `~/k1_mult/run.sh <name>`（同时跑 AdClaw 和 DataLens），把结果拷回 raw/
3. 运行上面的三条 python 命令
