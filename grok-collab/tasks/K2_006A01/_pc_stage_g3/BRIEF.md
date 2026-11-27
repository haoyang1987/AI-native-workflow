# BRIEF · K2_006A01 灰模 G3（L11 24–40s，S07–S09）
- 日期：2026-11-12（北京时间）；hop=1；派活：素材制作（Grok）；执行：公司 PC BJQJPC-0853 Codex
- 档位：gpt-6-astra，reasoning effort=ultra，speed=default（priority 禁开）——视觉判断+动线/镜头（AGENTS §6.1 第 3 条）
- 工程目录 W=`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3`
- 流程 skill：`codex-dispatch`、`blender-greybox-delivery`；本阶段止于 G5，不开 Seedance。
- **启动条件：MCP（127.0.0.1:9876）空闲；无第二份 Blender、无本任务 RUNNING.lock。Echo S5d A2 r3 若同机可并行（非 Blender），不抢 MCP、不杀其进程。007 灰模仍不开。**

## 1. 目标一句话
Jarvis 已核收 G2 r2 PASS。按已批准 layout_r1，从已核 G2 工作复制件接续，在新目录做出第三段灰模（L11，24–40s，S07–S09）：英雄持双头链球打通警局多房间并撤向西侧提取点。交出可播灰模片 + 穿插=0 + 俯视动线；不改母版、不拼 0–40s 全片、不成片、不开 Seedance。

## 2. 版本与输入锁（SHA256 全长）
- 母版 M=`C:\Users\Administrator\k2_scn01\v3e_r9_build`（只读）：assembled `K2_SCN01_assembled_v3e_r9.blend` = 9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297；modules `K2_SCN01_modules_v3e_r9.blend` = 17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399
- 起点（只读，禁止改 G2/G1 目录）：`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g2\work\K2_006A01_greybox_g2.blend` = cc1dc6758047debbaf0f1a4b5b0bf5784d3a7cadb140ea357e223518eb8e0991；一并拷入 G2 的 `work\assets\C18\`（含已建双头占位 `K2G2_DoubleHeadFlail_Placeholder`）。工作复制件 `W\work\K2_006A01_greybox_g3.blend`；拷入后先核 SHA=cc1dc675… 再改，只改本目录。
- 参考片 `W\ref\1614_3588154883786494088.mp4` = 42b4b556de141650619f554216766f2009a2b0a81eb9759b12ba24e71797f671（40.2s / 1206 帧 / 30fps / 800×1000；本段只用 24–40s）
- 布局锁（浩洋 2026-11-11 23:49 已批准，不得改动线）
  - shotlist = a977e47f3eae1e3e5f85d1a76e0820432732c4d971246e6e2592a842e6b56975
  - overview = 32ceadd04113ed6f347bde303940ece65ee107712e496f5d4f111b12686d42cf
  - S06（接缝参照，只读）= 3a8738eb74b2bdeb10432c704f29c085d35c274409d84669c14913bc24544922
  - S07 = 4d8f66966be418a14083cf573a095bd0541d16bcd760fa2a8770a008e1e43b88
  - S08 = 5f64b426500b1e2671ae041f91624af911a1b033a735631e32e7105410534333
  - S09 = 9fe35173732abf064993f376ae6c660a8e2e358fc161caef5666c80c5b89651e
  - route_crossing = 3962882588b68ae74947074fa386039c7af6953b9dc69034ad55100ee17abc96
  上述文件放入 `W\ref\` 与 `W\ref\layouts\`，文件名与 layout_r1 相同。
- 已核只读勿覆盖：G2 成片 1b8ad5b70aad47d21e104c292d07461db89392d15869214ab0391c46a27323cb，EXIT_G2.json = 169591213c57f3169b11e9df77e3efd7a5ef3eeab4b265c0034cf3abf552c767；G1 成片 045c162b59936ea0d7e3dc4c4cc1b2c68d22147675232b0bca62fd68ac0df7c7，EXIT_G1.json = cc7ec20af0d001b8f249311b5587e25ec63b73624e51454174b8d5df5ba78399，G1 blend = c3f165efa71221a7d5f5846c23b965216292531010b311a44a6003e344b6d2e3
- 创意拆解 `W\ref\CREATIVE_breakdown_v0.md` = 34b5ee981f0dfd0da0d94a391dae63a52cbf4193995a518e9bdbb3939645578b（资料）。规则：`W\_rules\AGENTS.md` c6db5437b9d7e352ad645b02c955117a49f3becb401ac77393315c29797cb974（只读 §6）；`W\_rules\K2.md` 6e0eb753a21f6647ee2fbc77847f207b21dfcc562028434f976cd2dfc40c6505

## 3. 冻结项与禁改项
- 母版 M 只读：不写、不覆盖、不回写；开工前、收尾后各核一次 SHA，写 `qa\base_sha_before.json` / `qa\base_sha_after.json`。
- 已批准布局不得改路线重排。穿插冲突时穿插=0 优先，局部微调须写入 STATUS（事实/假设/待验证）。
- 24s 接缝按已批 shotlist：S06 结束 hero_end_xy=[36.2, 12.0]（L10 仓库），S07 开始 hero_start_xy=[11.5, 21.0]（L11 警局楼板），属 L10→L11 切镜，不是连续步行。禁止为「接上」新造穿过实体的连接动线，也不得改 0–24s 已核 G1/G2 动画。
- 灰模口径（K2.md）：无贴图灰阶，禁 ImageTexture，禁「贴图去色」；UI/FX 只留锚点。救援标记若资产库没有，用灰模占位并写入 STATUS。
- 不改 G1/G2 工程树，不覆盖其 EXIT/STATUS/mp4/俯视/对照图/blend；不调用 Seedance；不上传、不发布、不对外发消息（C14）。
- Blender 只经 runner 已起的 MCP 宿主（127.0.0.1:9876），`--background --factory-startup`，日志进 `W\logs`；不自起第二个 Blender；不杀进程；会话内不 sleep/轮询；不改 `~/.codex/config.toml`。
- 只做 L11（24–40s，S07–S09），不渲更早片段，不拼 0–40s 全片。007 灰模不在范围内。

## 4. 硬门与验收（EXIT 机器门）
- 片段规格：16.0s、480 帧、30fps、800×1000；产物 `out\K2_006A01_g3_L11.mp4`（H.264，内容为 24–40s，不要先拼 G1/G2）。
- 本段要砸墙（仅这些对象、仅在所属分镜时间窗内可隐藏/切开；同一对象跨相邻镜列出时，在较早一镜砸开并保持隐藏，写入 STATUS）：
  - S07 24–28s：`WALL_STR_2M_INST_058`、`059`、`060`、`061`、`DOOR_SINGLE_INST_002`、`WALL_STR_2M_INST_054`
  - S08 28–33s：`WALL_STR_2M_INST_054`、`055`、`056`、`057`、`064`、`065`、`066`、`DOOR_SINGLE_INST_002`、`WALL_STR_2M_INST_042`
  - S09 33–40s：`WALL_STR_2M_INST_042`–`050`、`063`、`064`、`065`
  上列省略前缀的编号均指 `WALL_STR_2M_INST_0xx`，不得误砸其他对象。
- 穿插=0：`qa\K2_006A01_g3_collision_summary.json` + 逐帧 CSV；hits=0。
- 俯视：`out\K2_006A01_g3_top_S07.png` / `_S08.png` / `_S09.png` 与总览 `out\K2_006A01_g3_top_overview.png`；路径只穿过本镜「要砸」的墙。
- 镜头对照：每镜一张「参考帧 vs 灰模帧」`out\compare\K2_006A01_g3_S0n_sidebyside.png`。
- `qa\greybox_review.json`（静音、小屏、关键帧联系表）。
- 先查 C18：双头链球复用 G2 已建占位，不得把 G1 单头改称双头；英雄/骷髅优先复用已载入资产。S09 提取点用 `R9_VEHICLE_INST_04`，`pickup_xy=[-2.0, 13.0]`；是否改放到北侧道路保持待验证，无新证据不得替换。缺失写入 STATUS。
- STATUS 简体中文 UTF-8，写完回读，出现 `?` 乱码须重写。session 写本轮真实会话 id，不要写 unknown，也不要误写成上一阶段会话号。
- EXIT：`W\EXIT_G3.json` = {result PASS|FAIL, session, stage:"G3", base_sha_before, base_sha_after, evidence:[{check,path,sha256}]}，mp4、collision、俯视图、并排图、greybox_review、工作复制件、base_sha_before/after、STATUS 各一项。用合法 JSON 一次写成（UTF-8 无 BOM），禁止在 JSON 后再追加字面量 `\n`。runner 校验须在覆写 EXIT 前先备份；复核文件存在、SHA 一致、mtime 晚于本会话开始、母版前后 SHA=锁值、G1/G2 锁值未变、collision hits=0、mp4 为 16.0s±0.08 / 480 帧 / 30fps / 800×1000；任一不符改写 FAIL。

## 5. 浩洋最新原话（仍生效）
- 2026-11-11 23:49（私聊）：「那两个片子的布局我没什么太大问题，先继续推进吧，我先睡觉了」
- 2026-11-11 15:45（K2 群）：「尝试用blender我们搭的场景母版和MCP复刻这两条素材」

## 6. 当前一步 / 下一步
- 当前：runner 阶段 G3（单会话）：拷 G2 复制件到新目录并核 SHA → 查资产库 → 按 shotlist 摆 L11 角色/双头链球/骷髅/幸存者/提取皮卡 → 动画 24–40s → 自检（穿插、俯视、并排）→ STATUS + EXIT。
- 下一步：素材制作收 EXIT → 回传 box `/workspace/tasks/K2_006A01/greybox_g3/`（勿写入 greybox_g1/ 或 greybox_g2/）→ 报 Jarvis。007 灰模仍不开。今晚不向浩洋或 K2 群发中间过程。

## 7. 已知软注
- MCP 超时 180s，重活分块；缓存结束须删除。G2 双头占位本段复用。S09 皮卡朝向/是否改北侧道路待验证。Workbench 不可用时用纯灰 + EEVEE。近1.5小时或约 150 次调用须在完整子交付处收尾，不续旧会话；未完成不得写 PASS，产物不齐禁 Fin-only。
