# 006 原版技能实现对照 / COMPARE_006
## 目标一句话
在公司PC新独立目录/会话真实使用已安装原版 gameplay-prototype-workflow，交独立006实现、可玩包、完整录屏及对照结论；不是再做安装/规划验收。
## 执行授权与当前版本
用户本轮经Jarvis转交：真实制作独立006，与现版比较试玩和录屏；本执行BRIEF由本岗按本次授权落笔，不改主TASK或共享规则。
本轮hop=1，owner=可玩素材岗；执行机BJQJPC-0853，machineId=d812de87-cbd5-4df2-999c-d02ba6616ca1。
W=C:\Users\Administrator\codex-runs\006_skill_compare_20261125_01；所有源码、缓存、测试、录屏、产物仅在W。不得resume/queue无关会话。
只读基线：原Mac目录 /Users/zhaohaoyang/Documents/Codex/2026-11-25/web_game_ai_reskin_006_demo，PC复制品在W/reference_v01。
v0.1原包SHA=a8256d9375631f5afece98f46b7722a627b708c46bac1659884dee630a87bf5e；index.html SHA=e1e55d38baabb61ac5d05a2a9e517c5cc7af260885b6a7912a1435cd87950822。
W/baseline_evidence保存原手动/自动WebM、H.264、输入JSON、回放/接管与环境证据；按INPUTS_SHA.json核验。先读取该原版STATUS的适用边界，不把Mac headless实测当Windows实测。
## 冻结项与禁改项
保留相同目标玩法：手持链球砸墙/家具救人；人手/自动/重播用同一输入接口和固定物理步，人可随时接管，清洁录屏可用。
冻结玩法/输入/物理/链长、布局、镜头参数和全部既有CONFIG。以v0.1 src/sim.js、src/input.js、src/bot.js的逐字节SHA为硬冻结：不得改值、改接口或修改行为；项目独立但允许透明复用冻结核心，不冒充净室重写。
sim.js SHA=757bd0d9ca5d7e1eccc44594929cab72fa88052ccf8ea10d1ff1910282f04a76；input.js SHA=87f6abd4a06793ad89f4434a8a59f6e37d7efc6b672cb523ebebc30c5c093369；bot.js SHA=278ba97a5bf56e0170c5998aa81e77689d326c177d358b91e81a6b84ea60dd29。
包锁package-lock.json SHA=ab144638edbe655c81825e2374ff19ac69c767adb51afeacba49219a5c905ab2；优先按锁恢复，确需改锁/引擎/数值则停并交Jarvis，不为了公平比较先改CONFIG。
实现可在新app副本改表现与录制呈现/可靠性、非数值操作说明，需有可见/可运行的实际变化及差异清单，不能原包改名就称独立制作成功。若方案必须解冻核心则先停步说明理由。
沿用006 Three.js+Rapier任务级例外，不改回Phaser；不套群岛工坊GLB/大小限制。PLAN_DRAFT.md只复用流程方法，不把虚拟投递方块当本轮玩法。
布局/坐标/画幅/镜头保持原样，基线hud.png/clean.png/sequence.jpg作为既有布局参考；若要新布局则按C11先交示意图，不暗改也不重新设计现版已交用户的布局。
不修改Mac v0.1/v0.2、冻结Blender006/007、市场、PC策略评估目录或任何其他任务/配置/凭据；不使用既有浏览器个人profile、调试端口或杀全局进程。仅新建本任务浏览器profile/本地服务。
K2资产口径详见inputs/K2_ASSET_INTAKE.md：公司PC D:\K2_AssetLib 分类导出只读，最小主角/幸存者/跑待机可本地复制转换；禁止_src/_UE原始、GB级blend、未核授权第三方包、批量导出；环境/链球继续程序几何。
资产只用于本地解析/转换/渲染；不得上传公司二进制资产、内部视频或截图至任何外部AI/服务。Codex只处理已授权文本/本地工具，不调用视觉上传服务；不购买、不发布、不提交或对外发送。
不等、不接管Mac v0.2。先完成v0.1原版几何同条件对照；K2在本地可接时可加入新项目的原版/K2切换，但“与Mac v0.2同皮肤公平对照”在Jarvis正式交回后再补，当前标待补，不伪造。
## 硬门与验收
### 交付合格标准
W/app下独立可重建源码与可玩包（新版本名006_skill_compare_v0.1，不覆盖原包）、中文启动说明、真实完整连续WebM及H.264和操作日志；W/COMPARE_REPORT.md明确结果、原版复用比例/改动、skill实际贡献/局限。
一次实现阶段允许必要构建和自检，不另开大平台/编辑器，不把内部小步变审批门。重要变化即时写STATUS；需要正式新阶段时交父端，不无声扩活。
### 必须检查项
1. 第一轮工具先显式读取 C:\Users\Administrator\.codex\skills\gameplay-prototype-workflow\SKILL.md 与 references/workflow-sop.md；在写实现代码前运行 `python runner/verify_skill_gate.py`。该脚本核真实启动上下文发现+完成的文件读取+实档+8文件SHA，失败就退出留证，不自行改门禁。
2. 用相同种子/原始输入日志/脚本场景在同台PC同浏览器对照跑v0.1与新实现；手动输入事件完整救援、自动完整救援、中途手动接管、固定步长重播与清洁HUD切换录屏都要运行验证，不靠按钮存在或静态截图。
3. 记录同条件碰撞/破坏/救援主事件、重播差异、控制台/网络错误、实录时长/帧数/采集环境；PC与历史Mac差异和新旧实现差异分开。不能把编码帧率当真实FPS。
4. sim/input/bot/CONFIG原样，完整核心对照SHA与语义参数清单。脚本只能发输入不能指定胜利，移动键/空格能同状态接管。
5. 完整看本轮录屏并注明看过范围/局数；键鼠由自动化发事件须明写，不冒称浩洋实拖。手感只给工程代理指标/待用户实拖，观感不能凭单帧定稿。
6. 对比操作手感代理指标、视觉可读性、稳定性、制作成本与skill贡献：成本只报实耗时/调用和产物体积等可测项，不编节省百分比或模型账单。两版本同几何基线分开展示；未有同K2皮肤时不判该项优劣。
7. 产物/日志/完整录屏各写路径+全长SHA；新旧包SHA不同且新包确有实际代码差异；原输入副本和技能8文件收尾SHA不变。
### 可选改进项
更多环境资产、骷髅、额外关卡、自动换皮生成、编辑器、服务器、团队权限、跨浏览器均不在本轮；不得拖延当前救援闭环。
### 谁能决定
Codex实现与自证；本岗跟踪/抽查回Jarvis，Jarvis统一发用户；浩洋实拖/视觉定稿。解冻CONFIG/任何冻结参数或外发付费依旧需批，不因试用扩权。
## 当前一步与下一步
当前：核真实skill加载门→读取只读基线与能力边界→独立实现表现/录制对照→runner执行构建/同场景测试/录屏→证据化对照。
下一步：交Jarvis可玩包与完整录屏和待补项；等Jarvis交回v0.2才补同皮肤对照，不接管现会话。
## 必读资料与软注
仅读inputs/AGENTS_SECTION6.md、K2.md、TRIAL相关节、该BRIEF、原版skill/SOP及明确指向的基线，不扫TASK全史或其他项目。
inputs/ROLE.md说明该线不是K2产品试玩，K2“禁自动”不覆盖本轮已经授权的自动/接管；与外部skill宽泛的“续当前工程/发布”发生冲突时，以本BRIEF隔离/外发边界为准。
规则由runner保留必要只读快照，INPUTS_SHA.json逐项SHA，源未改；任务结束不再复制规则扩散。原包skill不改。
已知：v0.1链长偏短本轮不修；残砖挡路可能需横移，沿用原输入/原bot，若不能通如实报告，不调链长或门槛。Mac历史样例是headless软件光栅，桌面手感与真机未定稿。
## 执行/截止/退出
目标gpt-6.2-astra/ultra/default（只依据目标机可用清单、CLI显式tier和rollout turn_context核验，不默认max/priority、不降档）。
先核目标独立锁和资源；策略评估目录只读检查，若仍在跑且资源不够则排队，唯一截止16:55:08北京时间；不破锁/抢占。当前观察其锁completed且PID均不存活，不代替策略岗核收。
90分钟唯一截止=HEADER_OK+90min（Asia/Shanghai），HEADER记录精确时间、会话、PID与实档，实启即回父端建唯一截止，本岗不建routine。runner硬超时先落FAIL EXIT再结束仅本任务子进程，不影响其他会话。
容量满载每600秒同档重试，最多6轮；满6轮报告父端换机同档，不自行改机器/档位。本轮失败也保存已有可玩产物/诊断。
收尾Codex输出STATUS.md、EXIT_COMPARE_006.json，含result/session/stage=COMPARE_006/evidence[{check,path,sha256}]，所有PASS可追溯。ASK待批退出不等待，锁state=waiting_ask；runner验新鲜/存在/SHA/无越界并写runner/EXIT_runner_COMPARE_006.flag与RUNNER_VALIDATION.json。父端抽查一项，不凭模型success交付。
通知通道未验通，不发送webhook；NOTIFICATION_PENDING.json落明确结果由父端唯一截止收口，不建轮询。
