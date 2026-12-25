# 从实验记录到复用判断

只在获准跟踪效果时建实验记录，保存在对应项目运行中。研究、修改、制作和验收可以独立交付。实验文件不触发查询、编号、投放、预算或规则晋升。按[路由](../workflow/data/projects.md)和[素材身份](../workflow/data/material-matching.md)核对项目和来源。

## 同一个编号贯穿计划、结果和复盘

1. `experiment` 写假设、对照、唯一变化、判据、渠道角色和生命周期。四维标签采用有来源的结构化取值或权重。缺标签保留为待补，不据自由文本猜测。
2. `asset_variant` 以正式 material_id 关联母版、差异、来源。编号前用 asset_id 做计划，正式映射仍留在 asset-manifest.csv。多份文件是同一作品的不同角色，不能乘上消耗。
3. `deployment` 将每个投放实例唯一映射回正式素材。`sources[].rows` 是 observation，每个来源一行一个投放实例和获客日期。原始数据若有地域等维度，先在同一维度定义下分组汇总。不同币种、渠道角色或生命周期分别处理。
4. `decision` 由负责人据回收、留存、承接、投入及测试有效性给出 win、loss、insufficient 或 invalid。离线核对只记录这项判断。需要扩大、停改或补证时写明支持与反证，方向和预算由浩洋决定。
5. `learning` 引用原始证据并写明主张、范围、反例、置信度、生效和复查日期。下次只取仍在有效期、未被替代、有依据的结论及相关反例，记录 usage_outcome。已替代项用 superseded_by 指回新依据。候选未经确认不进入长期规则。

## 离线核对

从仓库根目录运行以下命令。输出使用新文件。示例全部为合成数字，与真实业务无关。

```text
python tools/packages/workflow-tools/workflow experiment tools/packages/workflow-tools/tests/synthetic.json --out reconciliation.json
```

输入结构见[合成样本](../tools/packages/workflow-tools/tests/synthetic.json)。真实快照要从已获授权的只读导出取得，用不含密钥的 evidence_ref 关联可复核证据。两个源的业务范围、日期、时区、归因窗、截止、币种、维度、成熟队列和指标版本必须一致。核对工具不访问在线服务，也无法证明上游授权或导出的真实性。

| 字段 | 定义 |
|---|---|
| cost、revenue_d3、revenue_d30 | 同币种非负金额，按原始分子分母分别求和。D3 与 D30 ROI 各为对应累计收入除以消耗 |
| installs、retained_d3 | 同队列安装数和第 3 日留存人数，人数总和除以安装总和 |
| multiplier | 同源同批成熟队列累计 D30 收入除以累计 D3 收入，分母为零时留空 |
| cohort、as_of | 对齐时区后的获客日和最后完整数据日。当前字典按日期差满 3 或 30 天判断。其他成熟口径先转换，不能直接套用 |

样本中消耗为 30，D3 ROI 为 1.5，D30/D3 为 2，D3 留存为 0.2。第二个源只核对，不与第一份相加。每个来源分别保留行数、截止、截断和参数。凭输入 SHA 可查原记录。

| 返回状态 | 可据此做什么 |
|---|---|
| route_blocked | 核项目和范围。K1 明确业务包体，K3 无映射、只按 label 记录 |
| failed、truncated、incomplete | 查失败、行数、截断或缺失的投放实例。缺数据不能补零 |
| not_independent、scope_mismatch、conflict | 先核来源是否独立、口径和逐行差异。相同合计不能抵消不同明细，不平均 |
| immature | 只看已成熟的指标，未到期的比率留空。source_mode 区分来源数 |
| single_source、aligned | 单源要说明原因和结论边界。双源一致只说明核对通过，仍需做业务判断 |

格式无效、重复主键或非法关联会拒绝计算。命令返回成功只表示已生成核对记录。消费方按 status 判断，不能用退出码代替数据质量。
