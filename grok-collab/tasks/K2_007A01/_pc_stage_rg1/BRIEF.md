# BRIEF · K2_007A01 按 L3 重渲 RG1（0–16s，S01–S04）
- 日期：2026-11-12（北京时间）；hop=1；派活：素材制作（Grok）；执行：公司 PC BJQJPC-0853 Codex
- 档位：gpt-6-astra，reasoning effort=ultra，speed=default（priority 禁开）——尸潮动态与镜头连续性的视觉判断（AGENTS §6.1 第 3 条）
- 截止时间：自 HEADER_OK 起 90 分钟（Asia/Shanghai）。派活岗只建该时刻一次性兜底例程，禁止周期看守；到点无 EXIT 一对一报 Jarvis，例程自删、不续期。
- 工程目录 W=`C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1`（新目录）。禁止写入 layout_l2 / layout_l3 / greybox_g1 / greybox_g2 旧树。
- 流程 skill：`codex-dispatch`、`blender-greybox-delivery`；止于 G5，不开 Seedance。
- 启动条件：MCP（127.0.0.1:9876）空闲；无第二份 Blender；无本任务 RUNNING.lock。不得杀其他任务进程。

## 1. 目标一句话
浩洋 2026-11-12 16:21（Grok 选择卡）批「按现版 L3 开 G1、G2 重渲」。本阶段只按 L3 布局渲 0–16s（S01–S04）灰模片：沿路往深处的连续透视跟拍、尸潮铺满路宽贴到小队跟前、人数节奏按 L3。16–26s 在下一阶段 RG2 从本段结束帧接续，同一条镜头，不切镜。

## 2. 输入锁（SHA256 全长，开工前重算，任一不对就停）
- 母版 M=`C:\Users\Administrator\k2_scn01\v3e_r9_build`（只读）：assembled 9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297；modules 17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399
- 起点（只读源，拷入 `W\work\K2_007A01_rerender_rg1.blend` 后先核 SHA 再改）：L3 工作副本 `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\work\K2_007A01_layout_l3.blend` = b1df2dc80afbc9f258bcf1e9b67711e6a72a4760cef4e8167e55a48ecc2a8fa5
- L3 布局锁（浩洋 16:21 批，镜头与动线不得改）：EXIT_L3 9f827a0ce1c39d9e3dc18661307100fe6a6dc56e06898bdf3f291d799f742d84；camera_plan 1423b2bef3edadac12df51d34e0e20524afa41b697ab1ada7b08c11dc8411681（PERSP，31.8mm，俯角 45°，离路面 8.8m，0 切镜）；squad_timeline 82e98117b09c688b96e5d831f591a56383e327ad1a5cb48f681962420a1a7282（0s 1 人→0.65s 2 人→13.65s 4 人→21.65s 7 人）；horde_plan a9e7259a50f6e00ea1125c7ba24a5b22ce435909701c6d3a1799744ac7bc740d；corridor_edits 只在副本内（沿用 L3 记录）。
- 旧成片（只读对照，不覆盖）：G1 182246d2c166a437b4adb8778a13d127475814cf6309ad90fcb2c65fce36168b；G2 e5e4faeeab6788c8c8f955f401ca1744fc16908da9b5db922e08058ef2473d15
- 参考片 `W\ref\1614_20260917-150825.mp4` = 2bcd92ac3923ec8585099c152d9ae6d2967934519b8fdefaa20bcc72b65fa79f（本段只用 0–16s）
- 规则：AGENTS.md 0b557dc3de500a39318b863997141d89a509b2423734806f58363bfa5723acfc（只读 §6）；K2.md 6e0eb753a21f6647ee2fbc77847f207b21dfcc562028434f976cd2dfc40c6505

## 3. 冻结项与禁改项
- 母版只读；开工前与收尾后各核一次 SHA，写 `qa\base_sha_before.json` / `after.json`。
- 镜头轨迹、俯角、焦距、高度按 L3 camera_plan，不重新设计；16.000s（帧 481）结束镜头写入 `qa\camera_end_16s.json`，供 RG2 接续。
- 灰模口径（K2.md）：纯灰无贴图，禁 ImageTexture；门/武器仍是 L2 占位锚点，UI/FX 只留锚点。
- 不渲 16s 之后；不拼接；不开 Seedance；不上传、不发布、不对外发消息（C14）。

## 4. 本阶段要改的（L3 软注里能在本段改的）
- 尸潮要「动」：成片从远端往小队压过来，前沿不齐、有冲在前面的散兵；远处不要再看出规则行列（打乱位置、朝向、步幅相位）。C18 骷髅代理静态姿态若有可复用的走路动作就用，没有就用整体位移加轻微起伏，并写进 STATUS。
- 尸潮全程铺满路宽、贴到小队跟前；尸潮不得穿护栏或实体。
- 两侧露出的母版街区外缘：在复制件里尽量用护栏外的灰色地面或简单遮挡处理成「路外是空地」，不改母版；处理不了就如实写软注，不为此改镜头。

## 5. 硬门与验收（EXIT 机器门）
- 片段规格：`out\K2_007A01_rg1_S01-S04.mp4`，H.264，无音轨，16.000s、480 帧、30fps、720×900。
- 穿插=0：逐帧胶囊对墙/门/家具检查，`qa\K2_007A01_rg1_collision_summary.json` + 逐帧 CSV；hits=0；尸潮对护栏 horde_wall_hits=0（逐帧，不只静帧）。
- 镜头与 L3 一致：`qa\camera_vs_l3.json`，逐分镜记录与 camera_plan 的位置、旋转、焦距差值。
- 人数节奏与 L3 一致：`qa\squad_vs_l3.json`。
- 俯视动线：`out\K2_007A01_rg1_top_S0N.png`（S01–S04）+ 总览；并排对照：`out\compare\K2_007A01_rg1_S0N_sidebyside.png`（参考 | 灰模同一时刻）。
- `qa\greybox_review.json`（静音、小屏、关键帧联系表）。G5 实时静音回放为硬项：用 ffplay（可见窗口、静音、1.0x、不跳播），墙钟 ≥16.0s，写 `qa\g5_playback.json`；环境拒绝就如实写 FAIL，不得用解码或连帧图冒充，不开 Fin-only。
- STATUS.md 简体中文 UTF-8，事实/假设/待验证分开写，回读无 `?` 乱码；session 写真实会话 id。
- EXIT：`W\EXIT_RG1.json` = {result PASS|FAIL, session, stage:"RG1", base_sha_before, base_sha_after, evidence:[{check,path,sha256}]}，以上每个文件及工作副本各一项。合法 JSON 一次写成（UTF-8 无 BOM）。runner 覆写前先备份；校验文件存在、SHA 一致、mtime 晚于会话开始、母版前后 SHA=锁值、旧树未改、mp4 为 16.0s±0.08 / 480 帧 / 30fps / 720×900、collision hits=0、horde_wall_hits=0、g5 performed=true；任一不符写 FAIL。

## 6. 浩洋最新原话（仍生效）
- 2026-11-12 16:21（Grok 选择卡）：按现版 L3 开 G1、G2 重渲。
- 2026-11-12 14:21：「007 的 G1 和 G2 一起改：镜头改成沿路往深处跟拍，尸潮铺满路面并贴到小队跟前」
- 2026-11-12 14:01：「感觉节奏、动线和怪物的压迫感和原片不一样啊」

## 7. 当前一步 / 下一步
- 当前：RG1 单会话：新目录拷入 L3 副本并核 SHA → 尸潮动态 → 渲 0–16s → 自检（穿插、俯视、并排、G5）→ STATUS + EXIT。
- 下一步：素材制作收 EXIT → 证据拷回 box `/workspace/tasks/K2_007A01/rerender_rg1/` → 报 Jarvis。Jarvis 核收后写 RG2（16–26s，从 camera_end_16s 接续）。不开 26s 之后 / Seedance / 拼接 / 006 G2_PHYS。中间过程不向浩洋或 K2 群发。

## 8. 已知软注
- 31.8mm/45°/8.8m 是单目反推的一组可行解，不宣称还原原片真实内参。
- S03 尸潮离小队略远于参考、S06 略近（量测口径不同），本段不作硬门。
- MCP 超时 180s，重活分块；缓存结束须删除。接近 1.5 小时或约 150 次调用须在完整子交付处收尾；未完成不得写 PASS。
