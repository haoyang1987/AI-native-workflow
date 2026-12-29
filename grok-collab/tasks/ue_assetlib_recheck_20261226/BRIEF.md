# 补跑 UE 资产库机器检查

通知任务号（task_id）：`ue_assetlib_recheck_20261226`
执行机：公司 PC BJQJPC-0853　模型：Codex `gpt-6.3-astra`，推理强度 `ultra`
本目录：`D:\orca\playable-studio\ue_assetlib_recheck_20261226\`

## 浩洋原话

2026-12-26 北京时间，在说明「缺口」大多是机器还没核完的未核实项之后：「让codex把检查补跑完吧」

同日 18:41 浩洋已定口径：AI 能用就行，不需要他一个一个核对。因此「机器检查过」且必查项已过的套件算 AI 可用。不要把任何套件改成「人看过可用」。

## 目标

补跑 `D:\K2_AssetLib\_db\assets.sqlite` 里现有套件中，状态为「有缺口」、且必查项仍是「未核实（unknown）」的机器检查。把「真缺项」和「已通过」分开。不要组新套件，不要处理尚未组套的新下载工程 P0026–P0036。

开工时先自己用只读方式重算一遍当前状态，不要只信下面的背景数字。背景数字是 2026-12-26 20:14 左右按当前有效批次统计的：

- 套件共 528 套。机器检查过：特效 46、武器 9。其余为有缺口：角色 130、场景 32、武器 77、特效 219、界面 15。人看过可用：0。
- 场景 32 套：`map` 全 pass；`captures` pass 26 / unknown 6；`lighting` unknown 32；`scale` unknown 32；`references` pass 5 / unknown 27；`style` pass 27 / unknown 5。
- 角色 130 套：`model` pass 126 / fail 2 / unknown 2；`skeleton` pass 127 / fail 2 / unknown 1；`idle` pass 1 / unknown 129；`run` pass 6 / unknown 124；`shoot` unknown 130；`hit` unknown 130；`down` pass 4 / unknown 126；`materials` pass 62 / fail 1 / unknown 67；`weapon_socket` pass 11 / fail 72 / unknown 47。
- 武器：`dependencies` unknown 72；`preview` unknown 7。
- 特效：`dependencies` unknown 185；`body` unknown 55；`preview` unknown 55。
- 界面：`dependencies` unknown 15；`preview` unknown 4。

套件所在工程主要是 P0001、P0003、P0023、P0024，另有 P0016 一套。工程副本在 `D:\K2_AssetLib\_db\work_copies\stage2\`。

## 优先级

1. 第一优先：场景（SCN，32 套）。优先把已有四视图的 26 套的灯光、尺度基准（门高 / 车高 / 路宽测点）、运行时依赖补核完。另外 6 套补齐视角实拍及对应检查。地图里真读到 0 个有效灯光组件的，如实标 `fail` 并写清中文原因，不要伪造 pass。单有灯光对象不能证明光照完整，按 DESIGN.md 的共同判据判断。
2. 第二优先：角色（CHR，130 套）。重点核验同骨架且语义明确的动作槽 `idle/run/shoot/hit/down`：能确认匹配且可播才标 pass，真缺则标 fail 并写原因。五槽须各有对应动作，至少五个不同动作；动作和模型必须指向选中的同一骨架。仅名称相似、骨骼数相同、可重定向或可临时适配都不能通过。同时核材质与贴图槽完整性，以及 47 套未核实的 `weapon_socket`。已确认 fail 的 72 套挂点不必硬改，除非真发现挂点存在。
3. 第三优先：武器、特效、界面。批量补核运行时依赖。这一步最快、产出最高；如果依赖核验可以离线完成、不占用 UE，可以先批量跑完，让大量武器、特效、界面尽快转为「机器检查过」，但不要因此跳过场景。然后再补跑约 55 套特效的 4 帧实拍验证，以及其余仍 unknown 的 preview。

场景 `style`：DESIGN.md 写明通过条件是「当前图组有浩洋确认过的风格」。不要替浩洋确认风格。已有浩洋确认记录的可以沿用并写明来源；没有的保持 unknown，在汇总里单列。不要为了变成 AI 可用而伪造 `style=pass`。

## 复用现有脚本和规则，不要另写一套判定口径

先读：

- `D:\K2_AssetLib\_db\DESIGN.md`，尤其第 4 节「程序如何判定套件完整度」和附录「AI 可用口径（2026-12-26）」。
- `D:\K2_AssetLib\_db\tools\schema.sql`
- `D:\K2_AssetLib\_db\tools\stage2_rules.py`：动作语义、必查项中文名和补齐方法。它自己不写库。
- `D:\K2_AssetLib\_db\tools\stage2_ue.py`：阶段 2 的 UE 只读检查。用 UnrealEditor-Cmd -run=pythonscript。调用方负责队列锁。不激活关卡以外的编辑、不保存。
- `D:\K2_AssetLib\_db\tools\stage3_gate.py`：同一时间只开一个编辑器的占锁启动方式。注意它内部有阶段 3 的哈希和阶段状态断言，不要直接拿它当本轮入口去改阶段状态；复用它的锁写法、启动参数和 -NoSave。
- `D:\K2_AssetLib\_db\tools\stage3_capture.py`、`stage3_cameras.py`、`stage3_qc.py`：实拍和画面有效性检查。
- `D:\K2_AssetLib\_db\tools\stage3_finish.py`、`stage2_verify.py`：既有收尾和核对方式，只读参考。
- 证据目录：`D:\K2_AssetLib\_db\_runs\stage2\`、`D:\K2_AssetLib\_db\_runs\stage3\`。
- 导出：`python -B -X utf8 D:\K2_AssetLib\_db\tools\export.py`（不要加 --search，否则只查询不写导出）。
- 看板：`python -B -X utf8 D:\K2_AssetLib\_db\site\dashboard\status_export.py`（无参数即写本地看板；不要加测试参数）。

本轮新写的检查或写库脚本放在本任务目录，或放在 `D:\K2_AssetLib\_db\_runs\recheck_20261226\`。不要改 `tools\` 里的既有脚本，不要改 DESIGN.md，不要改选材脚本和看板脚本。

## 写库规则

- 改库前先备份 `D:\K2_AssetLib\_db\assets.sqlite` 到 `D:\K2_AssetLib\_db\_runs\recheck_20261226\`，并记下备份的 sha256。
- `checks` 只能追加，不能 UPDATE 或 DELETE。按既有表结构追加新 `run_id` 的检查记录。`result` 只能是 pass / fail / unknown。`evidence` 必须是合法 JSON。`checked_at` 必须带时区。
- 当前有效结果取该套件最新一条 `run_complete=pass` 所在的 `run_id` 和 `rule_version`。新开一轮时，必须把该套件全部必查项都写入同一个新 `run_id` 和同一个 `rule_version`，包括上一轮已经 pass、且证据仍然有效的项；这些项可以引用原 `check_id` 作为依据后重新记 pass。只写新核的几项、漏写已通过项，会让套件继续停在「有缺口」。
- 每个 kit 一轮完成后写 `run_complete=pass`，由触发器按 `current_status` 刷新 `kits.status`。不要直接 UPDATE `kits.status`。
- 不要无故升高 `revision`。如果因为新实拍必须升修订，新修订下要把该套全部必查项重新写入同一 `run_id`。
- 绝不伪造 pass。确实缺的项如实标 fail，并写清中文原因。仍然没有证据的项保持 unknown，并写清为什么这轮核不到。
- 绝不写入 `human_usable` 的 pass，绝不把状态改成「人看过可用」。
- 不要改 files、kit_members 的既有成员关系，除非核验证明必须补记成员才能如实反映依赖；若要补，先在汇总里写明，且不得删除历史。

## 硬约束

- 原库原始资产包、原工程、NAS 只读。UE 检查只在 `D:\K2_AssetLib\_db\work_copies\` 的副本或本任务目录的副本上做。
- UE 5.8 打开 5.3 / 5.5 / 5.6 工程绝对不得保存。启动时带 -NoSave，并在结束后核对副本和原工程没有被保存改写。
- 如需启动 UE，遵守 `D:\K2_AssetLib\_queue\ue.lock` 互斥规范：锁已存在，或已有 UnrealEditor 在跑，不要抢，不要删别人的锁。自己占用时写入这把锁，结束时只释放自己写的锁。同一时间只做一个 UE 任务。
- 不要对 D:\ 做全盘递归搜索。
- 不要推送 GitHub，不要上传，不要发飞书。
- 不要处理 P0026–P0036 的组套。
- 不要额外加审核节点。补检、写库、重导、写汇总后直接交付。
- 全部写库完成后，运行 `status_export.py` 和 `export.py`，确认无报错，并确认 `D:\K2_AssetLib\_db\_runs\status_export_last.json` 的 success 为 true。

## 交付

在本目录写 `summary.md`，用白话写，浩洋能直接看懂。至少包括：

- 补检前后 5 类套件的「机器检查过 / 真有缺口 / 仍未核实」对比表。真有缺口指必查项已证实 fail；仍未核实指没有 fail、但仍有 unknown。
- 新增变为「AI可用」的套件清单（即新变为「机器检查过」的套件；「人看过可用」应仍为 0）。
- 剩余真缺口的分类原因。
- 备份路径和备份哈希，以及导出、看板是否成功。

然后在本目录写 `EXIT.txt`，单独一行 `result=PASS` 或 `result=FAIL`，并写 `task_id=ue_assetlib_recheck_20261226` 及关键证据路径。

确实做不下去、需要浩洋决定时，才写 `result=ASK`，待决定事项最多 3 项。能做完的部分先做完。部分完成时不要把未核完的项写成 pass；在 summary.md 写明已完成和剩余，EXIT 按实际结果写。
