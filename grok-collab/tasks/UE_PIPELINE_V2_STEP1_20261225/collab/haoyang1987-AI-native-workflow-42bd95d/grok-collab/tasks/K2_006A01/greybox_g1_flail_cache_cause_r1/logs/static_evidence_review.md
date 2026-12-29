# r10 既有文本证据静态审阅

本轮生成：2026-11-17 14:28:21（Asia/Shanghai）。父会话：`01a1e82c-9a4d-7b83-ab48-1720486e7567`；子任务：`static_evidence`，hop=2。范围仅为已冻结 r10 文本的哈希校验、字段核对、矩阵 JSON 与历史文件清单的静态计算；没有运行 r10 脚本、读取 blend/缓存二进制、启动 Blender/MCP、联网、改旧树、接触锁/PID 或轮询。本文不是官方源码映射结论，也不改变 r10 的 ASK。

输入根 R=`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r10`。先核 `EXIT_G1_FLAIL_r10.json` 的 SHA256 为 `d075157b1ce2c9858fd943f3405bfb5cb4774c834a87fb9eb463bd18fefd271a`，再逐文件与其 `evidence[].sha256` 比较；下表全部一致，没有替换期望值。

## 1. 保存、重开、采样的事实与证据缺口

1. `qa/cache_save.json`：`started_at=2026-11-17T11:31:39.825089+08:00`，`save_result=["FINISHED"]`，`before_save.is_outdated=false`、`after_save.is_outdated=false`，缓存名均为 `K2_G1_FLAIL_r10`。`saved_sha256` 为工作文件标识 `16f6627be1a01c2941d1824fd63d0773867688a6db290d3351fa7f402900d6a8`；本轮没有读取该 blend。
2. `qa/cache_reopen_immediate.json`：开始于 `11:31:49.293572+08:00`，`open_result=["FINISHED"]`，`pid_before=pid_after=41732`、`frame=1`、`any_frame_sampling_before_status=false`，`immediate_reopen_status.is_outdated=true`；`is_baked=true`、`use_disk_cache=true`、`use_external=false`、`filepath=""`，`info="270 frames on disk."`。
3. `qa/cache_reopened.json`：`entry_status.is_outdated=true`，仅一条 `status_transitions`，其 `frame=2`、`status.is_outdated=false`；`exit_status.is_outdated=false`。`qa/flail_bake.json.native_status_transitions_during_sampling` 同样报告 F2 转换。
4. `qa/r10_cache_diagnostic.py:62-89` 的 `capture(label)` 顺序为：第65行先读入口状态，第66行取磁盘清单；第74-77行依次 `scene.frame_set(frame, subframe=0)`、`evaluated_depsgraph_get()`、取各刚体的 `evaluated_get(dg).matrix_world`；第78-81行才读状态并记录变化；第83行恢复原 frame/subframe；第85行取出口状态及第二份清单。这意味着“F2=false”是在 F2 `frame_set`、依赖图获取及矩阵采样之后读到，无法只凭记录分辨三者中哪一步清了标记。F1 采样未产生不同于入口的状态记录。
5. 该已校验脚本只有106行，仅定义 `capture` 和 `rebake` 等辅助函数，没有 save/open 操作源代码、完整调度代码、Blender 内部栈或分支轨迹。保存→即时重开→采样的外层次序有 JSON 时间和字段支持；不能说已经在这个脚本中核实完整 save/open 调用链。`any_frame_sampling_before_status=false` 是历史记录字段，并非本轮重放验证。

**结论与边界：** 三个状态点和同 PID 的历史观测成立；`is_outdated` 的设置、清除究竟由序列化重置、加载后依赖图更新、缓存有效性处理还是其他路径触发，不能由这些本地文本单独定因。需要父任务匹配精确官方源码；即使发现静态可达路径，也不等于记录已经观测到该路径。保存前后 false 只说明两个状态观察点，不能证明保存文件中的所有运行时状态完整持久化。当前根因未知。

## 2. 738720 个相同元素和不变文件清单的证明范围

本轮直接解析 `qa/cache_matrices_{before_rebake,rebuilt,reopened}.json`，核对 `object_names` 顺序完全相同、171个对象、`rows[].frame` 恰为1至270、每对象矩阵16个有限数值；未调用任何旧诊断代码。

`rebuilt` 与 `reopened` 的矩阵文件 SHA 同为 `558d3897f7f951431b6e79352193672f4afc02a2d7fa409d93fa9ab5ad75d804`。静态逐元素复算得到 `270×171×16=738720` 个元素全部相等，0个不同对象帧、0个不同元素、最大绝对元素差0。与 `qa/cache_matrix_comparison.json.fresh_bake_to_reopen` 一致。

本轮对 `qa/cache_rebuilt.json` 与 `qa/cache_reopened.json` 中两个阶段的 `cache_inventory_before`、`cache_inventory_after` 作完整 JSON 比较：每份270条，四份清单完全相等，每条 `path`、`bytes`、`mtime_ns`、`sha256` 都相等。这里校验的是历史文本清单，不是本轮重新读取磁盘缓存；`bytes` 字段是文件长度，不是缓存文件的全字节内嵌证据。清单采集逻辑见 `qa/r10_cache_diagnostic.py:35-37`。

这些结果支持：在所记录的同一宿主重开和规定采样顺序下，所选171个刚体的整帧世界矩阵可以完全复现；在采样前后两个观察点，所记录的270个缓存文件路径、长度、SHA及mtime没有净变化。

这些结果不能单独证明：

- Blender 的实际结果一定由磁盘读回分支提供；也可能存在运行时内存状态或计算后得到相同结果的路径，是否可达须由精确官方源码另查。
- 中间从未发生读取、写入或先改后还原；端点清单不是 I/O 事件轨迹。SHA一致在所用哈希假设下支持内容一致，但mtime本身不记读取。
- 即时重开门已通过；采样前 `is_outdated=true` 是独立的明确失败条件。
- 新进程、不同环境、其他求值顺序同样一致；记录明确是同 PID41732。
- 全状态相同；没有逐项比较速度、接触流形、约束求解器状态、内部缓存标记、子帧、未采样对象和所有物理内部状态。

## 3. 输入缓存与空目录重建的差异

按历史记录时间和清单字段可整理出以下过程。本轮只比较文本，未重复任何操作。

| 阶段 | 记录与状态 | 相对前阶段的270条文件清单变化 | 矩阵证据 |
|---|---|---|---|
| 输入采样 | `cache_before_rebake.json`，缓存名 `K2_G1_FLAIL_r7` | 基准 | SHA `7090a787...f9497e` |
| 同名 free/bake | `cache_rebake_operation.json`，11:30:02.916625至11:30:03.409871；两个操作均报告 FINISHED | 路径、长度、SHA、mtime均0项变化 | `cache_matrices_after_rebake.json` 与输入文件同 SHA |
| 改名后 bake | `cache_fresh_rebake_operation.json`，11:30:43.491431至11:30:44.192831；名称 r7→r10 | 270项路径变化，长度/SHA/mtime均0项变化 | `cache_matrices_fresh_bake.json` 与输入文件同 SHA |
| 空目录重建 | `cache_empty_directory_rebake.json`，11:31:19.572491至11:31:24.931208；记录保存旧270文件后 bake | 270项mtime变化、247项SHA变化、239项长度变化；首个SHA变化为F24，路径0项变化 | `cache_matrices_rebuilt.json` 与输入不同 |
| 保存后同宿主重开采样 | `cache_save.json`、`cache_reopen_immediate.json`、`cache_reopened.json` | 相对 rebuilt 0项变化 | 738720元素全部相等 |

核对细节：`cache_empty_directory_rebake.json.preserved_files` 的270项 `source`/`sha256` 均与前一个 `cache_fresh_bake.json` 清单一致；`output_files` 与 `cache_rebuilt.json.cache_inventory_before` 全部相等。这为各阶段文本之间建立一致联系。改名操作记录的 `reason` 最初将“换新名”解释成强制新文件；后续空目录记录的 `reason` 更正为“改名只是重命名既有文件”。应优先依据清单和后续修正，不能把文件名中的 `fresh_bake` 当成已发生新计算的证明。

本轮静态复算 `before_rebake→rebuilt`：

- 比较738720个元素，有21401个对象帧至少一个元素不同，非零差元素共252069个；第一处在 F24 的 `R2_FlailBall`。这些数值与既有矩阵摘要一致。
- 最大绝对元素差为 `157.1282957792282`，位于 F270 的 `R6_Shard_DESK_WORK.001_201`，行主序扁平索引11，即零基 row2/column3；输入值 `0.26002490520477295`，重建值 `-156.86827087402344`。
- 采样代码按 `matrix_world` 的行迭代展平（脚本第77行）。该最大值出现在平移列的一个坐标分量；它仍然只是该元素的绝对差，不能当成米制位移，也不是三维欧氏位移长度。没有在本轮核对单位尺度或做单位换算。

**可解释的事实层：** 前两次 bake 标签下没有出现可见的缓存内容更新，空目录重建后才记录到新缓存内容和新矩阵轨迹，且两者首次差异均在F24。由此可以解释“为何仅看 FINISHED 或改名就断言重烘焙不足”，以及该差异是在输入轨迹与空目录重建轨迹之间测得。

**仍属假设：** 旧同名缓存被选中并复用、改名沿用了原缓存内容，是与记录高度一致的机制候选；需要官方实现核对文件选择、rename及bake分支。旧缓存与当前场景的生成历史可能不同、未记录内部状态可能影响重建结果等，均是竞争解释。单凭差异大小和时间不能判定缓存损坏，也不能判定 Bullet 非确定性。

**排除限制：** `qa/frozen_scene_comparison.json` 报告530个对象的局部变换、parent、刚体与刚体约束RNA、world RNA、相机类型、frame/fps/gravity/hero radius 未改（只有point_cache名称r7→r10），且 rebuilt/reopened 场景快照相同；该文件的 `scope` 明确没有覆盖未测顶点或 FCurve 序列化。本子任务未读取范围外场景文件，也未独立重算该场景摘要。因此它支持“被采集的显式参数未改”，不能推出所有生成条件及状态相同。21401个差异的物理根因仍未知。

## 4. 输入校验清单

以下均相对R。期望SHA来自已核 EXIT；本轮计算结果与期望完全一致。缓存 JSON 中的旧记录不冒充本轮动态运行结果。

| 路径 | SHA256 |
|---|---|
| `qa/cache_after_rebake.json` | `4b533b0dcd8aeb4a55a4af3f509a88696e2221ec1598a9d95e7a2e9a70036e6d` |
| `qa/cache_before_rebake.json` | `f099e76b4ee32e465cd9943da97cafbccf677e91000850d1a3acf6f928f11b99` |
| `qa/cache_empty_directory_rebake.json` | `b6ba747e4213140b4b5245b56220c1f9fa285c24569bb6aa5c0797873dd952cd` |
| `qa/cache_fresh_bake.json` | `9e10ea8a196ec74c218b6aa5a7972a5f778f2db7869b920fd917d149d7f801f7` |
| `qa/cache_fresh_rebake_operation.json` | `473faf6642ec6ee997bd8f331748cde8d62b6139f1e46d3168e85f0dbb343146` |
| `qa/cache_initial_observation.json` | `12c0fb88f6228fc9db1951aa67893428110a0cb1dfacedd56b52b63c5d4581b7` |
| `qa/cache_matrices_after_rebake.json` | `7090a787615ac132a2ce44deecb1d2d446f8b3a93685dcc5ef9d323df6f9497e` |
| `qa/cache_matrices_before_rebake.json` | `7090a787615ac132a2ce44deecb1d2d446f8b3a93685dcc5ef9d323df6f9497e` |
| `qa/cache_matrices_fresh_bake.json` | `7090a787615ac132a2ce44deecb1d2d446f8b3a93685dcc5ef9d323df6f9497e` |
| `qa/cache_matrices_rebuilt.json` | `558d3897f7f951431b6e79352193672f4afc02a2d7fa409d93fa9ab5ad75d804` |
| `qa/cache_matrices_reopened.json` | `558d3897f7f951431b6e79352193672f4afc02a2d7fa409d93fa9ab5ad75d804` |
| `qa/cache_matrix_comparison.json` | `efff1d6ef2fa2a113a63cece3a06179aeca68d1535ce628b700ecea1f7849b09` |
| `qa/cache_rebake_operation.json` | `52c2b1953450569d621907431ed817c0de53559fe83ccbb9801d376b2c611c7e` |
| `qa/cache_rebuilt.json` | `1915e0dbb870cc8d4a4a586ebb2b6c07abf4e61a8056ed0c7b0501f834135f6f` |
| `qa/cache_reopen_immediate.json` | `40d039a5f8fe406707df44fb554559fc348f223ef8283e33df8c842dbfeca38a` |
| `qa/cache_reopened.json` | `6dcf2f7c5e7e64e8a710f89f53225b36175a8404904c5f07b2b38a0df1f467ab` |
| `qa/cache_save.json` | `3c14c06699d3793bbd318380b3481c64afb06c75377bd60eddb871fd5c69baf5` |
| `qa/flail_bake.json` | `38e9acb82a57776e75aea614c14859a5dd9cd25ea4c63c5c23ed00231a60424d` |
| `qa/frozen_scene_comparison.json` | `5f9a7017be1ea42ae1e015cda701bf1fb75ca6821412377d4e1ea5c9cf143149` |
| `qa/r10_cache_diagnostic.py` | `de321fc5f2e686d92206619e4ec35227d5c950689ba608bb35ac065a6300e7f5` |

根因与内部实际分支留待父任务整合精确官方源码。r10 官方结果维持 ASK；本报告无权豁免门、提出生产继续或将诊断结果当制作通过。
