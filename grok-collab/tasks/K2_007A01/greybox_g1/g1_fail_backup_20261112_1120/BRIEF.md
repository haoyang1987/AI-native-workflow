# BRIEF · K2_007A01 灰模 G1（0–16s，S01–S04）
- 日期：2026-11-12（北京时间）；hop=1；派活：素材制作（Grok）；执行：公司 PC BJQJPC-0853 Codex
- 档位：gpt-6-astra，reasoning effort=ultra，speed=default（priority 禁开）——视觉判断+动线/镜头（AGENTS §6.1 第 3 条）
- 工程目录 W=`C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1`
- 流程 skill：`codex-dispatch`、`blender-greybox-delivery`；本阶段止于 G5，不开 Seedance。
- **启动条件：MCP（127.0.0.1:9876）空闲；无第二份 Blender、无本任务 RUNNING.lock。006 拼片 STITCH 若同机可并行（仅 ffmpeg，不抢 MCP）。不得杀其进程。**

## 1. 目标一句话
浩洋 2026-11-12 09:24 定：按现版 L2 开灰模。本阶段只做第一段（0–16s，S01–S04）：小队沿后撤中心线 y=29 向东撤，经过加人门/武器占位。交出可播灰模片 + 穿插=0 + 俯视动线；不改母版、不渲 16s 之后、不开 Seedance。

## 2. 版本与输入锁（SHA256 全长）
- 母版 M=`C:\Users\Administrator\k2_scn01\v3e_r9_build`（只读）：assembled `K2_SCN01_assembled_v3e_r9.blend` = 9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297；modules `K2_SCN01_modules_v3e_r9.blend` = 17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399
- 起点（只读，禁止改 L2 目录）：`C:\Users\Administrator\k2_replica\K2_007A01_layout_l2\work\K2_007A01_layout_l2_copy.blend`。拷到 `W\work\K2_007A01_greybox_g1.blend`（含 modules 复制件与 L2 已建占位：`ROAD_NORTH_TILE_02`、`K2_L2_GATE_ADD_*`、`K2_L2_WEAPON_ICON_*`、`K2_L2_HORDE_ZONE`、`K2_L2_BOSS_ZONE`、`K2_L2_CTA_ZONE`）。拷前先算 L2 源件 SHA 写入 `qa\l2_copy_sha_before.json`，拷后先核工作复制件与源件一致再改，只改本目录。
- 参考片 `W\ref\1614_20260917-150825.mp4` = 2bcd92ac3923ec8585099c152d9ae6d2967934519b8fdefaa20bcc72b65fa79f（50.83s / 1525 帧 / 30fps / 720×900；本段只用 0–16s）
- 布局锁（浩洋 2026-11-11 23:49 批布局、2026-11-12 09:24 批按现版 L2 开灰模，不得改动线）
  - shotlist = 8b98815278b989dc6160c0447bef08c35127e88c76d380cc42850f1335bde200
  - overview = 536fbcd824ca705320efe36334b2f1d080f9192bd114f870f1b52f77af671359
  - tile_note = 6693bdaae65dd225dbfc5c95c6cec4ef01923ab7e0fce44ca034a171b1202481
  - S01 = c7d9892fe2c745ec9c63a5f4b61db6c6595bd1c2c957c03a5a02ebf7274a026a
  - S02 = 32275bf9cb0321133c26dbcf0605bb56f9c8dd41e441f207d4e9adb5557b88f9
  - S03 = 9e21442f710cd58ae2f6efb9acb3597ef44607ba41207ddcb890ccc920b38ad3
  - S04 = fd01218e48a656d2d5ccf0263a19fdd2b1a6953ab13569249abf071fbc39b0ba
  上述文件放入 `W\ref\` 与 `W\ref\layouts\`，文件名与 layout_l2 相同。
- 已核只读勿覆盖：EXIT_L2.json = b026889f2bac39544f774d9908b33a67d98de4a944d16271d922d9ea194960c5；STATUS.md = cf00dc9d7c76d99aaab0382b4aba70602677057be6a57afd1a1212d54d33b186
- 创意拆解 `W\ref\CREATIVE_breakdown_v0.md` = 34b5ee981f0dfd0da0d94a391dae63a52cbf4193995a518e9bdbb3939645578b（资料）。规则：`W\_rules\AGENTS.md` c6db5437b9d7e352ad645b02c955117a49f3becb401ac77393315c29797cb974（只读 §6）；`W\_rules\K2.md` 6e0eb753a21f6647ee2fbc77847f207b21dfcc562028434f976cd2dfc40c6505

## 3. 冻结项与禁改项
- 母版 M 只读：不写、不覆盖、不回写；开工前、收尾后各核一次 SHA，写 `qa\base_sha_before.json` / `qa\base_sha_after.json`。
- 已批准 L2 动线保持：后撤中心线 y=29，主段 x=2–35.5；复制件上已有第二段 `ROAD_NORTH_TILE_02`（几何接合 x=36.484，逻辑接缝 x=35.5）。不得改路线重排，不得回写母版或改 L2 工程树。穿插冲突时穿插=0 优先，局部微调须写入 STATUS（事实/假设/待验证）。
- 16s 是本会话分段点（S04 结束 / S05 开始），不是镜头跳切。下阶段须从本段结束姿态与镜头接续，本阶段不得把 16s 写成已批准切镜，也不得为「接上」新造穿过实体的连接动线。
- x=14 / x=26、「镜头是否出台阶」仍为待验证；无新证据不得改写成已验证，也不得把镜头带出台阶。
- 灰模口径（K2.md）：无贴图灰阶，禁 ImageTexture，禁「贴图去色」；UI/FX 只留锚点。加人门/武器/尸潮/Boss/CTA 继续用 L2 占位，除非 C18 资产库已有可复用正式件（有则复制入库，无则保持占位并写入 STATUS）。不把占位登记进正式模块库。
- 不渲 16s 之后（S05–S10 / Boss / CTA），不拼全片；不调用 Seedance；不上传、不发布、不对外发消息（C14）。
- Blender 只经 runner 已起的 MCP 宿主（127.0.0.1:9876），`--background --factory-startup`，日志进 `W\logs`；不自起第二个 Blender；不杀进程；会话内不 sleep/轮询；不改 `~/.codex/config.toml`。
- 006 拼片不在本会话范围内。

## 4. 硬门与验收（EXIT 机器门）
- 片段规格：16.0s、480 帧、30fps、720×900（与参考片一致，不要改成 800×1000）；产物 `out\K2_007A01_g1_S01-S04.mp4`（H.264，内容为 0–16s）。
- 本段覆盖：S01 0–4s 起步；S02 4–8s 加人门 +1（`K2_L2_GATE_ADD_01@x=14` 为本段可见占位，触发时序仍待验证）；S03 8–12s 武器（`K2_L2_WEAPON_ICON_01@x=20`）；S04 12–16s 经过候选接缝 x=14。小队沿 y=29 向东撤；尸潮来向东→西、纵深约 12m。
- 穿插=0：`qa\K2_007A01_g1_collision_summary.json` + 逐帧 CSV；hits=0。本段无「要砸墙」清单，不得隐藏/切开母版墙体或道路。
- 俯视：`out\K2_007A01_g1_top_S01.png` / `_S02.png` / `_S03.png` / `_S04.png` 与总览 `out\K2_007A01_g1_top_overview.png`；路径沿中心线，不穿实体障碍。
- 镜头对照：每镜一张「参考帧 vs 灰模帧」`out\compare\K2_007A01_g1_S0n_sidebyside.png`。
- `qa\greybox_review.json`（静音、小屏、关键帧联系表）。
- 先查 C18：英雄/小队/尸潮优先复用已有资产；尸潮「200–380 可见实例」仍是假设，本段用可读的灰色实例或代理即可，把实际数量写入 STATUS，不得把 200–380 当成硬门。
- STATUS 简体中文 UTF-8，写完回读，出现 `?` 乱码须重写。session 写本轮真实会话 id，不要写 unknown。
- EXIT：`W\EXIT_G1.json` = {result PASS|FAIL, session, stage:"G1", base_sha_before, base_sha_after, evidence:[{check,path,sha256}]}，mp4、collision、俯视图、并排图、greybox_review、工作复制件、l2_copy_sha_before、base_sha_before/after、STATUS 各一项。用合法 JSON 一次写成（UTF-8 无 BOM），禁止在 JSON 后再追加字面量。runner 校验须在覆写 EXIT 前先备份；复核文件存在、SHA 一致、mtime 晚于本会话开始、母版前后 SHA=锁值、L2 目录锁值未变、collision hits=0、mp4 为 16.0s±0.08 / 480 帧 / 30fps / 720×900；任一不符改写 FAIL。

## 5. 浩洋最新原话（仍生效）
- 2026-11-12 09:24（Grok 选择卡）：「007 按现版 L2 布局开灰模」
- 2026-11-11 23:49（私聊）：「那两个片子的布局我没什么太大问题，先继续推进吧，我先睡觉了」
- 2026-11-11 15:45（K2 群）：「尝试用blender我们搭的场景母版和MCP复刻这两条素材」

## 6. 当前一步 / 下一步
- 当前：G1 的 0–16s、S01–S04 灰模已渲染；H.264 480帧/30fps/720×900，全片可解码；逐帧胶囊 hits=0，保守最小净空0.060558525m；四镜俯视、总览、参考对照、关键帧联系表及小屏检查已完成。工作副本和16秒连续接续状态均已保存。
- 本轮结论：FAIL。G5 实时静音回放未完成：浏览器控制宿主不可用，桌面输入拒绝访问；不能把逐帧解码或17张静帧检查写成实时播放通过。完整证据见 STATUS.md、qa/greybox_review.json、EXIT_G1.json 与官方校验记录。
- 下一步：在可控制播放器的 runner 环境补 G5 实时静音回放，再审阅小屏可读性和参考差异；如派生新任务 hop=2，不作为缺件情况下的 Fin-only 通过。当前不进入 G2、不回传、不发布、不报群；若后续获准开 G2，使用 qa/continuity_at_16s.json 连续接续，不把16秒定义成切镜。

## 7. 已知软注
- 两处局部绕墙：x约5.8–12.2、12.8–16.4，y从29最多偏到29.95；仅本工作副本角色路径微调，未隐藏或切开母版墙体/道路。小队经过x14门底占位时抬脚0.36m；L2锚点保持原物体。
- 本段主角1→2人，6秒加一为临时演示时序；门x14实际经过约12秒，武器x20只作前方锚点，本段止于x18。正式触发时序仍待验证。
- 本段36个尸潮灰模实例，C18主角及骷髅网格已复用；队列比参考窄，小屏人形偏暗，武器锚点语义偏弱。约40m、第二tile约6.5m、尸潮200–380，以及x14/x26接缝意义与镜头是否出台阶仍为假设或待验证。
- 相机投影始终沿y=29，14mm/高10m，未转入支路；场景无名称可识别的台阶对象，不能宣称台阶语义已核实。16秒仅本段边界。
- MCP重活已分块，调用逐条记录qa/mcp_calls.jsonl；结束删除本轮缓存。未启动其他Blender、未动RUNNING.lock、母版或L2工程树；不开Seedance。
