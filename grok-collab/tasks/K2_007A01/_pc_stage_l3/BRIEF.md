# BRIEF · K2_007A01 布局 L3（0–26s 改镜头+尸潮，先出布局给浩洋看）
- 日期：2026-11-12（北京时间）；hop=1；派活：素材制作（Grok）；执行：公司 PC BJQJPC-0853 Codex
- 档位：gpt-6-astra，reasoning effort=ultra，speed=default（priority 禁开）——镜头构图与尸潮空间判断（AGENTS §6.1 第 3 条）
- 截止时间：自 HEADER_OK 起 90 分钟（Asia/Shanghai）。派活岗只建该时刻一次性兜底例程，禁止周期看守；到点无 EXIT 一对一报 Jarvis，例程自删、不续期。
- 工程目录 W=`C:\Users\Administrator\k2_replica\K2_007A01_layout_l3`（新目录）。禁止写入 `K2_007A01_layout_l2`、`K2_007A01_greybox_g1`、`K2_007A01_greybox_g2`。
- 流程 skill：`codex-dispatch`、`blender-greybox-delivery`。**本阶段只出布局与机位静帧，不渲成片、不做 G5 回放、不开 Seedance。**
- 启动条件：006 G1_PHYS_G5 官方收口后再开（避免和实时回放抢桌面）；MCP（127.0.0.1:9876）空闲；无第二份 Blender；无本任务 RUNNING.lock。

## 1. 目标一句话
浩洋 2026-11-12 14:01 看 G2 后说「节奏、动线和怪物的压迫感和原片不一样」，14:21 拍板：「007 的 G1 和 G2 一起改：镜头改成沿路往深处跟拍，尸潮铺满路面并贴到小队跟前」。本阶段为 0–26s 重新出布局：每个分镜一张实机位静帧 + 一张俯视站位/来怪/镜头动线图，并把人数节奏对齐原片。浩洋看过 L3 才开 G1/G2 重渲（AGENTS §2 布局门禁）。

## 2. 输入锁（SHA256 全长，开工前重算，任一不对就停）
- 母版 M=`C:\Users\Administrator\k2_scn01\v3e_r9_build`（只读）：assembled 9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297；modules 17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399
- 起点（只读源，拷入 `W\work\K2_007A01_layout_l3.blend` 后先核 SHA 再改）：G2 工作副本 `C:\Users\Administrator\k2_replica\K2_007A01_greybox_g2\work\K2_007A01_greybox_g2.blend` = 51c235352017ca3fba1b5a20accc2367dcbfe223273cc3498e1dbef723a27a6d（含小队、C18 骷髅代理与宽排尸潮）
- 旧成片（只读，仅作对照，不覆盖）：G1 182246d2c166a437b4adb8778a13d127475814cf6309ad90fcb2c65fce36168b；G2 e5e4faeeab6788c8c8f955f401ca1744fc16908da9b5db922e08058ef2473d15
- 参考片 `W\ref\1614_20260917-150825.mp4` = 2bcd92ac3923ec8585099c152d9ae6d2967934519b8fdefaa20bcc72b65fa79f（只用 0–26s）
- L2 只读：shotlist 8b98815278b989dc6160c0447bef08c35127e88c76d380cc42850f1335bde200；tile_note 6693bdaae65dd225dbfc5c95c6cec4ef01923ab7e0fce44ca034a171b1202481
- 规则：AGENTS.md 0b557dc3de500a39318b863997141d89a509b2423734806f58363bfa5723acfc；K2.md 6e0eb753a21f6647ee2fbc77847f207b21dfcc562028434f976cd2dfc40c6505

## 3. 先量原片（写 `qa\ref_timeline.json`，只记看得到的事实，看不清写「不确定」）
按 0–26s 每 1 秒取一帧，记：小队人数；加人门 / 武器出现与被拿到的时刻；道路标线在画面里的移动方向（判断小队相对路面是前进还是后撤）及粗略速度；尸潮前沿离小队的距离（以小队身高为单位）；尸潮是否铺满路宽、是否延伸到画面顶端；小队在画面里的竖向位置（0=顶，1=底）。出一张 `qa\ref_contact_0-26.png`（每秒一格）。

## 4. 本阶段改什么（只在复制件上）
- **镜头**：改成沿道路方向、从小队身后高处往尸潮来向的深处看的斜俯视透视跟拍（参考片那样道路在画面里纵向延伸、远端收拢），不再是斜看整片街区。小队在画面下部约与参考相同的竖向位置；镜头高度、俯角、焦距按参考画面实测反推，写入 `qa\camera_plan.json`（每分镜起止 location / rotation / lens）。全程透视，禁止正下方 ORTHO。0–26s 用一条连续镜头，16s 不再是接缝。
- **道路走廊**：取母版 `ROAD_NORTH` 直线段为主路（实测 x=-0.33–36.484、路宽约 14.1m），长度不够就在复制件里按需平铺 ROAD_NORTH 复制段（临时灰模，不登记正式模块库）。复制件里挡住这条直线走廊的家具、伞、矮墙等可以隐藏或移开（Jarvis 拍板，母版不动），逐项写入 `qa\corridor_edits.json`（对象名、原位置、处理方式）。路两侧保留护栏或墙边界，让道路边缘清楚。
- **尸潮**：铺满整个路宽，从路边到路边；后方一直延伸到画面上缘或远端，看不到「方阵的后边」；前沿不齐，带零散冲在前面的个体，离小队距离按 §3 实测对齐参考（贴到小队跟前）。数量不设硬门（200–380 仍是假设），以静帧里是否「铺满」为准；写出每张静帧实际可见数与覆盖路宽比例到 `qa\horde_plan.json`。用 C18 已有骷髅代理，纯灰材质。
- **人数与门/武器节奏**：小队人数随时间变化、加人门和武器图标出现与被拿到的时刻，按 §3 实测对齐参考，写入 `qa\squad_timeline.json`。门/武器仍是 L2 占位，不做正式触发器。

## 5. 交付（止于布局，不渲成片）
- 每个分镜（S01–S06，时间按 L2：0–4 / 4–8 / 8–12 / 12–16 / 16–20 / 20–26s）各 1 张实机位静帧（720×900，用 §4 镜头）+ 1 张俯视图（站位、来怪方向、镜头动线、门/武器位置）：`out\S0N_cam.png`、`out\S0N_top.png`。
- 并排图：每分镜 1 张「参考同时刻 | L3 实机位静帧」`out\compare\S0N_sidebyside.png`，并附 1 张总联系表 `out\K2_007A01_l3_overview.png`。
- 穿插：静帧时刻小队与实体 hits=0（尸潮实例不计入固体但不得穿墙），写 `qa\collision_stills.json`。
- 母版前后 SHA：`qa\base_sha_before.json` / `qa\base_sha_after.json`；起点复制件 SHA：`qa\src_copy_sha_before.json`。
- STATUS.md（简体中文 UTF-8）：事实 / 假设 / 待验证分开写；特别写清走廊里移开了什么、与参考仍有差的地方。
- EXIT：`W\EXIT_L3.json` = {result PASS|FAIL, session, stage:"L3", base_sha_before, base_sha_after, evidence:[{check,path,sha256}]}，以上每个文件各一项。合法 JSON 一次写成（UTF-8 无 BOM）。runner 覆写前先备份；校验文件存在、SHA 一致、mtime 晚于会话开始、母版前后 SHA=锁值、G1/G2/L2 树未改、每分镜 cam/top/sidebyside 齐全、静帧 720×900、collision hits=0；任一不符写 FAIL。

## 6. 不要做
- 不渲 0–26s 成片，不做 G5，不渲 26s 之后，不开 Seedance，不拼接。
- 不改母版，不写 L2 / G1 / G2 旧树。
- 不把假设写成已验证；不向浩洋或 K2 群发中间过程。

## 7. 收口
- 素材制作收 EXIT → 证据拷回 box `/workspace/tasks/K2_007A01/layout_l3/` → 报 Jarvis。Jarvis 核收后把静帧和俯视图交浩洋看；他点头后再开 G1/G2 重渲（另写 BRIEF）。
