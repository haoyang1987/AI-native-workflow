# 个人工作台镜像发布

只写已约定的 AI 专项首页、复盘、历史目录与议题/规则镜像。Taskboard 和项目文件只读。

## 每次刷新

1. 按 `integrations/obsidian-sync/README.md` 采集到本工作区 `output/` 下新的批次目录。使用已登记工作区白名单，不读取 native Codex 记忆或认证文件。`source.status=partial` 时先说明缺口，不覆盖上一次完整镜像。
2. 将 render 输出目录设为新批次的 `vault/70-AI事项/议题记录`，`--vault-prefix` 使用 `70-AI事项/议题记录`。
3. `node integrations/obsidian-publish/stage-rules.mjs output/<批次>/vault output/<批次>/capture/snapshot.json` 生成规则和项目README镜像。白名单为 `integrations/obsidian-publish/workspaces.json`；项目新增/迁移时先核对再调整，不能把旧映射当作当前归属。capture的 `--memory-map` 参数同样使用该文件的JSON内容。
4. 只审阅本次生成内容与相对上次的变化。若需要周报，按 `docs/taskboard-delivery.md` 用 `apply_patch` 在暂存树中新增或更新本周复盘，以及精简首页；不改历史事实或补造业务结果。
5. `node integrations/obsidian-publish/publish.mjs --source output/<批次>/vault` 预览数量。首次改动现有首页，需要 `--reviewed <JSON文件>` 提供用户授权后已读取的原文件SHA-256；不对未知文件自动生成授权哈希。
6. 经授权后加 `--apply` 发布。脚本内部使用 `apply_patch`，对已登记镜像校验上次内容哈希；发现用户改动、移除、路径碰撞或symlink则停止，不覆盖。维护清单位于 `output/obsidian-publish-state/manifest.json`。
7. 用 `obsidian vault=个人工作台` 核验页面、链接和阅读视图。跨设备iCloud同步另行验证，不把本机成功当作远端到达。

脚本不删除旧页、不回写看板、不推送Git、不自动发公司汇报，也不启动模型或业务任务。未由此工具接管的文件默认拒绝覆盖；需要整理时保留原文归档后再明确审阅。批次目录是本机证据，不代表GitHub已同步。
