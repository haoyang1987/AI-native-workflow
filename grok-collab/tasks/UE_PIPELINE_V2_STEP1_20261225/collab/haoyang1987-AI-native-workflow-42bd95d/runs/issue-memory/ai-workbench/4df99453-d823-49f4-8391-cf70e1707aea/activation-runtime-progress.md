# AI-16 运行切换进展

已执行用户采用方案与“允许”授权：haoyang1987/AI-codex-taskboard 已设为私有；候选代码保留原初始历史并上传 codex/compat-1.1.22，29d02f31 的远端兼容检查成功（run34374604097）。专用「AI 工作台 Taskboard」入口已安装到用户 Applications。

真实数据库备份、完整性校验和服务切换已执行。原7项目与议题计数摘要、AI-16完整绑定/v14、running租约和原Codex PID92290均保持；未重发任何业务任务、未手改state或覆盖原数据库。新服务版本1.1.22+personal-compat.1，串行与记忆启用。

需要明确区分：首次迁移报告曾短暂verified，随后watcher退出，未捕获其原因，不能将该报告当持续上线成功。经过有边界的诊断启动和正常退出后，已从正式日常入口启动，当前supervisor31694/watcher31696，在独立工具调用中持续健康；重复start复用原watcher，共享锁竞争测试拒绝第二进程（exit3）。正在补充退出结果记录，避免旧verified状态失真。

诊断期间曾出现“Taskboard frame did not report ready”，因此CLI/服务健康不等同Codex左侧页面或调度桥已验证。已请用户检查目前左侧能否正常显示原项目/议题；工具不能读取Codex UI，不绕过限制。冷启动不测试，避免关闭进行中任务。候选仍不称已验收稳定版，整体AI-16不提前标done。

证据：本议题memory.md；本机controlDirectory中的migration-result.json、process.json和2026-09-09T16-11-15-551Z/taskboard.sqlite备份；软件仓库Actions run34374604097。实际私有路径配置、数据库及业务资料未上传软件仓库。
