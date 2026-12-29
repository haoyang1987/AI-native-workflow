# 素材复算

`*.sql` 为本轮提交的 SQL。`*_ad.out`、`*_dl.out` 为两个入口的原始响应；同名前缀的 `.meta.json` 保存具体命令、拉取时间与行数。每个 DataLens SQL 都带 `--max-rows 10000`。AdClaw 同时检查外层、内层状态、has_more、truncated 和 total_row_count。DataLens 核对 rowCount、实际行数与上限；本轮结果未触及上限。SQL 内有排名抽样时，完整分组先在数仓汇总，再输出明确的前十及额外总量行。完整 Google 状态历史按全部符合条件的状态对返回。

在任务目录运行 `python3 raw/creative/pull.py material google main_denominator` 可重跑列出的查询，名称替换为任意已留存 SQL 文件的主名。每次重拉会更新该组本地原始响应和时间。运行 `python3 raw/creative/assemble.py` 可用已有响应逐字段比较、重算 CSV 和摘要。源仓库有后续回传时，重拉值可能与已留存响应不同。

来源表由 DataLens 语义检索和双源 schema 查询定位，`catalog` 的 information_schema 读取两侧未获返回。各 SQL、语义查询及状态见 [校对日志](crosscheck.csv)。`google_state_transitions` 为诊断样本；`google_state_history` 进一步校验资产字段并提供全部行。公开统计不含作用人或平台操作时间。素材明细中的收入/花费缺值保留为空，百分比单位为 0 至 100 的百分数。
