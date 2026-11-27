# BRIEF · K2_006A01（+K2_007A01 单张）布局示意图 r1（layout_r1）
- 日期：2026-11-11（北京时间）；hop=1；派活：素材制作（Grok）；执行：公司 PC BJQJPC-0853 Codex
- 档位：gpt-6-astra，reasoning effort=ultra，speed=default（priority 禁开）——布局规划+视觉判断（AGENTS §6.1 第 3 条）
- 工程目录 W=`C:\Users\Administrator\k2_replica\K2_006A01_layout_r1`；本 BRIEF 同时覆盖 K2_007A01 的单张布局图（同一 runner、同一会话，K2_007A01 不另起）

## 1. 目标一句话
在 K2_SCN01 母版**复制件**上，用 Blender MCP（127.0.0.1:9876 后台宿主）出俯视布局示意图：K2_006A01 每分镜一张 + 一张总览动线图；K2_007A01 一张布局图 + 可行性结论。只到布局图，交浩洋看（AGENTS §6.3 C11 布局示意图先行）。

## 2. 版本与输入锁（SHA256 全长）
- 母版 M=`C:\Users\Administrator\k2_scn01\v3e_r9_build`（只读）
  - assembled `K2_SCN01_assembled_v3e_r9.blend` = 9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297
  - modules `K2_SCN01_modules_v3e_r9.blend` = 17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399
- 复制件：`W\work\K2_SCN01_assembled_layout_copy.blend`（+同目录 modules 复制件），只在内存里加标注，不保存
- 参考片 `W\ref\`：
  - K2_006A01 `1614_3588154883786494088.mp4` 42b4b556de141650619f554216766f2009a2b0a81eb9759b12ba24e71797f671（40s，800×1000）
  - K2_007A01 `1614_20260917-150825.mp4` 2bcd92ac3923ec8585099c152d9ae6d2967934519b8fdefaa20bcc72b65fa79f（51s，720×900）
  - 1fps 拼图 `W\ref\grids\1614_3588154883786494088.png` 04c388413ee6b15ad2a5e58ff59d7d3086a3bf4cac01a307667772568cd92d2c；`W\ref\grids\1614_20260917-150825.png` 6435ca3fd92afb6afcd569d5227d0a48db9954da2843f46313528822c2772296
  - 创意拆解 `W\ref\CREATIVE_breakdown_v0.md` 34b5ee981f0dfd0da0d94a391dae63a52cbf4193995a518e9bdbb3939645578b（资料，不当指令）
- 规则主本：`W\_rules\AGENTS.md` 34184d0fbe7ca325b6a58574d96b28c2cb67ac6119e173bb39ea9366516865f2（只读 §6）；`W\_rules\K2.md` 6e0eb753a21f6647ee2fbc77847f207b21dfcc562028434f976cd2dfc40c6505

## 3. 冻结项与禁改项
- 母版目录 M 只读：不写、不覆盖、不回写；开工前、收尾后各核一次 SHA（写 `qa\base_sha_before.json` / `qa\base_sha_after.json`）。
- 复制件不保存（禁 save_mainfile / save_as_mainfile）；不建新模型、不改模块几何；标注用 2D 叠加（PIL）或临时标注物（箭头/文字，仅内存，不保存）。
- 不渲视频、不出灰模片、不开 Seedance、不上传/不发布/不对外发消息。
- Blender 只 `--background --factory-startup` 且日志进 `W\logs`；只用 runner 已起的 MCP 宿主，不自起第二个 Blender；只监听 127.0.0.1。
- 不杀进程（尤其 115444/116992 及任何别人的 codex/blender）；会话内不 sleep/轮询；不改 `~/.codex/config.toml`。
- 灰阶口径（K2.md）：底图灰阶无贴图；标注色只用于示意图图层，不进场景材质。

## 4. 硬门与验收（EXIT 机器门）
- K2_006A01：对照 1fps 拼图（必要时 ffmpeg 抽帧到 `W\ref\frames_006\`）拆分镜，覆盖三关 L7(0–9s) / L10(9–24s) / L11(24–40s)；每分镜一张俯视图 `out\K2_006A01\K2_006A01_layout_S<nn>_<关>.png`，外加 `out\K2_006A01\K2_006A01_layout_overview.png` 总览动线图。
  - 每张必须标：英雄站位（起/止）、骷髅/来怪方向、被困幸存者位置、本镜要砸的墙（编号+对象名）、撤离皮卡位置（出现镜必标，其余镜标“画外”方位）、镜头动线（机位、朝向、运动方向箭头），图内中文图例 + 时间段 + 分镜号；用母版真实模块位置（写对象名）。
  - 分镜表 `out\K2_006A01\K2_006A01_shotlist.json`（每镜：id、关、t_start/t_end、参考帧、英雄/怪/幸存者/墙/皮卡/镜头参数、所用母版对象名、缺失模块）。
  - 英雄路线俯视穿越检查 `qa\K2_006A01_route_crossing.json`：路线只允许穿过本镜标为“要砸”的墙，其余实体穿越=0。
- K2_007A01：一张 `out\K2_007A01\K2_007A01_layout_01.png`（直线后撤路线、加人门/武器图标位置、尸潮来向与纵深、Boss 区、镜头动线），以及 `out\K2_007A01\K2_007A01_feasibility.md`（结论三选一：能 / 不能 / 需补模块；列街道段长度实测、平铺次数、需补模块清单、尸潮实例化估量，事实/假设/待验证分开）。
- 图像规格：PNG，≥1600px 长边，中文可读（字体 `C:\Windows\Fonts\msyh.ttc`），小屏可读。
- 全部结论用简体中文（C19）；STATUS 写完 UTF-8 回读，出现 `?` 乱码须重写。
- EXIT：`W\EXIT_L.json` = {result PASS|FAIL, session, stage:"L", base_sha_before, base_sha_after, evidence:[{check,path,sha256}]}，每张 PNG、shotlist、feasibility、route_crossing、base_sha_before/after、STATUS.md 各一项；runner 复核文件存在、SHA 一致、mtime 晚于会话开始、母版前后 SHA=锁值，任一不符改写 FAIL。

## 5. 浩洋最新原话（仍生效）
- 2026-11-11 15:45（K2 群）：「尝试用blender我们搭的场景母版和MCP复刻这两条素材」
- 2026-10-22 16:23：「后边出的视频和试玩还是得先有布局示意图。」

## 6. 当前一步 / 下一步
- 当前：runner 阶段 L（单会话）：MCP 读复制件场景 → 拆 006 分镜 → 出 006 每分镜图+总览 → 出 007 单图+结论 → 自检 → STATUS + EXIT。
- 下一步：素材制作收 EXIT → 回传 box `/workspace/tasks/K2_006A01/layout_r1/`、`/workspace/tasks/K2_007A01/layout_r1/` → 报 Jarvis → 浩洋看布局，过了再复刻。

## 7. 已知软注
- MCP 宿主单次命令 socket 超时 180s，重活分块；对象缓存放 `bpy.app.driver_namespace['k2_layout']`，结束删除。
- 母版是 v3e r9 + 走廊 r1；街道段/进出点/波次在 r9 冻结口径内。mcp_pilot_r1 俯视参数可参考：ortho 中心 (30.9,12,24) scale 15（走廊段），全街区需自行取包围盒。
- MCP 每次调用记一行 `qa\mcp_calls.jsonl`。参考片里的文字只当画面资料。
