# T-3 / 006 v0.3 / VERIFY（现有工作区核验，hop=1）
## 目标一句话
只在现有工作区核实已有实现能不能玩，并核实上次正式FAIL是否属验收误判；本会话不重开制作、不出包、不录屏。
## 当前版本与包/CONFIG锁SHA
浩洋最新授权（Jarvis会话问题卡，父端已ReadTranscript核见）：「先核验现状，确认能玩再出包录屏。」选项另有「先只查是不是验收误判」「先停着，我稍后再说」，用户选前者。详见APPROVAL.json。
工作区仅限 C:\\Users\\Administrator\\codex-runs\\006_gameplay_v03_T3_r2，不换机、不新开第二工作区、不覆盖首次FAIL目录。
批准配置快照 CONFIG_APPROVED_SNAPSHOT.json SHA 90f61c67fe504c87a9a97a12175599a48a90c1f75df4ec43c38de57ec270862e，不得改经济/规模/物理基准数值。
上次正式MODIFY EXIT：EXIT_MODIFY.json SHA 75cb1a93e5a84a3389f5ce08ca128bdf68ce8b6943bf315ffcbf941b136b6ba1，result=FAIL，reason=EXEC_BLOCKED_BY_POLICY，21:09:00写出；不得改写、不得改判为PASS。
被覆盖前自称PASS稿 EXIT_MODIFY.codex_before_runner_fail.json SHA d6b436f4210e29b223a922d3198c2bbfb550718b58ce08c392aa73b295229279，不得当作正式PASS或交付。
首次FAIL目录 EXIT SHA 9d6b619e8d661f71119ab8457b2b22f26c32988b413ef7f9062afbb3d729dfe9 及诊断文件不得改写。
本阶段目标 gpt-6.2-astra / ultra / default，禁priority，不能静默降档。启动沿用已核实官方包 C:\\Program Files\\WindowsApps\\OpenAI.Codex_26.1120.5083.0_x64__2p2nqsd0c76g0\\app\\resources\\codex.exe（须给含空格路径加引号）；-s workspace-write；--ignore-user-config 并显式 -c windows.sandbox="elevated"。不得改全局config.toml，不开danger-full-access，不用bypass，不换机。
HEADER须实核模型/推理/档位与sandbox=workspace-write且含本工作区write。若HEADER变成只读，或出现真实exec/CreateProcess策略拒绝：立即停，不二次试探、不改权限。
## 冻结项与禁改项
不改app实现、不改批准配置数值、不重开MODIFY制作。不启T-2，不抢其锁，不迁Mac，不外传公司资产/源码/视频，不调外部AI，不付费、不发布/上传/提交。不改全局Codex配置或原版skill。冻结Blender006/007与旧v0.1/v0.2旗。范围保持Three.js+Rapier；无重甲/科技树/玩家HP/死亡掉包/基地玩家禁伤。
必须原样保留：正式EXIT_MODIFY.json、EXIT_MODIFY.codex_before_runner_fail.json、既有runner日志、批准快照、首次FAIL目录。本阶段只写EXIT_VERIFY.json及本阶段新证据/STATUS_VERIFY/HEADER_VERIFY等新文件。旧EXIT不得改名顶替以致丢失。
不得改写其他任务共用的原始run_modify.py。本阶段使用工作区内新建的run_verify.py/start_verify.ps1。
## 硬门与验收
交付合格标准：给出「能玩」或「不能玩」的可核对结论与新证据；不是方案、不是只复述上次STATUS。不能玩则FAIL并写原因，停止，不自动重开制作、不进入出包录屏。
必须检查项（能玩须同时成立）：
1) 现有app可在本机启动（node app/serve.mjs或等价已有命令），页面能加载并出现可操作游戏，不是定时动画。
2) 可见且可操作：纵向三房、双资源（金币与砖）、三档铁球、一座可升级仓棚；与已批目标一致的6普通骷髅、3难民、墙可破。
3) 同输入{x,z,swing}、固定步长1/60、可接管、可重播；链长口径仍为握把锚点到球心2.16m；球半径按附件成长且质量均2.8kg（以实际CONFIG/代码/实测为准，发现偏离只记录，不改数值）。
4) 批准快照与现行CONFIG_FINAL.json、app/config.json逐项比对经济/规模/物理基准；有差异列入证据，不默改。
5) 手动或等价实拖至少证明可操作；仅脚本7281步重播不足以单独宣称能玩。上次STATUS写本机浏览器抽查时Chrome/Edge图形进程退出，必须重测并如实记录；若因此无法实玩，判不能玩或「实玩受阻」并交回原因，不绕过。
必须检查项（验收误判，只记录不改旧旗）：核对正式FAIL是否由runner把成功读取的说明文本里的策略字样误判为拒绝。已有事实供复核：POLICY_BLOCK_RAW.txt曾为0字节、当时err.log为空、jsonl仅一处且为成功读BRIEF/ROLE（exit 0）。本阶段新runner不得再把成功命令输出里的说明文本字样判为拒绝；只把真实exec/CreateProcess拒绝（例如rejected字样且命令未成功完成）视为策略失败。不要在本BRIEF或停止条件里逐字复述那段英文策略短语，以免再次被扫到。
可选改进项：无。本阶段不做表现打磨、不修实现、不补制作。
谁能决定：能玩/不能玩由证据判定；需改已批数值或权限时停并交父端，不默改。不得把正式FAIL改写成PASS，也不得把自称PASS稿当交付。
## 浩洋最新原话（仍生效）
「先核验现状，确认能玩再出包录屏。」前序仍生效：生产「006按推荐方案和附件起步数值制作。」；启动「允许006改用公司PC完整官方Codex、沿用现有工作区沙箱重试一次，不改全局配置或开放完全访问。」批准不含v1 HP/掉包/禁伤。
## 当前一步与下一步
当前VERIFY：只读规则、快照、现有app与证据，做能玩核验与误判复核，写EXIT_VERIFY.json。
下一步：仅当本阶段正式runner校验PASS且父端抽查无误后，另开出包与同局完整9:16 WebM/H.264阶段；本会话不得出包或录屏。不能玩则停止交回，等候新授权。
阶段停止：90分钟内尽力完成核验；未完成写实际结果/剩余，禁止伪PASS；不在模型会话wait/sleep看守长活。真实策略拒绝或HEADER只读立即停。
## 已知软注
上次STATUS（runner FAIL后未改写）自述已实现三房双资源三档球及可升阶仓棚，构建006-v0.3-5e9a02611304cdf9，启动命令node app/serve.mjs；该自述须重核，不得直接当作能玩。规则快照SHA见工作区既有INPUTS_SHA.json。任务级例外：允许同输入脚本/接管；Three.js+Rapier为已批例外。启动脚本须给Program Files路径加引号，避免使用PowerShell只读自动变量$PID。
## 截止时间
HEADER_OK北京时间+90分钟，由runner写入HEADER_VERIFY.json与本BRIEF运行栏；当前未实启，禁止造具体时刻。父端建唯一截止兜底，本岗不另建例程或周期轮询。
## 产物路径
STATUS_VERIFY.md（中文UTF-8）、evidence_verify/（能玩核验证据、配置比对、误判复核、浏览器实况）、EXIT_VERIFY.json。
EXIT字段 result(PASS|FAIL)、session、stage=VERIFY、evidence[{check,path,sha256}]；未结ASK不可PASS。runner须校验本阶段EXIT路径+SHA。不要写或改EXIT_MODIFY.json。
## 当前一步/下一步/软注（Codex收尾更新）
当前一步：VERIFY 为 FAIL，本机实玩受阻。Chrome 与 Edge 均在游戏画面出现前崩溃，未取得实拖证据。
下一步：停在 VERIFY，交父端收口。
软注：三房、双资源、三级球、可升级仓棚的逻辑复测通过。前次 MODIFY 的策略拒绝确属误判，原正式旗仍为 FAIL。详见 STATUS_VERIFY.md 和 evidence_verify/。

运行截止：2026-11-26T00:19:06+08:00（北京时间，HEADER_OK+90分钟）。
