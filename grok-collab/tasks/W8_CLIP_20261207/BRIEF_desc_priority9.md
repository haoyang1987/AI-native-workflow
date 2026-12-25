# BRIEF · W8_CLIP_20261207 · 阶段 desc_priority9

- hop: 1
- 档位：6.2 astra max，速度 default，开新会话，不 resume 任何旧会话
- 执行机：公司 PC BJQJPC-0853
- 规则：只读 `_rules/AGENTS.md` §6、本 BRIEF、流程 skill `codex-dispatch`。不读 TASK 历史（除本 BRIEF 指定路径）。不读其它课题卡。
- 主本路径：`/workspace/tasks/_rules/AGENTS.md`；本 BRIEF：`/workspace/tasks/W8_CLIP_20261207/BRIEF.md`

## 目标一句话
为 W8 候选片源写出可用来定剪辑点的全片描述，本阶段先完成主推 9 条。

## 课题定位与完整目标
这条线是孵化周度原型筛选（W8）：把 UX 已交的候选视频，补上剪辑时间点和开头片段，供产品策划在周二下午碰头前评完，并用于和研发对候选。本阶段不是定剪法、不是出成片、不是改创意库页面。

## 最终要达成的目标
每条视频都有一份按时间轴写清的全片描述，让创意策划不必再卡住看片通路，就能写出剪辑入出点与开头片段。描述要写到秒、写清看见了什么，不能只靠稀疏抽帧或文件名猜测。

## 当前版本与包/CONFIG 锁 SHA
本任务无游戏 CONFIG、无出包。输入以 `raw/` 为准：
- `raw/download_20261207.md` SHA256 `0cfd0a2ccb05ce445fba078dd326bfb889e169f94e7194447b6a09097b77b2fe`
- `raw/vids_540_priority9.zip` SHA256 `b6f6f07580b75f6985f19126da17deccb523e0c688ecda5641b56da6a2e76d68`（104/105/107 共 9 条 540p 看片副本）
- `raw/vids_540_rest21.zip` SHA256 `6edcef6ae035982d252270e6ea78fa8a694e865d9f85e45eec51704a676981e8`（其余 21 条，本阶段只同步、不描述）
清单里的「UX 建议剪辑段」只是线索，不是本阶段结论。

## 冻结项与禁改项
- 不改片源、不重编码覆盖 `raw/` 与源 zip
- 不写剪法定稿、不改 UX 候选表、不改创意库页面
- 不得真实上传/提交/发布（C14）
- 不 resume 其它课题会话（含 007 试玩/上色、市场洞察、轰鸣营地）
- 不把密钥、webhook、机器账号写入仓库、STATUS、EXIT 或描述稿

## 硬门与验收
交付合格标准：
- 主推 9 条各有一份中文 UTF-8 描述：`out/fullwatch/104_1.md` … `107_3.md`（文件名与源片编号一致）
- 另有索引 `out/fullwatch/INDEX.md`，列出 9 条路径与 SHA256
- 每份描述必须来自对该本地视频的实际观看/逐段核对，至少包含：编号与游戏名、文件名、时长；开场 0–3 秒看见什么、主动作是否单一可读；按时间轴（建议 5–10 秒一档，关键动作到秒）写清画面与规则如何出现；可作素材的片段建议（入出点到秒）及理由，并标明这是描述建议、不是剪法定稿；不适用的问题（片头 logo、解说、UI 遮挡等）
- 写不出来或无法看片时写 ASK，禁止编造没看见的内容
- STATUS 中文 UTF-8；EXIT 文件为 `out/EXIT_desc_priority9.json`

必须检查项：
- 9 份描述 + INDEX 都在，SHA 写入 EXIT evidence，且与文件重算一致
- 每份都有到秒的时间轴，不是只根据抽帧或清单文案改写
- 未改 raw、未上传发布

可选改进项：
- 若时间有余，可在 INDEX 里标明 9 条里哪些更适合先剪

谁能决定：
- 本阶段描述是否收口：runner 校验 EXIT，Jarvis 抽查后交创意策划
- 剪法定稿：创意策划
- 本路径已由浩洋 2026-12-07 选择卡批准，无需再问是否改走别的看片方式

## 浩洋最新原话（仍生效）
「公司 PC 用 Codex 出全片描述，创意策划再写剪法」（2026-12-07 选择卡）

## 当前一步与下一步
当前一步：在公司 PC 解压 `vids_540_priority9.zip`，按上列格式写出 9 条全片描述、INDEX、STATUS 与 EXIT。
下一步：Jarvis 抽查后先把这 9 条交创意策划写剪法；其余 21 条另开阶段描述，不在本阶段展开。

## 已知软注
- 创意策划内置看片通路报当前区域不可用，故改由公司 PC 出描述
- 不能只靠抽帧定时间点
- 不发群、不向浩洋汇报过程细节
- 产品策划需在 2026-12-08 下午碰头前评完，故 9 条要先交
- 特殊文件名本阶段未涉及（106_2、111_1 在 rest21）

## 截止时间
本阶段截止：2026-12-07 13:30 Asia/Shanghai。若 HEADER_OK 晚于 12:00，则改为自 HEADER_OK 起 90 分钟，并把实际截止写入 STATUS。

## 产物与通知
- STATUS：`/workspace/tasks/W8_CLIP_20261207/STATUS.md`（执行机可先写本地再同步回 box 同路径）
- EXIT：`/workspace/tasks/W8_CLIP_20261207/out/EXIT_desc_priority9.json`，字段含 `result`（PASS|FAIL）、`session`、`stage=desc_priority9`、`evidence`（每项 path+sha256）
- runner 校验完 EXIT 或 ASK 后必须立刻调用本机 `notify_exit.py` 通知 Jarvis 一次；不得把密钥或 URL 写入任何产物
- 本阶段只做描述，不做剪法、不做上传
