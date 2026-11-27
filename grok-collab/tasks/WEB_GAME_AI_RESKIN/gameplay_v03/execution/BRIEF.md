# T-3 / 006 v0.3 / MODIFY（独立执行，hop=1）
## 目标一句话
按浩洋已批准v2与附录，在公司PC隔离实现三房双资源救援玩法；本会话只做逻辑把关+物理验证与代码实现。
## 当前版本与包/CONFIG锁SHA
批准原话：「006按推荐方案和附件起步数值制作。」2026-11-25 19:34北京时间，见APPROVAL.json；父端已ReadTranscript核见。
批准附件 inputs/RECOMMENDATION_FOR_REVIEW.md SHA 6c33a3b99d4f387011d025bbbd3a904d1a8c329371c838ea624b4173564c9ee7；配置快照 CONFIG_APPROVED_SNAPSHOT.json SHA 90f61c67fe504c87a9a97a12175599a48a90c1f75df4ec43c38de57ec270862e。
只读底座 inputs/BASELINE_SOURCE_READONLY.zip + BASELINE_V02_READONLY.zip，SHA见INPUTS_SHA.json；不写回输入。
工作区 C:\Users\Administrator\codex-runs\006_gameplay_v03_T3；实现只在 app/；目标 gpt-6.2-astra / ultra / default，禁priority，不能静默降档。
## 冻结项与禁改项
旧v0.1/v0.2和旧旗、skill原版006公平对照T-2、Blender006/007、其他在跑项目/资产源文件冻结。
不迁Mac；不外传公司资产/源码/视频，不调外部AI，不付费、不发布/上传/提交，不改全局Codex配置或原版skill。
范围保持Three.js+Rapier，不扩通用编辑器/平台；无重甲/科技树/玩家HP/死亡掉包/基地玩家禁伤。
## 硬门与验收
交付合格标准：app/内有可继续出包的实际实现；逻辑/物理验证有证据，EXIT_MODIFY.json每项PASS均带新证据路径+全SHA；不得只给方案称实现完成。
必须检查项：三房6怪3人、三级球/一仓棚/全部墙可破；两资源闭环；握把锚点→球心2.16m；球半径按附件成长且质量均2.8kg；同{x,z,swing}输入/1/60步长/可接管重播。
必须检查项：真实加载已装 gameplay-prototype-workflow/SKILL.md 与 references/workflow-sop.md 留工具读取证据；不重装/重写原版skill，不套无关群岛编辑器流程。
必须检查项：同输入脚本只能经动作接口驱动，不可直改破墙/击杀/资源/救出结果；资源唯一ID守恒、背满/不足额/满级/中途离开/升级空间不足均不吞资源。
必须检查项：最大球/长链动态通路与墙角卡死、物理稳定性；初级球能破任一墙杀任一怪；新尺寸碰撞与渲染一致。
可选改进项：边界内轻微表达修整；不新增审批链、不为细节延误当前闭环。
谁能决定：已批边界内未定技术量（链节数/精确布局/镜头/冲击标定）自行落实并留理由/证据，不逐项等批；需改已批数值时集中列差异交父端，不默改。
## 浩洋最新原话（仍生效）
「006按推荐方案和附件起步数值制作。」对应附件SHA见上；批准不含v1 HP/掉包/禁伤。
## 当前一步与下一步
当前MODIFY：先读规则与快照/skill，做最小逻辑与物理把关，再在app/实现；相关局部测试属于实现验证，不宣称整体正式自检/出包已完成。
下一步：本阶段EXIT经runner验证后交父端续推出包与独立自检/完整录屏；整体必须可玩包+同局完整9:16 WebM/H.264+输入/事件日志。
阶段停止：90分钟内尽力完成当前阶段；未完成写实际结果/剩余，禁止伪PASS；不在模型会话wait/sleep看守长活。
## 已知软注
附件提纲是已批目标与数值，技术待测项可在边界内落实；数值集中CONFIG并给最终SHA/旧新差异。新对象模型可用程序几何，K2原角色仅本机只读基线复制接入，不外传。
历史v0.2 Codex EXIT PASS但正式runner旗FAIL abnormal_exit须保留，不改旧旗。根TASK/BRIEF不改。
规则快照 inputs/AGENTS_SECTION6.md、K2.md、TRIAL_20261118.md、ROLE.md 的SHA见INPUTS_SHA.json；因跨机runner需要快照，后续收口按规则处理。
任务级例外：本线允许同输入脚本/接管，K2产品试玩禁AI接管不覆盖此独立demo；Three.js+Rapier为已批例外。
## 截止时间
HEADER_OK北京时间+90分钟，由runner写入HEADER.json与本BRIEF运行栏；当前未实启，禁止造具体时刻。父端建唯一截止兜底，本岗不另建。
## 产物路径
STATUS.md（中文）、app/、evidence/LOGIC_PHYSICS.json、evidence/IMPLEMENTATION_DIFF.md、evidence/SKILL_LOAD.json、CONFIG_FINAL.json、EXIT_MODIFY.json。
EXIT字段 result(PASS|FAIL)、session、stage=MODIFY、evidence[{check,path,sha256}]；未结ASK不可PASS。
## 当前一步/下一步/软注（Codex收尾更新）
当前一步：尚未实启。下一步：当前阶段通过后交父端续推出包。软注：真实未测项如实写。
