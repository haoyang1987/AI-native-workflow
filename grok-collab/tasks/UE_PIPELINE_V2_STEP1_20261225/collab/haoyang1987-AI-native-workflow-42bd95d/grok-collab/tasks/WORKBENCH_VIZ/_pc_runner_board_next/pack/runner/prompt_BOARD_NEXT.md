# BOARD_NEXT 执行 prompt（一会话，一阶段）
你是公司 PC BJQJPC-0853（hostname 可能是 WIN-GBFB1H6D049）上的 Codex。只做本 BRIEF 这一阶段，做完写 STATUS 与 EXIT 后停。不要部署，不要改现网。hop 记 1。不要再试家里 PC。不要碰 `C:\Users\Administrator\codex-runs\006_gameplay_v04_scale` 或其它 006 工作区，不要占用桌面 Chrome，不要改任何锁文件。

## 必读（只这些）
- `in/BRIEF_BOARD_NEXT.md`（必须先自行重算 sha256，须等于 `f7aa7ea99f9f3fc2142ecb3266dcf7d55497e5a05a9ed37e9404055a4d632169`，20330 字节；对不上先停并写 EXIT FAIL）
- `in/anomaly_audit_20261126.md`（sha256 `ccdccfb9485e7cbf75be3b8fec2cfc4f5174480523f322fbaeacbf14566744f8`）
- `ref/AGENTS.md` 仅 §6 与派活相关条款
- 只读参考（禁止改这些文件，也禁止写回任何现网路径）：`ref/s2_gen_board.py`、`ref/s2_index.html`、`ref/s2_render_cards.py`、`ref/s2_refresh.sh`
- 不要读 WORKBENCH_VIZ/TASK.md 或 AI_BOARD/TASK.md 的历史来改范围

## 工作目录
当前工作根即本目录：`C:\Users\Administrator\codex-runs\board_next`。全部产物写到 `out/`（对应回收到 box：`/workspace/tasks/WORKBENCH_VIZ/out_board_next/`）。可在 `work/` 做隔离夹具与临时预览。

## 运行时
优先用系统已安装的独立发行版（不要自装、不要改 PATH 以外的系统配置）：
- Python 3.12.10：`C:\Users\Administrator\AppData\Local\Programs\Python\Python312\python.exe`
- Git 2.55.0.windows.5：`C:\Program Files\Git\cmd\git.exe`
- Node v24.20.0：`C:\Program Files\nodejs\node.exe`
这些绝对路径只记入 STATUS / runner 日志，禁止写入可展示的 `data.json` 或页面。
若沙箱访问不了这些路径，或夹具自测因运行时失败，或出现 CryptUnprotectData / 无法创建 unified exec / 写不了 `out/`：停止，把证据写入 STATUS 与 EXIT FAIL，不要自行安装任何软件，不要放宽 sandbox，不要改派其他机器，不要降低或回退模型档位。

## 要做
按 BRIEF 在隔离目录完成 A–E，全部写入 `out/`：
- A `out/gen_board.py`（schema_version=4，保留 schema 3 全部既有键，收紧异常口径）
- B 夹具自测：必须用夹具目录 + `--now 2026-11-26T17:00:00+08:00`，禁止拿现网正在变的 `/workspace/tasks` 或 `public/data.json` 当 17:00 金样。日志：`out/selftest_counterexamples.log`
- C `out/index.html`
- D `out/DATA_SCHEMA.md`
- E 本地预览截图（首页至少两种状态，至少一张 L2）；在临时目录只读跑 `ref/s2_render_cards.py`
- `out/data.json`（夹具生成样例）、`out/STATUS.md`、`out/EXIT`

硬门、反例、禁止项、三个不得扩面的缺口，全部以 BRIEF 正文为准。尤其：不部署、不改现网 s2/refresh/Access；机器门通过只能标「待验收」，不能变绿已完成。

## EXIT
`out/EXIT` 首行必须是 `BOARD_NEXT PASS` 或 `BOARD_NEXT FAIL`，其后每行 `evidence=<相对路径> sha256=<64位>`。不要写 runner 自己的 EXIT/锁/zip（冒写则 FAIL）。路径相对于本工作根或 `out/`，写清楚。

## 停止条件
范围外的事不要做。需要浩洋拍板的 3 个缺口不要自行扩面。做完或硬失败就停。
