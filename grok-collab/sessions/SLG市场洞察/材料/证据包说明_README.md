# 证据与复算 · 海外 SLG V2

[回到离线报告](../../03_breakout_and_next_hit_codex.html)　·　[本轮结论变化](../../ITERATION_V2_NOTES.md)　·　[离线浏览器测试](verification/offline.json)　·　[数值复算记录](verification/recalculation.json)

报告可单独打开。以下材料让读者能从图表查回观测值，在本地重算关键结果。下表首列的字母与报告右上角「取证口径」对应。原网页仅在点击链接时访问。表中部分商店、分析平台或发行商页面需要网络、地区可用性或访问权限。

## 从哪个文件开始

| 报告标号 | 第一张表 | 继续核查 |
|---|---|---|
| Y 起量与市场 | [49 款筛查](screen_49.csv) | [35 个月](market_month.csv) · [年度汇总](annual.csv) · [年度增减](annual_bridge.csv) · [244 个起量月龄](age_cells.csv) · [前后两段](first_six.csv) · [不同新品定义](entry_sensitivity.csv) · [换门槛](threshold_cases.csv) |
| M 商店量收 | [32 款全景](market_32.csv) | [699 个产品月](product_month.csv) · [1,632 个地区与系统组合](country_os.csv) · [同权对照](country_standard.csv) · [64 个包与日期](release.csv) |
| C 下载来源 | [地区与系统](country_os.csv) | [逐月来源](reused/category_channels.csv) · [双区独立基线](reused/disjoint.csv) · [补充表](extracts/chstore.csv) |
| S 曝光 | [4,380 个 SOV 观测](net_sov.csv) | [API 参数](requests.json) · [视频查询覆盖](video_queries.csv) |
| A 受众 | [包级画像](audience.csv) | [跨应用](affinities.csv) · [产品与原型交叉使用](pool_overlap.csv) |
| V 广告 | [113 组实帧标注](video_observations.csv) | [单元前五](video_top5.csv) · [逐对比较](video_pairs.csv) · [主体](video_body.csv) · [换判定条件](video_distance_sensitivity.csv) · [回查前月](video_previous.csv) · [常青](video_persistence.csv) · [旧版高峰](ad_timeline.csv) |
| R 长留 | [当地主包](local_retention.csv) | [美国参考包](anchor_retention.csv) · [190 对](paired_contrasts.csv) · [同获客月](retention_same.csv) · [同产品月龄](retention_age.csv) · [日](daily_curve.csv) · [周](weekly_curve.csv) · [十款共同样本](matched_ten.csv) · [五组差值](matched_ten_pairs.csv) · [人月拆分](activity_math.csv) |
| Q 评论 | [美国 iOS 汇总](review_total.csv) | [窄词与联盟逐月](extracts/review_check.csv) · [同期复核](reviews_recent.csv) · [旧表摘要](reused/review_audit.csv) |
| F 流程 | [100 条来源、事实及限制](public_games.csv) | [产品判断与立项卡](editorial.json) · [公开网址](web_index.csv) |
| X 跨品类 | [60 款入池依据](pool_members.csv) | [55 款同年窗](mobile_year.csv) · [分端](mobile_os.csv) · [逐月留存](mobile_ret.csv) · [29 条公开案例](public_pool.csv) |
| G 玩法检索 | [200 个位置](gameplay_200.csv) | [检索新增 5 款](extra_prototypes.csv) · [新增留存原值](extracts/hold_ret.csv) · [108 条片段命中](embedding_108.csv) · [旧 aggclaw 目录](reused/aggclaw.csv) · [旧平台记录](reused/agg_notes.md) |
| P 立项 | [八张卡](prototypes.csv) | [四组权重及对照](weights.csv) · [逐项去权](weight_stress.csv) |

## 连接键、单位和样本

- **身份**　先看 `market_32.csv`。`code` 是报告短名，`uid` 或 `UID` 是 ST 统一产品，`app`、`APP_ID`、`PKG` 为商店包。iOS 数字 ID、日期与文件指纹建议按文本导入。`primary=1` 是 20 款重点，含指定 17 款和 Lordrush、Top Force、Last Beacon。32 款包含 28 款首次放量、3 款旧参照与相邻品类 Palmon。额外的 Top War 仅有背景来源，不加入 32 款。
- **文件格式**　CSV 使用 UTF-8 BOM，分隔符为逗号，列表、对象用 JSON。数值以次、美元计，报告表头注明万或亿。`rpd` 等于同窗商店流水合计除以全部下载合计。地区份额、画像、留存及搜索占比用百分数，`sov` 和单元 `share` 是 0–1 的原值，网页乘 100。`dx`、`dy` 是第 4–6 月除以前 3 月的倍数。空字段、未返回、窗口不完整与明确的 0 分开处理。显示取整可能引入尾差。
- **起量**　以读取时的 4X Strategy 统一产品分类回看 2019.04–2026.11，各地商店合计排除 CN、WW。`extracts/breakthrough.csv` 取 2024.01–2026.11 任一月下载 ≥100 万或流水 ≥1,000 万美元的并集。`BREAK_DL` 为历史首次过下载线，`BEGIN_M` 为最早正下载，`BREAK_BOTH` 要求同月双过线。M0 从首次过下载线的自然月起算。年度同期固定 1–11 月，起量史含 2024 和 2025 年 12 月。现有分类、分包、改名以及估计覆盖会影响筛选。
- **地区与端**　T1 七国为 US、DE、GB、JP、KR、CA、AU。新兴四国为 IN、BR、ID、MX。全海外另含其他地区，两组占比不会加总到 100%。`country_os` 中 `ALL`、地区集合和单国重叠，`all` 已含双端。`obs` 为完整覆盖数，全海外行用是否有数标记。`country_standard` 以两端各自下载占比的平均值作为共同国家权重，只取两端都完整且达到指定下载数的国家。
- **量收与渠道**　ST SQL 表中 `EST_REVENUE / 100` 计美元。旧版 [15 个产品月](reused/revenue_check.csv) 的 WW 两项 API 与 SQL 均一致。Last Asylum 9 月与公开月报仍有差额，见报告 M 和 `web_index` 的 M-01、M-02。`pc = 100 × search / paid`，`paid` 是付费来源下载。`srcdl`、`chdl` 为来源表下载。SOV 按国家、网络、月分别比较，没有跨网换算预算。商店流水不含广告收入，用户级收入、投放花费和净回收不可见。
- **留存**　重点产品以 2026.09–11 各地各端下载领先包反查 6–8 月，可能漏掉较早的旧包。补充 12 款采用美国参考包。每格下载至少 1,000 且 D1、D7、D30、D60、D90 齐全，取等权中位数。`paired_contrasts` 是各对的最大共同样本。专题 `retention_same` 固定 24 格，美国参考包覆盖六国，无日本，18 格 iOS、6 格 8 月 Android。十款名次也严格用这 24 格。先逐格相减再取中位数，与两款中位数相减可能不同。周和日是两条独立序列。
- **评论与画像**　评论按 2026.01–11 美国 iOS 主包，以有正文的记录为分母。宽词表为广告与落差词共现，窄词表和联盟讨论另查 12 款，匹配表达式见两版 SQL。词表不能判断每条评论的真实态度。画像使用 2026 Q3 美国参考包 59 个观测，另取日本、韩国、巴西、印度 `leader=True` 的 86 个观测。另 15 个非领先包留作核查。跨应用亲和为统一产品有向关系，至少两个月且平均渗透不低于 1%。
- **原型**　名称前缀和已知 ID 检索返回 591 个统一 ID，有同名或工具应用。取 46 款与原研究的 9 款组成初选池，按 2025、2026 年 1–11 月对齐。另用玩法检索得到 195 个去重 ID，11 个当期下载达百万，其中可核对为非 4X 的 7 个有 2 个已在初选池。另外 5 个独立保留。`mobile_os.n` 为可比月份数，展示至少两个月。小程序排名、销量、评价和商店数据分别记录。公开案例与两批移动产品有交叉。
- **立项**　`i` 为原型号。七项依次是同类验证、三秒理解、回城复用、联盟深度、跨区广度、素材空间、制作轻便。评分为 20 × 加权平均分，满分 100。≥82 进 Tier 1，≥75 且低于 82 进 Tier 2，其余为 Tier 3。`drop=0` 为完整权重，1–7 为依次移去一项再归一。分值和停止线均为研究建议。

## 广告复核方法

1. 2026 年 11 月美国统一产品、视频、每个网络最多前 5 个单元。20 × 7 共 140 组，103 组有返回，487 个位置，98 个首位有正份额。选单元第一条有效视频，单元份额不可直接分给其中一条。29 个首位含多条视频。另有 4 个 IP 加样、2 个地区 TikTok 样本和 9 个历史参照，共 113 张八帧图，按 `key` 内嵌在 HTML 的 `clipdata` 中。`times` 是秒，`sha` 是视频文件指纹，图像指纹单独记录。`signals` 三位依次代表能否看清目标、动作和反馈。标注针对画面，未听审原声。
2. `video_pairs` 在同产品内跨网配对。原片灰度预处理为 `fps=4,scale=32:48:flags=area,format=gray`。各至少 100 帧且宽高比相差不超过 10% 才比较。头 12 帧，尾段为结束前 22 至 2 秒的 80 帧，两端各允许平移 0、±1、±2 帧。平均绝对差 ≤10 算相近。头段命中 ≤2 且尾段 ≥56 归为异头近尾。不同片长不截成同一时长。
3. 主体各去掉头 12 帧、尾 8 帧。允许前后平移 20 帧，取匹配点数最多的平移，平局先取偏移量更小再取有符号值更大者。按较长主体作分母，未对齐位置计未匹配。`bins` 和 `bin_n` 记录分为 12 段的命中数与点数。`verification/frame_delta.json.gz` 含 163 对各个平移下逐点灰度绝对差均值的向上取整字节，Base64 编码。整数阈值下可无损复核判定，`h`、`t` 按 −2 到 +2 帧，`m` 按 −20 到 +20 帧排列。未打包整段视频。该检验不能排除变速、比例变化和音轨差异。
4. 常青检验先找 11 月首位单片、单元份额 ≥50%、第一监测日在 9 月以前的 30 组，再查同口径 9、10 月前五。`video_previous` 保留这 60 次回查的 294 个单元与子视频 ID。只按同一视频 ID 跟踪，不用首次监测日推断持续投放。`v1_visual_index` 与 `crosscode` 以文件 SHA-256 对上两轮编码。历史周库不区分国家与系统，不能回填美国分网结果。

## 如何复算

在含报告 HTML 的目录中运行以下命令。数值复算只需 Python 3 标准库，不联网，不会改写文件。

```sh
python3 -B evidence/v2_codex/verify.py
shasum -a 256 -c evidence/v2_codex/SHA256SUMS.txt
```

- [校验程序](verify.py)从旧表、增补提取表、图片及画面差值重新计算关键计数、比率、排名与方法敏感性，再对照 HTML 数据和校验清单。校验通过只代表已检查的计算、文件一致性及已记录的交互测试，不验证因果或第三方估计是否等于厂商后台。
- [浏览器测试脚本](verification/check_offline.cjs)为可选复测，需已安装的 Node、`playwright-core` 和 Chrome。运行 `node evidence/v2_codex/verification/check_offline.cjs`，使用本机临时目录输出测试记录和截图。默认走 macOS 版 Chrome，可用 `CHROME_PATH` 指定本地可执行文件。浏览器在离线环境打开本地 HTML，禁止远端请求，覆盖 320–1,440 像素、32 款档案、190 对比较、图片解码、评分调权和 15 组 CSV 导出。
- [原始文件清点](v1_index.csv)列出旧证据 278 项的大小、哈希及可用行数。`local_input` 标出本轮直接复用或用于核对的 37 项。`reused/` 保留所需副本与选定行，部分素材台账只保留索引。`reused/agg_notes.md` 是 12 月 14 日的平台记录，调整了本包内相对链接。没有新开付费分析。
- [补充 SQL](queries.sql)与[旧模板](reused/queries.sql)使用授权视图占位符。[回执](sql_receipts.csv)登记 41 份未截断的补充结果，`extracts/` 同名 CSV 保留 6,726 行。另有一份竞品按周汇总 `additional_five_weekly.csv`。[请求参数](requests.json)含 269 份成功请求模板，保留覆盖探查与分批调用。模板数量不等于独立观测数。账号、密钥和临时媒体链接均不在包内。
- [公开索引](web_index.csv)包含 153 条来源记录、150 个不同网址，产品流程用 F、跨品类用 X、追加原型用 G、口径核查用 M。单包日期另见 `release.csv`。资料的发布时间、产品版本和可支持的结论以各表的日期、事实与限制列为准。

