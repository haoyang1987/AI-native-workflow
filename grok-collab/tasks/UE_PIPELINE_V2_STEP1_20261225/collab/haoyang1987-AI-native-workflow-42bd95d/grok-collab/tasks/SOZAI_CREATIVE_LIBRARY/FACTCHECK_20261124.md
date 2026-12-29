# Sozai vs 创意库 · 初步核实笔记（2026-11-24 Asia/Shanghai）

本目录只存本轮核实源资料与笔记，不写中央 TASK 或规则。未迁移、未改例程/库、未开账户、未生成素材、未发外部消息。

## 已回收材料

- Gemini 指定会话摘录：`gemini-conversation.txt`（标题「素材创意库系统优化评估」，URL https://gemini.google.com/app/c4ed40f67e34d96e）
- 会话内可见 1 问 1 答。评估对象是内网 `http://10.83.30.27:8788/preview/`，不是旧 AdClaw HTML 日报页。
- **该会话未出现 Sozai 名称或链接。** 用户提出「在 sozai 上实现是否更好」是独立判断，不能写成 Gemini 在推荐 Sozai。
- Gemini 结尾三个 Codex 阶段选项：本轮未执行。
- 用户聊天附件截图为私人文件，本执行端未能读取；不以截图推断替代会话摘录。

## Sozai 产品身份

- 公开检索无法确认 FunPlus Sozai 产品页（对 `sozai-koa1.funplus-marketing.ai` / `sozai-koa2.funplus-marketing.ai` 的 WebFetch 返回 500；公开搜索命中的是无关同名 3D/图库产品，已忽略、未评估）。
- 现有内部文件可指向唯一候选：`/workspace/gh/AI-native-workflow/docs/sozai-integration.md` 与 `docs/capability-inventory.md`（验收日期 2026-09-03）。产品名「Sozai 素材助手 for KOA」，页面自称 IGNIS Performance Engine；飞书源文档 `https://funplus.feishu.cn/wiki/LTAIwTiBhiSZVikDTlDcw1RDnyg`；入口 K1=`sozai-koa1.funplus-marketing.ai`，K2=`sozai-koa2.funplus-marketing.ai`。本轮未重新登录核验。
- 本执行端目录中 GetMcpServerStatus / SearchPlugins 工具不可用。已见 MCP 命名空间为 Google Sheets、Cloudflare、GitHub、Origin、X，无 Sozai 连接器。未使用该服务。

## 现库独立核验（v8.3.2 SQLite / 2026-11-23 17:41 部署记录）

对账对象：`K2_REF_LIBRARY/LIBAPP_S1/out/data/library.sqlite` sha256=`a1863dd3318b7f1c87d75cfd0b34fe9dcd317365ac5b9bf428bd4d91251bf44a`；目录接口记录方向 64、视频 207、日报 40、研究 4，共 315，导出索引 186。

已独立核对、与 Gemini 数字一致的部分：视频项目配比「新孵化项目」192 /「K2 新包装方向」15；优先级 P0=61、P1=53、P2=93；证据级 A=72、B=132、C=3；YouTube 197（含搜索页 4）、B 站 4、其他页 6；剪法字段非空仅 8 条（W6 84–86）；原缩略图 0；导出缺口 21（W6 87–93）。

新版 8788 前端 `library.js` 仅展示「已进入原导出索引 / 缺此卡」，未见旧 HTML 的已选/高优先级/已排除标记与 JSON/CSV 导出按钮。内网 IP 直开禁用第三方内嵌；封面为 10 张「主题插画」。服务为用户级 systemd，Linger=no。模块二「素材测试追踪」在 v8 即声明本版不加，8788 库中无投放读数字段。

8788 仍为 v8.3.2（日报 40）。本地 v8.3.3（日报 48）2026-11-24 已生成，AdClaw 官方入口与 8788 均未更新。

## SLG 灵感日报（现有链路，应保留）

例程仍在试跑：固定源清单 + 筛选规则，每天 6–8 条灵感（至少 3 条可看视频原型），「能怎么用」、去重后入库；周一另出周报。不因入库自动批准制作。2026-11-24 日报已出，库发布受阻。这是按源清单定时采集，不是 Sozai Agent 式「按给定需求方向持续自动收集」。

## Sozai 能力（仅 2026-09-03 只读核验 + 产品文档，非本轮实测）

页面可见：首页、Agents、素材库、创意发现、资产包维护、调度入口。文档主链路：社媒热梗或竞品融合搜索 → 创意源 → 创意方案 → 成片 → 编辑/反馈 → 人工确认创意基因。当时未创建 Agent、未上传、未生成、未反馈。「一轮约 20 条」「通常需数分钟」为产品说明，未重新计时。无 Ignis CLI/MCP 调度。K1/K2 项目入口隔离有文档，不等于已测团队细粒度隔离、定时按方向自动化、或可承接本库现有源与导出格式。
