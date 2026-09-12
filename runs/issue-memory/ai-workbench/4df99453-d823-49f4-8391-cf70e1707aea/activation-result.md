# AI-16：私有仓库和受控入口已安装，侧栏连接仍待检查

状态：阶段交付，整体等待页面检查，未宣称完整修复/验收。

## 已执行与已验证

- [AI-codex-taskboard候选源码](https://github.com/haoyang1987/AI-codex-taskboard/tree/codex/compat-1.1.22) 已上传用户指定私有仓库，保留原main初始化历史。最新候选5b492be97af72465d43ce1318456bbb5ef57e2df；[最后远端检查成功](https://github.com/haoyang1987/AI-codex-taskboard/actions/runs/34376102599)。main暂不提升为稳定版，默认页面仍可见原README；源码请看候选分支。
- 已安装本机入口：[AI 工作台 Taskboard.app](</Users/zhaohaoyang/Applications/AI 工作台 Taskboard.app>)。日常启动使用这个入口，官方App保留，不需要同时启动。源码位于`/Users/zhaohaoyang/.local/share/ai-codex-taskboard/source`，运行包位于同级`releases/1.1.22-personal-compat.1`。
- 当前实际服务为`1.1.22+personal-compat.1`，串行调度与议题记忆启用。正式入口watcher31696/supervisor31694在独立调用中持续运行，唯一数据库服务31697；重复打开复用同一watcher，官方共享锁争用返回3且没有启动第二子进程。
- 切换前完成SQLite备份与完整性校验；切换后原7项目/议题计数摘要、AI-16 v14完整绑定及running执行租约一致。当前Codex PID92290保持，没有关闭Codex或重发业务。live DB quick_check=ok。
- 新服务已成功保存本议题记忆回执（75d1eef4-ea5c-4331-80e3-65ff961cd037，memoryCheckpoint=saved）。没有手改state.json。

## 失败与边界

1. 首个远端构建发现Linux不支持测试写死的/private/tmp；改用系统临时目录后通过。
2. 两次迁移止于新WAL备份的只读校验，旧服务未受影响；改为仅对新私有备份正常打开检查，并补真实WAL回归后通过。
3. 第一次真实迁移短暂通过后watcher退出，原日志/退出码未保存，原因未知。未恢复数据库或重发任务；诊断启动正常停止后，正式日常入口启动并持续健康。已补迁移退出码/信号/时间/健康记录，4项迁移测试通过，避免未来退出后仍保留旧verified结论。原migration-result.json仅代表历史时点，当前运行以process.json和实时检查为准。
4. 诊断期间出现“Taskboard frame did not report ready”，说明后台健康不足以证明Codex左侧页面和调度桥已成功。已请用户核对当前左侧是否正常显示原项目/议题，尚未收到回答；工具禁止读取Codex UI，未绕过。当前完整界面集成与未来真实业务派发不标已验证。

没有修改签名官方App，没有上传凭据、真实本机配置、业务附件或原始数据库到软件仓库。没有创建定时自动更新。未知官方版本仍需候选兼容检查，不能自动承诺可用。

## 恢复资料与下一步

本机私有备份：`/Users/zhaohaoyang/.local/state/ai-codex-taskboard/backups/2026-09-09T16-11-15-551Z/taskboard.sqlite`。原旧试用程序和此前备份保留，不要用旧备份覆盖新增任务。

本议题同目录`AI-codex-taskboard-5b492be.bundle`已验证包含完整原历史和最新候选；实际私有控制配置仍只在本机。安全审阅和模型记录位于本议题model-routing/01a085fc-13f1-7eb2-a52f-a3f40eabda33/。

请检查当前Codex左侧Taskboard能否显示原有项目和议题；若一直加载，请提供界面现象，不需要重新授权仓库或安装。先解决该反馈，再完成本机集成验收和稳定版推广。关闭/重开Codex的完整冷启动只在没有进行中工作时验收，本轮不为测试强行退出。

采用评论e842f237-b913-483a-b11f-de744521ef19的实施部分已推进到上述阶段，但整体未完成，因此仍保留needs_confirmation（原因是页面反馈，不是仓库可见性）。AI-16本阶段记blocked，不进in_review/done。其他议题不处理、不重跑。
