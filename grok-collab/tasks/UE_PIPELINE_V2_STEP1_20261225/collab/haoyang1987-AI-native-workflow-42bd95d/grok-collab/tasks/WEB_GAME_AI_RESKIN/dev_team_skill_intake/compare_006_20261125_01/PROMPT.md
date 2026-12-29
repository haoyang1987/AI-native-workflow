本任务已授权真实实现，不是再次做纯规划。先读 BRIEF_COMPARE_006.md，遵守全部冻结与隔离边界；hop=1。只读其中明确指向的资料，不扫主TASK/其他任务。

最先显式调用 $gameplay-prototype-workflow。第一轮实际工具动作必须读取安装原文（不能只说读过、只算SHA或从prompt拷贝），用 Get-Content -Raw -Encoding utf8 分别读取：
C:\Users\Administrator\.codex\skills\gameplay-prototype-workflow\SKILL.md
C:\Users\Administrator\.codex\skills\gameplay-prototype-workflow\references\workflow-sop.md
让工具输出完整所需原文，随后执行 python runner/verify_skill_gate.py；未生成SKILL_GATE_OK.flag或返回FAIL时只写STATUS/EXIT诊断并停止，不改门禁也不先开始游戏代码。
runner会从启动rollout核实技能自动发现与实档，独立抓取上述已完成读取工具记录。你自述已加载不算证据。

通过启动门后，请自主调查只读基线，做出本BRIEF要求的独立006可玩版本和有证据的真实对照。冻结的物理/输入/bot/包锁不改，允许透明复用；不得只把旧包改名或抄一份报告当制作成功。表现/录屏一类改动要有真实价值和具体差异，不保证skill一定优于现版。只在 app/ 写你的实现，不动reference_v01/、baseline_evidence/、inputs/、runner/run_compare.py、runner/verify_skill_gate.py、BRIEF、锁、HEADER和源规则。需要子任务脚本可放runner/jobs/。必要的局部构建/测试属于本实现自检，不另开无关会话。

资料：inputs/AGENTS_SECTION6.md + K2.md + TRIAL_20261118.md相关段 + ROLE.md + inputs/PLAN_DRAFT.md + inputs/K2_ASSET_INTAKE.md；已批准006 Three.js+Rapier例外继续，不要套Phaser或虚拟投递方块数值。baseline_evidence/STATUS.md与evidence/browser/提供v0.1实际验证边界/同场景原始输入日志，reference_v01/提供只读原版源码与index。不要整份读取2.8MB压缩index；看源码与必要模块。INPUTS_SHA.json/REFERENCE_SHA.json/FROZEN_CORE.json写固定SHA。

资源预检显示策略评估锁已completed、原PID不存活，现有桌面其他Codex/Chrome不得触碰，只新开headless测试浏览器/独立profile/独立本地端口。不resume/抢占、杀其他进程、重启应用或改全局配置。若安全并行条件改变先停并记录。

公司资产只可本地工具解析/转换/渲染；不把任何公司二进制资产/内部视频或截图上传外部AI，不调用生成/发布/外发服务。仅允许必要公开依赖下载到本项目，不能付费、读凭据或要求提权；依赖失败要报真实受阻，不能绕过审批/权限。K2同皮肤的Mac v0.2正式核收还没交回，只先做与v0.1同几何对照，不等待或接管Mac会话。

测试和录屏应由你创建的runner/jobs一次跑完落结果，你读结果，不在会话里wait/sleep轮询。优先改造本地副本测试而不是碰原baseline。输出可运行app/out/index.html、独立zip、README、完整连续WebM与H.264（evidence/new/*.webm,*.mp4）、原始输入日志、同场景事件/接管/重播/录屏报告 evidence/SAME_SCENE_TESTS.json、evidence/IMPLEMENTATION_DIFF.md、COMPARE_REPORT.md。测试数据不得伪造，自动化发键鼠要明示，不能声称浩洋实拖。完整看视频的方式/范围实报，不凭单帧作观感最终判定。

收尾写简体中文UTF-8 STATUS.md与EXIT_COMPARE_006.json（result=PASS/PARTIAL/FAIL, stage=COMPARE_006, session取HEADER.json, evidence=[{check,path,sha256}]），每个PASS留本轮新证据。只输出建议或没制作时不能PASS。不覆盖原包、原日志。确需改冻结CONFIG/数值或权限就写ask块和ASK文件后退出，不挂等。不要改BRIEF或规则源，需变更交回父端。
唯一截止及会话信息见HEADER.json，HEADER_OK+90min（Asia/Shanghai），不要自建routine；父端收口。留足收尾时间，未知项明确标待补，不假PASS。
