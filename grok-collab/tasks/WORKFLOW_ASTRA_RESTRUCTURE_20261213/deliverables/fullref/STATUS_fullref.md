# STATUS · WORKFLOW_ASTRA_RESTRUCTURE_20261213 · 全文复核版

**PASS · 2026-12-13**　已对照浩洋指定的诊断并重构全文第 1–15 节，修订 HTML 及同内容 Markdown。PASS 只覆盖本轮评审交付与校验。所有方案仍待后续决定，未实施改造。

- 评审阶段为 `restructure_review`，本次复核运行阶段为 `restructure_fullref`。
- 公司 PC 会话为 `01a26f67-5f57-7050-89ab-e5d706a2cef1`。`logs/codex_restructure_fullref_try.log` 会话头核对为 `gpt-6.3-astra / ultra`。
- 本轮未改仓库、未推送。未删除或改写 GitHub 内容，未改现行规则、main 或任何分支，未执行 force push。未操作 Grok daemon、既有业务任务目录、定时例程、Bot 或个人项目。未打印凭据。

## 对照来源与修订原因

本轮结构参考为《AI 工作系统深度体检与 100× 提效重构报告》V1.0 全文，文件为 `materials/REFERENCE_20261213_诊断并重构_AI工作系统_全文.md`，共 1,295 行。SHA256 为 `3da4ff2fd14d9603d7a47808cfc3fd4290473c152b85960b6340b41be4c4481c`。

上一版依据的是 `materials/REFERENCE_20261213_深度体检_规则架构.md` 节选，主要讲规则放置和角色交接，未充分反映能力分工、结果复用和商业验证。本版已换用全文行号，报告第 06 节列明采纳、调整与不沿用的部分。

1. **重排目标结构**　依全文 §5.1、§6.1–6.2 和第七节，明确用户全局、仓库与项目、专业、任务四层规则。区分 L0 脚本、L1 Skills、L2 工作流、L3 Agent、L4 人类，按需组合。补足任务分流、独立核验、人工决定、结果和成本、失败复盘与学习候选的关系。
2. **补两项限能规则**　对照 `docs/operations.md` 第 5、25–34 行、`docs/task-contract.md` 第 55–58 行和共享素材学习技能第 12、27–31 行，新增默认同步三个项目和要求每单走完业务周期的冲突。建议按授权范围交接版本、按获准阶段验收。合计 17 项，改写 12、删除 2、归档 1、保留 2。
3. **补执行与业务示例**　依全文 §5.2–5.9、第八至十五节，区分纯查询和恢复，按任务选择依赖，按输入内容与版本复用证据。扩展从创意规格、试玩及视频、实验、实际投放到同源成熟队列和下一轮决策的示例。以同等质量的可比样本衡量效率，未把历史观测、100× 目标、费用或工时情景当成本轮实测。
4. **保留现行协作与退役结论**　Jarvis 总控，独立 owner 跟进跨天多阶段跨岗课题，Gemini 创意与审美，Codex 工程与验证，公司 PC 主力、Mac 热备，完成靠通知。未沿用原文 §5.4 的旧看板唯一派发权或 §5.8 的固定型号分档。建议先解除依赖，再从活动树移出 20 个集成文件和 9 份专属文档。现有任务卡、通用工具及历史证据保留。独立私有仓 `AI-codex-taskboard` 未访问远端，建议另核后优先只读归档。

## 其他核对材料

- 本次回读上一版 HTML、Markdown、STATUS 和 EXIT，核对上次交付哈希。沿用上轮已核对的 `materials/AGENTS.md`、`PLAYABLE_DEMO_WORKFLOW.md`、`START.md`、`CHANGELOG.md` 与 `materials/05_目前工作流_规则现行文本/` 下盒子规则、协作资料和 main 只读副本的证据。四对同名规则拷贝逐一一致。
- Taskboard 范围沿用 `materials/taskboard_inventory/` 的定位说明、5 份流程文档和 4 份项目绑定，及上轮对 README、专属目录、执行器和同步工具的依赖核对。本轮复查 `D:\orca\AI-native-workflow` 的本地 main 为 `b5015be44d693f981dae133d677fcdf3520fcba0`。
- 按全文引用定向查看本地工作台操作说明、任务契约、共享素材学习技能正文、factoryctl 查询与预检、授权规格、生成回执、github-sync 和视频矩阵代码。仅做静态阅读，未执行可能唤醒调度或更新 Git 引用的状态命令。核对 `run_codex_fullref.ps1` 的结果读取段，本轮独立重算报告哈希。

## 交付与校验

- HTML 路径为 `C:\Users\Administrator\workflow_astra_restructure_20261213\deliverables\workflow_astra_restructure_20261213.html`。
- HTML SHA256 为 `480d55b9865536bda642e26f5ccd1f2d9df5e820fefc8d61dd48a98dc4c880f2`。
- Markdown 路径为 `deliverables/workflow_astra_restructure_20261213.md`。
- Markdown SHA256 为 `10c7a11d41ba211005bea539fca53b4e46c2501b1ef55c75db73b45fe4a364ab`。
- 两份报告 UTF-8 回读通过，逐段核对正文与表格无缺失，HTML 清单及 Markdown 所列 29 个路径与本地 Git 跟踪清单匹配。
- 浏览器校验 6 章、13 张表、17 条处置和 29 个候选。8 种宽度覆盖 320 至 1440 像素，未见横向溢出或脚本异常。目录、四类筛选和清单展开收起均通过。
- 本版预览位于 `evidence/fullref_desktop.png`、`fullref_design.png`、`fullref_mobile.png`、`fullref_flow_mobile.png`、`fullref_audit.png`。上轮 `evidence/html_check_46baqF/` 的清理曾被自动审批拒绝，本次复用该隔离预览目录并关闭浏览器，未重试删除。
