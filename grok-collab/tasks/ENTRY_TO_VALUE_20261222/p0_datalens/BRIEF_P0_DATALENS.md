# P0 行为补查（Mac 的 Codex，DataLens 只读）

课题：入口兴趣到长期价值。

最终目标：找出哪些素材表达能把更多人拉进来，同时让这些人里有足够多的人留下来、付费、进入联盟和大地图；把答案变成 K2 下一批可做的素材方向。P0 只做数据盘点，为后面的承接层和素材层准备口径，不出结论。

本轮目的：公司 PC 上的 P0 已交回 PARTIAL。安装、留存、付费已经盘过。行为层当时没查成，因为公司 PC 没有装 DataLens 命令行工具。浩洋 2026-12-22 17:56 同意改到 Mac 上，用已登录的 DataLens 做只读补查。

## 读

- 本目录 `inputs/K1_p0-data.md`、`inputs/K1_query.md`
- 本目录 `inputs/K2_p0-data.md`、`inputs/K2_query.md`
- 本目录 `inputs/EXIT_p0_partial.txt`
- 本目录 `plan_entry-to-value.md`

## 范围

- K1：`koa.global.prod` 和现行军团包 `koa.legion_lof02.prod`，分开盘，不合并。
- K2：只盘 `lob.test_01.prod`。不要盘 `lob.bwa_qa.prod`。
- 浩洋已确认：行为数据可以用 DataLens 作主源。

## 用什么查

- 用 Mac 上的 `datalens sql` 做只读 SQL。先 `datalens whoami` 确认登录。
- 不要用 `datalens chat`、`datalens repl`，不要新建 AggClaw 分析，不要发起会扣额度的 Sensor Tower 查询。
- 数仓只读。不写仓，不改表。
- 仓外只保存聚合结果。不要把用户 ID、设备号或能还原到个人的明细写进交付文件。

## 要补的内容

按 P0 盘点里已经写下的候选口径，补全期、按安装连接的行为分布。历史切片不能代替全期分布。

K1 两包分别补：

- D7 主城最高等级分布，以及和已入盟的联合人数。
- 入盟、帮助、捐献的到达情况。
- 主动参与竞争的次数分布：集结、攻城、PVP、大地图对人战斗、联盟对抗。缺共同战斗键时分开列，不加总。
- 首次受损、商品分类，如果表能连上就补；连不上就写明缺什么。

K2 `lob.test_01.prod` 补：

- D7 基地等级、英雄等级、关卡进度。
- 入盟、帮助、捐献。
- 真实进入大地图，以及它和基地等级的交集。
- 主动竞技场、主动大地图对人战斗的场次分布。
- 首次受损，如果字段能核实就补。

能算出分布就写入结果，并附查询留痕。表不存在、没权限、分区不齐或事件对不上，就写明原因，缺失留空，不要填 0。

## 交付

写到本目录：

- `project/K1/research/entry-value/p0-behavior.md`
- `project/K1/research/entry-value/behavior-query.md`
- `project/K2/research/entry-value/p0-behavior.md`
- `project/K2/research/entry-value/behavior-query.md`
- 需要的聚合 csv 放在各自 `evidence/`
- `EXIT.txt`：`result` 为 PASS、PARTIAL、ASK 或 FAIL。写清补上了什么、还缺什么、有没有需要浩洋决定的事。

不要覆盖公司 PC 上已有的 P0 盘点。不要提交或推送仓库。不出研究结论，不给方向建议。门槛和定义不要冻结。测试素材不制作、不提交。

模型：gpt-6.3-astra，推理强度 ultra。不用 priority。
