# T-3 / 006 v0.3 / DIAGNOSE（公司PC排查桌面Chrome/Edge GPU崩溃，hop=1）
## 目标一句话
只在现有工作区排查并尝试修好桌面 Chrome/Edge，使其能出游戏画面；本会话不重开制作、不改玩法或游戏源码、不重做VERIFY、不出包、不录屏。
## 当前版本与包/CONFIG锁SHA
浩洋最新授权（Jarvis会话问题卡 position 6824，父端已ReadTranscript核见，不是仅凭转述）：「先在公司 PC 排查 Chrome/Edge 的 GPU 崩溃，修好后只重做核验。」详见APPROVAL.json。
工作区仅限 C:\\Users\\Administrator\\codex-runs\\006_gameplay_v03_T3_r2，不换机、不新开第二工作区、不覆盖首次FAIL目录。一阶段一会话：本会话只做DIAGNOSE，不得在同一Codex会话里接VERIFY，不得resume旧VERIFY会话 01a2132e-7901-7de0-81b1-5f3796ac5fef。
批准配置快照 CONFIG_APPROVED_SNAPSHOT.json SHA 90f61c67fe504c87a9a97a12175599a48a90c1f75df4ec43c38de57ec270862e，不得改经济/规模/物理基准数值，不得改玩法/物理/游戏源码。
正式EXIT_MODIFY.json SHA 75cb1a93e5a84a3389f5ce08ca128bdf68ce8b6943bf315ffcbf941b136b6ba1，不得改写。
正式EXIT_VERIFY.json SHA 545ec17ddf8cb2916dd4262e9d7bc6d3d9a8cfcbef2e7de140788bbe73b31ff2，result=FAIL，reason=LOCAL_BROWSER_GAMEPLAY_BLOCKED，不得改写、不得改判为PASS。
VERIFY BRIEF已原样备份为BRIEF_VERIFY.md SHA c6b3329fd8adf20599c2b65602079716670e9de59c6644008c93e26a447e1965。
被覆盖前自称PASS稿、首次FAIL目录及诊断文件不得改写。旧run_modify.py SHA a1dbffd8e22a694e288f0f6cf337883e8ac539aec3701a2cf0facd16235b9f74 与已入队run_verify.py不得改写。
本阶段目标 gpt-6.2-astra / ultra / default（GPU崩溃原因不明，属视觉/诊断门），禁priority，不能静默降档。HEADER必须实核回显。
官方exe以目标机实际存在路径为准：先前核过的 26.1120.5083.0 包已不在。本机现有官方WindowsApps包为已安装的 26.1117.4957.0（codex-cli 0.171.0-alpha.13）以及磁盘上已存在、含sandbox-service、CLI为 0.171.0-alpha.13.2 的 26.1120.6357.0（Get-AppxPackage -AllUsers 显示 Status=Servicing / Staged）。本阶段启动采用 C:\\Program Files\\WindowsApps\\OpenAI.Codex_26.1120.6357.0_x64__2p2nqsd0c76g0\\app\\resources\\codex.exe（须给含空格路径加引号）。启动：exec --ignore-user-config --skip-git-repo-check -s workspace-write -m gpt-6.2-astra -c model_reasoning_effort="ultra" -c service_tier="default" -c windows.sandbox="elevated" -c project_doc_max_bytes=0。无network_access覆盖，不得改全局config.toml，不开danger-full-access，不用bypass，不换机。
HEADER须实核模型/推理/档位与sandbox=workspace-write且含本工作区write。若HEADER变成只读，或出现真实exec/CreateProcess策略拒绝：立即停，不二次试探、不改权限。
## 冻结项与禁改项
不重开制作，不改批准CONFIG/经济数值，不改玩法/物理/游戏源码。若发现必须改WebGL上下文或游戏启动参数才能出画面，只记录建议交回，不擅自改游戏代码。不启T-2，不开研发skill对照，不重试创意库发布，不排Gemini，不抢其他任务锁，不迁机，不外传公司资产/源码/视频，不调外部AI，不付费、不发布/上传/提交。不改全局Codex配置或原版skill。冻结Blender006/007与旧v0.1/v0.2旗。
必须原样保留：正式EXIT_MODIFY.json、正式EXIT_VERIFY.json、EXIT_MODIFY.codex_before_runner_fail.json、既有runner日志、批准快照、首次FAIL目录、BRIEF_VERIFY.md、run_modify.py、run_verify.py。本阶段只写EXIT_DIAGNOSE.json、HEADER_DIAGNOSE.json、STATUS_DIAGNOSE.md、evidence_diagnose/ 及本阶段新日志。旧EXIT不得改名顶替以致丢失。
## 硬门与验收
先读既有 evidence_verify/BROWSER_chrome.json（SHA 9e6996a9d3b045b23e018390133dc35c276e4043dd229f453c75e089cd6418cf）、evidence_verify/BROWSER_edge.json（SHA c05cb64b905f8bac8d6055c32b8c5fcd2519b4ced57983e473ab6ded0d956a2f）、STATUS_VERIFY.md（SHA 0bf48e9577a4fcad97b85daeb8d90b5f67d99904ca617d4f29cb2afd9c3f67d1）、EXIT_VERIFY.json，避免重复盲查。已核实事实：node app/serve.mjs 可从回环取得首页/入口脚本/配置且HTTP 200与磁盘一致；玩法逻辑与7281步重播复测通过；但Chrome 158.0.8127.37与Edge 158.0.4370.33在默认图形设置下均于出画面前Target crashed，GPU子进程退出码 -1073741790，无截图、无实拖。日志还出现GPUPersistentCache被占用（0x20）。退出码 -1073741790 可能对应 0xC0000022，必须实测，不要只凭换算猜测。
优先查浏览器/驱动/系统侧：游戏进程退出码、GPU型号与驱动、硬件加速开关、浏览器启动参数、事件查看器、安全软件干扰等。可对本机用户级Chrome/Edge做非破坏诊断调整（如临时启动参数）；不要改全局系统驱动、不要关安全软件、不要开完全访问。
可用软件渲染做诊断对照，但不能用Headless/软件渲染代替「能玩」或浩洋实拖。DIAGNOSE的「修好」标准：桌面Chrome或Edge（非Headless）能出游戏画面并留下证据（截图或等价画面证据、启动参数、GPU/渲染路径记录）。若只有SwiftShader/软件渲染能出画面，记为诊断有收获但桌面硬件路径未修好，EXIT不得写PASS。未出画面前不得称能玩。
交付合格标准：给出可核对的诊断结论与新证据；修好则EXIT PASS且desktop_hardware_path_fixed为true；未修好则FAIL并写清原因与已排除项。不是方案空谈，不是把VERIFY逻辑复测再写一遍当修好。
谁能决定：是否修好由桌面非Headless画面证据判定；需改游戏代码、已批数值、全局驱动、安全软件或权限时停并交父端，不默改。不得把正式EXIT_MODIFY或EXIT_VERIFY改写成PASS。
本阶段新runner不得把成功命令输出、BRIEF/规则引文、空err.log或旧会话rollout里的字样判为策略拒绝；只把真实exec/CreateProcess拒绝（命令未成功完成且确有rejected/策略闸门证据）视为策略失败。不要在本BRIEF或停止条件里写那段英文策略短语，以免再次被扫到。
## 浩洋最新原话（仍生效）
「先在公司 PC 排查 Chrome/Edge 的 GPU 崩溃，修好后只重做核验。」前序仍生效：生产「006按推荐方案和附件起步数值制作。」；启动「允许006改用公司PC完整官方Codex、沿用现有工作区沙箱重试一次，不改全局配置或开放完全访问。」；核验「先核验现状，确认能玩再出包录屏。」批准不含v1 HP/掉包/禁伤。修好后的VERIFY与出包录屏均另开阶段，本会话不做。
## 当前一步与下一步
当前DIAGNOSE：只读规则、既有核验证据与系统/浏览器侧信息，排查并尝试修好桌面Chrome/Edge出画面，写EXIT_DIAGNOSE.json。
下一步：仅当本阶段正式runner校验PASS且父端抽查无误后，另开独立VERIFY会话重做能玩核验；本会话不得接VERIFY、不得出包或录屏。未修好则停止交回，等候新授权。
阶段停止：90分钟内尽力完成诊断；未完成写实际结果/剩余，禁止伪PASS；不在模型会话wait/sleep看守长活。真实策略拒绝或HEADER只读立即停。
## 已知软注
逻辑可复测不等于能玩。先前浏览器探测使用隔离user-data-dir与远程调试端口、默认图形设置，未加软件渲染参数。启动脚本须给Program Files路径加引号，避免使用PowerShell只读自动变量$PID。规则快照SHA见工作区既有INPUTS_SHA.json。
## 截止时间
HEADER_OK北京时间+90分钟，由runner写入HEADER_DIAGNOSE.json与本BRIEF运行栏；当前未实启，禁止造具体时刻。父端建唯一截止兜底，本岗不另建例程或周期轮询。
## 产物路径
STATUS_DIAGNOSE.md（中文UTF-8）、evidence_diagnose/（根因与复现、GPU/驱动、事件日志摘要、浏览器启动参数、桌面画面证据或未能出画面的原始日志、软件渲染对照若有）、EXIT_DIAGNOSE.json。
EXIT字段 result(PASS|FAIL)、session、stage=DIAGNOSE、desktop_hardware_path_fixed（布尔）、renderer_path（hardware|swiftshader|unknown或更精确实测值）、evidence[{check,path,sha256}]；未结ASK不可PASS。若只有软件渲染能出画面，result必须为FAIL，desktop_hardware_path_fixed必须为false。runner须校验本阶段EXIT路径+SHA。不要写或改EXIT_MODIFY.json或EXIT_VERIFY.json。
## 当前一步/下一步/软注（Codex收尾更新）
当前一步：尚未实启。下一步：诊断结论交父端。软注：真实未测项如实写。
