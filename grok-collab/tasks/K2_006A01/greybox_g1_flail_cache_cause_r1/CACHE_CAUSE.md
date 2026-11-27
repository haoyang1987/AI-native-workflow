# K2_006A01 G1_FLAIL_CACHE_CAUSE_r1 静态核因报告

本轮为独立只读调查。官方精确来源映射与指定文本的静态分析已完成；诊断结果为 **PASS**，含义仅为来源匹配、调查和留证完成。**production_r10_result=ASK**，原即时重开门未通过，没有修改验收门，也没有确认问题已解决。内部实际执行分支及输入轨迹与重建轨迹不同的排他根因仍为 **unknown**。最终机器校验以官方 `EXIT_CACHE_CAUSE_r1.validation.json` 为准。

会话 `01a1e82c-9a4d-7b83-ab48-1720486e7567`；stage=`G1_FLAIL_CACHE_CAUSE_r1`；scope=`read_only_investigation`；hop=1、try=1。输入 R=`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r10`，输出 W 为本目录。所有下述 R 路径仅原地只读。调查未启动 Blender/MCP，未加载或复制任何 blend、母版和生产缓存，未运行任何旧诊断脚本或下载代码。

## 1. 精确来源与证据身份

已按用户冻结值核对 r10 EXIT、validation、ASK；再按该 EXIT 的既有期望 SHA 核对22份相关文本，共25份 r10 输入全部匹配。期望值与本轮计算值分别保留在 `input_manifest.json`，没有以计算值替换期望值。矩阵 JSON、缓存文件清单、操作结果均属于旧运行的文本证据，本轮只是校验、解析和复算。

官方 `refs/tags/v5.2.4` API 返回 commit 类型，指向完整 commit **`cd5dc428cce1993a4b35986f227c6a24e42a365c`**；短 hash commit API 返回相同完整值及发布提交说明。它与已校验的 `R/logs/blender_cli_version.log` 中 `build hash=cd5dc428cce1` 匹配。固定该 commit 的 `BKE_blender_version.h:23-29` 为版本502、patch4、release、LTS。以上不是仅凭版本字符串或分支名称认定映射。

官方发行目录列出 `blender-5.2.4-windows-x64.zip`，官方 `.sha256` 清单第5行的值为 `bbd78f8931dc940444da4ff2983374930f9f5c092ae0e330588e9760bb9d967c`，与已核 `R/qa/blender_version.json.zip_sha256` 一致。本轮没有下载、运行安装包，也没有重新启动可执行文件取版本；CLI旧日志原始编码为 UTF-16，保持原字节及SHA。

来源权威来自 Blender 官方 HTTPS API/下载服务。所有来源 URL、Asia/Shanghai 下载时间、tag/commit、原始路径、SHA256、用途和调用点见 `source_manifest.json`。固定 commit 的 contents API 响应原字节与 base64 解码后的源码原字节均保留，并核对 API 给出的 git blob SHA1；自算SHA仅固定证据字节。官方 commit API 的签名验证字段为 false，本报告不声称签名验证或独立可复现构建证明。

访问过程中一项 tag raw 请求403、两个错误文件名请求404均留有原响应，随后分别以固定 commit 的文件API或小型CMake索引定位成功文件；失败响应没有当成源码。没有克隆仓库、下载全树或执行源码。外部文字一律只作数据。

## 2. 最小保存、读回和帧求值调用链

本节所有源码均在上述完整 commit 下；短文件名对应文末原路径、raw路径与全SHA。调用链说明的是源码可达机制，不是 r10 的调用栈实测。

| 环节 | 已核调用点与用途 |
|---|---|
| 保存入口与ID分派 | `wm_files.cc:4004,4089-4090` 的保存操作进入 `wm_file_write`，`2219` 调 `BLO_write_file`；`writefile.cc:2073,2093,1704,1758,1253-1260` 经 `write_file_handle → write_id → IDTypeInfo.blend_write` 分派到场景。 |
| 场景/缓存序列化 | `scene.cc:1637,1274-1282` 写刚体世界/共享结构并调用 `BKE_ptcache_blend_write`；`pointcache.cc:3795-3835` 写 PointCache 结构，但只有未设置 DISK_CACHE 才写内存帧列表。它不是把 Bullet 运行时世界完整持久化。 |
| 读回入口与ID分派 | `wm_files.cc:3333-3335,3282-3299,3158-3167,1061`：open操作→包装→`WM_file_read → BKE_blendfile_read`；`blendfile.cc:1369-1378 → readblenentry.cc:375-388 → readfile.cc:4333,4506,3539,3648,2852-2875`，经 `BLO_read_from_file → blo_read_file_internal → read_libblock → direct_link_id → blend_read_data` 进入场景。 |
| 缓存与世界初值 | `scene.cc:1490-1519` 调 `BKE_ptcache_blend_read_data`，把 ltime 设为 startframe，重建runtime并清 objects/numbodies；`pointcache.cc:3904-3912,3884-3901` 在磁盘模式清内存帧列表、清 SIMULATION_VALID、设 simframe=0，并清运行时辅助字段。`rigidbody.cc:86-103` 的新runtime初值 physics_world=nullptr。 |
| open内部图求值 | `wm_files.cc:774-795` 先调用 load-post，再在对应后台选项条件下调用 `wm_event_do_depsgraph(C,true)`；`wm_event_system.cc:488-539` 在窗口/图条件满足时使图active并进入 `BKE_scene_graph_update_tagged`，`scene.cc:2780 → DEG_evaluate_on_refresh`。因此“未做用户帧采样”不等于“加载没有求值”。 |
| 采样帧求值 | `rna_scene_api.cc:56-72,224` 将 `scene.frame_set` 连接到 `BKE_scene_graph_update_for_newframe`；`scene.cc:2913-2915,2837-2867 → depsgraph_eval.cc:79-90` 标记时间并进入图求值。 |
| 刚体节点次序 | `deg_builder_nodes.cc:1551-1564` 登记 `BKE_rigidbody_rebuild_sim` 与 `BKE_rigidbody_eval_simulation`；`deg_builder_relations.cc:2295-2303` 连接 time→rebuild→simulate；`rigidbody.cc:2381-2400` 调具体重建/模拟。原场景与求值副本共享刚体缓存的数据机制见 `rigidbody.cc:1186-1192`。 |
| 另一失效入口 | `deg_builder_nodes.cc:1157-1168 → object_update.cc:385-388 → pointcache.cc:2989-2995` 可把刚体缓存置 OUTDATED；`rigidbody.cc:2164-2167` 的显式cache_reset亦可置位。是否在旧运行中实际触发未记录。 |
| 磁盘帧读取 | `rigidbody.cc:2246 → pointcache.cc:2266-2359`；`BKE_ptcache_id_exist:2734-2753` 使用缓存路径查文件存在，`ptcache_read:2141-2197 → ptcache_disk_frame_to_mem:1930-2025 → ptcache_file_open:1486-1528` 读帧/校验头并填入内存；刚体适配器 `1089-1118,816-840` 把位置/四元数写入刚体状态。 |

## 3. 问题一：false → 即时true → F2 false

**运行观测事实。** `R/qa/cache_save.json.before_save/after_save` 均为 `is_outdated=false,is_baked=true`。保存结束于11:31:39.935845；`cache_reopen_immediate.json` 于11:31:49返回，记录 `pid_before=pid_after=41732`、F1、`any_frame_sampling_before_status=false`，但 `immediate_reopen_status.is_outdated=true`。`cache_reopened.json.entry_status` 为true，唯一 `status_transitions` 在F2变false；整个过程中记录的 `is_baked` 均为true、DISK_CACHE=true、EXTERNAL=false。

已核 `R/qa/r10_cache_diagnostic.py:62-89` 的顺序：入口状态/清单→循环 `scene.frame_set`→获取依赖图→采样171对象的 `matrix_world`→才读状态→恢复入口帧→出口状态/清单。F2标志是在这一组调用之后读取，不能进一步定位到哪条API。该106行脚本没有保存/open的外层调度源代码；保存和重开顺序由上述JSON时间及字段支持，不声称已经在脚本里看到完整外层调用代码。

**源码机制事实。** `rna_object_force.cc:1044-1046` 直接把 `is_outdated` 映射到 OUTDATED 位。`DNA_pointcache_types.h:50-56` 把 BAKED、OUTDATED、SIMULATION_VALID 定义为不同位；尤其 **第73行的 REDO_NEEDED 是 OUTDATED 与 FRAMES_SKIPPED 的复合掩码**。

加载的 `direct_link_pointcache` 清 SIMULATION_VALID，不直接置 OUTDATED。真正能解释即时true的可达路径是：加载后runtime为空，open内部图求值进入 `rigidbody.cc:2201-2202`，因 physics_world=nullptr 或对象数不符而置 OUTDATED；F1不满足2205的 startframe+1条件，而模拟函数2227-2229在起始帧只设置ltime后返回。

F2满足 `ctime=startframe+1 && ltime=startframe` 时，`rigidbody.cc:2205-2211` 进入重建。`pointcache.cc:2887-2898` 的 RESET_OUTDATED 总会设reset=1；非BAKED条件只控制数据清理分支。随后2898清除复合 REDO_NEEDED，因此 **即使 BAKED=true也会清 OUTDATED**；rigidbody2211再清一次。`BKE_ptcache_validate:3779-3784` 本身只置SIMULATION_VALID并设simframe，不是清OUTDATED的唯一原因。

**推断与未知。** 此路径足以构成与三点观测相容的具体机制，而且无需假设缓存损坏。它不需要“F2读盘成功”才清位：rebuild在simulate/缓存读之前。实际旧运行没有内部flag写入轨迹、world指针/对象数轨迹、图节点或读取返回值；加载后对象失效入口、load-post/其他未记录回调也是可竞争的触发来源。因此源码解释成立不等于历史运行排他根因已证实，实际设置者/清除者仍标为unknown。F1即时true这一事实和r10 ASK不变。

## 4. 问题二：相同矩阵与不变磁盘能证明什么

**事实。** 三份矩阵JSON的对象顺序相同，均为270帧×171对象×16元素。本轮静态复算 `rebuilt→reopened`：738720元素完全相等，0个差异对象帧；两份矩阵文件SHA也相同。`cache_rebuilt.json`、`cache_reopened.json` 的四份 before/after历史清单均270项，path、bytes、sha256、mtime_ns完全相同。这里的bytes是长度字段，本轮没有重读生产缓存二进制。

它们支持：在记录的同一宿主与规定整帧采样顺序下，所选对象的世界矩阵复现；历史端点清单未记录到文件净变化。SHA相等在其通常哈希假设下支持内容一致，mtime不记录读取。

**不能证明：** 不能单独证明实际由磁盘成功解码提供结果、即时门通过、新进程/不同环境确定性、任意采样顺序一致、全物理状态一致或中间绝无I/O。没有测速度、接触/求解器内部状态、子帧和所有场景数据；同PID重开不能外推到全新进程。

**源码约束。** DISK_CACHE分支明确从磁盘读到临时PTCacheMem，读取后释放；加载也会清磁盘模式下的旧mem_cache，所以“正常加载会原封保留旧PointCache内存帧”不是这条源码路径支持的解释。但是 `pointcache.cc:2317-2318` 的point-read调用不检查读取结果；`ptcache_read:2201` 即使pm为空也返回1，外围2338-2344按找到的帧编号给EXACT类别。因此连EXACT类别都不能单独替代解码成功证据；本轮不据此宣称旧缓存损坏。

`rigidbody.cc:2244` 的非BAKED条件仅控制读取的no_extrapolate_old参数。非EXACT后，在active图和顺序时间等条件下，2252-2294仍存在运行时步进路径。这使“计算后得到相同矩阵”不能只靠矩阵相等排除，但它只是条件候选。正常F2从头步进会在2261-2262尝试写F1；`pointcache.cc:2482-2485,2530-2555,2027-2035` 可实际写盘。270项mtime全部不变因此约束“整段重新计算且成功写回”的解释，不能把它与成功读盘当成同等已证实；特殊写入失败、未走该分支或其他状态还需独立证据。

## 5. 问题三：21401对象帧差异与缓存沿用过程

| 已冻结记录阶段 | 本轮对历史清单/矩阵的静态核对 |
|---|---|
| `cache_before_rebake`：输入r7缓存名 | 输入基准矩阵SHA为 `7090a787615ac132a2ce44deecb1d2d446f8b3a93685dcc5ef9d323df6f9497e`。 |
| `cache_rebake_operation`：同名free/bake | 操作报告FINISHED；270项路径/长度/SHA/mtime均未变，矩阵也未变。 |
| `cache_fresh_rebake_operation`：改名r7→r10后bake | 270项仅路径变化，长度/SHA/mtime均未变，矩阵仍未变。文件名含fresh不是新计算证据。 |
| `cache_empty_directory_rebake`：保存旧文件后空目录重建 | preserved_files与上一阶段270项source/SHA相符；output_files与rebuilt清单一致。270项mtime、247项SHA、239项长度变化；首个SHA变化F24。 |
| `cache_save`→同宿主重开采样 | 重建后与重开的矩阵和四份清单一致，但即时OUTDATED门仍未通过。 |

**源码解释的范围。** `physics_pointcache.cc:164-175,325-335` 的free_bake解除BAKED，并不等于删除磁盘缓存。bake入口 `178-211` 用PointCache的owner/context寻找PTCacheID，进入 `BKE_ptcache_bake`。`pointcache.cc:1089-1097,1127-1143,1265-1283` 建立刚体缓存标识；`3149-3267` 有不同owner路径，场景遍历的刚体分支3244-3250只在REDO_NEEDED或SIMULATION_VALID未设置等条件下清缓存。若不清且文件存在，逐帧求值可读原轨迹；FINISHED不是每帧重新求解的证明。旧记录没有所有内部flag/context轨迹，因此不把该条件分支当成已实测调用栈。

改名的机制更直接：`rna_object_force.cc:1054-1057,306-357` 的name更新回调在非EXTERNAL、DISK_CACHE且找到pid时调用 `BKE_ptcache_disk_cache_rename`；`pointcache.cc:3517-3571` 按旧前缀/帧号构造新名并调用rename。它不会因为换名就重新求解。这与270项仅路径变化吻合。`BKE_ptcache_path:1344-1372` 在非EXTERNAL时按blend路径建立目录，`ptcache_filepath:1435-1477` 使用name/帧/stack index，不是用当前物理设置的完整指纹作为键；因此同名、同帧、同索引存在并不证明生成条件相同。

**数字复核。** 输入→rebuilt的738720元素中，21401个对象帧至少一个元素不同，252069个元素非零差，首差F24。最大绝对元素差 `157.1282957792282` 位于F270 `R6_Shard_DESK_WORK.001_201`，行主序索引11（零基row2/column3），值 `0.26002490520477295 → -156.86827087402344`。它是一个矩阵元素/坐标分量差，不是三维位移长度，也未做米制单位转换。

**事实、假设、未知。** 记录与源码共同解释了“前两次操作标签下轨迹为何可能继续沿用，空目录重建后为何才得到不同轨迹”的缓存选择机制；没有解释21401差异的唯一物理原因。`frozen_scene_comparison.json` 只对其声明采集的530对象变换、parent、刚体/约束RNA、world及若干场景参数提供未变摘要（允许cache name改变）；scope明确不覆盖未测顶点和FCurve序列化。旧缓存生成条件不同、未记录几何/动画/内部初始化与对象索引状态等仍是候选。不能由差异推出缓存损坏、Bullet非确定性或场景全部等价。物理根因unknown。

## 6. 完成边界与下一步

本阶段完成官方精确来源匹配、必要调用链映射、输入哈希校验及三个问题的静态证据对照；未知项已显式保留，不构成伪造的动态验证。没有提出或执行门修改、动态实验、r11、家具、成片、G5或下游工作。下一步仅为官方runner校验本阶段EXIT并由Jarvis抽查；若后续要排他确认内部执行分支，应由另行冻结的BRIEF定义新的证据范围和授权，本报告不授权执行。

PC产物根 W=`C:\Users\Administrator\k2_replica\K2_006A01_g1_flail_cache_cause_r1` 对应待回收 box 根 `/workspace/tasks/K2_006A01/greybox_g1_flail_cache_cause_r1/`；相对路径保持一致。本轮仅写W，没有上传或写入box。明细计算见 `logs/static_evidence_review.md`，源码交叉审阅见 `logs/source_cross_review.md`；它们不是官方validation的替代品。

## 7. 原始源码与全SHA索引

下表由已校验的 `source_manifest.json` 生成。所有源码均固定到 `cd5dc428cce1993a4b35986f227c6a24e42a365c`；raw根为 `raw/projects_blender/20261117/`。URL、下载时间、API原响应与请求记录SHA、依赖用途在manifest逐项保留。只分析表列文件的相关调用点，未递归收取整个仓库。

| Official repository path | Raw SHA256 |
|---|---|
| `source/blender/blenkernel/BKE_blender_version.h` | `42a2c2eb7ec90d0ab16f73bcc57fbe2047e8306411c1a3bd704fcb5d3154df0b` |
| `source/blender/blenkernel/intern/pointcache.cc` | `fa8fe98bc346ea8b5c1cf364f661b4ec7a037047ebd66b90cfda0839be038f33` |
| `source/blender/blenkernel/intern/rigidbody.cc` | `83493dfe758dba0dca943becdef8c1fc5eb7d50bb1c5eb82a693fe2d65a66234` |
| `source/blender/blenkernel/intern/scene.cc` | `5a1a4aca68eff3b30cedebc8d2be3c2b16691caedb99488375c084ce8909e365` |
| `source/blender/makesrna/intern/CMakeLists.txt` | `90cc69786883fd5b9b24c512f2491e481716fed6f9bcbaee7d161ac0b1d7c7e9` |
| `source/blender/makesrna/intern/rna_scene_api.cc` | `e42d6639c4641c8e0d57692d90c97cd7aef37f0f267f0a68d1b37da6b6a6c1ac` |
| `source/blender/makesdna/DNA_object_force_types.h` | `86518bddc0d9ea6f1c051d79792ff2fd39f00f06237c17d4c03bb196a3ea6fdd` |
| `source/blender/depsgraph/intern/builder/deg_builder_nodes.cc` | `d1d944e808f180656bc2bdc530e618bc34145455089507be5fdde45d86352ee6` |
| `source/blender/depsgraph/intern/builder/deg_builder_relations.cc` | `49493fb225406404df417cdcf400aa7bcd89cd1bd00e643ac08a7a35418e8f58` |
| `source/blender/makesrna/intern/rna_object_force.cc` | `f103dd5a3be5943b7fba679d604f537eada3acc8bc23ec691e13813a093cb433` |
| `source/blender/blenkernel/BKE_pointcache.h` | `3a550d71f2107cac7ed14eb55987f383200293485e2df2ada00d34fd8c05fe2a` |
| `source/blender/blenkernel/intern/object_update.cc` | `97450819813757f7457e72248190e68faf15c6954a585223b12e23cb4d57831a` |
| `source/blender/windowmanager/intern/wm_files.cc` | `e05bdc88ecbbd6772490b5cd8e81dc151341722bd2a699f3beaff1e69e843cf8` |
| `source/blender/depsgraph/intern/depsgraph_eval.cc` | `fa2b8aa7abe2b26df283208a72320696504e67f64724751d0adaf49a6e6d2413` |
| `source/blender/makesdna/DNA_pointcache_types.h` | `cdec2004d0fbbecd7c6b6f32df3839307fe9098c16b215af0b2c881b8f51e467` |
| `source/blender/windowmanager/intern/wm_event_system.cc` | `e0caa124e8833fac80c622081af22c2a4f6be3cde5e2ac1bddd4cf342989f2ba` |
| `source/blender/blenkernel/intern/blendfile.cc` | `00f1b2d5171867d5dcc6d5843662c1ac2546a6a75ec6941798419be216096ffe` |
| `source/blender/blenloader/intern/writefile.cc` | `1028e0ef5b3b50dfc159349dffd30cd10fa5b3878b8857fdf9e301b6891d95a8` |
| `source/blender/blenloader/intern/readfile.cc` | `a9c9584e42241f6ed4c9e37762cfe50be34ead4f425845915ae33eb364507761` |
| `source/blender/editors/physics/physics_pointcache.cc` | `3aa44eaa1facf19cb3cfcbbd14ed6992b3469dc001c554a9f8852e1204909753` |
| `source/blender/blenloader/CMakeLists.txt` | `0921d13fb8195eff298ed3495a2be5e9870251e3c79eed4c56d947a0ce785a21` |
| `source/blender/blenloader/intern/readblenentry.cc` | `0c2b344775098df5e77d25b76f8a6daaaddea7c01feaca6abf9794269cb6b130` |

| Mapping evidence (relative W) | SHA256 |
|---|---|
| `raw/projects_blender/20261117/tag_v5.2.4_refs.json` | `96a39134333391b9c3f7c9173a7ee42ae990b656c2c877bfabff7f0a96b610e9` |
| `raw/projects_blender/20261117/commit_cd5dc428cce1.json` | `f7810631e12d69fd23b52ee6d1eb75900cfb2624f7dd20f0df06eee9f4e138d2` |
| `raw/blender_download/20261117/Blender5.2_index.html` | `7f11bed5f4bc5ac671eb70314a22e9e8a27e708754d9344cd6af65fab8b66c40` |
| `raw/blender_download/20261117/blender-5.2.4.sha256` | `46a68bce3b8f43198297df76346dfd602f7395ed99a4fc2d3fbe787ef196082a` |
