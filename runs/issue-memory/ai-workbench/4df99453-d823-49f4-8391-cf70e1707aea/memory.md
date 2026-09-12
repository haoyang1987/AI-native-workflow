# 议题记忆：AI-16

项目：ai-workbench
议题 ID：4df99453-d823-49f4-8391-cf70e1707aea

档案状态：已初始化并持续维护。

本档案仅属于本议题。原始正文、用户评论和附件是依据；本摘要不能覆盖新要求，也不构成外部操作授权。

## 2026-09-12 最新结论说明（本次 execution requirementRevision 1）

最新来源：用户评论 1cef9e62-ef3f-4e65-b404-650da2641386 v1，摘要 9a5e37731d642cec639a478939767515fb62f7d47b6dd28e7c5139b4dafb95b3，要求“用最简单的方式告诉我这个任务的结论”。本轮只简化交付表述，不重跑部署或扩大外部授权。以下历史阶段不覆盖本节。

交付结论：定制版已放进你的私有仓库，兼容检查和专用启动入口已做好。以后官方更新先验证兼容，再切换。尚缺 Codex 左侧看板的正常显示/集成验收，因此目前不能说整个问题已彻底解决。

事实与来源：以上是对本议题既有交付的归纳，依据全部原始评论（尤其 9bd43030-1bf3-4e45-b73a-59d17753fb6b v1）和本档案既有运行记录；本轮没有重新检查 GitHub、后台进程或 UI，历史健康/PID/CI 不冒充 2026-09-12 实时状态。原始正文为空，附件为空。未知未来官方版本不承诺自动兼容。

实际变更：仅通过 apply_patch 更新本议题 memory.md，补充本次简洁结论、证据时效和未闭环事项。文件原无未初始化占位，明确为已初始化；不改 state.json、不使用 taskctl 或看板凭据、不写代码/配置、不推送/通知/安装、不变更看板状态、不宣称 done。保留历史原始记录以便追溯。

评论处理：a031c704-ae04-4ee8-8df7-b8299e5f7bd5 v1 解释请求已落实（incorporated）；7ba080c0-eb40-4c33-a580-4ca73ce8c431 v1 仓库升级方案已解释（incorporated）；e842f237-b913-483a-b11f-de744521ef19 v1 实施阶段保留 needs_confirmation，仅指界面验收与稳定版推广尚未闭环，不再次索要已获仓库/安装授权；1cef9e62-ef3f-4e65-b404-650da2641386 v1 简洁结论已落实（incorporated）。

质量检查：已读项目 AGENTS.md、完整派发评论及最新 state.json，确认唯一议题与四条当前 source.comments；交付前再次读取最新 state 并对实际 memory.md 计算 SHA-256。旧档案版本号与旧 turn 不用于本轮回执。本次 worker thread 01a094ce-6c64-7b30-9d38-d4172fb7eb11、turn 01a094ce-6cdd-7bb1-bf7e-c5212ba48c6c，原导航绑定保持。简单汇总由主 Agent 直接完成，未委派；冻结策略 astra-terra-luna-v1 / 5c52fec0e28e2c72cd25d7a8c4b4033440b26e5b8151b23af47fcd68785d5969，成本/token 未观测。

遗留：既有侧栏显示、调度桥、本机完整冷启动与稳定版推广仍未验收；首次 watcher 退出根因未知。用户本次未提供新界面反馈，本轮不据此改变历史验收结论。

## 当前目标与验收（历史阶段）

当前进展（2026-09-10，requirement_revision 5，优先于下方历史阶段描述）：指定仓库已私有化并上传，候选 29d02f31 的 GitHub CI 34374604097 成功；用户 Applications 中专用入口已安装。数据库备份与原项目/绑定/执行租约核对完成，原 Codex PID92290 保持。实际运行已切为 1.1.22+personal-compat.1，正式日常入口 supervisor31694 / watcher31696，独立调用持续健康、串行/记忆=true，重复打开复用同一实例，共享锁争用拒绝第二进程（exit3）。这不是图形侧栏已验收的证据。

当前待解决：迁移首次启动曾短暂 verified 后 watcher 退出，根因未知（没有保存原stderr/退出码），不能以报告中旧 verified 断言持续成功。正式入口随后启动并持续健康；Terra 已补充迁移器退出状态记录防止未来报告失真，5b492be97af72465d43ce1318456bbb5ef57e2df 已推送私有候选并同步本机源码，4项迁移测试与CI34376102599成功。该修复不会追补此前未捕获的退出原因。诊断启动期间观察到白名单错误 Taskboard frame did not report ready，图形桥接不能标已通过。已请用户核对当前左侧看板是否可显示，尚未收到回答；工具禁止直接读取 Codex UI，不绕过。整体AI-16本阶段按blocked等待页面检查，不把候选分支提前推广成已验收稳定版。

新备份失败已定位并修复：macOS SQLite 对新生成的 WAL 模式备份使用 -readonly 校验会因侧文件初始化失败退出；改为只对新备份正常打开校验，新增真实 WAL 备份回归通过。此前两次均止于备份检查、未停止旧服务。正式迁移备份 2026-09-09T16-11-15-551Z 完整性通过；不恢复旧备份覆盖数据。

本阶段收尾证据：2026-09-09T16:21Z复核正式watcher31696/supervisor31694、唯一数据库服务31697，原Codex92290仍在；live DB quick_check=ok；完整31条评论cursor308和附件cursor0重读，无新用户修正。新版记忆回执75d1eef4-ea5c-4331-80e3-65ff961cd037已saved。最新版完整历史bundle已验证，见AI-codex-taskboard-5b492be.bundle；完整阶段结果见activation-result.md。全部子Agentcompleted，无后续写入；没有原生UI验收或真实业务新派发证明，main仍保留原初始化提交，软件在候选分支。

采用评论e842f237-b913-483a-b11f-de744521ef19 v1：私有仓库/上传/构建/受控安装/保留数据已落实；整体侧栏连接和最终稳定版推广尚未闭环，继续needs_confirmation，但理由已从可见性选择替代为需要用户反馈当前侧栏状态。可见性与安装授权本身无需再次确认。

当前唯一目标：处理个人定制调度与 Taskboard 升级兼容，保留串行队列、议题记忆、Astra/Terra/Luna 试用规则以及现有项目/会话/数据。

本轮计划验收：针对已安装 1.1.22 提供并验证兼容方案；明确升级后的唯一入口与生效检查，修复已发生的双实例绕过调度；不把未知未来版本称为已兼容。先离线验证，再在保持当前执行轮和用户数据的前提下切换。

## 保持不变的约束

只处理 AI-16；不改写或重跑 K1/K2/neo 业务。使用原完整五项绑定，当前工作区 main。保留其他任务的未提交文件与已有恢复脚本改动。不读写凭据，不改签名 App，不关闭当前 Codex，不手改 state.json、不发布上游。此前不推送/不安装的等待约束已被 revision 4 的当前实施授权局部替代；仅限批准方案及指定软件仓库，现存内容和业务资料仍须保留。

## 已确认决策与来源

有效：用户创建并进入队列的 AI-16 标题为“处理一下定制调度功能和taskboard升级兼容的问题”，正文为空，无用户评论/附件（首次读取 cursor 255 / 0）。范围依据该标题、当前派发和本会话刚完成的更新故障恢复，不将历史全量安装授权扩展至本轮。

调度策略：astra-terra-luna-v1，SHA-256 5c52fec0e28e2c72cd25d7a8c4b4033440b26e5b8151b23af47fcd68785d5969；turn 01a08579-320a-7ba0-8d98-a7e0e52137f1。子 Agent 只承担独立、有明确所有权的工作，不更新看板和议题档案。

## 已验证事实与待验证假设

已验证：AI-16 in_progress v2、ai-workbench、完整绑定与本会话和工作区一致。已读取 AGENTS、Taskboard Skill、排查 Skill、议题记忆契约和冻结模型策略。

现状证据入口：docs/rollouts/2026-09-09-taskboard-update-recovery.md，记录本会话刚完成的双实例恢复。官方 1.1.22 tag 与已安装 App 的 app.mjs 哈希匹配。新版移植隔离验证已完成，不把旧试用状态当作新版兼容。

已验证：23 项队列/记忆/模型/实际 API 拖动测试、4 项临时进程 flock 测试、2 项版本/哈希门禁测试通过；TypeScript/Vite 与从干净官方源码重建通过，197 个运行文件哈希通过。原版拖动回归失败，兼容版通过。ApiError 已按新版 shared/api-fields.mjs 适配。

事实边界：没有线上部署或重开 App 验收。独立 supervisor、版本门禁和停止时保留 Codex 的补丁尚未集成到日常入口。官方锁为 advisory，且取锁前可能同步受管 Skill，不能保证任意未来版本或任何启动方式。

## 进展、产物与阻塞

阶段产物：docs/rollouts/2026-09-09-taskboard-1.1.22-compatibility.md；integrations/taskboard/compat-1.1.22.patch、build-compat.mjs、verify-compat.mjs、flock_supervisor.py 及对应回归。临时重建包 /private/tmp/taskboard-ai16-rebuild-1.1.22，非安装位置。

待选择：是否采用独立「AI 工作台 Taskboard」兼容日常入口。已向用户提出非阻塞问题但截至交付前未收到回答；不把推荐预选当作同意。现有服务保持原样，不重启当前 Codex、不重跑业务、不变更现有绑定。本轮没有新增用户评论/附件（交付前全量 cursor 263 / 0），requirement_revision 仍为 1。

Terra 审计和 supervisor 隔离原型已结束，无子 Agent 后续写入；主 Agent 已审阅并在共享集成路径复跑 4 项测试。未调用 Luna，因为没有值得再次独立委派的轻任务。

## 下一步

用户已采用仓库与受控入口方案（revision 4），并在当前 Codex 对话明确回复“允许”，批准将 haoyang1987/AI-codex-taskboard 改为私有，再继续上传和安装（revision 5）。可见性选择已解决，不再等待同一确认。恢复本议题串行排队后，由新执行轮先复核仓库，改为私有并验证，再上传已审查候选、验证远端构建、完成受控安装和安全切换。未实际切换前不将 AI-16 标为已完成或待验收。

## 2026-09-09 可见性授权与恢复入队（requirement_revision 5）

正式恢复执行：本轮 turn 01a085fc-13f1-7eb2-a52f-a3f40eabda33；AI-16 in_progress v14、state v15，原完整绑定和 main 一致；已重读完整评论 cursor302 和附件 cursor0。冻结策略原文哈希匹配。已根据同一对话原始“允许”授权，将唯一仓库 haoyang1987/AI-codex-taskboard 改为私有，GitHub 实查 isPrivate=true、ADMIN。接下来上传已审查候选与验证远端构建，完成入口和安全迁移；尚未安装/切换。

部署准备进展：38f8469 候选已上传私有仓库；首轮远端失败原因是模型测试写死 /private/tmp，修为系统 tmpdir 后7967e1d远端检查成功；重复入口改用已有watcher的官方SIGUSR2打开信号，4e5197b远端也成功。新增一次性迁移工具acc7289：官方共享锁贯穿旧服务正常停机与新watcher生命周期，备份完整性、唯一DBwriter、项目计数hash、issue版本/完整绑定、memory execution和running lease后验。Terra指出的后验lease遗漏和Node身份差异已修正，其stage未声明误报已撤回。

本机已安装候选运行包、私有路径配置、源码及用户Applications内的「AI 工作台 Taskboard」图标，但尚未切换服务。首个迁移check因历史9231端口过期被正确拒绝，无进程被停止；当前Codex PID92290及旧watcher65986实际共用58623，核对后配置已更新，check ready=true。当前旧server65987，7项目hash73a3f26644e232dc42d0b64972dcbcc86840e9d3cb28d2e18d926d84bcbd6781。用户直接回复“继续”仍针对本议题，不扩展任务。

轮次区分：看板running lease/档案turn仍01a085fc-13f1-7eb2-a52f-a3f40eabda33；宿主read_thread当前活动native turn为01a086da-6667-7743-9561-6cbb5a4399ec。分别记录与保留，不手改lease/state、不宣称二者相同。原生Codex UI读取被工具安全规则禁止，不改用CDP/截图方式绕过；图形侧栏最终可见性由用户验收，继续授权内CLI/服务/数据检查。

有效来源：当前同一 Codex 任务 01a061e4-caa2-7b90-9173-5dffe2462333 的用户直接回复“允许”，紧接助手问题“是否允许我将它改为私有，然后继续上传和安装？”。这是用户本次明确授权；本条摘要仅记录该原始对话来源，不冒充用户 Taskboard 评论。与用户评论 e842f237-b913-483a-b11f-de744521ef19 v1 的采用指令共同确定范围。

本次改变：允许将唯一目标 haoyang1987/AI-codex-taskboard 的可见性由公开改为私有，确认私有后上传已准备的定制版软件候选，继续原方案的受控安装、验证与安全切换。此前“等待可见性确认”已被此授权替代。保持：不上传工作台全量内容、业务附件、原始数据库、真实个人配置或凭据；不改签名 App、不关闭当前 Codex、不重跑其他议题、不覆盖已有仓库历史和其他工作。

恢复核验：issue get 为 blocked v12，ai-workbench 与原完整五字段绑定一致；评论 cursor300、附件 cursor0，没有新增用户看板评论。state.execution.turnId 仍为上一次执行轮 01a085d2-b713-7d52-9a73-713452c02d5f，不能冒充当前新执行轮。当前只记录授权和恢复原议题入队，不绕过串行调度直接修改线上服务；正式执行由调度器在当前对话轮结束后另起一轮。

状态边界：本次授权已收到并记录，但尚未改变 GitHub 可见性、推送或安装，不把“获准”记作“已执行”。原采用评论的实施部分仍需后续真实交付；不提前标 incorporated 或进入 in_review。本轮为恢复入口，不委派子 Agent，不重跑已有39项检查。

恢复结果：授权评论 4f5a6f01-a102-41e6-85cf-d6de27f34eff 已保存；按最新 issue v12 和原完整绑定成功恢复 todo，返回 v13。当前非后台认领的执行轮，尝试使用 state 中旧执行轮提交档案回执返回 MEMORY_CHECKPOINT_OWNER，未保存处理回执，不重试旧 turnId、不伪造执行权。下一轮由调度器认领后，以新 state.execution.turnId 和最新来源重新保存本议题档案回执；授权选择已解决，不能因此再次请求用户确认可见性。

## 2026-09-09 采用方案实施轮（requirement_revision 4）

有效来源：用户评论 e842f237-b913-483a-b11f-de744521ef19 v1，明确“按照你的方案处理”，目标仓库 AI-codex-taskboard。当前授权取代之前仅评估的限制：按原方案整理定制版、建立兼容验证与受控本机入口；不扩大为整个 AI 工作台上传或其他业务执行。

开工核验：AI-16 in_progress v11，原五字段绑定一致；当前 turn 01a085d2-b713-7d52-9a73-713452c02d5f。全部评论 cursor 294、附件 cursor 0；state v12。冻结策略原文与 SHA-256 一致，档案保存在本轮 model-routing 目录。

已验证：当前 GitHub 登录账号为 haoyang1987；目标 haoyang1987/AI-codex-taskboard 存在、有 ADMIN 权限、main 已有 README.md（20 字节），不是空仓库，必须保留原提交历史。仓库 isPrivate=false，与上一轮建议私有仓库不一致。已询问是否改为私有或仅公开通用软件；未获回应前不更改可见性、不推送内部定制配置，独立本地整理继续。

保持不变：现有数据库、项目、任务、评论、议题记忆与完整绑定；不读写凭据，不改签名 App，不关闭当前 Codex，不重跑历史业务，不覆盖其他工作。源码、测试、配置样例与本机私有配置/运行数据分离。

实施进展：本地克隆 /private/tmp/ai16-personal-repository 保留新仓库初始提交 ca8fd879656e3f8bc3d29d6e66208bf82f0e76ba；该仓库是独立仓库（isFork=false），仍公开。Terra /root/portable_compat_build 仅负责补丁/可移植构建/校验/测试/候选 CI，主 Agent 负责 launcher/、来源说明、维护文档；不合入业务资料或真实本机配置。远端和实际安装均未改变。

已核对现状（本轮当前）：官方 App 1.1.22，launcher 二进制 SHA-256 35a6c939f85ec49b67658107dc3dce578782c36e61fdc419dd428b311ad0fff8；官方 app.mjs SHA-256 6b7b9efd678d959eb3cd2d063182126294d923600c14019810325df435e2bb2b。健康服务仍为 1.1.20+model-routing-pilot，serialDispatch/issueMemory=true；旧 watcher 65986、server 65987，Codex PID 21125。未重启或迁移。local-preflight-config.json 仅用于本轮检查，是实际路径配置，不进入新软件仓库或其源码包。

初步验证：可移植独立源码重建成功；主 Agent 新增入口配置/信息保护 3 项与 supervisor 4 项测试通过。主 Agent 审阅要求补齐 verifier 对未列入清单文件、父目录 symlink、受信任锁文件和 runtimeVersion 的校验，并保留原有完整模型队列测试；收尾以最终实测为准，初步通过不当作整体上线完成。

最终阶段结果（revision 4，取代以上初步验证）：本地候选分支 codex/compat-1.1.22，提交 38f8469676b512b1cc7b62cd458c6c43258c1e2b，保留原 main 初始提交。最终独立上游重建 /private/tmp/ai16-build-reviewed-final 成功，193个文件清单通过，本机只读 preflight ready=true。35项 Node 测试（既有23、包校验9、入口3）与4项 Python 测试通过，0失败/0跳过。真实迁移、App图标、线上启动、重开及GitHub CI均未执行，不称上线修复完成。

产物：repository-implementation-result.md、final-node-tests.tap、AI-codex-taskboard-source-candidate.tar.gz、AI-codex-taskboard-candidate.bundle、taskboard-1.1.22-personal-candidate.tar.gz，均在本议题目录；bundle完整历史验证通过。source归档不含业务数据/个人配置，local-preflight-config.json 仍仅留在本议题本机档案。详情与SHA见阶段报告。

主 Agent 复核并接回 package-verifier.test.mjs，恢复被简化的原模型组合测试、修正清单/路径门禁并移除 skip；最终测试输出已保存。Terra completed，无子 Agent 后续写入；未调用 Luna，因为额外轻任务委派不能节省本轮共享状态复核的工作。

交付前全量重读：AI-16仍in_progress v11，全部评论 cursor297、附件 cursor0，用户评论仍只有已知3条，没有可见性选择。e842f237-b913-483a-b11f-de744521ef19 v1 的采用要求已经落实到本地候选软件与验证，但远端和部署部分尚未完成，因此回执 disposition=needs_confirmation，不能记为整体已落实。整体AI-16转blocked等待这项新确认，不转in_review/done。不是再次索要采用方案/目标仓库的同一授权，而是解决实查公开仓库与原私有方案的差异。

## 2026-09-09 新评论解释轮（requirement_revision 2）

有效来源：用户评论 a031c704-ae04-4ee8-8df7-b8299e5f7bd5 v1，询问“独立「AI 工作台 Taskboard」日常兼容入口这个我怎么理解？”。这是解释请求，不是安装/切换同意。

本次改变：优先解释启动入口、看板与原有项目的关系，以及日常操作和升级维护代价。保持：兼容修复目标、全部原绑定/数据/串行/记忆约束不变；不安装、不切换、不重启、不重跑。

开工核验：AI-16 in_progress v5，ai-workbench、五字段绑定相符；已重读全部评论与附件（cursor 269 / 0），唯一新用户评论如上。当前 turn 为 01a085ac-f05d-79e0-ad43-bf6011d45d31，策略 ID/哈希不变。本轮简单说明不委派子 Agent。

已落实说明（有效，来源同上）：entrypoint-explanation.md 将方案解释为“带兼容检查的专用启动器”。拟改变日常启动图标及升级流程，不另建看板或数据集；计划沿用 Codex 左侧面板、现有项目/议题/评论/记忆/绑定，建卡拖动评论方式不变。说明个人定制功能不在官方原版中，独立入口用于选择已验证兼容包并避免已知双服务问题；代价是官方新版仍要先适配，不能保证未知版本自动兼容。

评论处理判断：a031c704-ae04-4ee8-8df7-b8299e5f7bd5 v1 的解释请求已产出完整说明，按 incorporated 处理；安装选择是仍未获得的另一项决定，不将该提问记为授权。此前“截至上一轮无用户评论”仅为历史记录，当前以上述 revision 2 为准。本轮不改代码、不安装、不切换，整体 AI-16 继续等待用户选择，不称已修复或已验收。

## 2026-09-09 自有仓库升级方案评估（requirement_revision 3）

有效来源：用户评论7ba080c0-eb40-4c33-a580-4ca73ce8c431 v1，询问是否可在个人GitHub自建定制版仓库，官方更新后先做兼容匹配，再更新到Codex。问题是可行性/维护方式评估，不推断为创建仓库、上传或部署授权。

本次改变：补充自有仓库、候选版本验证与本机入口的分工。保持：全部原数据/绑定/队列/记忆约束，不改签名App，不安装切换，不执行其他议题。

开工核验：AI-16 in_progress v8、ai-workbench、五字段绑定相符，全文评论cursor279、附件cursor0。本轮turn01a085bf-b939-7543-abdc-5c9408d5065c；无新子Agent。已查看现有构建/校验脚本，并查阅GitHub官方同步与fork可见性文档。方案细化中，外部仓库和自动更新尚未建立。

已产出repository-upgrade-plan.md，回答评论7ba080c0-eb40-4c33-a580-4ca73ce8c431 v1：自有仓库可管理官方源码基线、个人定制、测试和稳定发布；候选升级先合并/构建、行为测试和本机Codex验证，再在安全切换点启用。强调兼容检查要在本机安装之前，不等同于代码无冲突；源码仓库与受控启动入口互补，不要求重建另一套看板。

新增方案判断（候选，未获创建/部署同意）：建议独立私有软件仓库，业务规则/运行记录沿用现有AI-native-workflow分工，凭据与原始任务数据库不进入软件仓库；公开fork不能单独转私有已由GitHub官方文档核对。当前构建脚本依赖本机路径/1.1.22环境，需参数化和锁定依赖才能成为远端自动构建，尚未建立持续检查、GitHub仓库或发布流程。

状态边界：本轮解释/评估问题已落实，按incorporated处理；整体安装修复仍等待采用和目标仓库的明确指令。此前各轮等待状态仅为历史，本轮没有重复索要同一问题的答案，也不把可行性问题扩成外部写入。保留旧数据/绑定/串行/记忆和禁止业务重跑的全部约束。
