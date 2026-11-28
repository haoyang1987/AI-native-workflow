# K2_007A01 RG6 预检 ASK 停（未启会话）

- 结论：开工前现场预检未通过，ASK 停，未启 RG6 Codex 会话，未写 007 `RUNNING.lock`，未创建 W，未复制 blend，未建截止/看守例程。
- 时刻：2026-11-28 约 01:52–01:55 Asia/Shanghai（盒上报告落盘见本文件 mtime）。
- 机器：公司 PC BJQJPC-0853，machineId `d812de87-cbd5-4df2-999c-d02ba6616ca1`，已连接。`$env:COMPUTERNAME`=`WIN-GBFB1H6D049`，`hostname` 显示 `BJQJPC-0853`。未使用 Mac。
- 原因：同一台机上已有无关 Codex 活会话（非桌面残留 app-server/exec-server）。按派活要求「有无关 Blender/Codex 活进程则 ASK 停，不杀共享端口或他任务进程」，故不强行开跑。9876 此时空闲，不是旧的「006 r16 占端口」假设。

## 阻断会话（只读取证，未改、未 resume、未杀）

- 工作区：`C:\Users\Administrator\codex-runs\006_workflow_v2_revise_techplan`
- 阶段：REVISE_TECH_PLAN（其 STATUS 自称「修订技术说明，不是实现/能玩/出包/重新冻结」）
- session：`01a21e20-c5bf-7972-a599-7a834fc17977`（其记录称新会话，非 resume）
- 档位：gpt-6.2-astra / ultra / default，priority 未开
- 启动：2026-11-28 01:49:53 Asia/Shanghai
- HEADER_OK：2026-11-28 01:49:57 Asia/Shanghai
- 其自己的建议截止：2026-11-28 03:19:57 Asia/Shanghai（HEADER+90 分钟）
- PID（01:55 仍活）：python/runner `55980`（Start 01:49:53）；codex.exe `66304`（01:49:53）；codex-code-mode-host `49216`（01:50:01）
- 父进程 61632 在取证时已不在（python 成孤儿，但仍活）
- Codex 官方路径：`C:\Program Files\WindowsApps\OpenAI.Codex_26.1120.6357.0_x64__2p2nqsd0c76g0\app\resources\codex.exe`（cli 0.171.0-alpha.13.2）
- 其工作区锁 `state=running`，自注不得碰 007 锁及其他任务锁。本岗未改该锁，只做了只读拷贝。

## 其余预检（通过，仅作记录）

- 盒上无活 `RUNNING.lock`。Jarvis 备份 `RUNNING.lock.bak_20261123_rg5_stale` 仍在，509 字节，mtime 2026-11-23 21:02:44 +08，SHA256 `4ce523284ecbf70a8f5c56f678531bcb0d74cc1dbdce227c94c8d98d1b5882b9`，未改未删。
- 旧 PID 53472 / 35612：不在。
- 9876：无监听、无 owner。
- Blender 进程：无。
- 007 在 PC 上无 `RUNNING.lock`。`K2_007A01_rerender_rg6` 不存在。未回写 RG5/RG4/RG3。
- 桌面残留 Codex（不杀、不接管）：sandbox-service 20552、ChatGPT.exe 44684（均自 2026-11-24 11:03:59）；app-server 9136、exec-server 13572。
- 未动 `/workspace/tasks/K2_006A01/`，未 resume 任何 006 会话，未启 T-2。
- 未建例程、未轮询 EXIT、未联系浩洋/Jarvis/群/飞书。

## 盒上开制依据现场重核（均相符；因预检停，未再往 PC 落盘）

- BRIEF `/workspace/tasks/K2_007A01/BRIEF_RG6.md` 18648 字节，SHA256 `f4b3d817803a1bff2def84a7341b74bf9503ff2485bc7cb5236e773d3a7098db`。未用 `BRIEF_RG6.md.bak_20261124_prereview`。
- INPUT_LOCKS `/workspace/tasks/K2_007A01/INPUT_LOCKS_RG6.json` SHA256 `1d57d6db69aeb7fc93d05e5966969cfa11aac4fffe5790b9091e95bba82cb371`。未用 bak_20261124_prereview。
- 正式评审全文 `/workspace/tasks/K2_007A01/gemini_review_rg5_20261127/FULL_REPLY.md` SHA256 `87730de2982dd297cd92cbc77442c036d3f6299fa32db655301496de5fd736e3`。
- AGENTS.md SHA256 `e3f6632dcd15fd9e1424f33ef153eacaa3c877259eba537993a3ae39fd83f34b`
- K2.md SHA256 `6e0eb753a21f6647ee2fbc77847f207b21dfcc562028434f976cd2dfc40c6505`
- TASK.md SHA256 `3d5b0135a0239fa1f03bb35c3f91b91e526f9f0dc9427897dd372e9963101a14`（76828 字节）。BRIEF 与 TASK 的 mtime_ns 完全相同（2026-11-28 01:38:46.517853447 +08），BRIEF 并不早于 TASK，故未 touch。
- skill 正本（含 frontmatter）：
  - `codex-dispatch` `/home/box/agent-data/workflows/codex-dispatch/SKILL.md` 全文件 SHA256 `bc55aa87a2de7cccb840165f002cc3d5ac76e53f219069322bd1c700b23d1729`（9199），正文 SHA256 `1ad13d0136f19e6a4744565e9588bdcc60e5f1293c0dacc17bbf76ec77a0238b`（8773）
  - `blender-greybox-delivery` `/home/box/agent-data/workflows/blender-greybox-delivery/SKILL.md` 全文件 SHA256 `e33af2a4fa7441e30ad2fb15f8691abc033ddaff962a5c2e48c918288158f16e`（5877），正文 SHA256 `c7cf814c7a0e53f607356b645308f75bbd8925831ee6b7144dd0d5befb67b4cc`（5553）
- 因未开工，未把 skill/BRIEF 拷进 W\_rules，也未建 `_pc_stage_rg6` / `greybox_rg6`。起点 blend 未在本轮重算（W 未建）；权威路径仍为 `C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg5\work\K2_007A01_rerender_rg5.blend`（RG5 树存在，文件存在），锁值 `a608ae64e2d1911f31e26c4a669ea439a16cc44a73ec3740a071033fe38073da` 待下次通过预检后再现场核复制 SHA。

## 建议（交父端，不自行换机、不杀进程、不重开）

- 等该无关会话自己收口（其截止 2026-11-28 03:19:57 Asia/Shanghai），或由父端/Jarvis 确认机上已无无关 Codex 活会话后，再派一次 RG6 预检。
- 不要杀 55980/66304/49216，不要接管其会话，不要动其工作区或盒上 `K2_006A01`。
- 本事件是预检 ASK，不是满载 6 轮，执行岗不换机。

## 证据

- 盒上目录：`/workspace/tasks/K2_007A01/precheck_rg6_20261128_ask/`
- 公司 PC 同源临时目录（只读证据，非任务 W）：`C:\Users\Administrator\k2_replica\_tmp_rg6_precheck`
- 清单与 SHA 见同目录 `SHA_MANIFEST.json`（拷贝后与 PC 源 SHA 一致）。
