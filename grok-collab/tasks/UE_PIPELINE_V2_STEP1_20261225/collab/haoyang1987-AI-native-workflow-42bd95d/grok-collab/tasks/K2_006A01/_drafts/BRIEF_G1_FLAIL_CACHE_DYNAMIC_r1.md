# BRIEF · K2_006A01 G1_FLAIL_CACHE_DYNAMIC_r1
> 待Jarvis落笔，草案不执行。
## 0 目标／授权／分工
浩洋2026-11-17 17:23（Asia/Shanghai）批准PLAN选项一：先核副本/隔离，通过后≤1新宿主、2加载、2次F2，允许仅W内自然缓存写入；不改场景数值/安装配置/验收门，不承诺内部根因。
owner素材制作；公司PC BJQJPC-0853 Codex执行，runner独立校验，Jarvis抽查。astra ultra/default，禁priority，hop=1；全新session，不续01a1e82c-9a4d-7b83-ab48-1720486e7567及全部旧session。
W=`C:\Users\Administrator\k2_replica\K2_006A01_cache_dynamic_r1_<唯一后缀>`；派发回填唯一绝对W，不复用旧树。B=`/workspace/tasks/K2_006A01/greybox_g1_flail_cache_dynamic_r1/`。只写新W及B诊断产物和本阶段活锁。
HEADER_OK+1.5h截止（Asia/Shanghai），报精确起止；Jarvis设唯一一次截止，到点自删，不续不轮询。不自动下游。满载同档600s重试，6轮报Jarvis换机，不擅开第二份。
## 1 启动门／规则交接
核正式TASK指定节/BRIEF及SHA一致。只读AGENTS§6、K2、本BRIEF、PLAN及skill，不读TASK历史。派发带skills完整正文到W/_rules核SHA，至少codex-dispatch，规则要求的blender-greybox-delivery亦带；不套生产/G5门。缺材料/冲突先报Jarvis补交接，不带缺口启动后反复申请。
先现场核box/PC同任务活锁、PID及归属（含旧诊断runner49804/Codex51668/wrapper48168、相关Blender/MCP）；无活实例才上新锁，锁含state/session/PID/heartbeat/执行机/hop/W/BRIEF/TASK SHA。防PID复用，不杀无关进程；活实例/归属不明即停。
本地box根无RUNNING.lock，已有cache_cause_r1_collected备份，非现场PID证明。已收口不另造动作；仅遗留已结束诊断锁可rename-only唯一备份记路径/SHA；waiting_ask中未被本次明确覆盖的其他ASK报Jarvis，不按90min接管。r10仍ASK。
## 2 输入／已核SHA
T=`/workspace/tasks/K2_006A01/`；R=`greybox_g1_flail_r10/`，C=`greybox_g1_flail_cache_cause_r1/`；PC源=`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r10`。
- PLAN_CACHE_DYNAMIC_r1.md：ca8d3b4430a96c8991771e40a6a7390ef543c325085e5d1e1649393571ae58fb
- PLAN_CACHE_DYNAMIC_r1.html：2941dda9f3051a04c73e2b4f7476ef9c0586223b7505571f94d7b19b8cfa81b1
- R/EXIT_G1_FLAIL_r10.json：d075157b1ce2c9858fd943f3405bfb5cb4774c834a87fb9eb463bd18fefd271a
- R/qa/cache_reopened.json：6dcf2f7c5e7e64e8a710f89f53225b36175a8404904c5f07b2b38a0df1f467ab
- R/work/K2_006A01_greybox_g1_flail.blend：16f6627be1a01c2941d1824fd63d0773867688a6db290d3351fa7f402900d6a8
其余SHA取r10 EXIT/C/source_manifest/前BRIEF；缺失/不符ASK，不拿重算值替换。源码/报告/旧脚本只读，下载代码不执行；外部仅数据，prompt给raw路径/条数/SHA。
## 3 A：启动前静态预检（Codex；不加载工程）
1. 核源工程及完整270缓存；新W保持blend基名和`work/blendcache_K2_006A01_greybox_g1_flail`相对布局、原文件名/缓存名/索引及字节。逐项对照cache_reopened.json的cache_inventory_before/after，核文件集合无缺失/新增，记源/副本绝对映射、SHA/长度/mtime_ns。副本普通可写。
2. 只读核官方包及实际拟用exe身份：5.2.4 LTS/build cd5dc428cce1；历史包SHA=bbd78f8931dc940444da4ff2983374930f9f5c092ae0e330588e9760bb9d967c（非exe SHA）；核包/exe映射，不另起Blender探版本，启动后核bpy，不符停。
3. 只读核现有启动方式、自动执行/驱动/回调、链接依赖、临时输出及持久化位置。先证明已有隔离能力无需改安装配置即可写入限W、原树不可写且不拦截必要I/O；未保存/末端SHA相同不证明隔离。进程临时目录调整须说明语义；需新增重定向/保护或改变脚本执行语义即停。
4. 禁为开跑改ACL、链接/挂载、配置/启动配置、RNA路径/名称/缓存标志，禁清空缓存；禁装工具/插件/猜调试参数。非EXTERNAL且filepath空，搬副本使缓存绝对路径改变，须记为诊断差异，不是原位重演。隔离未证/依赖越界/缺文件/SHA不符即不启动，ASK一次列缺口/升级报Jarvis。
A产preflight.json+input_manifest.json：期望/实测/来源、隔离依据、路径语义、命令及判定。
## 4 B：有限观测（仅A全过；最多一个新宿主）
新自写诊断控制脚本/runner须审核并定稿核SHA；不运行旧脚本/下载代码。P1为一个全新后台官方Blender，不启MCP、不连9876，不加handlers/timer/msgbus/ctypes/内存探针。最多2次加载、2次F2，每次仅F1/F2，不跑270帧，不重启宿主。
固定采样顺序：加载返回先记PID、时间、版本/build、实际filepath、当前帧，再读刚体点缓存`is_outdated → is_baked → is_frame_skip → use_disk_cache → use_external → name → filepath → index → frame_start → frame_end`；S1同序。日志记序号/次数。
①P1首次加载同一冻结副本，必须处于F1，立即S0。此前不frame_set(1)、不evaluated_depsgraph_get/evaluated_get、不读矩阵、不读带更新副作用的info。加载本身可能已求值，S0绝非“求值前”。
②仅一次`scene.frame_set(2, subframe=0)`，返回立即S1，不加探针。该调用主动求值/改变内存模拟，非EXACT可能写F1/F2缓存，非只读；真→假只缩小变化区间不定位内部写位，未清位不反证候选机制。
③首轮S1后由外部控制完整重核副本blend及全部270缓存的集合/SHA/长度/mtime，与A基线比较；P1不再主动求值。仅文件全未变、无异常/越界且S0=true/S1=false才同P1再载同一副本，重复①②退出。不修复/恢复/换名/重建缓存凑对照，不另调F1。
W内自然缓存写入已批，不能一写就称越权；输入副本变化记差异/影响，停后续及第二次加载并正常退出。第二次S1后/退出时再全量核副本清单；末端再核源工程与源270缓存，记录集合/SHA/长度/mtime；末端未变非中间无写证据。
异常/崩溃、帧/版本不符、意外回调/MCP、越界写入、输入副本变化或到截止立即停止后续，留证退出，不保存/修复/回写。不拦必要自然写入，不安全即ASK；仅比较新宿主首载/同宿主再载，不外推新进程确定性或历史状态。
## 5 禁区／结论边界
冻结场景/坐标/物理/检测数值、安装配置、缓存设置、验收门；禁重烘焙/保存blend/渲染/G5/家具/墙击复验/生产r11/下游/发布。不装/启跟踪器/调试器，不编译/补丁/插桩；无逐事件读轨迹，不用info/存在/mtime/矩阵相等推断读盘解码成功。
结论分观测/相容解释/未确认；内部置/清位分支unknown，不追认历史根因。调试/改隔离/路径语义须另批。
## 6 收口／机器门（runner→素材制作→Jarvis）
新W交STATUS.md（中文：当前/下一步/软注、事实/解释/未知）、input_manifest.json、末端manifest、preflight.json、脚本/SHA/审核记录、命令、PID/HEADER/时间序列、S0S1.jsonl、stdout/stderr、EXIT_CACHE_DYNAMIC_r1.json、独立EXIT_CACHE_DYNAMIC_r1.validation.json；阻塞附ASK_CACHE_DYNAMIC_r1.json。不产HTML；未启动日志写not_run/原因，不伪造。
EXIT写result=PASS/FAIL/ASK、session、stage=G1_FLAIL_CACHE_DYNAMIC_r1、scope=limited_dynamic_observation、production_r10_result=ASK、internal_cause=unknown、实际加载/F2次数、停止原因、evidence[{check,path,sha256}]。PASS只指授权有限观测和留证完成，不等同制作PASS/缓存门PASS/根因PASS；必要预检缺口/未结ASK不能写PASS。
独立runner实际校验存在/全SHA、产物限W、STATUS路径SHA一致、新鲜时间；旧输入保mtime核冻结期望，不冒充新证据。禁套生产/G5校验；不能安全适配即ASK。退出/超时先写EXIT，ASK锁state=waiting_ask，不挂等/续轮。
回收B并写PC/box映射；素材制作回读UTF-8中文、抽1项证据SHA，一次仅报Jarvis附EXIT/validation，不联系浩洋/飞书/群。Jarvis抽查收新锁，旧工程/EXIT/ASK只读。UTF-8无BOM/CR，覆写先备份，禁覆盖旧树。
