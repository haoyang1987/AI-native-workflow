# 交叉校对日志

观察到两端在相同包、源安装日、非 PC 过滤和相同 SQL 下，经营、素材和成熟倍率所用的可加字段逐格一致。两端读取同一个仓库对象时，该结果支持复现查询；不同视图之间另做金额核对。时间、原始命令、行数、截断标志和无法读取的接口按查询保留在 [原始记录](raw/README.md)。〔清单 1、2、7、17〕

| 表或来源 | 校对状态 | 观察到的覆盖与差异 | 记录 |
|---|---|---|---|
| rs_dw.ad_tech.v_koa_agg_marketing_roi_test_geo | 双源一致 | schema 760 列。两包最近 10 个安装日共 20 行。近 60 天 828 个包×渠道×日，campaign 四片分别 975、994、978、835 行；从 campaign 汇总到渠道日，828 格的成本、安装、D3/D7/D30 收入逐项闭合。 | [逐查询](raw/core/crosscheck.csv) · [闭合](raw/core/closures.csv) |
| fpdw.koa_share.agg_marketing_roi_test_geo | 双源一致 | 120 个包×安装日。两入口逐格一致，与上一视图汇总后的 120 格、5 个可加字段亦相同。 | [对照 SQL](raw/core/sql/alt_control.sql) · [闭合](raw/core/closures.csv) |
| ROI 主视图的 D360 参考窗和 D30 基准窗 | 双源一致 | Global 近期／历史分别 680／666 行，军团 606／66 行；另查军团更早的成熟记录 1 行。近期 8 组包×经营窗×全渠道或付费桶与结构表的分母、成熟收入一致。 | [逐笔校对](raw/outlook/crosscheck.csv) · [跨交付校对](raw/core/deliverable_closures.csv) |
| rs_dw.ad_tech.v_koa_agg_material_roi_view_v2 | 双源一致；与主表部分冲突 | 金额按各视图独立列示。近30天 Facebook 素材减主表，Global +0.0022、军团 +0.0123 USD。Global CPE 素材表低 55,024.64 USD，且其花费全部缺编号。具体素材份额尚不能判断。 | [逐查询](raw/creative/crosscheck.csv) · [逐窗差额](creative_coverage.csv) |
| rs_dw.ad_tech.v_koa_google_bq_asset_report | 双源一致；与主表冲突 | 近30天资产表花费高于主表，Global +10,406.0159、军团 +9,154.2104 USD。资产／组合记账与 campaign 归因粒度不同；各原因占差额多少尚不能判断。主表与素材表均保留各自分子分母。525 条相邻日报表状态变化在两入口逐格相同。 | [覆盖](creative_coverage.csv) · [状态明细](creative_google_states.csv) |
| fpdw.koa_share.dws_applovin_asset_campaign_report | 双源一致（仅列结构） | 两入口 LIMIT 0 的 14 列相同；当前两包经营窗无 AppLovin 净花费，未用于包级素材分摊。 | [素材逐查询](raw/creative/crosscheck.csv) |
| DataLens 指标与视图语义 | 单源 | 仅作元数据。花费 USD、源默认 UTC 和 ROI 字段定义可定位。实际两入口 SQL 会话的时区及日期相同；分别执行的时间戳各自保留。 | [花费](raw/core/results/cost_semantic.datalens.raw) · [语义](raw/core/results/semantic.datalens.raw) · [源时钟](raw/core/crosscheck.csv) |
| 项目表／列目录的通用 information_schema 探针 | 两侧读取缺口 | 两端对相关目录均未给出可用结果。目标数据表通过已知项目视图、业务语义和直接列结构核对。目录不可见不能作为没有业务记录的依据。 | [结构探针](raw/core/crosscheck.csv) · [素材目录探针](raw/creative/crosscheck.csv) |
| ROI 主视图的对象绑定、起投和事件前后队列 | 双源一致 | 106 行绑定、65 行起投、1,549 行包／对象／安装日的花费、安装与校准收入，逐字段一致。 | [对象与效果逐表](raw/history/crosscheck.csv) · [事件前后](raw/history/event_follow.csv) |
| Google Ads change_event；customer、campaign、campaign_budget | 单源（AdClaw） | 4 个已绑定 Global campaign 中 3 个返回 357 条事件。两包内对象与仓库 ID 对齐，未取得独立 DataLens 事件日志。首次字段序列化失败后用原始前后资源复取；其中 200 行的返回再分段取得 184 + 16 行，事件 ID 和前后值闭合后引用。 | [逐事件](raw/history/google_events.csv) · [回执](raw/history/receipts.csv) |
| Facebook adrules_history；AdClaw 平台目录 | 单源（AdClaw） | 指定 50 个 campaign 和 17 个广告组的规则历史返回 0 条，接口未给覆盖起止日。其他对象与人工活动尚不能判断。 | [范围与缺口](change_history.md) · [逐次回执](raw/history/receipts.csv) |

## 数据覆盖

本轮 38 次 DataLens SQL 均显式设置 --max-rows 10000，见[逐调用参数](raw/core/datalens_limits.csv)。经营主表 campaign 先估行，再按包及连续30天分片；分片结果均低于两端上限。实际校验使用 AdClaw 外层 ok、内层 success、返回行数／总数及 has_more、truncated，以及 DataLens 响应行数、上限和行键。完整性及差异统计以各查询记录为准。平台读接口的记录上限与可见日期另见调整历史。〔清单 1、2、17〕

观察到两包的近 60 天都没有负成本，IS_FRAUD 标识下 Global 有 1 个、军团有 4 个校准安装，标识行成本均为零。保留原视图的校准值，扣除 PC 后同一过滤用于两端。〔清单 3、4〕 [核对明细](raw/core/hygiene.csv)

观察到素材所用的 24 个主表来源／窗口分母均与渠道结构表闭合。需要精确包级实际花费或项目回本时，引用主表；需要查看素材时同时引用对应渠道的覆盖差额。〔清单 1、2、7〕 [表间校对](raw/core/deliverable_closures.csv)
