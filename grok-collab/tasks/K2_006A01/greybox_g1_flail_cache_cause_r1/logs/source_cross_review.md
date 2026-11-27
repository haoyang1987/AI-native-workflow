# 精确源码机制交叉审阅

生成：2026-11-17 14:34:13（Asia/Shanghai）；父会话 `01a1e82c-9a4d-7b83-ab48-1720486e7567`，子任务 `static_evidence`，hop=2。仅读本轮已下载源码及此前已核 r10 文本，未联网、运行任何下载代码或旧脚本、启动 Blender/MCP、观测进程、访问锁或改动 r10。源码只作证据数据。

**审阅结论：存在与全部三个标志观察点相容的官方源码机制；F2 清 `is_outdated` 不需要先证明磁盘读取成功。关键是 `PTCACHE_REDO_NEEDED` 为复合掩码，包含 `PTCACHE_OUTDATED`。如果只搜索字面 `PTCACHE_OUTDATED`，会漏掉适用于已烘焙缓存的清位路径。该机制的条件成立可以由源码严格推导；r10 没有记录内部调用栈、ltime、物理world指针和读写分支，因此不能宣称已经排他地确认实际根因。**

## 证据身份

官方完整 commit 由父任务映射为 `cd5dc428cce1993a4b35986f227c6a24e42a365c`，tag=`v5.2.4`。本子任务对以下原始文件重算 SHA，与当前 `source_manifest.json` 的成功条目一致；不独立扩大 tag 核查范围。源文件根为 `raw/projects_blender/20261117/`。

| 源码路径 | SHA256 | 本次引入目的 |
|---|---|---|
| `source/blender/blenkernel/intern/pointcache.cc` | `fa8fe98bc346ea8b5c1cf364f661b4ec7a037047ebd66b90cfda0839be038f33` | 序列化、加载、重置、读写及清标志语义 |
| `source/blender/blenkernel/intern/rigidbody.cc` | `83493dfe758dba0dca943becdef8c1fc5eb7d50bb1c5eb82a693fe2d65a66234` | F1/F2 world重建、缓存读取与步进分支 |
| `source/blender/makesrna/intern/rna_object_force.cc` | `f103dd5a3be5943b7fba679d604f537eada3acc8bc23ec691e13813a093cb433` | 对齐Python观测字段与底层位标志，检查改名/外部缓存回调 |
| `source/blender/makesdna/DNA_pointcache_types.h` | `cdec2004d0fbbecd7c6b6f32df3839307fe9098c16b215af0b2c881b8f51e467` | 解析 `PTCACHE_REDO_NEEDED` 掩码；这是判断清位机制的必要依赖 |

本地观察点与全文SHA清单见 `logs/static_evidence_review.md`；其中 `qa/cache_save.json`、`qa/cache_reopen_immediate.json`、`qa/cache_reopened.json` 所有相关状态的 `is_baked` 均为 true，`use_disk_cache=true`，`use_external=false`。F2 的 `is_outdated=false` 在采样代码完成 `frame_set`、依赖图获取和矩阵读取之后才观察到。

## F2 清位：完整条件推导

1. `rna_object_force.cc:1026-1028` 将 `is_baked` 映射到 `flag & PTCACHE_BAKED`；`:1044-1046` 将 `is_outdated` 映射到 `flag & PTCACHE_OUTDATED`，两者均清除可编辑属性。它们不是同一个标志，也不是 `SIMULATION_VALID` 的反值。
2. `DNA_pointcache_types.h:50-52` 定义 BAKED、OUTDATED、SIMULATION_VALID 为不同位；`:73` 定义 `PTCACHE_REDO_NEEDED = PTCACHE_OUTDATED | PTCACHE_FRAMES_SKIPPED`。因此清 `~PTCACHE_REDO_NEEDED` 同时清 OUTDATED 与 FRAMES_SKIPPED，不会清 BAKED。
3. `rigidbody.cc:2201-2202` 在物理world为空或对象数改变时设置 OUTDATED。`:2227-2229` 的模拟入口在 `ctime<=startframe` 时将 `ltime=startframe` 后返回。与保存F1、重开F1的记录相容，但 r10 未直接记录这些内部值和分支。
4. `rigidbody.cc:2205-2207` 在 `ctime==startframe+1 && ltime==startframe && OUTDATED` 时调用 `BKE_ptcache_id_reset(..., PTCACHE_RESET_OUTDATED)`。r10 的起始帧为1，所以该时间条件对应F2。
5. `pointcache.cc:2887-2888` 在 RESET_OUTDATED 模式下无条件设置 `reset=1`。虽然`:2890-2893` 的显式清 OUTDATED 和 `clear=1` 受 `!BAKED` 条件限制，但随后`:2896-2898` 的 reset 分支仍会执行 `BKE_ptcache_invalidate(cache)` 和 `flag &= ~PTCACHE_REDO_NEEDED`。所以即使 BAKED=true，OUTDATED也会在这里清除；受BAKED保护的是清缓存数据的路径，不能把它误读成整个标志重置均被禁止。
6. 返回后 `rigidbody.cc:2208-2211` 重建模拟world，调用 `BKE_ptcache_validate`，再清一次 REDO_NEEDED。`:2211` 也是一个直接适用于该路径的复合掩码清位点。
7. `pointcache.cc:3779-3784` 的 `BKE_ptcache_validate` 仅设置 SIMULATION_VALID、写 `simframe`；它自身不清 OUTDATED。不能用“validate了”代替上述精确掩码解释。
8. 之后 `rigidbody.cc:2246-2249` 才尝试并处理缓存 EXACT 读取。由此，F2 OUTDATED=false 可以在磁盘读取结果产生之前已经成立；该标志变化不是读盘成功的判据。

这条链能在 BAKED=true 持续成立的同时解释 F2 标志自然清除，无需假设先取消烘焙，也无需猜测缓存损坏或求解器非确定性。仍应写成“精确源码支持的条件机制，与历史观察一致”，不能写成“本轮观测到Blender实际执行了此分支”。

## 保存、加载和即时 true 的边界

`pointcache.cc:3795-3800` 写出 PointCache 结构；磁盘缓存条件下不把 `mem_cache` 链表写入blend。`direct_link_pointcache`（`:3884-3901`）在磁盘模式清空内存链表、清 SIMULATION_VALID并重置 simframe/运行时指针，但并不直接置 OUTDATED。

因此，“加载函数无条件把 is_outdated 设true”不成立。更合适的候选链是：加载重置运行时状态，后续world重建/失效路径设置 OUTDATED；相关设置点包括 `rigidbody.cc:2164-2168` 的 cache_reset、`:2201-2202` 的空world/对象数检查，以及 `pointcache.cc:2876-2885` 的 depsgraph/baked reset。父任务应结合已下载调用者补足加载后调度链。没有内部状态轨迹时，不能区分每个可能设置点在本次运行中的贡献。

## 在已审文件内发现的其他清位点

下表是这些文件内的最小符号追踪结果，不宣称穷尽整个仓库或所有运行时写入。此表的目的在于避免漏看别名掩码。

| 位置 | 清位条件与意义 |
|---|---|
| `pointcache.cc:2482-2485` | 首帧写入检查清 REDO_NEEDED；这是与F2重建/读取不同的潜在清位来源。 |
| `pointcache.cc:2890-2893` | 非BAKED且OUTDATED时显式清位并标记要清缓存。 |
| `pointcache.cc:2896-2898` | RESET_OUTDATED 导致 reset=1 后清 REDO_NEEDED，BAKED=true也适用；本问题核心。 |
| `pointcache.cc:3060-3066` | 不复制cache数据时只保留设置位，也会清OUTDATED和BAKED；不应直接用于解释“BAKED始终true”，除非另有恢复/复制证据。 |
| `pointcache.cc:3337-3342`、`:3376-3386` | 烘焙收尾清 BAKING/REDO_NEEDED或OUTDATED，并可置BAKED；r10重开后采样没有记录此阶段新烘焙，不能任意套用。 |
| `pointcache.cc:3673-3674` | 外部缓存加载设置BAKED/DISK/SIMULATION_VALID并清OUTDATED/FRAMES_SKIPPED；已观测use_external=false，已审RNA改名入口`:320-325`要求EXTERNAL，因此这条RNA入口不是当前记录的首选解释。 |
| `rigidbody.cc:2211` | Fstart+1的重建路径再次清REDO_NEEDED。 |

## EXACT、磁盘未变与重算假设

`BKE_ptcache_id_from_rigidbody`（`pointcache.cc:1089-1118`）为刚体绑定 `read_point=ptcache_rigidbody_read`、`read_stream=nullptr`，数据类型为位置和旋转。磁盘分支 `ptcache_read`（`:2148-2149`）会调用 `ptcache_disk_frame_to_mem`；取到内存帧后才调用read_point（`:2185`）写入刚体的位置和旋转（`:816-839`），之后释放临时帧（`:2194-2197`）。因此“同PID”并不等于“必然沿用加载前的PointCache内存列表”；官方加载磁盘缓存路径会清空该列表。其他运行时状态是否重建/共用需按对应生命周期另查，不能笼统说整段旧内存直接重用。

`BKE_ptcache_read` 通过所找到的 cfra1/cfra2 决定 EXACT/INTERPOLATED/OLD（`:2338-2344`）。刚体read_point路径在`:2318`调用 `ptcache_read`，而后者即使没有得到pm也在`:2201`返回1。因此，即便记录了EXACT返回值，它也不单独构成全部文件成功解码及正确应用的完整证明；当前r10连该返回值也没有记录。这个源码事实不是指控旧缓存损坏。

读取函数发现OUTDATED时调用id_clear（`:2348-2350`），但 `BKE_ptcache_id_clear` 在BAKED标志存在时直接返回（`:2595-2596`）。F2重建的RESET_OUTDATED也因BAKED不进入clear=1。因此，清标志而不更改磁盘缓存与当前清单完全一致。

关于“内存重算得到相同矩阵”的竞争假设，应收窄而非泛化：

- 成功EXACT读取在 `rigidbody.cc:2246-2249` 直接返回，不执行下面的Bullet步进；这是最直接与矩阵/磁盘都不变相容的路径之一，但历史记录没有证实分支。
- `can_simulate` 的 `!BAKED` 条件（`:2244`）只是作为read的 `no_extrapolate_old` 参数传入，不是读失败后整个模拟分支的统一禁止门。读未返回EXACT后，仍须检查活动依赖图（`:2252-2255`）和顺序时间（`:2258-2259`），才可能运行步进（`:2277-2287`）及写缓存（`:2290-2291`）。不能仅凭BAKED=true声称源码绝无重算可达路径。
- 如果F2按常规活动图顺序路径重新步进，重建设 `last_exact=0`，`:2261-2262` 会尝试写首帧；`pointcache.cc:2482-2485` 对首帧返回“需要写入”。正常成功落盘应对mtime留下变化。因此270个文件的端点SHA/mtime全部不变，约束了“常规整段重算且成功写回这些文件”的假设；不能把它当成已发生的同等证据结论。
- 后续帧的 `ptcache_write_needed`（`:2488-2528`）可能因现存帧范围而返回0，`BKE_ptcache_write`也可提前返回（`:2533-2547`）。另有非活动图、错误或不同内部状态的路径，但当前记录没有其运行时证据；不应无依据选择其中一条来定因。

端点清单不能证明全过程没有I/O或中间临时变化；相同矩阵也不覆盖全部物理内部状态。最稳妥的结论是：官方源码已给出不依赖成功读盘的F2清标志机制；矩阵与清单提供一致性证据，但实际读取/步进分支以及输入轨迹差异的物理根因仍未被本轮静态证据排他确认。r10官方结果保持ASK，任何生产门不变。
