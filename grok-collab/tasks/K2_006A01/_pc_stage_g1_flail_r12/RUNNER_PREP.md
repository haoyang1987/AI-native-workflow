# r12启动交接（准备清单，不是可运行launch）
状态：approved_waiting_resource。不得现在运行；父端核收007后再现场preflight。

## 最小信息
- 执行机：BJQJPC-0853；预定新W：C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r12。
- 只授权r12一个新会话，6.2 astra ultra/default；现场models_cache核实际slug及ultra，HEADER再核；不能沿用此前查007时的清单作为r12当次现场核验。
- 实际session/PID/HEADER/截止当前均无；启动后HEADER_OK+90分钟给父端一次截止核收。
- 正式BRIEF：/workspace/tasks/K2_006A01/BRIEF_G1_FLAIL_r12.md；TASK只有当前摘要与本次授权需要交接，不读长历史。

## 安装/启动前（均未执行）
1. 核007已核收结束、9876空闲；逐个核006活锁/实例与PID命令行、创建时间、W归属。不用旧PID直接杀，不抢007资源。资源不齐只等待父端，不重问浩洋批准。
2. 现场重算r10源.blend、r11转换前备份、原270缓存与只读pre基准所有SHA。源和备份必须16f6627be1a01c2941d1824fd63d0773867688a6db290d3351fa7f402900d6a8，不能用r11损旋转结果。INPUT_LOCKS_r12.json标出哪些仅为历史锁、尚待PC重核。
3. 满足条件且即将启动时，仅对当前box/PC r11 waiting_ask锁rename-only唯一名归档；不直接清锁、不改旧锁内容、不批量处理r10/诊断证据锁。新W不得覆盖旧工程。
4. 在新W安装：正式BRIEF为BRIEF.md，TASK启动快照；本目录INPUT_LOCKS_r12.json→W/ref/同名；G5脚本→W/ref/run_live_playback.py。规则主本的必需快照与两skill全文→W/_rules/，核SHA。全部输入主本/旧树只读，快照不得改规则。
5. runner参考006 _pc_stage_g1_flail_r11/run_codex_g1_flail_r11.ps1的新session流程，模型/effort/speed由参数传；新W专用stage/root/prompt/log/EXIT/ASK。不要直接运行旧setup/pre/post/launch：可能写旧W或停错宿主；需逐个路径/所属PID核验并派生后核脚本SHA及TASK/BRIEF一致。
6. validator只在新W派生，修stage硬编码r10→G1_FLAIL_r12及家具视觉从正确furniture_break对象读取；实现/核验正式BRIEF既有矩阵、后续硬门，禁止改门值。未结ASK不能PASS，缺语义校验不能PASS。
7. 所有Blender操作只由Codex做；四元数仍超3.814697265625e-06则ASK停，不重烘焙/手K/换方案。runner写EXIT和证据、独立校验、按真实归属清自己资源；不启动其他阶段。

## 已准备、未运行
- INPUT_LOCKS_r12.json：含源/备份历史锁、r11 pre输入、r10原缓存库存/胶囊来源、规则/skill、G5源与派生SHA。
- run_live_playback.py：仅r11→r12工作目录字节替换，反向比对其余字节完全相同，未执行。
- PRESERVED_LOCKS.json：本轮准备前box四份旧锁SHA；准备后再次核一致。未访问PC或核007状态。
- 不交付可误运行的旧launch/pre/post；本次没有安装到PC，没有Codex/Blender会话。
