# 独立执行器与账号隔离

这是 Mac 端按需使用的独立执行工具。它不承担常驻派发、服务切换或业务验收。[双账号设计](../../docs/plans/2026-09-10-5x-intake-20x-execution.md)及[阶段一记录](../../docs/rollouts/2026-09-11-executor-stage1.md)仅供追溯，不能据此判定当前设备、套餐、模型或授权。

## 隔离与检查

沿用本机 `/Applications/ChatGPT.app/Contents/Resources/codex`，独立状态目录 `/Users/zhaohaoyang/.local/share/ai-workbench-executor/worker-20x` 权限为 0700，配置 0600，禁止整目录同步。已有环境不重复安装、登录或覆盖。配置只接受最小配置和既有工作台的精确信任项。发现临时候选目录信任或其他配置差异时先核查，脚本不会重写配置。

如确需登录，用户自行在 `login-20x.command` 专用终端和官方浏览器中操作，保留当前桌面账号，不分享密码或验证码。取消时仅中止独立进程。

在仓库根目录按需调用 `node integrations/executor-20x/worker.mjs status` 查询第二账号，`capabilities` 查询第二环境模型及额度，`baseline` 查询桌面账号。它们会调用真实账号接口，不能用作离线测试。不要用套餐字段推断具体额度倍数。

## 按需验证

确认第二账号及本次调用范围后，调用方从盒子 `skills/codex-dispatch/runtime.json` 取目标模型和推理强度，替换以下占位符。脚本不内置模型或自动降级。

```sh
node integrations/executor-20x/smoke.mjs --confirmed-second-account --model <model> --effort <effort>
```

桌面身份基线缺失或变化、同账号、身份不可比、套餐不符、模型或强度不可用时停止。脚本在独立临时目录通过只读沙箱验证合成 CSV，检查实际读取、3 行合计 80、进程退出、账号保持和模型观测。模型和推理强度分别记录请求值与实际报告值。报告缺项时记作 `unknown`，缺项或不一致时不判通过。审阅时保留合成输入、执行引用和用量。真实业务、桌面插件和子任务能力需按任务另验。

## 离线排障

`node integrations/executor-20x/run-monitor.mjs` 只在需要排障时读取一次 `output/executor-20x/attempts/<UTC时间>-<名称>/status.json`，例如 `2026-12-13T050000Z-engineering`。该目录由调用方提供。无快照时返回空列表。采集中断或长时间无新事件不会触发重派。完成以通知和对应交付证据为准。
