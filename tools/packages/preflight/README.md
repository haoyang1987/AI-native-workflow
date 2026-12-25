# 按任务离线预检

在仓库根目录运行 `python tools/packages/preflight/preflight-check --profile aggregate`。命令输出一份 JSON，`ok` 为真时退出码为 0。无需先安装完整 Mac 工具集。通常让 [factoryctl](../factoryctl/README.md) 按契约自动选取范围，`plan` 会补查仓库内的编译依赖和规格。

| `--profile` | 只检查本次需要的能力 |
| --- | --- |
| `aggregate` | 纯 JSON 汇总只查 Python SQLite 的 JSON 遍历能力。 |
| `probe` | 汇总包含 MP4 时加查本机固定路径的 ffprobe 及其校验值，不启动硬编。 |
| `playable` | Node 22 以上。队列入口另核实浏览器、esbuild 与锁文件版本和默认规格。 |
| `matrix` | 加查 Swift、Pillow、媒体路径和校验值、硬编、Mac 进程时钟与本地端口。仅声明相应外调时增加 `--agy` 或 `--ignis` 检查。 |
| `full` | 独立运维巡检。省略范围时采用此项，不作为单项任务的统一准入条件。 |

默认离线。只有全量运维检查显式给出 `--online` 才会查询 Ignis 实时限额。仅在本次查询已获授权时使用。`measure.py` 也默认只运行离线测试。媒体完整巡检与安装程序针对 Mac。受理条件、实际成本和外调授权分别核实，预检通过不授予外调权限。
