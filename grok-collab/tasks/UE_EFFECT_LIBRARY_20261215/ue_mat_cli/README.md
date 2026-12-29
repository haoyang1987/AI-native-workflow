# ue-mat：UE 素材生产流程统一命令行（P1）

版本：`0.2.0-p1`。仅用 Python 3 标准库（3.9 及以上），兼容 Windows。

同事仍然只对 Codex 说白话。Codex 按 ue-material skill 决定下一步，遇到固定步骤时调用 ue-mat。Skill 管顺序和判断，CLI 管重复执行。

本目录是待验收版本：没有覆盖原 `team_skill_pack.zip`，没有改飞书文档，也没有推 GitHub。

## 文件

| 文件 | 作用 |
| --- | --- |
| `ue_mat.py` | 主入口 |
| `ue-mat.cmd` | Windows 包装，优先用 `py -3`，否则用 `python` |
| `config.example.json` | 脱敏配置模板，复制为 `local.config.json` 后填写 |
| `ue_mat_lib/config.py` | 配置查找、占位符判断、临时目录校验与写入 |
| `ue_mat_lib/doctor.py` | 环境体检 |
| `ue_mat_lib/qc.py` | 自动检查的输入读取与报告输出 |
| `ue_mat_lib/qc_rules.py` | 原自动检查判定逻辑，原样抽离 |
| `ue_mat_lib/record.py` | 制作档案生成 |
| `ue_mat_lib/archives.py`、`assets.py`、`storage.py` | 清单、查询、按需拉取与清理 |
| `ue_mat_lib/local.py`、`ledger.py` | 本机路径、原子写入和编号台账 |
| `ue_mat_lib/render.py`、`ue_render_mrq.py` | 三相机预演和 UE 端 MRQ 任务 |
| `vendor/install_or_update.ps1` | 团队包原安装脚本，逐字节一致 |
| `vendor/sync_usage_log.py` | 团队包原使用记录脚本，逐字节一致 |
| `vendor/usage_log_template.json` | 使用记录模板 |
| `tests/selftest.sh` | P0 自测脚本 |
| `SKILL_CLI_PATCH.md` | SKILL.md 改为调用 ue-mat 的对照说明 |

Windows 上用 `ue-mat.cmd <命令>`，其他系统用 `python3 ue_mat.py <命令>`。下文统一写 `ue-mat`。

## 配置

查找顺序：`--config` → 环境变量 `UE_MAT_CONFIG` → 当前目录 `local.config.json` → ue-mat 安装目录 `local.config.json` → 用户目录 `.agents/skills/ue-material/local.config.json`。

所有本机和内网路径只写在 `local.config.json`，它不入库。`config.example.json` 只有占位符。

`local_temp_project_dir` 是本机临时解压工程目录。每个制作人按自己电脑上剩余空间大的本地盘填写。必须是本机磁盘，绝不往 NAS 解压。

### 首次配置临时目录

`install`、`update`、`doctor` 和 `asset pull` 运行时，如果 `local_temp_project_dir` 没配置或仍是占位符：

- 传了 `--temp-dir <本机目录>`：校验通过后写入 `local.config.json`，以后直接复用。
- 没传、且在终端里交互运行：提示输入一次，不合格可以重输，最多 3 次。
- 没传、且非交互（Codex 调用通常如此）或加了 `--non-interactive`：不提问，打印“请先问制作人选哪个本地盘路径”，退出码 5。P0 的 doctor 在此情况下汇报体检 FAIL 并退出 1，安装和更新预演保留原有命令预览行为。资产索引与查询不依赖临时目录。

校验规则：拒绝 UNC 路径（`\\\\服务器\\共享` 或 `//服务器/共享`）；Windows 上拒绝映射的网络盘符；Linux 上拒绝 cifs/smb/nfs 等网络文件系统；拒绝落在配置里 NAS 只读源或可写区之下的目录；要求绝对路径，且目录或上级目录可写。`--dry-run` 只校验，不写入。

## P0 子命令

| 命令 | 作用 | 主要参数 |
| --- | --- | --- |
| `ue-mat install` / `ue-mat update` | 调用 `install_or_update.ps1` 安装或更新 skill，已有 `local.config.json` 由脚本保留 | `--dry-run` `--source-dir` `--dest-root` `--repo-url` `--ref` `--installer` `--powershell` `--temp-dir` |
| `ue-mat doctor` | 逐项输出 OK / WARN / FAIL：Python 版本、配置文件与字段、NAS 只读源是否可读、可写区是否可达、本机临时目录是否在本机盘且可写、UE 编辑器、git、7z、WinRAR、PowerShell。有 FAIL 退出码 1 | `--json` `--nas-readonly-source` `--nas-writable-index-root` `--temp-dir` |
| `ue-mat log check` | 调用 `sync_usage_log.py --dry-run`，只做字段校验和脱敏扫描，不写入、不推送 | `--input` `--out`，其余字段参数可透传 |
| `ue-mat log sync` | 校验通过后推送到使用记录分支；`--dry-run` 只预览 | `--input` `--dry-run` `--replace` `--out` |
| `ue-mat qc check` | 读取逐帧、事件、规格、资产清单，按问题清单脚本项判定，输出 JSON / Markdown 报告 | `--run-dir`（别名 `--export-dir`）`--input` `--frames` `--events` `--spec` `--assets` `--name` `--questions` `--out-json` `--out-md` `--report-dir` |
| `ue-mat record build` | 按轮次目录生成制作档案和证据文件 | `--asset-id` `--round 阶段=目录` `--rounds-manifest` `--spec-card` `--qc-report` `--ai-review` `--artifacts-dir` `--material-id` `--project` `--out-dir` |

### qc check 输入约定

`--run-dir` 指向导出目录，自动查找：

- 逐帧：`frames.json` / `逐帧.json` / `frames.csv` / `逐帧.csv`
- 事件：`events.json` / `事件.json`
- 规格：`spec.json` / `规格.json`
- 资产清单：`assets.json` / `资产清单.json`
- 已规范化的单个 JSON：`qc_input.json` / `normalized.json`

也可用 `--frames` 等参数分别指定。字段名与原自动检查工具的规范化输入一致，例如逐帧的 `red_back`、`blue_back`、`fire`、`empty_attack`、`bad_gun`、`muzzle_cm`，事件里的 `segments`、`gates`、`unhit`、`tail_frames`，规格里的 `combat_end`、`waves`、`safe`。

退出码：0 全部通过；1 有不通过项；3 没有不通过但有数据不足（不放行）；2 输入错误。Q06、Q14、Q16 需要 AI 看片结论，没有 AI 结论时记为数据不足，这是原判定逻辑。

### record build 输出

- `<素材编号>_制作档案.md`：规格卡、逐轮记录（执行分钟、token、本地时间、回执）、自动检查摘要、AI 看片、产物目录清单、逐轮反馈原话和出处。
- `<素材编号>_证据.json`：起止对、token 日志、引用文件哈希。

没有 `--out-dir` 时写到配置 `output_root/<素材编号>/制作档案/`。

## P1 资产索引与本机副本

只读源由 `nas_readonly_source` 或 `--source` 指定。本机索引目录按 `--out-dir`、`archive_index_dir`、当前工作目录下的 `index` 依次选取。以下命令中的尖括号表示待替换值。可把 `--config <本机配置文件>` 放在子命令参数中。

```text
ue-mat asset index --source <只读源> --out-dir <本机索引目录> --jobs 4
ue-mat asset index --incremental
ue-mat asset list --kit <编号> --index <索引JSON>
ue-mat asset list --keyword <关键字> --type ue_project --scene
ue-mat asset list --character <角色目录关键字> --json
ue-mat asset pull --kit <编号> --temp-dir <本机绝对目录> --dry-run
ue-mat asset pull --relative-path "<完整相对路径>" --temp-dir <本机绝对目录>
ue-mat asset clean --id <登记ID> --dry-run
ue-mat asset clean --id <登记ID>
```

### 索引与查询

- `index` 只列包内清单。ZIP 用标准库读中央目录，仅按需在内存读取不超过 64 KiB 的 .uproject 或 Build.version 以确定版本。RAR 优先调用 UnRAR 的 `lt`，未安装或清单语言不识别时用 7-Zip 的 `l -slt`。7z 用同一列包命令。RAR 和 7z 的版本线索无法从清单确认时留空。可在 PATH 中提供工具，也可用 `seven_zip_path` 或 `--seven-zip` 指定本机 7-Zip 可执行文件。子进程不在源目录运行。
- 默认每次重读清单，`--jobs` 可选 1 到 8。访问繁忙时可降低并发。`--incremental` 仍遍历全部文件，仅复用同一源、相对路径、字节数和修改时间都一致的成功记录。它不会发现大小与修改时间均未变化的内容替换。失败条目每次重试。单个外部列包进程超时上限 300 秒。
- 输出 `koa_archive_index.json` 和带 UTF-8 BOM 的同名 CSV。JSON 的 `archives` 是逐包记录，`skipped` 单列未完成下载、其他文件或链接，CSV 用 `status` 区分。`summary` 统计包数、字节、类型、失败、跳过、复用数和耗时。时间以 UTC 和原始纳秒时间戳保存。清单读取成功不代表包内容已通过 CRC 校验。
- 判定顺序为 .uproject 或同级 Content 与 Config、AE/PR 后缀、其他资产。空清单或失败标作 `unknown`。场景与角色只据目录名归纳，分别保留最多 24 项。线索不证明整套资产齐全。
- `list` 不访问源包。支持 `--kit` / `--number` 选择编号、一级目录或相对路径，`--relative-path` / `--path` 精确匹配，`--keyword` / `-k` 查路径、版本、工程和线索，`--type` 可选 `ue_project`、`post_production`、`non_ue_asset`、`unknown`。可组合 `--scene [词]` 与 `--character [词]`，不传词表示存在此类线索。加 `--json` 查看完整字段。查询与拉取均可用 `--index` 指定 JSON 文件。

### 拉取与清理

- `pull` 只接受唯一记录。多包时列出候选并退出，请选一个完整相对路径。索引与源必须一致。复制前在源上只读复核条目、路径和解压大小。除压缩包与展开体积外，还预留每条目 8 KiB 和固定 1 MiB。本机复制后再核对清单和可用空间。ZIP 用标准库解压，RAR 与 7z 拉取需 7-Zip。拒绝危险路径、链接、加密、分卷和不支持的压缩方式。预演显示当次计划路径与空间检查，正式拉取会生成新的随机登记 ID。
- 每次生成 `<临时根>/ue-mat-<ID>/archive/`、`project/` 和同级的 `ue-mat-<ID>.json`。登记包含来源、时间、路径和文件身份、大小与修改时间。在工作副本外保留需要的成果。复制或解压途中异常会报告现场路径，未登记现场需人工核对。
- `clean` 按 `--id`、`--kit` 或已登记副本的绝对 `--path` 选择。省略选择条件时，预演可列多份，正式操作必须只有一份匹配。可用 `--temp-dir` 指向这次清理的本机根，不改配置。逐项复核后仅删除登记的原文件、空目录和登记文件，保留临时根。未登记、增加、替换、缺失或改动文件会拒绝清理。请先关闭使用该副本的程序，清理期间不要并发修改。文件被锁定可能造成清理中断。
- 所有 P1 写入目标必须在本机。UNC、网络盘、已配置的 NAS 只读和可写目录、符号链接与重解析点均不可作为目标。临时根必须提供绝对路径。预演不会保存配置或登记文件。

## P1 三尺寸导出

```text
ue-mat render sizes --project-dir <定稿工程> --output-root <本机输出根> --dry-run
ue-mat render sizes --project-dir <定稿工程> --manifest <相机清单> --ue-editor <编辑器程序> --size 9x16=720x1280
```

预演核对工程与清单中的 `70_CAM/CAM_9x16`、`70_CAM/CAM_16x9`、`70_CAM/CAM_1x1`，打印命令与输出路径。正式运行才启动 UE，校验关卡相机及三条对应的 Camera Cuts 绑定，用 MRQ 各自渲染 PNG 序列。默认尺寸为 1080×1920、1920×1080、1080×1080。输出根可取 `output_root`，编辑器可取 `ue_editor_path`。不改相机、不裁切、不编码或合成音轨。工程侧清单示例与限制见 [RENDER.md](RENDER.md)。

## P1 编号台账

```text
ue-mat record ledger --asset-id K2-20261229-01 --ledger <本机台账JSON>
ue-mat record ledger --asset-id K2-20261229-01 --material-number 19351 --material-id 19351A01 --ledger <本机台账JSON> --dry-run
```

预演确认后去掉 `--dry-run` 回填。路径按 `--ledger`、`ledger_path`、当前目录的 `ue_mat_ledger.json` 依次选取。内部号由项目名、有效日期 YYYYMMDD、两位序号以短横线连接。可附一个版本和一个画幅，例如 `_v2_9x16`，归入同一主记录的 `variants`。两个正式字段可分次填写，只保存提供的值，不自行生成或推算。重复值不重写，冲突拒绝覆盖。正式更新使用独占锁和原子替换，遇到锁须先核实是否有其他写入。

## 退出码与自测

| 退出码 | 含义 |
| --- | --- |
| 0 | 成功或预演通过。查询结果可为空 |
| 1 | P0 检查未通过、索引已输出但有清单失败，或 UE 正式渲染及输出核验失败 |
| 2 | 参数、路径、输入、空间或工具错误，编号冲突，拉取选择不唯一，或清理被拒绝 |
| 3 | P0 自动检查数据不足 |
| 4 | 旧版预留，当前 P1 不再使用 |
| 5 | 需要制作人先选择本机临时解压目录 |

P0 外部脚本仍可透传其原退出码。Windows 回归可运行 `python -B tests/p0_windows.py --cli . --out <空白本地证据目录>`，本地资产保护测试运行 `python -B tests/test_assets.py -v`。不会将真实素材、索引、本机配置和台账纳入分发包。
