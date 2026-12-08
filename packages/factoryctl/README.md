# factoryctl

Grok Bot 保存幂等键，使用短命令提交工作与取回 Staging 路径。安装入口时，从仓库根目录执行：

```sh
python3 -m pip install --target ~/.local/share/ainw-factory/python-libs -r packages/factoryctl/requirements.txt
python3 packages/preflight/install.py
mkdir -p ~/.local/share/ainw-factory/bin
xcrun swiftc -O packages/factoryctl/owner-presence.swift -o ~/.local/share/ainw-factory/bin/owner-presence
chmod 700 ~/.local/share/ainw-factory/bin/owner-presence
ln -s "$PWD/packages/factoryctl/factoryctl" ~/.local/bin/factoryctl
```

三类任务的 JSON 契约在 [task_contract.schema.json](task_contract.schema.json)。例子：

```json
{"kind":"playable","inputs":{"variant":"ember"}}
```

```sh
factoryctl submit --contract task.json --key playable-ember-v1
factoryctl status JOB_ID
factoryctl artifacts JOB_ID
factoryctl cancel JOB_ID
```

SQLite WAL 默认保存在 `~/.local/share/ainw-factory/factoryctl.sqlite`，工作目录是同级的 `jobs/JOB_ID/`。测试可以用 `FACTORYCTL_DB` 指向独占目录里的新数据库。任务提交先校验 JSON Schema 与本机预检，再用一个事务保存契约、唯一键并启动独立调度进程。相同键与相同规范化 JSON 会返回原任务。同键异参会报错。首次准入失败也会持久记录。修复后使用新键提交。

相同机器工具指纹在 400 ms 内共享一次刚完成的本机预检。工具路径、inode、大小、权限、内容变更时间和校验清单参与指纹，变化后重新探测。每次新探测都会计算两个媒体二进制的 SHA-256 并实际硬编三个数据包。返回 `shared_age_ms` 的预检收据记录了复用时龄。CLI 使用 <1 秒的本机准入截止时间；独立在线检查另包含实时 Ignis 限额查询。

最多四个进程组运行，各自持有独立工作目录。取消信号只发给该工作组，调度器用 PID 与内核进程出生时间区分所有者，必要时强制收尾。生产日志留在 `pipeline.log`，临时数据放 `work/` 和 `tmp/`，交付留在 `staging/`。调度器退出时，后续提交或状态查询可重新唤起它。已认领工人意外丢失会进入 `failed_verify`，保留证据供检查；有外部副作用的任务未经确认不得重放。

流水线固定使用 `pipelines/run.py --contract PATH --job-dir DIR`。在还可安全重试的瞬时错误上，退出码 75 会释放车道，持久记录 30 秒和 60 秒两轮退避。其他非零退出进入 `failed_verify`。运行超过一小时的任务由看门狗中止。脚本可调用 `control.stage` 更新验证或审美阶段。

人工在本机终端打开 Staging 画廊、检查成片后运行：

```sh
factoryctl issue-token JOB_ID
factoryctl approve JOB_ID --token - --staging-only
```

签发时需要在本机交互终端键入完整批次 ID，再由 macOS LocalAuthentication 要求设备主人认证。设备不支持认证、用户取消或超时均会拒绝签发。独立测试库允许显式传入 `--simulate`；生产库、其硬链接或同目录的其他数据库会拒绝测试模式。单次 Token 有效期十分钟，重新签发会撤销旧 Token。审批也接受显式的 `--token TOKEN`；使用 `-` 可在终端隐藏输入，避免令牌出现在命令历史。签发与审批都会核对封包清单、gallery/detail 的 SHA-256，以及媒体索引文件和成片的大小、mtime。每次批准只更新本机 Staging 状态。

回归测试包括真实回包丢失，以及在隔离数据库和测试工人上演练并发、取消、退避、篡改画廊和一次性审批。以下命令只会为真实的本机聚合任务创建 Staging，审批演练始终在临时库执行：

```sh
python3 packages/factoryctl/gateway_drill.py --out ~/.local/share/ainw-factory/phase2-evidence/control/gateway.json
python3 packages/factoryctl/drill.py --backoff --out ~/.local/share/ainw-factory/phase2-evidence/control/drill.json
```


### 矩阵输入

`matrix.inputs.creative` 可指向创意节点本地收据；缺省时在作业中调用节点。默认从三个原生玩法剧本取四个开场片段。`matrix.inputs.hooks` 接受四槽 JSON 文件的绝对路径，各项含 `id`（H1 至 H4）、`path`、`source`，空槽由本地补足。与该字段互斥的 `matrix.inputs.ignis="4x4s-draft-once"` 将触发付费生成；只在已获相应费用授权时采用。任务按单条 4 秒、最多 4 条写入持久收据再发送，未知的提交结果交人工核对。升级模型只作只读契约探测。返回未披露费用时保存 null。

[实测报告](../../docs/benchmarks/2026-12-08-phase2-verification.md)
