# 回执与桌面路由修复验证

构建版本：1.1.22+personal-compat.4；官方固定提交 bd264e7ff3402785f1e8b0bb789106358352707b。四层补丁从干净官方源码重建，TypeScript、Vite、196 个运行文件校验通过。

最终运行包上的 39 项检查全部通过，0 失败、0 跳过。覆盖回执提取、错误身份/指纹拒绝、议题记忆、真实 API 状态入口、FIFO、评论归属、丢失确认不重试、只读观测、桌面路由、终态回切及运行中禁止回切。全套执行用合成数据与模拟 RPC，未调用真实模型、未重跑业务。

修复前定向测试复现说明文字/围栏回执解析失败；整合阶段发现嵌套事务和运行中回切响应问题，修复后定向 25 项及最终运行包 39 项通过。不删除旧 Worker 的错误证据，不修正它抄错的 sourceFingerprint，不把旧结果当作已验收。

检查入口：维护源码 test/project-serial-dispatch.test.mjs、project-serial-api.test.mjs、issue-memory-workflow.test.mjs、worker-20x-api.test.mjs、worker-result.test.mjs。TASKBOARD_COMPAT_RUNTIME 指向构建产物。生产生效以另存部署记录为准。

分工：主 Agent 负责调度、迁移边界、集成审查及部署；Terra 子 Agent checkpoint_parser 负责独立提取函数及相关测试，已结束。无额外 Luna 子任务。工具未提供本轮完整 token/成本，记录为 unknown。
