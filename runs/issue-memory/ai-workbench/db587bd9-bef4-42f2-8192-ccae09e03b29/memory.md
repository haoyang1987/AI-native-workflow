# 议题记忆：AI-19

项目 ai-workbench；议题 db587bd9-bef4-42f2-8192-ccae09e03b29；main。当前 requirement_revision 4。

## 当前目标与有效来源

落实调度、Skill 与规则的局部精简，减少无关读取和重复传输；交付改动、可比体量、验证与回退。实际 token、费用及业务质量未观测时写 unknown。

本轮来源为用户评论 333bada0-240b-404a-a8d4-7ace342ca992 v1“继续”及原议题正文。继续原范围，不把它理解为生产切换、推送或其他业务授权。开工 AI-19 in_progress v12、ai-workbench 和原五字段完整绑定已核对相符。

当前桌面 turn 01a0990a-e24b-7f53-b74f-a7dca8ff1b2b；交付前 state v10，sourceFingerprint 178c5621e7c838226602acc3b29f22007014c26a14b2d939fea89366ebaf6953 未变，复用完整派发快照，无重复评论列表查询。唯一用户修正为“继续”，无附件。完整绑定与来源摘要以本议题 state.json 为准，不能手改。

## 保持不变的约束

- 仅 main 的通用维护，不执行 K1/K2/neo 业务或读取其他项目记忆；不动生产、账号路由、冻结模型策略、凭据、托管插件或其他工作。
- AGENTS.md、docs/task-contract.md、docs/taskboard-issue-memory.md、docs/taskboard-delivery.md 为相关权威入口；保持完整绑定、FIFO、评论归属、原始内容、回执与人工验收。
- 策略 astra-terra-luna-v1 / 5c52fec0e28e2c72cd25d7a8c4b4033440b26e5b8151b23af47fcd68785d5969，本轮原文及执行记录在 model-routing/01a0990a-e24b-7f53-b74f-a7dca8ff1b2b/。主 Agent 处理该小范围连续工作，未新建子 Agent；无本轮子 Agent 遗留写入。

## 已完成的阶段与证据

上轮 revision 3：三个入口按需读取精简，27,558 → 16,436 UTF-8 字节；项目模式完整路径增加 355 字节，不能宣称所有任务节省 40.4%。详见 result.md、verification.json、local-changes.patch、baseline/、agents/dispatch-review.md；这是历史阶段，不重复计功。旧 Worker 只改记忆的误解已被原正文的实际代码/文档授权取代。开工旧摘要完整留在 continuation/memory-at-start.md，不复用其旧 turn 或过期状态。

本轮 revision 4：新增 integrations/taskboard/prompt-comments.mjs 及测试，桌面/Worker 两处接入保存为 continuation/prompt-comments.patch，仅在隔离候选验证。只省略头像 URL、重复 taskId、空会话字段和重复 legacyLocalThreadId；原文、机器回执、作者、版本、时间、附件、未知字段、非空历史绑定全部保留。不删数据库评论，顶层身份与来源指纹不变。

有效取舍：初步“移出旧会话绑定”收窄为只省略空值和相同 legacy 值；非空历史绑定与所有评论原文可能用于排障，保留。共享小函数在两个发送边界复用标准对象复制，无新依赖；按 ponytail-review 不为减少行数删除校验。

确定性 20 条模拟评论：18,931 → 15,961 JSON UTF-8 字节，减少 15.69%。初始样本把本来不可枚举的 changeRevision 计入，17.39% 已被校正，不计为真实模型/费用收益。真实 token、成本和业务效率仍 unknown。

48 项不同检查通过（新增 4、既有 44），0 失败/0 跳过；覆盖内容/附件保留、桌面/Worker、来源变化、记忆回执、FIFO、模型/账号/审批门禁。补丁正反向检查通过；测试只用模拟模型与临时数据库。证据与初始失败说明在 continuation/verification.json、tests.txt、final-projection-tests.txt、api-tests-summary.txt。

## 交付状态与下一步

最新结果：continuation/result.md。本轮局部代码候选和验证已完成；评论“继续”按 incorporated 回执，指向以上实际改动。看板交付 in_review，由用户验收，不自动 done。

未提交/推送、未更新正式构建锁、未切换生产。隔离候选 /private/tmp/ai19-prompt-review-sxyfBE/runtime 不得直接绕过包校验上线。需上线时先取得对应授权，核对届时基线、合入候选、重新生成清单与新版本，再安全切换；当前无生产回退需要。本地撤回先核对哈希/后续修改再反向补丁，不影响数据库。

后续观察按 docs/taskboard-delivery.md 的每周复盘；历史“每晚复盘”不再生效。不新增自动化、不重跑业务或自动晋升共享偏好。
