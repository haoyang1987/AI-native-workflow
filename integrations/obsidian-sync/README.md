# Obsidian 只读投影

`obsidian-sync.mjs` 是离线、单向的 Taskboard 记录投影工具。它不读取原生 Codex 记忆、`state.json`、凭据或附件内容；不会写入 Taskboard 或真实 Obsidian vault。

```sh
node integrations/obsidian-sync/obsidian-sync.mjs capture \
  --output output/obsidian-snapshot-YYYYMMDD \
  --memory-map '{"ai-workbench":["/verified/main"],"k1":["/verified/k1-worktree"]}'

node integrations/obsidian-sync/obsidian-sync.mjs render \
  --snapshot output/obsidian-snapshot-YYYYMMDD/snapshot.json \
  --output output/obsidian-mirror-YYYYMMDD \
  --vault-prefix '70-AI事项/议题记录'
```

默认只调用 `/Applications/Codex Taskboard.app/Contents/Resources/bin/taskctl` 的读取命令：`project list`、`project readme get`、`issue list/get`、`comment list`、`attachment list`。`--taskctl` 仅用于离线 fixture 测试；生产运行不应改用其他二进制。

输出目录和快照均须在启动时的当前工作区内，路径组件不得经过 symlink；已有 `snapshot.json`、`索引.md` 或同名议题页会被拒绝，以免旧结果被伪装成全量刷新。采集可保留部分成果并以 `partial` 退出；可重试到新输出目录。

`--memory-map` 是 JSON 字面量，不接受配置文件路径。键为 Taskboard `projectId`，值为经人工核验的工作区绝对路径数组。工具只在议题含有完整五项绑定、议题项目与采集项目一致，且绑定 `workspacePath` 的 `realpath` 与该项目白名单之一相等时读取对应 `runs/issue-memory/<projectId>/<issue UUID>/memory.md`；目录链中出现 symlink、无绑定、白名单不匹配或文件缺失都会显示缺口。它从不读取 `state.json` 或其他文件。

`--vault-prefix` 只用于生成 Obsidian vault 根目录可解析的内部 Wikilink；它不创建或写入 vault。
