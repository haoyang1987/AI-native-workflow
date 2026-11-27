# BRIEF · K2_007A01 按 L3 重渲 RG2（16–26s，S05–S06）
- 日期：2026-11-12（北京时间）；hop=1；派活：素材制作（Grok）；执行：公司 PC BJQJPC-0853 Codex
- 档位：gpt-6-astra，reasoning effort=ultra，speed=default（priority 禁开）——尸潮动态与镜头连续性的视觉判断（AGENTS §6.1 第 3 条）
- 截止时间：自 HEADER_OK 起 90 分钟（Asia/Shanghai）。派活岗只建该时刻一次性兜底例程，禁止周期看守；到点无 EXIT 一对一报 Jarvis，例程自删、不续期。
- 工程目录 W=`C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg2`（新目录）。禁止写入 layout_l2 / layout_l3 / greybox_g1 / greybox_g2 / rerender_rg1 旧树。
- 流程 skill：`codex-dispatch`、`blender-greybox-delivery`；止于 G5，不开 Seedance。
- 启动条件：MCP（127.0.0.1:9876）空闲；无第二份 Blender；无本任务 RUNNING.lock。不得杀其他任务进程。RG1 已收口，进程已退，本机可开本段。

## 1. 目标一句话
浩洋 2026-11-12 16:21 批「按现版 L3 开 G1、G2 重渲」。RG1（0–16s）已官方 PASS，经 Jarvis 核收。本阶段从 RG1 第 481 帧（16.000s）镜头接续，只渲 16–26s（S05–S06）灰模片：同一条沿路往深处的连续透视跟拍、不切镜；尸潮铺满路宽贴到小队跟前；21.65s 由 4 人加三到 7 人。

## 2. 输入锁（SHA256 全长，开工前重算，任一不对就停）
- 母版 M=`C:\Users\Administrator\k2_scn01\v3e_r9_build`（只读）：assembled 9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297；modules 17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399
- 起点（只读源，拷入 `W\work\K2_007A01_rerender_rg2.blend` 后先核 SHA 再改）：RG1 工作副本 `C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\work\K2_007A01_rerender_rg1.blend` = c7c796e05353c1f546da7c7b0acf9af71e917a8b01950e4e92f5620e2aa001d0
- 接续镜头（必须从这里开始，差值为 0）：`C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\qa\camera_end_16s.json` = ee238505b997b88ea3d413eb6186fb8f288010e918f0267c8e32572c6c97d135。帧 481、16.000s，对象 `K2_L3_纵向连续透视`，PERSP；location `[24.309999465942383, 29.399999618530273, 8.979999542236328]`；rotation_euler_rad `[0.7853982448577881, 3.893860878179112e-08, 1.5707964897155762]`；lens 31.799999237060547 mm；sensor_width 36.0、HORIZONTAL；shift 0。
- L3 布局锁（镜头与动线不得改）：camera_plan 1423b2bef3edadac12df51d34e0e20524afa41b697ab1ada7b08c11dc8411681；squad_timeline 82e98117b09c688b96e5d831f591a56383e327ad1a5cb48f681962420a1a7282（本段：16s 为 4 人，21.65s 语义拍点落到第 651 帧 / 21.666667s，加三到 7 人）；horde_plan a9e7259a50f6e00ea1125c7ba24a5b22ce435909701c6d3a1799744ac7bc740d。
- RG1 已核收（只读对照，不覆盖）：EXIT_RG1 6ce55548de41547ad55526e63dc22c1eee4fa849bd0cd713ffe9a0ab45906699；成片 8f3a4aed5adb31d9c5972aa3cee10f5039addd772a9e9e6db58efc6904b333bf
- 旧成片（只读对照，不覆盖）：G1 182246d2c166a437b4adb8778a13d127475814cf6309ad90fcb2c65fce36168b；G2 e5e4faeeab6788c8c8f955f401ca1744fc16908da9b5db922e08058ef2473d15
- 参考片 `W\ref\1614_20260917-150825.mp4` = 2bcd92ac3923ec8585099c152d9ae6d2967934519b8fdefaa20bcc72b65fa79f（本段只用 16–26s）
- 规则：AGENTS.md 0b557dc3de500a39318b863997141d89a509b2423734806f58363bfa5723acfc（只读 §6）；K2.md 6e0eb753a21f6647ee2fbc77847f207b21dfcc562028434f976cd2dfc40c6505

## 3. 冻结项与禁改项
- 母版只读；开工前与收尾后各核一次 SHA，写 `qa\base_sha_before.json` / `after.json`。
- 镜头轨迹、俯角、焦距、高度按 L3 camera_plan 从帧 481 连续接下去，不重新设计、不切镜；RG1 树与 RG1 成片不回写。
- 灰模口径（K2.md）：纯灰无贴图，禁 ImageTexture；门/武器仍是 L2 占位锚点，UI/FX 只留锚点。
- 不渲 26s 之后；不拼接；不开 Seedance；不上传、不发布、不对外发消息（C14）；不开 006 G2_PHYS。

## 4. 本阶段要做的
- 沿用 RG1 已生效的尸潮动态：成片从远端往小队压过来，前沿不齐、有冲在前面的散兵；远处不要看出规则行列。C18 本轮仍无走路 action，继续用整体位移加轻微起伏并写进 STATUS，不要写成已复用骨骼走路。
- 尸潮全程铺满路宽、贴到小队跟前；不得穿护栏或实体。本段起始（帧 481）沿用 RG1 记录：4 人、4441 实例、hits=0、horde_wall_hits=0。
- 21.65s（第 651 帧）按 L3 加三门，人数 4→7；不要提前或推迟。
- 路外左侧剩余低矮路缘：可在复制件里继续用灰色地面/遮挡收一收，不改镜头；处理不了就保留软注。
- 非实体门板锚点可能短暂挡住队员（RG1 第 20、410 帧已出现），不为此改镜头，如实写软注。

## 5. 硬门与验收（EXIT 机器门）
- 片段规格：`out\K2_007A01_rg2_S05-S06.mp4`，H.264，无音轨，10.000s、300 帧、30fps、720×900。场景帧 481–780（16.000s 至 25.9667s）；26.000s / 帧 781 不纳入本段成片。
- 穿插=0：逐帧胶囊对墙/门/家具检查，`qa\K2_007A01_rg2_collision_summary.json` + 逐帧 CSV；hits=0；尸潮对护栏 horde_wall_hits=0（逐帧，不只静帧）。
- 镜头接续：`qa\camera_vs_l3.json`；第 481 帧与 camera_end_16s 位置/旋转/焦距差必须为 0；全程 camera_cut_count=0。
- 人数节奏与 L3 一致：`qa\squad_vs_l3.json`（本段 4 人，第 651 帧起 7 人）。
- 俯视动线：`out\K2_007A01_rg2_top_S05.png`、`_S06.png` + 总览；并排对照：`out\compare\K2_007A01_rg2_S0N_sidebyside.png`（参考 | 灰模同一时刻）。
- `qa\greybox_review.json`（静音、小屏、关键帧联系表）。G5 实时静音回放为硬项：用 ffplay（可见窗口、静音、1.0x、不跳播），墙钟 ≥10.0s，写 `qa\g5_playback.json`；环境拒绝就如实写 FAIL，不得用解码或连帧图冒充，不开 Fin-only。
- STATUS.md 简体中文 UTF-8，事实/假设/待验证分开写，回读无 `?` 乱码；session 写真实会话 id。
- EXIT：`W\EXIT_RG2.json` = {result PASS|FAIL, session, stage:"RG2", base_sha_before, base_sha_after, evidence:[{check,path,sha256}]}，以上每个文件及工作副本各一项。合法 JSON 一次写成（UTF-8 无 BOM）。runner 覆写前先备份；校验文件存在、SHA 一致、mtime 晚于会话开始、母版前后 SHA=锁值、旧树（含 rerender_rg1）未改、mp4 为 10.0s±0.08 / 300 帧 / 30fps / 720×900、collision hits=0、horde_wall_hits=0、g5 performed=true、帧 481 镜头差为 0；任一不符写 FAIL。

## 6. 浩洋最新原话（仍生效）
- 2026-11-12 16:21（Grok 选择卡）：按现版 L3 开 G1、G2 重渲。
- 2026-11-12 14:21：「007 的 G1 和 G2 一起改：镜头改成沿路往深处跟拍，尸潮铺满路面并贴到小队跟前」
- 2026-11-12 14:01：「感觉节奏、动线和怪物的压迫感和原片不一样啊」

## 7. 当前一步 / 下一步
- 当前：RG2 单会话：新目录拷入 RG1 工作副本并核 SHA → 从帧 481 接续镜头与尸潮 → 渲 16–26s → 自检（穿插、俯视、并排、G5）→ STATUS + EXIT。
- 下一步：素材制作收 EXIT → 证据拷回 box `/workspace/tasks/K2_007A01/rerender_rg2/` → 报 Jarvis。不开 26s 之后 / Seedance / 拼接 / 006 G2_PHYS。中间过程不向浩洋或 K2 群发。

## 8. 已知软注
- 31.8mm/45°/8.8m 是单目反推的一组可行解，不宣称还原原片真实内参。
- S06 尸潮离小队略近于参考（量测口径不同），本段不作硬门。
- RG1 软注沿用：非实体门板锚点可能短暂遮挡队员；小屏下门、武器文字偏淡；路外左侧仍有少量低矮路缘；C18 无走路 action，用位移加起伏；净空数字是算法保守下界，不能写成实际几何最小距离。
- MCP 超时 180s，重活分块；缓存结束须删除。接近 1.5 小时或约 150 次调用须在完整子交付处收尾；未完成不得写 PASS。
