# 能力验收快照

验收日期：2026-09-03。

## 已验证可运行

- AdClaw CLI `0.3.17`：登录状态有效；账号已发布 Skill 14 个；本机受管当前 Skill 14 个。
- 14 个 AdClaw Skill 的 `SKILL.md` 名称与目录一致，Codex/Claude 受管链接均指向 AdClaw 当前版本目录。
- Ignis CLI `0.12.3`：`whoami`、`doctor`、`skills` 均成功；当前可发现 34 个平台 Skill。
- DataLens CLI `1.0.10`：按官方 Skill 安装，`auth whoami` 成功；仅配置 CLI，Codex MCP 配置未改动。
- GitHub：目标私有仓库管理权限与认证推送链路已验证。
- Codex Taskboard `1.1.20`：源码固定到 release commit `5b43434d7ab7430dcc15751e832239c0d307c134`；依赖安装、类型检查、构建和测试通过（371 通过、1 跳过、0 失败）。公证的 universal macOS App 已安装到 `/Applications/Codex Taskboard.app`，Developer ID 签名与 Apple 公证验收通过；只使用本机环回服务，未配置云端或局域网入口。
- `taskctl` 与 `manage-taskboard` Skill：已安装；命令入口现指向桌面 App 内置包装器。Taskboard 已按通用工作流、K1、K2、neo 四个项目层上下文整理，各项目 README 保存默认 Codex 绑定及对应分支/worktree 路由；AI-7 已验证“未绑定 todo → 读取项目 README → 自动认领 → 派发到既有任务”，且没有新建 Codex 会话。源码试用数据库保留为回退副本。

## 已安装但未端到端验证

- Taskboard 议题专属记忆：2026-09-05 本机试用；新议题独立 memory.md/state.json、版本化评论落实记录及 AI 待验收门禁。隔离 API/CLI 双议题测试与实际演示页展示已验证，真实 Codex 执行仍待验收。已有议题、原生 Codex 记忆及签名 App 不改；详见 `docs/taskboard-issue-memory.md`。

- Taskboard 项目串行队列：2026-09-05 修复同项目多议题混入同一执行轮。面板、详情、CLI、会话派发统一入队；独占项目及目标任务，持久化回执，当前议题评论定向修正。队列和服务相关回归 44/44 通过，类型检查和网页构建通过；真实 Codex 双议题端到端仍待验收，不标为已验证可运行。正式 App 未修改；安装、备份和回退见 `docs/taskboard-serial-queue.md`。
- `personal-material-learning-loop`：结构和指令可验证；尚未用 K1/K2/neo 的真实数据完整跑一轮。
- Ignis 素材生成：CLI/账号/Skill 发现已验证；本次未产生计费素材，也未验证下载、人工 QC 与投放承接。
- AdClaw 各业务 Skill：同步、名称和链接已验证；未逐个执行真实业务查询。
- `adclaw-material-push`：已同步，但任何素材推送均未执行。
- Ignis 自我进化：当前只验证了运行、人工反馈和人工更新规则/Skill 的治理路径；自动读取历史、自动改 Skill、自动发布、评估与回滚均未证实。
- DataLens 数据分析：安装和登录已验证；尚未在 K1/K2/neo 中执行真实语义、SQL 或与 AdClaw 的端到端交叉校验。
- Sozai 素材助手：当前账号已只读打开 KOA1/KOA2 独立项目首页，并核对一份实际制作交付表；交接模板已对齐“方向与资产板 + 参考来源 + 秒级分镜（镜号/时间段/描述/要点/参考图）+ 治理回执”。本次未创建 Agent、上传素材、生成或反馈，参考表和历史案例均不代表效果验证。

## 尚未安装或配置

- K1 已映射到 AdClaw `koa`，但每次调用前必须明确 Global、军团包、PC 或其他业务范围。
- K2 尚无独立 AdClaw 项目注册；仅允许对服务确认归属的 K2 素材受控复用 KOA 语义能力，`gamecode=k2` 数据查询保持阻断。
- neo 尚未映射，所有依赖项目身份的 AdClaw 调用保持阻断。
- 自动投放、自动预算变更与自动发布连接：未配置。
- 跨项目经验自动晋升：刻意不安装；只允许人工确认后合并。
- KOA@AdClaw 机器人工作区中的素材生成/修复、经营报告、飞书协作和投放预检 Skill 家族：交接包只提供能力目录，未提供可分发正文或调用授权，因此没有安装。
- Sozai Web 产品的 Codex/CLI 调度能力：当前 Ignis CLI Skill 列表中未发现 Sozai、KOA、热点搜索、竞品融合或创意基因对应 Skill；需要中台提供受管 Skill/CLI 与只读、写入、费用、幂等和审计契约。
- KOA@AdClaw 当前 9 个定时任务：没有迁移、创建、修改或触发；任务与机器人身份、会话及通知路由仍留在原环境。

## AdClaw 交接包审计

- 交接包 `1.0.0` 的 32 个载荷文件哈希全部通过；没有路径穿越、链接或可执行文件，未发现实际凭据模式。
- 机器人端 AdClaw CLI 快照为 `0.3.14`；本机当前为 `0.3.17`，不可混为同一运行环境。
- 交接包列出的 14 个受管 Skill release 与本机当前目录全部一致；交接内 `SKILL.md` 是元数据存根，不替换本机正式受管版本。
- 本机复核：AdClaw 登录有效、已发布 Skill 14 个；Ignis `0.12.3` 健康检查通过，可见平台 Skill 34 个。复核未读取或输出任何身份值、Token 或配置内容。
- 审计与导入边界见 `docs/handoffs/adclaw-2026-09-02-audit.md`。
- v1.0.1 补充包的外部 SHA-256 为 `fe2e97d6e215ee3da1a78bcd8202bd3f8f09c4194aa48067529ed7229dbec62e`；34 个文件齐全，33 个非 manifest 文件哈希全部通过，JSON 全部可解析，未发现链接、可执行文件或凭据模式。

## 受管 AdClaw Skill 清单

1. `adclaw-aggclaw`
2. `adclaw-campaign-naming`
3. `adclaw-funplus-data-query`
4. `adclaw-game-basic-info`
5. `adclaw-gameplay-analysis`
6. `adclaw-material-evolution`
7. `adclaw-material-inventory`
8. `adclaw-material-push`
9. `adclaw-material-understanding`
10. `adclaw-mcp-gateway`
11. `adclaw-metric-fluctuation-analysis`
12. `adclaw-query-pc-data`
13. `adclaw-query-remote-data`
14. `adclaw-sensortower-intelligence`
