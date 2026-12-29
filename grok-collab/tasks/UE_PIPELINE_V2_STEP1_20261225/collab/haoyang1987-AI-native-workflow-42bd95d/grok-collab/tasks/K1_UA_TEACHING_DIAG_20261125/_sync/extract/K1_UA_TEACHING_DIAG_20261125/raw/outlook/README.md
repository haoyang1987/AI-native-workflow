# 回本与成熟度复算

以下命令从本任务目录执行。as_of.txt 保存已冻结的源安装日（UTC）。已有原始响应时，从第 3 步可离线重算。

1. 用本次源日生成四份按包、安装日、来源分组的 SELECT。
2. 两个 CLI 同时执行同一 SQL。legion_earlier 核对参考窗以前全部军团记录，schema 以 LIMIT 0 核对字段。
3. 校验双层返回、行数、截断标志、列序及全部字段，再重建四张结果 CSV。

    python3 raw/outlook/make_sql.py 2026-11-24
    python3 raw/outlook/pull.py schema global_recent legion_recent global_m360 legion_m360 legion_earlier
    PYTHONDONTWRITEBYTECODE=1 python3 raw/outlook/compute.py

每次执行的 SQL 为同名 .sql，两个入口的原始 stdout、stderr 与命令、开始和结束时间、行数分别为 *.raw、*.stderr、*.run.json。DataLens 的每条 SQL 显式传入 --max-rows 10000。逐表截断检查与本次实际拉取时间见 [交叉校对记录](crosscheck.csv)。

观察到本轮比较同一主视图两路读取，schema 的 760 个字段名、业务查询所有返回值逐格一致；全部 DataLens 返回数低于 10000，AdClaw 返回行数等于总数，has_more、truncated 均为 false。金额、安装、收入、倍率和推算以 Decimal 聚合。原分子分母和完整倍率保存在任务根目录 outlook_*.csv。CSV 中 ROI、占比使用小数（1 对应 100%），空白为无可用分母、未成熟或缺同渠道历史；跨渠道敏感性 full_match_mature_paid_D360_est 仅在所有当前付费渠道均有历史直接倍率且当期有成熟 D30 样本时提供。
