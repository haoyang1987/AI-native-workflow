# K2_007A01 SEAM_R1 换路开制报告 · HEADER_OK

- 结论：**通过并开制**，HEADER_OK。执行机=公司 PC BJQJPC-0853（仍锁屏，未解锁、未抢前台）。未走 Mac。未发消息给浩洋；未自报 Jarvis；未建截止/轮询例程；未轮询 EXIT。
- 证据目录：`/workspace/tasks/K2_007A01/reroute_seam_r1_20261129/`（未改写 `precheck_seam_r1_20261129/`）。

## 1. 公司 PC 后台探查

- 时刻：2026-11-29 11:34:44–11:34:51 Asia/Shanghai。LogonUI PID 66460 始终仍在（自 2026-11-27 22:07:13），未解锁、未点 UI、未抢前台。
- 官方 Codex 最小 exec：`C:\Program Files\WindowsApps\OpenAI.Codex_26.1120.6357.0_x64__2p2nqsd0c76g0\app\resources\codex.exe`（codex-cli 0.171.0-alpha.13.2），参数 `--ignore-user-config -s workspace-write --skip-git-repo-check`，无 `--resume`、无 priority、无 danger-full-access/bypass（探查策略仅用于探查）。退出码 0，stdout 精确一行 `SEAM_R1_BG_PROBE_OK`。探查会话 `01a2255e-93b2-77f3-b4e0-71dc168bf903` **不是**开制会话，之后未 resume。
- Blender `--version`（无 GUI）：官方便携 `C:\Users\Administrator\blender\blender-5.2.4-windows-x64\blender.exe` 输出 **Blender 5.2.4 LTS**（build 2026-11-10，hash `cd5dc428cce1`，branch blender-v5.2-release）。zip SHA 仍为 `bbd78f8931dc940444da4ff2983374930f9f5c092ae0e330588e9760bb9d967c`。未用已装 5.2.1。
- 二者都通过，因此留在公司 PC 开制，未改走 Mac。

## 2. Mac

未改走。未解压、未下载、未触碰 `/Applications/Blender.app`，未用 5.3.0 Alpha，未用 `~/.local/bin/codex`，未用 006 实现目录。

## 3. HEADER_OK

- 时刻：**2026-11-29 11:55:38 Asia/Shanghai**
- 建议截止：HEADER_OK+90 分钟 = **2026-11-29 13:25:38 Asia/Shanghai**
- session id：`01a22570-c9e8-7b61-b4ff-96a72da44129`（新会话）
- 确认无 `--resume`：runner 启动参数与现场 cmd/codex 命令行均为 `exec --ignore-user-config --skip-git-repo-check -s danger-full-access -m gpt-6.2-astra -c model_reasoning_effort=ultra -c service_tier=default -c project_doc_max_bytes=0 ...`，无 `--resume`，无 priority。开制沙箱沿用该机 RG6 hop2 已跑通的 `danger-full-access`（探查用的 workspace-write 未当作开制策略）。
- HEADER 原文（`HEADER_SEAM_R1_RAW.txt` SHA `1b2ee6867b4629db9eb83b60dfb7ec2e73fd7d2b2d0e22b7e4fce4373fc7a7df`）：

```
OpenAI Codex v0.171.0-alpha.13.2
--------
workdir: C:\Users\Administrator\k2_replica\K2_007A01_seam_r1
model: gpt-6.2-astra
provider: openai
approval: never
sandbox: danger-full-access
reasoning effort: ultra
reasoning summaries: none
session id: 01a22570-c9e8-7b61-b4ff-96a72da44129
--------
```

- runner 核验文件 `HEADER_SEAM_R1.txt`（SHA `2426d4171e60321e67cb1a53ea282bab88875e79f28304c4fa389c407eadea41`）：`result=HEADER_OK`，expected=gpt-6.2-astra/ultra/default；HEADER 无 service_tier 行（`speed=not_in_header`），default 由启动参数确认。
- 实际机器与 W：公司 PC BJQJPC-0853 / machineId `d812de87-cbd5-4df2-999c-d02ba6616ca1` / COMPUTERNAME `WIN-GBFB1H6D049`；W=`C:\Users\Administrator\k2_replica\K2_007A01_seam_r1`；工作副本=`W\work\K2_007A01_seam_r1.blend`。
- PID：runner=63108（powershell）；wrapper_cmd=54380（cmd）；codex=65592；codex_code_mode_host=25860；mcp_cmd=38232；mcp_for_blender=55700；mcp_python=64244,60232；Blender=63020。
- Blender：官方便携 5.2.4 LTS，`--background --factory-startup`，host_ready 2026-11-29 11:54:37 Asia/Shanghai。
- 9876 owner：`127.0.0.1:9876` LISTENING，owner=63020（本任务宿主 Blender）。
- 锁：
  - 盒上新锁 `/workspace/tasks/K2_007A01/RUNNING.lock` state=`running`（见本目录更新后 SHA，写于本报告之后单独列出）。
  - PC 锁 `C:\Users\Administrator\k2_replica\K2_007A01_seam_r1\RUNNING.lock` HEADER_OK 快照 SHA256 `c0e30b2081a4e912cdf5161997a5dd9d3986f779e3affeb4ab9cf17793d95926`（state=running，session 与 header_ok 已写入；心跳仍会刷新，故以快照为准）。
  - 旧盒锁 rename-only 归档为 `/workspace/tasks/K2_007A01/RUNNING.lock.bak_20261129_rg6_hop2_exited_pass`，SHA256 仍为 `97ddb048da879f300a9c8e6004a2d27f5fa23a2d08eccbd0116f3ed4103b5cf9`（5162 字节）。四个指定 bak 未改。
- 关键输入 SHA（现场重核，源未被回写）：
  - BRIEF_SEAM_R1.md `18ef07171ec1101bd2b372daabffa1c1c5ddbec2238d04239ffa40657ce74916`（10540 字节；盒上原件仅 touch 到 2026-11-29 11:32:05，未改字节、未预写截止钟点；W 副本同字节、同时刻）
  - INPUT_LOCKS_SEAM_R1.json `046d541d7019213c02606538b4fec084c157907ff7027c173cf6bc63f5a92a62`
  - 起点 RG6 工作副本源与 W 拷贝均为 `604f8211f606f8e18186d7c94e66f8eee4e672e288e15c4e6c91aaf3e987ea43`
  - 0–26s `2a1c82f0b319922c5ab62d8c0ac9abb04fae84901a1ab2cfb5561d486d05c169`
  - RG6 成片 `e514d241d51f56fcd4bc4c39512dc9fce7470fb4fd4d6b25b8beede0cb05a7f9`
  - 全片预览对照 `32ebe4614b250e0a014d326dc662d5b159a9d153dec7062d495d93ea5538907e`（盒上原件未覆盖；因整文件 CopyFromBox 对约 25MB 回报 unreachable，按 2MiB 分段 CopyFromBox 后在 W\raw 重组并核 SHA 一致，随后删除仅用于传输的临时分段）
  - AGENTS `e3f6632dcd15fd9e1424f33ef153eacaa3c877259eba537993a3ae39fd83f34b`；K2 `6e0eb753a21f6647ee2fbc77847f207b21dfcc562028434f976cd2dfc40c6505`
- runner 留在公司 PC 继续跑。本岗不等 EXIT、不轮询、不建例程。

- 本报告落笔时盒上新 RUNNING.lock SHA256 `a06b10018c106688fb34d7088fa5e5d6375cd2995c0a08234c277a1985d28b33`，3663 字节。
