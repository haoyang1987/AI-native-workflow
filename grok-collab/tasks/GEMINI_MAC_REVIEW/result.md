# Gemini Mac核验 2026-11-24 Asia/Shanghai

机器1c4e281f-300d-4b31-ae1e-6f044a08cd59，所有本地检查经正规Shell审批。

实测：
- /Applications/Gemini.app，com.google.GeminiMacOS，1.147.6.1557，Google LLC (EQHXZ8M8AV)签名，Gatekeeper accepted / Notarized Developer ID。
- Spotlight加入时间2026-11-24 13:56:33 Asia/Shanghai；不等同下载时间。
- 常见路径与npm全局包未见gemini CLI。
- 另发现 /Users/zhaohaoyang/.local/bin/agy，1.5.15，Google LLC签名；这是Antigravity CLI，不是Gemini桌面App命令。
- `agy models`成功返回Neon、Carbon、Argon、Hydrogen等模型列表，包括gemini-4-neon-high/xhigh/medium/low。
- help支持-p、--model、--output-format json/stream-json、--json-schema、--mode plan/auto/accept-edits、--sandbox、--disable-slash-commands、--print-timeout、--settings（本会话）。
- 没有生成实测：help没给出硬禁全部工具的独立参数；未猜permissions键，未将plan/sandbox误认为硬只读锁。模型目录成功不等于每个模型可生成或额度充足。
- 未读凭据、未切认证、未动GUI/用户配置/Codex。GUI登录状态、额度、账号种类及自动化许可尚未核验。
- 无已安装Gemini连接器；工具表未提供SearchPlugins/GetMcpServerStatus，不能断言市场没有。

原PDF已提取kazike.txt：119-122界面文案顾问；133-137重大方案独立出稿，只给原话必要背景，不给主稿倾向；主持人用事实合并、注明采纳与否；小改不双跑。原方案agy-ask未发现，但底层agy已在。保留Jarvis授权门，不照搬做完直接发布。

下一步：根据官方Antigravity Permissions/Settings核验1.5.15会话级deny-all工具设置及账号自动化许可，再做隔离空目录、固定JSON、45秒超时微测试。现有help支持调用骨架为：
`agy --mode plan --sandbox --disable-slash-commands --model gemini-4-neon-low --output-format json --print-timeout 45s -p '不得使用工具或读取文件。只返回固定JSON。'`
这是未执行骨架，尚缺经官方验证的全工具deny约束，不能当已可安全生产调用。

建议协作：需求/冻结项/验收/必要获准证据→Gemini独立风险/改法/待核实项→Jarvis证据合并。大方案、执行前审计划、结果证据复核、反复阻塞才触发；Codex执行，Gemini不改范围不发布。
建议低风险试跑：虚构3步任务列表，故意缺验收与失败退出，返回JSON风险清单；未执行，未外发公司资料。
终止条件：新登录/付费、403或权限拒绝、额度不足、45秒超时、请求执行工具/越界读文件、无效JSON。不换号或危险模式绕过。

官方来源：
https://support.google.com/gemini/answer/17011627?hl=en
https://antigravity.google/docs/getting-started?tab=cli
https://antigravity.google/docs/cli
https://geminicli.com/docs/get-started/authentication/
https://geminicli.com/docs/cli/cli-reference/
不得把gemini CLI参数套到agy。社区会话bridge未采用，自动化许可说法未当官方定论。
