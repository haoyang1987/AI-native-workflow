# 独立 20X 执行环境：阶段一

当前仅支持账号隔离检查和一次临时只读冒烟；尚未接入 Taskboard，不运行 K1/K2/neo 业务。用户于2026-09-11明确开始阶段一。授权与设计见 [双账号方案](../../docs/plans/2026-09-10-5x-intake-20x-execution.md)。

## 登录与检查

本机复用 `/Applications/ChatGPT.app/Contents/Resources/codex`，本次版本0.153.4。代码不修改签名App。独立状态目录：`/Users/zhaohaoyang/.local/share/ai-workbench-executor/worker-20x`，权限0700；最小配置0600。目录位于工作台和Git之外，不能整目录归档或同步。

1. 双击本目录 `login-20x.command`，在专用终端按回车，通过正常浏览器流程选择另一账号。不要退出当前桌面账号。用户自行处理密码/验证码，不发到对话；工具不读取终端登录输出。
2. 登录入口通过只读账号接口比较登录前后的原账号，并确认新旧账号不同。`planType`不等同于已精确验证“20X”倍数，套餐选择仍由用户确认。
3. 返回当前对话告知“第二账号已登录”，再执行下列只读检查。模型调用前必须明确其为用户要用的第二账号。

```sh
node integrations/executor-20x/worker.mjs status
node integrations/executor-20x/worker.mjs capabilities
node integrations/executor-20x/smoke.mjs --confirmed-second-account
```

这些命令在工作台根目录执行。`baseline`只读检查当前默认Codex账号，不启动模型；`status`只检查第二环境；`capabilities`查询第二环境模型目录和额度。结果仅保留登录类型、套餐及匿名身份比对标记，绝不输出凭据、邮箱或原始服务错误。

本机终端/网络访问需要遵守宿主权限；脚本不以修改环境声明解除沙箱或审批。自动探针不调用登录、登出、执行轮、购买或重置额度接口。登录仅由独立终端中的官方CLI处理。

## 冒烟通过条件

单次使用实际目录中可用的 `gpt-6-astra`；同账号、缺少可比身份、非预期Pro套餐、模型缺失时停止，不自动换模型、换账号或API计费。

脚本使用新临时目录中的合成CSV，要求实际读取、计算3行合计80，不接触项目证据。`read-only`沙箱、审批拒绝升级、临时会话；保存实际退出码、执行引用、工具事件类型、结果校验和接口提供的usage。模型名请求值与实际观测字段分开。临时输入保留供核查，不自动删除未知文件。

只有执行成功且登录前后身份保持、输出匹配、实际读取事件成功，才算阶段一的小闭环通过。真实业务CLI、桌面专属插件和子Agent能力仍要按需另验；不因命令行已安装就宣称具备桌面全部能力。

## 启动与停止

- 没有后台常驻服务、定时派发或开机自启；检查命令执行完即结束其独立子进程。
- 登录尚未完成：在专用终端按Ctrl+C停止。不要运行默认环境的`codex logout`，它会影响当前账号。
- 冒烟正在执行：只中止该命令/其独立执行进程，不停止当前桌面或Taskboard。
- 暂停试用：不再调用本目录入口即可；保留结果和独立状态，不删除或搬运认证缓存。退出第二账号需另按正常CLI流程明确操作。

## 已有验证与剩余工作

阶段一已通过（2026-09-11）：5项针对性测试通过，第二账号登录前为null、登录后为独立ChatGPT/pro，原账号保持；模型与额度接口可用，实际CSV读取和结构化结果验证成功。结果与用量见 [阶段一记录](../../docs/rollouts/2026-09-11-executor-stage1.md)。登录步骤已完成，无需重复登录或重跑冒烟；只有变更、故障或明确验证需求时再执行。首次安装脚本拒绝已存在目录，恢复时先核对状态，不重复安装或覆盖。

来源：[官方状态目录](https://learn.chatgpt.com/docs/config-file/config-advanced#config-and-state-locations)、[官方登录与凭据存储](https://learn.chatgpt.com/docs/auth#credential-storage)、[官方App Server](https://learn.chatgpt.com/docs/app-server)。本次已实际读取文档，并按0.153.4本机CLI生成的协议Schema核对账号接口；文档支持机制，不代替真实登录与执行验收。
