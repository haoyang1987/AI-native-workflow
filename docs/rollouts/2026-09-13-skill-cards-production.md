# Skill 分类卡片：暂存记录，已由合并版本上线

更新：2026-09-13 17:30 已随结论卡合并版 `1.1.22+personal-compat.8-prompt.1` 上线。以下保留此前 compat.7 暂存和等待记录，**不要再执行此处的旧切换脚本**。当前结果与恢复依据见 [合并上线记录](2026-09-13-conclusion-cards-production.md)。

2026-09-13，用户明确要求“Skill 列表改成按类型分组的卡片的这个需求，更新上线吧”。本次已完成合入、构建、验证、备份和正式目录暂存；**尚未切换生产**。

## 可交付功能

项目 → 项目文档 → 技能：按市场与研究、数据与分析、素材与创意、设计与文档、开发与部署、工作流与协作、其他工具分组；类型筛选带数量，卡片显示名称和描述，点击打开完整目录描述与元数据详情。

沿用之前已审阅的三文件补丁。保留搜索、手动刷新、桌面/20X 环境和项目范围选择；只读目录，不执行 Skill，不修改 Skill 文件、权限或任务路由。详情不是 SKILL.md 全文阅读器，目录启用标记不等于已验证可运行。

实际路径：`ProjectReadmeView.tsx` 的 `skills` 页签 → `SkillCatalog.tsx` → 原 `GET /api/projects/:id/skill-catalog` → 本地按类型筛选/卡片展示 → 原生 dialog。没有新增数据写入接口。

## 当前基线与候选

- 现场核验生产为 `1.1.22+personal-compat.6-prompt.1`，不是旧 compat.5；包含已上线 AI-19 精简及按钮反馈修复。
- 新候选为 `1.1.22+personal-compat.7-prompt.1`。完整原补丁链加 `skill-catalog-cards.patch`，固定上游提交 `bd264e7ff3402785f1e8b0bb789106358352707b`，无冲突应用。
- 198 个运行文件校验通过；运行差异仅网页构建文件与补丁锁，后台全部文件哈希与当前生产一致。保留原源码未提交改动，未推送 GitHub，未改项目记忆或原生账号。

## 本轮验证

- TypeScript / Vite 正式构建通过。
- 4 项现有 SkillCatalog 组件检查通过；10 项包完整性/固定版本检查及 4 项 AI-19 评论投影检查通过，共 18 项，0 失败、0 跳过。
- Chrome 使用新完整运行包与独立模拟 API，通过“项目文档 → 技能”看到 15 张示例卡片、七类分组。素材筛选显示 3/15；点击 ignis-cli 打开详情，名称、完整描述、环境、目录状态和路径均显示；Esc 关闭且焦点回到原卡片。已检查真实截图的卡片布局和弹窗，没有拿截图或模拟数据冒充生产实际 Skill 清单。
- 沿用早期预览已验证的搜索与环境切换，不重复扩大全矩阵。未做真实业务派发、Skill 执行或账号操作。

## 唯一阻塞与续接

15:25 本轮准备时，生产仍有 1 个执行租约和 1 个活跃 Worker。其任务为 AI-20（`9cfe81e9-6c5e-46f9-ae2c-2a9b48b04a1f`），阶段 `running`，平台等待类型为 `item/fileChange/requestApproval`。仅读取调度占用和等待类型，没有读取其业务记忆、代替用户批准、暂停、取消或重新派发该任务。

重启会使当前 Worker 连接和等待中的平台审批失效，因此未执行 stop / activate / start。用户的卡片上线授权已经明确，缺少的不是重复批准本需求，而是当前执行任务尚未结束。用户先在 AI-20 处理文件修改确认；待其自然释放执行通道后再继续受控切换。没有新增定时任务、自动切换程序或后台轮询。

续接目录：`output/20260913-skill-cards-production/`。`preparation.json` 已存在，`production.json` 不存在即不能称上线成功。继续前先核对当前基线、配置/软件哈希、Codex 进程和执行占用；若均符合本次记录且无活跃执行，可按 `switch.mjs stop` → `activate` → `start` 操作。不要重跑 prepare，也不要清理租约来制造空闲。若基线、Codex PID 或源文件变化，重新核对并准备新切换记录，不绕过门禁。

- 暂存运行目录：`/Users/zhaohaoyang/.local/share/ai-codex-taskboard/releases/1.1.22-personal-compat.7-prompt.1`
- 暂存维护源码：`/Users/zhaohaoyang/.local/share/ai-codex-taskboard/prepared/skill-cards-20260913`
- 私有备份：`/Users/zhaohaoyang/.local/state/ai-codex-taskboard/backups/skill-cards-2026-09-13T07-25-56-629Z`
- 新清单 SHA-256：`dcc6b00b7ce83766e31afd965f9a704c0254cc348a998bfe43b37543b74f1881`
- UI 补丁 SHA-256：`f74461f4da58f55d081c79cee2a56e80aca6a0eba5e83681923c594d5f21e31b`
- 运行包 SHA-256：`c254f092b4d388d2eaf8ced018cf89ae88579384e7603e324731fd1537149992`
- 维护源码包 SHA-256：`4771d26bf670405f602525ef9b037c225d79cb85e017097ae0e2d371bb883de3`

当前生产未改，无需回滚。将来上线后的恢复应保留当前数据库及新增任务，以前后哈希定点恢复本次六个维护文件与旧运行指向，不全量覆盖后续工作，不恢复旧数据库抹掉新记录。备份仅留本机，不含原生账号登录文件。
