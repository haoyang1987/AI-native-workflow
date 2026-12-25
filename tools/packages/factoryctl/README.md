# factoryctl

Jarvis 协调跨机与优先级。任务 owner 用 `factoryctl` 处理任务内的本地作业，保存任务键、输入版本和回执。完成由现有 runner 通知。查状态只用于排障或交接。

### 公司 PC 上的本地汇总

在仓库根目录运行。Python 需能导入 [requirements.txt](requirements.txt) 中的依赖。以下命令适用于 Windows，也适用于 Mac。把 `task.json` 写成 `{"kind":"aggregate","inputs":{"files":["D:/project/sample.json"]}}`，换成已获授权的本机绝对路径。

```sh
python tools/packages/factoryctl/factoryctl plan --contract task.json
python tools/packages/factoryctl/factoryctl local --contract task.json --out new-output
```

`plan` 只读输入，计算执行标识和离线依赖检查，返回 `scope_sha256` 和调用数量上限。它不签发或校验外调授权。`local` 只支持本地汇总，创建全新的输出目录，保存 `aggregate.json`、独立 SQLite 复核结果 `shadow.json` 和含版本、耗时、输出摘要的 `execution.json`。只有复核通过且执行标识未变才写成功回执。两条命令都不创建作业库、不起调度、不调用模型。

### POSIX 队列入口

调度依赖 POSIX 进程组。媒体硬编、Vision 和人工签发依赖 Mac。需要安装 Mac 入口时，在仓库根目录执行以下命令。

```sh
python3 -m pip install --target ~/.local/share/ainw-factory/python-libs -r tools/packages/factoryctl/requirements.txt
python3 tools/packages/preflight/install.py
mkdir -p ~/.local/share/ainw-factory/bin
xcrun swiftc -O tools/packages/factoryctl/owner-presence.swift -o ~/.local/share/ainw-factory/bin/owner-presence
chmod 700 ~/.local/share/ainw-factory/bin/owner-presence
ln -s "$PWD/tools/packages/factoryctl/factoryctl" ~/.local/bin/factoryctl
```

三类任务的 JSON 契约见 [task_contract.schema.json](task_contract.schema.json)。以下为本地试玩示例。

```json
{"kind":"playable","inputs":{"variant":"ember"}}
```

```sh
factoryctl submit --contract task.json --key playable-ember-v1
factoryctl status JOB_ID
factoryctl artifacts JOB_ID
factoryctl recover JOB_ID
factoryctl cancel JOB_ID
```

SQLite WAL 默认保存在 `~/.local/share/ainw-factory/factoryctl.sqlite`，工作目录是同级的 `jobs/JOB_ID/`。测试用 `FACTORYCTL_DB` 指向独占目录的新数据库。以上是可选命令，按需要分别使用。`status` 和 `artifacts` 仅以只读方式打开已有库，不建库、不建表、不恢复。显式执行 `recover JOB_ID` 前先核实原进程与在途外调。它在需要时唤醒**整个本地队列**的调度器，不会重放终态作业。`cancel` 只针对指定作业。

`submit` 校验契约与本机依赖，事务保存任务键与执行标识。同键且规范化契约、实际输入内容（含四槽清单引用的片段）、相关代码、规格和工具指纹均一致，返回原任务，不重启调度。同键对应的内容变化会拒绝复用，工人开工和验收前也会复核。新探测失败会记录为 `failed_preflight`，先修复依赖，再为新执行使用新键。升级前先让旧工人和在途作业自然结束。旧版仅以 JSON 计算的标识仍可按 ID 查证，不自动迁移或重跑。

相同任务类型、工具指纹在 400 ms 内可共享一次本机预检。指纹包括 Python、SQLite 版本及所需可执行文件的路径、inode、大小、权限和变更时间。预检收据记录复用时龄 `shared_age_ms`。准入探测的 1 秒上限不含读取输入和计算执行标识。详见[预检范围](../preflight/README.md)。

最多四个进程组运行，各自持有独立工作目录。取消信号只发给该工作组，调度器用 PID 与内核进程出生时间区分所有者，必要时强制收尾。生产日志留在 `pipeline.log`，临时数据放 `work/` 和 `tmp/`，交付留在 `staging/`。已认领工人意外丢失会进入 `failed_verify`，保留证据供检查。

流水线固定使用 `pipelines/run.py --contract PATH --job-dir DIR`。仅纯本地作业的瞬时错误退出码 75 可自动退避 30 秒和 60 秒。其他非零退出进入 `failed_verify`。运行超过一小时的任务由看门狗中止。脚本可调用 `control.stage` 更新验证或审美阶段。

人工在本机终端打开 Staging 画廊、检查成片后运行以下命令。

```sh
factoryctl issue-token JOB_ID
factoryctl approve JOB_ID --token - --staging-only
```

签发时需要在本机交互终端键入完整批次 ID，再由 macOS LocalAuthentication 要求设备主人认证。设备不支持认证、用户取消或超时均会拒绝签发。独立测试库允许显式传入 `--simulate`；生产库、其硬链接或同目录的其他数据库会拒绝测试模式。单次 Token 有效期十分钟，重新签发会撤销旧 Token。审批也接受显式的 `--token TOKEN`；使用 `-` 可在终端隐藏输入，避免令牌出现在命令历史。签发与审批都会核对封包清单、gallery/detail 的 SHA-256，以及媒体索引文件与成片的 SHA-256，并核对大小和 mtime。每次批准只更新本机 Staging 状态。

### 测试

从 `tools/packages/factoryctl` 运行 `python -B -X utf8 -m unittest test_execution`。使用合成输入与临时库，不启动生产调度器。另有 Mac 端断线和审批演练，以下命令需从仓库根运行。`gateway_drill.py` 会实际创建本机汇总和暂存，`drill.py` 在临时库使用测试工人。

```sh
python3 tools/packages/factoryctl/gateway_drill.py --out ~/.local/share/ainw-factory/phase2-evidence/control/gateway.json
python3 tools/packages/factoryctl/drill.py --backoff --out ~/.local/share/ainw-factory/phase2-evidence/control/drill.json
```


### 矩阵输入

`{"kind":"matrix","inputs":{}}` 默认本地全矩阵，保留 12 个母版、48 个分发件与每件六项硬检查。没有审美外调时明确标记跳过并交人审。`inputs.creative` 可给出创意本地回执。四槽 `inputs.hooks` 清单和每个片段使用绝对路径，各项含 `id`（H1 至 H4）、`path`、`source`，空槽用本地素材。预览和选择性生产见 [workflow-tools](../workflow-tools/README.md)。

### 已授权外调

只有矩阵可显式声明 `project`、`business_scope` 和 `actions`。先用 `plan` 取得本次动作与输入绑定的 `identity.scope_sha256`。在已有授权覆盖时按来源编号引用该记录，不再重复请求批准。契约中的 `authorization` 只放非敏感的来源编号，禁止放令牌、签名链接或登录信息。

| 动作 | 限定 |
| --- | --- |
| `creative` | 需明确 `goal`，与已有创意回执互斥，最多 1 次调用。 |
| `aesthetic` | 6 组画面，每组至多初审一次和定向修订两次。 |
| `ignis` | 另需 `inputs.ignis="4x4s-draft-once"`，与本地开场清单互斥，最多 4 条各 4 秒草稿。 |

外调仅绑定 POSIX 系统账户实际主目录下的 `.local/share/ainw-factory/factoryctl.sqlite`。指定其他测试库、同目录第二个库或替换 `HOME` 均无法另开外调账本。受信审批通道保管该固定目录的 `authorizations/<来源编号>.json`。工具不签发记录。文件和所在目录归当前账户所有，不允许组或其他用户写入。

同一份授权记录包含 `source`、`project`、`business_scope`、`scope_sha256`、按字母排序的 `actions`、三字母大写 `currency`、整数 `budget_minor` 和按动作名列出的整数 `max_unit_minor`。所有金额以该币种最小单位计。单次上限乘以数量上限后合计不得超过总额。

同一记录内的 `pricing` 按动作名列出供应方计价依据。每项含非敏感来源编号 `reference`、准确的 `model`、`unit`、`currency`、整数 `ceiling_minor` 和有效期 `valid_until`（Unix 秒）。Gemini 的 `cli_all_turns` 覆盖一次 CLI 内的全部服务端轮次与重试，只有明确包内计费 `included=true` 才能填零。Ignis 的 `draft_4s_including_lookup_and_observation` 覆盖单条四秒草稿及相关模型查询、结果观察。四条指提交次数，查询与结果观察另有请求。参考 [identity.py](identity.py) 的模型绑定。程序核对字段、时限和余额。来源真实性与真实费率由已有受信通道核实。上界未知时停止对应动作，独立步骤使用不含该动作的本地契约继续。

每个批准编号最多占用一次。外调前复核执行标识、批准记录、工人所有权与预算余量。先按上界预留，实付仍以账单为准。受理不明、工人中断或缺失账单均不返还额度。Ignis 的任务号、受理状态和片段保留在 `jobs/JOB_ID/ignis/H*/receipt.json`。同一对象有在途或已预留且未对账的同类动作时，换键或更换编号仍不能重发。确需另做一次时，用受信通道核过的 `reconciliations/<原作业号>.json` 记录原 `job`、`scope_sha256`、`currency`、`actual_minor` 与 `outcome`（`settled` 或零实付的 `not_accepted`）。这是既有回执的对账，不再要求同一任务重复批准。跨机器由 owner 核对原执行和受理状态，本地账本不跨机同步。暂存审批不授予外调、上传或发布权限。

实测报告已归档（`docs/benchmarks/2026-12-08-phase2-verification.md`，见 [`decisions/archive.md`](../../../decisions/archive.md)）
