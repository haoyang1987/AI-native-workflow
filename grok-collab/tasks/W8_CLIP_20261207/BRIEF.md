# BRIEF · W8_CLIP_20261207 · 阶段 desc_rest21

- hop: 1
- 档位：6.2 astra max，速度 default，开新会话，不 resume 任何旧会话（禁止 resume `01a24e9a-6bbf-7810-a11f-c46d72fe7639` 或其它课题会话）
- 执行机：公司 PC BJQJPC-0853
- 规则：只读 `_rules/AGENTS.md` §6、本 BRIEF、流程 skill `codex-dispatch`。不读 TASK 历史（除本 BRIEF 指定路径）。不读其它课题卡。
- 主本路径：`/workspace/tasks/_rules/AGENTS.md`；本 BRIEF：任务根目录 `BRIEF.md`（旧阶段已备份为 `BRIEF_desc_priority9.md`）

## 目标一句话
为 W8 其余 21 条候选片源写出可用来定剪辑点的全片描述（主推 9 条已完成，勿改写）。

## 课题定位与完整目标
这条线是孵化周度原型筛选（W8）：把 UX 已交的候选视频，补上剪辑时间点和开头片段，供产品策划在周二下午碰头前评完，并用于和研发对候选。本阶段不是定剪法、不是出成片、不是改创意库页面。主推 9 条（104/105/107）已于 desc_priority9 交创意策划写剪法；本阶段只补其余 21 条描述。

## 最终要达成的目标
每条视频都有一份按时间轴写清的全片描述，让创意策划不必再卡住看片通路，就能写出剪辑入出点与开头片段。描述要写到秒、写清看见了什么，不能只靠稀疏抽帧或文件名猜测。

## 当前版本与包/CONFIG 锁 SHA
本任务无游戏 CONFIG、无出包。输入以 `raw/` 为准：
- `raw/download_20261207.md` SHA256 `0cfd0a2ccb05ce445fba078dd326bfb889e169f94e7194447b6a09097b77b2fe`
- `raw/vids_540_priority9.zip` SHA256 `b6f6f07580b75f6985f19126da17deccb523e0c688ecda5641b56da6a2e76d68`（已完成，勿改）
- `raw/vids_540_rest21.zip` SHA256 `6edcef6ae035982d252270e6ea78fa8a694e865d9f85e45eec51704a676981e8`（本阶段解压并描述）
清单里的「UX 建议剪辑段」只是线索，不是本阶段结论。

## 冻结项与禁改项
- 不改片源、不重编码覆盖 `raw/` 与源 zip
- 不覆盖已交的主推 9 份描述：`out/fullwatch/104_1.md` … `107_3.md`，以及已交的 `out/fullwatch/INDEX.md`
- 不写剪法定稿、不改 UX 候选表、不改创意库页面
- 不得真实上传/提交/发布（C14）
- 不 resume 其它课题会话（含 desc_priority9 会话 `01a24e9a-6bbf-7810-a11f-c46d72fe7639`、007 试玩/上色、市场洞察、轰鸣营地）
- 不把密钥、webhook、机器账号写入仓库、STATUS、EXIT 或描述稿
- STATUS 只在现有文件末尾追加本阶段段落，不要删除 desc_priority9 收口记录

## 硬门与验收
交付合格标准：
- 其余 21 条各有一份中文 UTF-8 描述（文件名与编号一致）：
  `out/fullwatch/106_1.md` `106_2.md` `106_3.md`
  `108_1.md` `108_2.md` `108_3.md`
  `109_1.md` `109_2.md` `109_3.md`
  `110_1.md` `110_2.md` `110_3.md`
  `111_1.md` `111_2.md` `111_3.md`
  `112_1.md` `112_2.md` `112_3.md`
  `113_1.md` `113_2.md` `113_3.md`
- 另有索引 `out/fullwatch/INDEX_rest21.md`（路径+SHA256），**不要覆盖**已交的 `INDEX.md`
- 每份描述必须来自对该本地视频的实际观看/逐段核对，至少包含：编号与游戏名、文件名、时长；开场 0–3 秒看见什么、主动作是否单一可读；按时间轴（建议 5–10 秒一档，关键动作到秒）写清画面与规则如何出现；可作素材的片段建议（入出点到秒）及理由，并标明这是描述建议、不是剪法定稿；不适用的问题（片头 logo、解说、UI 遮挡等）
- 写不出来或无法看片时，**只**写真正的 ASK 文件 `out/ASK_desc_rest21.json`（含明确 question/options），禁止编造没看见的内容；收尾时不要在会话输出里复述 ASK 文件名，不要仿造 ```ask 代码块，以免 runner 误检
- STATUS 中文 UTF-8，末尾追加 rest21 段；EXIT 文件为 `out/EXIT_desc_rest21.json`

必须检查项：
- 21 份描述 + INDEX_rest21 都在，SHA 写入 EXIT evidence，且与文件重算一致
- 每份都有到秒的时间轴，不是只根据抽帧或清单文案改写
- 未改 raw、未覆盖主推 9 条与 INDEX.md、未上传发布

可选改进项：
- 若时间有余，可在 INDEX_rest21 里标明哪些更适合先剪

谁能决定：
- 本阶段描述是否收口：runner 校验 EXIT，Jarvis 抽查后交创意策划
- 剪法定稿：创意策划
- 本路径已由浩洋 2026-12-07 选择卡批准（授权卡 id：t1684s7855），无需再问是否改走别的看片方式

## 浩洋最新原话（仍生效）
「公司 PC 用 Codex 出全片描述，创意策划再写剪法」（2026-12-07 选择卡）

## 当前一步与下一步
当前一步：在公司 PC 解压 `vids_540_rest21.zip`（勿覆盖已解压的 priority9），按上列格式写出 21 条全片描述、`INDEX_rest21.md`、STATUS 追加段与 `EXIT_desc_rest21.json`。
下一步：Jarvis 抽查后把 rest21 描述交创意策划写剪法。

## 已知软注
- 创意策划内置看片通路报当前区域不可用，故改由公司 PC 出描述
- 不能只靠抽帧定时间点
- 不发群、不向浩洋汇报过程细节
- 产品策划需在 2026-12-08 下午碰头前评完
- 特殊文件名：`106_2_-8y4JQl3Xbs.mp4`、`111_1__-WFpaPgXDE.mp4`（两个连字符）；描述文件仍按编号命名 `106_2.md`、`111_1.md`
- 上一阶段 runner 曾因输出正文里出现 ASK 文件名/仿 ask 块被误检；本阶段收尾勿复述 ASK 文件名或仿造 ask 块

## 截止时间
本阶段预估截止：2026-12-07 16:30 Asia/Shanghai（自派活约 90 分钟）。若 HEADER_OK 晚于预估起点 15:00 超过 15 分钟（即晚于 15:15），则改为自 HEADER_OK 起 90 分钟，并把实际截止写入 STATUS。

## 产物与通知
- STATUS：任务根目录 `STATUS.md`（只追加，不删旧段）
- EXIT：`out/EXIT_desc_rest21.json`，字段含 `result`（PASS|FAIL）、`session`、`stage=desc_rest21`、`evidence`（每项 path+sha256；21 份描述 + INDEX_rest21 + STATUS）
- runner 校验完 EXIT 或 ASK 后必须立刻调用本机 `notify_exit.py` 通知 Jarvis 一次；不得把密钥或 URL 写入任何产物
- 本阶段只做描述，不做剪法、不做上传
