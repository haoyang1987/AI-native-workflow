# BRIEF · K2_SCN01 Blender MCP 试点 r1（mcp_pilot_r1）
- 日期：2026-11-02（北京时间）；依据：浩洋 11-02 13:43 批，周报 ai_weekly_20261102 第 2 项
- 执行机：BJQJPC-0853；工程目录 W=`C:\Users\Administrator\k2_scn01\mcp_pilot_r1`
- 只读参照：母版 M=`C:\Users\Administrator\k2_scn01\v3e_r9_build`（assembled 9d32328b…d297 / modules 17e24117…d399）；走廊 W0=`C:\Users\Administrator\k2_scn01\v3e_r9_corridor_r1`

## 1. 目标
用 MCP（mcp-for-blender 2.2.6，后台宿主）在母版**复制件**上做：①逐帧穿插检查（300 帧，胶囊 r0.35 h1.7）；②俯视动线图。再与原脚本（promote collision audit / walkthrough_R 俯视 path overlay）结果对比是否一致。

## 2. 选型（Grok 定，2026-11-02）
- 选 **mcp-for-blender（ahujasid，PyPI 2.2.6）**；不选 blender-codex-mcp（webita，v1.5.5，2026-04 后无更新，每条命令单独注册 bpy.app.timers，上游已知 Windows 下回调丢失；依赖 supabase）。
- 两者上游都不支持 `--background`：mcp-for-blender 在 `-b` 下明确拒绝起 socket；webita 依赖 timers，后台不会执行。
- 解决：`_mcp\mcp_bg_host.py` 复用上游 `BlenderMCPServer` 类，只把 socket 绑 **127.0.0.1:9876**（Windows SO_EXCLUSIVEADDRUSE），主线程循环 `_drain_command_queue()`；STOP 文件优雅退出；不强杀。
- MCP server 由 Codex 经 `_mcp\mcp_blender.cmd` 启动（stdio，`--host 127.0.0.1`，DISABLE_TELEMETRY=true，BLENDERMCP_NO_UPDATE_CHECK=1）。不改全局 `~/.codex/config.toml`，只在 runner 命令行 `-c` 注入。

## 3. 冻结 / 禁止
- 母版与走廊目录只读；**不回写母版**；只在 `W\work\` 复制件上操作，复制件也不保存（MCP 代码禁 save_mainfile）。
- Blender 只 `--background --factory-startup` + 日志；不开 GUI；不开外网端口（只 127.0.0.1）。
- 不开 Seedance；不发布/上传；不强杀进程（尤其 115444/116992）；禁 priority；不 sleep/轮询。
- MCP 调用失败不得用脚本结果冒充 MCP 结果。

## 4. 阶段
- M（gpt-6-astra max）：MCP ①② + 参照脚本同件复跑 + 对比 + 稳定性记录。prompt `logs\prompt_M.txt`
- C（gpt-6-astra max）：自检 SHA/只读/回环/对比复算 → `SELFCHECK_MCP.txt/json`。prompt `logs\prompt_C.txt`
- Grok：写 UTF-8 中文 `STATUS.md`，只报父端。

## 5. 产物
`qa\mcp_collision_frame_report.csv`、`qa\mcp_collision_summary.json`、`qa\mcp_path_overlay_topdown.png`、`qa\mcp_plan_topdown.png`、`qa\ref_*`、`qa\compare_mcp_vs_script.json`、`qa\overlay_diff.png`、`qa\mcp_stability.json`、`qa\mcp_calls.jsonl`、`SELFCHECK_MCP.*`、`SHA256SUMS_MCP.txt`、`STATUS.md`

## 6. 原脚本基线（对照）
- promote：300 帧 hits=0 tight=0 min_clearance 0.260m @f300 vs R1C_CHAIN_DOOR_LOCK；候选 177；`W0\qa\collision_summary_promote.json`、`W0\qa\collision_frame_report_promote.csv`；原脚本 `qa\_promote_collision_audit.py` 已删，内容可从 `W0\logs\codex_promote_R_exec.log` 找回。
- 俯视：`W0\scripts\walkthrough_R.py` 的 setup_plan_stills（ortho (30.9,12,24) scale15，workbench 1280×720）；`W0\qa\path_overlay_walk.png` 是 r1（终点 35.2，升版前），与当前母版终点 35.0 差 0.2m。

## 7. 当前一步 / 下一步 / 软注
- 当前：等 PC 释机（Inc-B v0.2.4 硬门在跑）→ runner 跑 M→C。
- 下一步：Grok 收 EXIT，写 STATUS，报父端。
- 软注：单次 MCP 命令 socket 超时 180s，逐帧检查须分块（≤50 帧/次），BVH 缓存在 bpy.app.driver_namespace。
