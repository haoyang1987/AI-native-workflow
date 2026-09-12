# 议题记忆：AI-19

项目 ai-workbench；议题 db587bd9-bef4-42f2-8192-ccae09e03b29；main。当前需求修订 3：旧 Worker 已终止，用户批准回切，桌面合法派发执行实际精简。

## 当前目标与验收

落实调度、Skill 与规则的最小精简，减少不相关的必读内容、重复读取及回传；交付实际改动、可比上下文体量、验证与回退。不是只写记忆。实际 token/费用和业务质量没有观测值时保持 unknown。

## 有效范围与来源

- 当前议题正文及本轮派发为依据；state 指纹与派发快照一致，可复用该完整正文/评论/附件快照。issue in_progress v9，state v5，原五字段绑定与当前工作区一致；当前桌面 turn 01a095cd-cea6-7053-9911-002b2bbfc65a。无用户评论、无附件。
- 仅当前 main 的共享规则/Skill 和调度直接依赖；不执行 K1/K2/neo 业务、不改账号或冻结模型策略，不改 state.json，不安装 Ponytail hooks/全量能力，不改托管插件缓存、不推送、不重启生产。
- 原规范：AGENTS.md、用户级 AGENTS.md、docs/task-contract.md、docs/taskboard-issue-memory.md。按 writing-for-agents 和 ponytail-review 保留权限、项目路由、完整绑定、FIFO、议题记忆/回执及证据边界。
- 策略 astra-terra-luna-v1、SHA-256 5c52fec0e28e2c72cd25d7a8c4b4033440b26e5b8151b23af47fcd68785d5969。完整快照保存在本次 model-routing/01a095cd-cea6-7053-9911-002b2bbfc65a/policy.md。

## 已替代的历史解释

旧 Worker 将“只维护当前议题的记忆文件”理解为“所有工作只能改 memory.md”，因此未落实正文要求。此限制已被当前明确派发和正文取代；历史摘要保存在 baseline/worker-memory.md，不沿用其抄错的来源指纹和旧执行身份，不认作成功交付。

上一轮兼容修复和资料去重已上线，属于既有基线，不计为 AI-19 新收益。生产事实见 docs/rollouts/2026-09-12-checkpoint-routing-repair.md；本轮不重新部署。

## 开工发现与计划

已验证：议题记忆必读契约同时包含执行规则与旧版本/PID/安装历史；personal-material-learning-loop 的 main 模式也需读取整段项目制作流程。计划将模式无关历史与项目专用步骤移至按条件读取的引用，保留关键边界和完整原文备份。调度源单独审查是否仍有可移除重复，不把已上线优化再算一次。

事实与假设：入口字节数可以直接测量；减少无关阅读有望减少开销，但实际模型 token、端到端耗时及质量收益仍待真实任务观察。

## 实际交付与验证

已修改三份入口、新增两份条件引用：议题记忆契约移出旧运维史并区分桌面/Worker 资料和回执；personal-material-learning-loop 将项目模式正文移至 project-execution.md；任务契约用权威流程引用替代重复派发段落。main 入口已落地；未改生产代码、账号、定时任务或其他项目分支，未提交/推送。

静态 UTF-8 入口总量 27,558 → 16,436 字节，减少 40.4%。这不是实测 token/费用。项目模式完整 Skill 路径反而增加 355 字节，收益主要面向共享优化和普通议题的按需加载。根 AGENTS、冻结策略、Skill 描述及项目 run contract 不变；完整项目步骤、历史安装和迁移原文保留。20 个本地引用和锚点、补丁反向预检、空白检查均通过。

Python Skill 验证器因缺 PyYAML 未运行成功，使用 Ruby Psych 完成等价的本次格式检查，不装新依赖。手工检查 main/项目/单点请求、来源变化、桌面与 Worker 路径。详细范围与限制见 result.md、verification.json、validate-changes.mjs、local-changes.patch；基线在 baseline/。

Terra /root/ai19_dispatch_review 已完成，只读审查认为生产 compat.4 的剩余相似文本覆盖不同后备/阶段，不宜安全删除。主 Agent 复核接受该结论；本轮不为凑改动增加调度抽象或删除校验，不重复计入上一轮上线收益。无子 Agent 后续写入；Luna 未调用。

交付前来源核对：state v6，指纹仍与本轮完整派发快照相同，用户评论/附件为空；议题仍 in_progress v9、原完整绑定和当前桌面 turn 相符。handledComments=[]。此前旧 Worker 的只写记忆/旧指纹记录只作历史，不作为当前执行或完成证明。

## 下一步

提交本轮当前桌面记忆回执和独立结果，进入 in_review 等待用户验收。后续真实任务可在已有夜间复盘中观察重读、返工和可观测用量；不自动改规则、重跑业务或分发到其他项目。回退仅针对本轮五文件补丁并先核对后续修改，不回滚数据库或其他工作。
