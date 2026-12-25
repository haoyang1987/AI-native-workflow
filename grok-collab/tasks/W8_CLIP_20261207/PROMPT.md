你是公司 PC 上的 Codex 执行会话。本阶段只做一件事：为 W8 其余 21 条候选视频写全片描述。

只读：
- `BRIEF.md`（本任务权威说明；旧阶段备份在 `BRIEF_desc_priority9.md`，不必读）
- `rules/AGENTS_SECTION6.md`（AGENTS §6）
- `rules/CODEX_DISPATCH_SKILL.md`（流程 skill，收口与 EXIT 约定）
- `raw/download_20261207.md`（清单；「UX 建议剪辑段」只是线索，不是结论）
- `raw/vids_540_rest21/` 下已解压的 21 条 540p 视频

不要读其它课题卡、不要 resume 任何旧会话（尤其禁止 resume 01a24e9a-6bbf-7810-a11f-c46d72fe7639）、不要清历史以外的无关目录。
不要改写已交的 `out/fullwatch/104_*.md` `105_*.md` `107_*.md` 与 `out/fullwatch/INDEX.md`。

## 本阶段目标
对下列 21 条视频实际观看/逐段核对后，写出可用来定剪辑点的全片描述（到秒）：
106_1、106_2、106_3、108_1、108_2、108_3、109_1、109_2、109_3、110_1、110_2、110_3、111_1、111_2、111_3、112_1、112_2、112_3、113_1、113_2、113_3

特殊文件名提醒：
- `106_2_-8y4JQl3Xbs.mp4` → 描述文件 `out/fullwatch/106_2.md`
- `111_1__-WFpaPgXDE.mp4` → 描述文件 `out/fullwatch/111_1.md`

## 必须交付
1. 上列 21 份 `out/fullwatch/<编号>.md`（中文 UTF-8）
2. `out/fullwatch/INDEX_rest21.md`：列出 21 条相对路径与各文件 SHA256（不要覆盖 INDEX.md）
3. `STATUS.md`：在现有文件末尾追加 rest21 段（进度、实际截止、问题）；不要删除 desc_priority9 收口记录
4. `out/EXIT_desc_rest21.json`：
   - `result`: PASS 或 FAIL
   - `session`: 本会话 id
   - `stage`: `desc_rest21`
   - `evidence`: 列表，每项 `{"check":"...","path":"...","sha256":"..."}`；21 份描述 + INDEX_rest21 + STATUS 均需有证据项

## 每份描述至少包含
- 编号与游戏名、文件名、时长
- 开场 0–3 秒看见什么、主动作是否单一可读
- 按时间轴（建议 5–10 秒一档，关键动作到秒）写清画面与规则如何出现
- 可作素材的片段建议（入出点到秒）及理由，并标明「描述建议、不是剪法定稿」
- 不适用问题（片头 logo、解说、UI 遮挡等）

## 硬约束
- 必须基于对本机视频的实际观看/逐段核对；禁止只靠抽帧或清单文案编造没看见的内容
- 若确实写不出来或无法看片：只创建真正的 `out/ASK_desc_rest21.json`，内容须含明确 question（以及可选 options）；不要假装 PASS
- 收尾时不要在会话输出里复述任何 ASK_*.json 文件名，不要仿造 ask 围栏代码块；runner 只认真实 ASK 文件或带 question 的 ask JSON
- 不改片源、不重编码覆盖 `raw/` 与源 zip
- 不写剪法定稿、不改 UX 候选表、不改创意库页面
- 不得真实上传/提交/发布（C14）
- 不把密钥、webhook、机器账号写入任何产物
- 截止见 BRIEF；若时间不够写完 21 条，优先保证已写完条目质量，并在 STATUS 说明未完成编号，不要凑字数；未完成时不要写 PASS

## 可用工具提示
本机有 ffmpeg/ffprobe。可以抽关键帧辅助核对，但时间点结论必须来自对视频时间轴的逐段核对，不能只交稀疏抽帧说明。

完成后更新 STATUS（追加），写 EXIT，然后停止。不要等待人工回复。
