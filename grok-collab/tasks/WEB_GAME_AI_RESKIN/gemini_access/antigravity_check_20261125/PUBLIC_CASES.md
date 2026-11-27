# 少量强相关一手案例（只读原网页，未看片、未试玩、未审源码）
检索/阅读：2026-11-25 17:44–17:46 Asia/Shanghai。3次搜索、5个原始网页全文读取；搜索摘要不当独立证据。下列“可核”仅限页面确实公开了什么，不代表复现实验或验证了作者结论。公开页声称提供的成品链接未打开游玩，视频均未观看，仓库均未审阅。

## 1. 同题浏览器物理游戏对照：Dolphin Olympics
原URL：https://goodaiguide.com/possible/same-brief-different-models/
日期：网页标Added October 2026；运行表列Gemini 4 Neon/Antigravity Extra为2026-11-19，Gemini 3.8 Flash/Antigravity High与GPT-6 Astra/Codex Max为2026-10-10。这些均是作者记录，不是我们读取产品后台核实。
任务：同一约1450词海豚跳跃游戏brief，涉及重力、水、动量、UI。正文有完整brief和交付要求、逐模型运行表及Play入口。
提示/迭代：七个后续模型各一次、无人工反馈；原始Grok版本有五轮手玩反馈；内部agent修订次数未公布。Neon作者称约20分钟，界面用量14%五小时/4%周限，不能外推成我们的账号额度。
作者自述：Neon视觉元素偏小、夜空裁切、先难后易；评分4/5是作者个人评价。工具不同且原版获得五轮反馈，作者自己明确不是完全公平对照。
可核事实：网页确有完整文字任务、运行表及上述局限说明；我们没有验证“成品真的全功能通过”或排名。
对006/小样启示：完整输入+同验收比产品名有效；分别记录人工反馈与内部修订；测试窗口缩放、HUD可读性和长路径状态，不能只看首屏。局限：非Three.js证明、单次样本、非相同工具链，Astra当时Max不等于本次ultra。

## 2. 炮弹物理/可破坏地形，直接暴露“功能有了不等于好玩”
原URL：https://goodaiguide.com/possible/artillery-four-ways/
日期：网页标Added October 2026，具体每轮日期未列。
模型/工具：作者记录Gemini 3.8 Flash/Antigravity High，GPT-6.1 Sol/Codex Ultra；并有其他两路。
任务：单HTML、程序图形/音频、离线、重力/风/可破坏地形，两人同设备；原始约800词prompt全文公开。
提示/迭代：Gemini两版本/一次人工反馈，Codex五版本；后续需求不同，完整逐轮原始对话未公开，不能当严格榜单。
作者自述：首版几路都可低角度满功率直击，甚至默认设置就中；修订增加高山/距离/不必中默认角。Codex“250场模拟、1800轨迹”明确来自模型自报，并非我们审计的测试结果。
可核事实：全文需求、反馈摘要、版本数、独立Play入口在网页；没有实际验证轨迹或试玩结论。
启示：006冻结物理仍须验证可玩路径而非只验参数；本小样把不足、快速连按、动画中重置作为行为门。局限：二维炮战并非006链条物理、版本数不等，不能推断哪个模型必胜。

## 3. Three.js/Rapier真实故障复盘，但混合了Antigravity与Gemini CLI
原URL：https://medium.com/@jengas/google-antigravity-made-my-game-sing-my-gpu-scream-and-my-mac-die-6c22168dfb2f
作者Josh English；网页日期2025-11-19（不是2026当前模型测试）。
任务：React+React Three Fiber+Rapier倒置Pong，Zustand状态，砖环旋转/碰撞/镜头。模型作者称Gemini 3 Pro Preview；过载后曾切到独立Gemini CLI及其auto routing，不能将整个后半段归为Antigravity单产品结果。
公开提示：“Take a deep look at this project. Tell me how it works before you touch anything.” 以及键控故障描述可见；完整prompt链、确切迭代次数未知，只称couple of passes等。
作者自述：初期修正砖块重叠/击中特效坐标/相机；随后发现输入hook定义却未接入场景；接上后十秒才转一圈，逻辑正确但手感不可用；最终有GPU/kernel panic。路由切换和驱动根因是作者解释，我们未审日志证明，不可当作当前产品自动降档事实。
可核事实：有详细第一人称故障叙述和具体文件/hook名称；没有在本轮复现故障或证明模型导致Mac崩溃。
启示：核输入→状态→渲染全链、用日志验经济与UI同步；记录实际模型，出现不可确认切换就报告；Mac不加压力测试。局限：早期版本、混合工具、现有复杂项目，不可外推当前Neon/Carbon性能。

## 4. 官方团队的一手开发记：DashLander（带营销利益，作流程参考）
原URL：https://flutter.dev/blog/vibe-once-run-anywhere-with-antigravity-and-flutter
作者Craig Labenz、Rody Davis；2026-06-29。Flutter/Flame，不是Three.js；正文仅称Gemini，没有明确可复现模型ID/努力档。
任务：月球着陆风格游戏、程序小行星、物理与ghost replay；先AI Studio原型，后Antigravity+多个MCP+人类修改+外部生成资源，多工具工作流，不能当纯Antigravity单prompt成果。
提示/迭代：作者称首个五分钟原型只三关、镜头不跟随且比例错误；再约100条prompt（大部分组织代码/测试）才到最终状态。完整prompt链未公开。
故障自述：数学看着正确但实玩不对，用地形/角度/碰撞调试overlay定位；仅记录推力时间导致ghost漂移，增加物理状态检查点。其“flawless”是作者结论，未被我们验证。
可核事实：官方作者正文公开约100次prompt与具体失败描述，链接产品/仓库/视频；本轮只读文字，未看视频/跑代码。
启示：录屏与事件重播必须分开验收；同输入比较按逻辑tick/检查点，不靠墙钟setTimeout；真实成本含迭代/测试而非“五分钟出图”。局限：厂商推广、不同引擎、资产来源/后端与我们无资产离线试验不同，不据此引入Firebase/MCP/付费资源。

## 低证据候选，仅保留不作主结论：Road Kill Animals
原URL：https://medium.com/@suzutaku6311/how-i-built-a-3d-browser-game-without-writing-a-single-line-of-code-just-by-tell-ing-antigravity-a17f237c3a3c
Suzutaku，2026-02-19。八天第一人称过程，有“Please build an MVP based on this document”等片段、浏览器成品链接；但确切模型未知、总prompt/修订数未知。最初需求提Godot，不能据文认定Three.js；使用Sketchfab/Suno/外部资产。订阅费用及“零代码”仅作者自述，不据此判断官方价格/当前能力。仅说明长迭代与美术/声音来源必须计成本，不作为本次模型胜负或可调用资格证明。

## 跨案例结论
值得试的是“同起点小闭环+反例+真实视频+日志”，不是扩大成平台或接受营销速度。上述案例都不能证明当前Mac账户已通过地区资格，也不能授权第三方消费版CLI封装。没有通过视频视觉推断质量。HTML归档部分被403拒绝，见fetch_log；原文均已通过WebFetch读取，未再绕防护，比较页完整WebFetch文本另存。其余保留本报告中的原始URL及逐例可见原文摘录，不伪造完整HTML。
