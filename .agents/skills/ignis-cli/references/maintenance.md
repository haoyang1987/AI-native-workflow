## Install

Use this section when installation or upgrade is within the authorized task and needed for execution. Install globally:

```bash
npm install -g ignis-agent-cli@latest
```

Use this exact npm package name:
- `ignis-agent-cli`
- command name after install: `ignis`

Check that the command is available:

```bash
ignis --help
```

Upgrade later:

```bash
ignis update --channel latest
```

Check authentication with the non-secret status from `ignis whoami` or `ignis doctor` when it matters to execution. Do not read or print raw CLI configuration, tokens, private keys, or temporary configuration links. If login is missing or points to the wrong environment, have the user complete the CLI's secure login flow directly; `ignis login --help` describes the installed version's flow. Do not request credentials in the conversation or place them in commands, files, or Git.

Windows note:
- Windows support is not yet formally verified
- Windows setup must be completed by the user through the CLI's supported login flow; do not handle credential-bearing config JSON on their behalf
- after that, run `ignis --help` and a simple command like `ignis skills` to confirm the environment works

Command and parameter source of truth:
- use `ignis --help` for commands, `ignis <command> --help` for arguments, and `ignis imagine --models` for the current model catalog
- if this guide conflicts with `--help`, follow `--help`
- the model catalog is not a complete material-input contract; do not infer every accepted media type from it

## 完整命令面

以下命令都存在但本指南前面没展开过。`ignis --help` 是权威，这里只是让你知道它们存在。

会话：
- `ignis sessions list --limit 20` / `ignis sessions show <session-id>` —— 列会话、看单个会话
- `ignis cancel <turn-id>` —— 取消正在跑的 turn

任务：
- `ignis task list` —— 列出当前**正在跑**的 turn 和 imagine 任务。不知道自己手上有什么在跑的时候先用这个
- `ignis task debug <gwr_id>` —— 只支持 gateway 任务，排障用

生成与资产：
- `ignis models show <model>` —— 看单个模型的详细契约（比 `imagine --models` 的表格更细）
- `ignis imagine --tail-file <file_id>` —— 尾帧参考（只接受已有 file_id，不会上传本地文件）
- `ignis imagine --batch req.json --jsonl --output out.jsonl` —— 批量生成边完成边流式落盘，一行一个完成项

技能：
- `ignis skills show <name>` —— 打印某个平台技能的完整 SKILL.md 正文

环境自检：
- `ignis whoami` —— 当前认到的身份
- `ignis limits` —— 当前配额 / 并发上限
- `ignis doctor` —— 环境体检，配置或连接出问题时先跑它
- `ignis docs` —— 拉取本指南的最新版本

所有命令通用的运行时参数：
- `--base-url <url>` / `--token <token>` —— 单次覆盖本地配置，不写回 `~/.ignis/config.json`
- `--json` —— 原始响应体，字段冻结，适合脚本消费
- `--json-envelope` —— 包一层 `{ok, command, data}`，适合需要统一错误处理的调用方。与 `--json` 互斥

`ignis ask` 还有几个前面没提的：
- `--prompt-file <path>` —— 从文件读 prompt。长提示词走这个，不要塞进命令行
- `--canvas <id>` —— 在已有画布下开新会话（只在不传 `--session` 时生效）
- `--agent <name>` —— 指定 agent
- `--wait-ms` / `--timeout-ms` —— 见上面的超时说明
