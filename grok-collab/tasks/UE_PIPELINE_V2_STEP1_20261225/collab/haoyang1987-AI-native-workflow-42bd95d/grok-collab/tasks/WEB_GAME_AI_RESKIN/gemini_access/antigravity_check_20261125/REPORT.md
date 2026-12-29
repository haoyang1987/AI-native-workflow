# Mac Gemini / Antigravity 只读核查

核查时间：2026-11-25 17:42–17:44（Asia/Shanghai，中国标准时间）。

## 结论
**可以确认官方 Antigravity CLI 已安装、当前可执行帮助/版本；不能确认模型可调用，更不能说已由我们接通。** 昨日真实生成请求已被账户地域资格拒绝，本轮没有重试或换通道。今日入口可见不推翻这一拒绝。此外官方现行 FAQ 明确限制把消费版 `agy -p` 包装进第三方 coding agent/application，故不能直接承诺把现有 CLI 当 Grok Bot 的模型后端。

## 实机确证
机器 HaoyangMacBook Pro（1c4e281f-300d-4b31-ae1e-6f044a08cd59）在线。
- `/Applications/Gemini.app`：bundle `com.google.GeminiMacOS`，版本 **1.150.3.1601**；codesign 显示 Google LLC / TeamIdentifier EQHXZ8M8AV，exit 0。这是 Gemini Mac app。
- `/Users/zhaohaoyang/.local/bin/agy`：`--version` **1.5.16**，exit 0；`--help` exit 0，含 print/JSON/schema/timeout/session-settings/plan/sandbox 等官方参数。这是独立 Antigravity CLI，不是 Gemini.app 的 GUI 命令。
- 仅检查 `/Applications` 与 `~/Applications` 顶层，未见名含 Antigravity 的独立 app；这不是对全磁盘所有安装位置的穷尽证明。指定的常见 gemini CLI 路径未见文件，也不等于全机绝无 Gemini CLI。
- 相比 11-24 记录，Gemini.app 从 1.147.6.1557 变为 1.150.3.1601，agy 从 1.5.15 变为 1.5.16。本轮未执行升级。
- 未操作 GUI，故用户所说入口的确切名称、目标、是否打开成功及权限/账户绑定均未验证；不能声称点击过。

## 旧阻塞仍需保留
先读 `/workspace/tasks/GEMINI_MAC_REVIEW/{result.md,followup.md,generation-test-output.json}`。11-24 一次去敏隔离生成调用 exit 1，8.79秒，返回：
`Eligibility check failed: Your current account is not eligible for Antigravity, because it is not currently available in your location.`
conversation_id为空、num_turns=0、total_tokens=0。历史 models 列表成功不代表生成资格。本轮仅帮助/版本不触碰生成，不能知道资格是否后来改变，不能将其表述为今日新测仍失败；准确表述是“既有拒绝未被解除证据推翻”。

## 官方公开支持与边界
1. Gemini Mac 帮助介绍写作/问答/图片/语音/窗口共享等桌面能力，没有给出本次可据以自动操控该 GUI 的 CLI 接口。
   https://support.google.com/gemini/answer/17011627?hl=en
2. Antigravity 官方 Getting started 区分 app、CLI、IDE extensions、SDK；CLI 默认位置 `~/.local/bin/agy`，官方验证命令 `agy --version`。`/docs/cli` 当前重定向至此。
   https://antigravity.google/docs/getting-started?tab=cli
   https://antigravity.google/docs/cli
3. 官方 FAQ 表明账户资格还取决于关联地区等条件；不能从 app 入口推定通过。FAQ 同时明确：
   - 第三方软件使用 Antigravity login 违反其条款，可能导致封停；第三方 coding agent 应用官方推荐 Gemini Enterprise 或 Google AI Studio API key。
   - headless `agy -p` 面向 direct scripting / CI；消费版不支持把它包进第三方 coding agents/applications，也不支持自动轮换账户。
   https://antigravity.google/docs/faq
   因而“CLI有print参数”不等于“当前可用消费版账号供我们封装调用”。本轮不判定实际账号类型/套餐，不推定 Carbon/Neon 或5小时额度。

## 已停止与可继续路径
- 已完成：只读身份/版本/帮助核查与官方文档归档。
- 未做：模型生成、登录/换号/网络变化、地区修正、付费、安装/更新/配置、应用点击、开发任务、资产上传、任何现有会话接管。
- 真实缺口：当前账户资格未有新证据；现有计划是否允许第三方集成不明；GUI入口去向未经操作核实。
- 受支持路径：用户自行在官方 app/CLI 内核实资格；有误走官方支持/真实账户资料纠正，而非换网络/账号绕过。若以后明确需要第三方 agent 集成，应另行核实官方 Enterprise/AI Studio API 授权及费用后才讨论实现，本轮不创建key/项目、不花钱、不测试。单纯再运行帮助无助于证明模型可用。

## 证据与范围
`mac_metadata_raw.txt`、`agy_help_version_raw.txt`、`COMMANDS.md`、`prior_*`、`official_*.html`、`official_fetch_log.txt`、`SHA256SUMS.txt`。
检索工具未提供 SearchPlugins/GetMcpServerStatus；已动态发现确认缺失，未声称连接器市场绝无相关插件。无 connector 不阻碍本次明确授权的本机官方 help/version 调查。没有读凭据、内部接口或使用浏览器，也未打断006/市场/现有Gemini任务。主TASK/BRIEF/ROLE未改。
