# 只读拉取与复算

统计截止为 2026-11-24 UTC。取数开始、结束时间以各次执行记录的带时区时间为准。源金额单位 USD、默认 UTC 的 DataLens 语义定义见 [花费](core/results/cost_semantic.datalens.raw) 与 [源时区](core/results/semantic.datalens.raw)，两入口的 SQL 会话时区均返回 Etc/UTC。本轮机器、CLI 版本、启动档位、session 及 HEADER 核对见 [环境记录](core/environment.json)。冻结输入 SHA 在 [输入校验](core/input_hashes.csv)。

| 数据与交付 | 查询、命令与时间 | 校验与复算 |
|---|---|---|
| 包、来源、campaign、安装日、校准安装与收入 | [SQL](core/sql/)、[命令和时间](core/logs/)、[原返回与 stderr](core/results/) | [逐查询结果](core/crosscheck.csv)、[渠道与 campaign 闭合](core/closures.csv)、[汇总脚本](core/snapshot.py) |
| 倍率与成熟度 | [分包 SQL、两端返回与 run.json](outlook/) | [复算说明](outlook/README.md)、[逐查询结果](outlook/crosscheck.csv) |
| 素材、覆盖与报表状态 | [分表 SQL、两端返回与 meta.json](creative/) | [复算说明](creative/README.md)、[逐查询结果](creative/crosscheck.csv) |
| 平台操作与效果 | [范围绑定、平台读取回执、SQL 及 meta.json](history/) | [生成脚本](history/make_reports.py)、[命令和时间索引](history/receipts.csv)、[逐查询结果](history/crosscheck.csv) |

## 结构表复算

在本任务目录执行以下两条命令，可从本次原始返回重新生成渠道与 campaign 表。复算只使用已通过双层状态及截断检查的完整结果。

```sh
PYTHONDONTWRITEBYTECODE=1 python3 raw/core/compare.py
PYTHONDONTWRITEBYTECODE=1 python3 raw/core/snapshot.py
```

重拉某条仓库 SQL 时，将 raw/core/sql/ 中的文件名去掉扩展名传给 raw/core/pull.py。脚本把完全相同的 SQL 传给两端。AdClaw 采用 query funplus-data --file，DataLens 采用 sql 并显式设置 --max-rows 10000（该版本服务端上限）。本轮将 campaign 按包、连续30日分片，单个结果在两端行数均低于上限；样本为零的 LIMIT 0 查询用于核对列。查询名称 inventory 表示初步容量估计，正式 campaign 分片对缺 ID 的占位值还按名称区分。

仓库两路读取同一底层视图。对返回记录保留重复行的计数，比较列及所有字段；另外将 campaign 逐日归集与来源表闭合，将来源表逐日归集与 fpdw 同语义视图闭合。回本、素材与操作历史的不同粒度、补充来源及权限范围均见各自校对记录。

主表 CSV 的 ROI 和占比以 1 表示 100%，金额保留源精度。素材 CSV 的 pct 字段使用百分数。无成熟队列、无正分母和不可对齐的格不以 0 ROI 填充。仓库持续回传时，未来重新查询可能返回修订值；本次证据使用已落盘的响应。
