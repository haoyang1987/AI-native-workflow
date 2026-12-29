# K2_006A01 G3_PHYS · G5 补实时静音回放

只读本 BRIEF + `_rules/AGENTS.md` 第 6 节 + `_rules/K2.md`。不要读 TASK 历史。一会话只做本阶段。流程 skill 口径：`codex-dispatch`、`blender-greybox-delivery`（本轮止于 G5 回放补证据，不启 Blender）。

## 档位与宿主
- 档位：`gpt-6.1-sol max`；speed=default；priority 一律不开。hop=1。
- 公司 PC BJQJPC-0853。工程目录（已有，沿用，不要新建、不要覆盖旧 G1/G1_PHYS/G2/G2_PHYS/G3 树）：`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3_phys`
- 本轮**不启动 Blender、不连接 MCP、不重渲、不改 mix、不改工作副本 .blend、不改成片**。
- 新会话，禁止 resume 上一轮 G3_PHYS 会话。HEADER 写出后由派活岗收口；不要向浩洋或 K2 群发。
- 截止时间：HEADER_OK 后 90 分钟（Asia/Shanghai）。

## 锁定 SHA（开工前重算，任一不对就停）
- AGENTS.md：`0b557dc3de500a39318b863997141d89a509b2423734806f58363bfa5723acfc`
- 母版 assembled：`9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297`
- 母版 modules：`17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399`
- G3_PHYS 成片 `out\K2_006A01_g3_phys_L11.mp4`：`043a94f720d0a47fc7e5aa2752b910b60495c38da5d1c213a18822aa4579b39a`（16.000s / 480 帧 / 30fps / 800×1000，无音轨）
- G3_PHYS 工作副本 `work\K2_006A01_greybox_g3_phys.blend`：`6287ef7918a1236900429972d95a8a5d3269974f8ee53ac253ad84512b92cb3c`
- 原官方 FAIL EXIT（只读，禁止改写）：`EXIT_G3_PHYS.json` = `b7ccb1af4b3d85d4ac97cb283abf301263a342ec4ec00f05fe0c989a876e0fe4`（session `01a1d495-2825-7cf1-bef7-dd49dc2db98a`）
- 原官方 validation（只读，禁止改写）：`EXIT_G3_PHYS.validation.json` = `f33f7085a07f308dc1bfac4222ea69c995c2e7c8e3a609c7351f9cd12340370e`
- 改前官方回放脚本 `ref\run_live_playback.py`：`16d52274fa11865673369bc8943995461edbdedec02f20f57476c390ffd052c3`（含 `-autoexit`）
- 改后脚本（**只删** `-autoexit` 这一个参数；计时条件和阈值一律不改）：`11a1773f7b05982c9b6d35b106a781914898ac984c7b312de32e37de6e9b92fb`

其余 22 项已核技术证据（禁止改字节；本轮校验允许其 mtime 早于本会话）：
  - `mp4` `out\K2_006A01_g3_phys_L11.mp4` = `043a94f720d0a47fc7e5aa2752b910b60495c38da5d1c213a18822aa4579b39a`
  - `collision` `qa\K2_006A01_g3_phys_collision_summary.json` = `9d78fef9b8109b78cbe4495317c6ee297c53b98d3490579ebcd11befa7940f8f`
  - `collision_csv` `qa\K2_006A01_g3_phys_collision_frames.csv` = `ebe3c3ede6644ef5c52427315095621cd59670e24718180e73593e2df77dd8b0`
  - `top_S07` `out\K2_006A01_g3_phys_top_S07.png` = `13bb1312707dc13d2ab50785a650c0a8b1bb1bee70af9083bc9f8fdaa88de4aa`
  - `top_S08` `out\K2_006A01_g3_phys_top_S08.png` = `7b4edd22f0e6160479088b10af05b5b4bf8edad931b0b0a9b31a13371e2e4b1d`
  - `top_S09` `out\K2_006A01_g3_phys_top_S09.png` = `3fa3a6d77dcb8e335170ff5be084997da96101805700f9f8375972dc2e82eda4`
  - `top_overview` `out\K2_006A01_g3_phys_top_overview.png` = `cc454f623847b1d2b2d0773d57a33348a24aca7b1171213500d5b5f68cb92a97`
  - `compare_S07` `out\compare\K2_006A01_g3_phys_S07_sidebyside.png` = `e05111fb4a599833a045fcb4651554a734d5e487be13c0a6e9f1ba7f77ba39be`
  - `compare_S08` `out\compare\K2_006A01_g3_phys_S08_sidebyside.png` = `e2500c1edd48aa77053939277b27e8d04ac401238b54dc15ab75fb4099cce4ca`
  - `compare_S09` `out\compare\K2_006A01_g3_phys_S09_sidebyside.png` = `f1232e0fce4e29ae9e9c379f0d51bf26b7961b410e0350c3a29dc4c39b6e6ed8`
  - `greybox_review` `qa\greybox_review.json` = `a2a1f9d31cd026b3720d0eea852866bd37676ed26798bbe0b1ddfdfd4f966d54`
  - `camera_vs_ref` `qa\camera_vs_ref.json` = `ffbd7047ba6ad22ed9b452d5f5f3598dc40ba7726c5214d9ddcc75e26592e1b9`
  - `physics_events` `qa\physics_events.json` = `74e9d7b7e5b23cfca49f5efd58380f82c9cac76646bb5707e092f533471411dc`
  - `physics_bake_summary` `qa\physics_bake_summary.json` = `c35e87cbed0a2edd814709a76557e549f0e478658c9dcd843b6ba05e5c8776e9`
  - `physics_replay_check` `qa\physics_replay_check.json` = `d52222419c5f4b7d476884845b38bc1073d43db203088689052c5daffed267ff`
  - `frame_consistency` `qa\frame_consistency.json` = `2113d53ebf6c1cd6902e7ae9ef4e4766eca1e88e4191b35315ff5cffdb2ee2f2`
  - `camera_visual_review` `qa\camera_visual_review.json` = `0280eea292391433909671964823db86252c5b2bc265eb462da631eef6145354`
  - `input_locks` `qa\input_locks.json` = `d04355e3b9533c7ee0a9dfc7f5c7dd5de77894dd1e213917f0903edf4311df81`
  - `c18_asset_search` `qa\c18_asset_search.json` = `dc7ad2ebea6b5caf3eec1cd99a978d7c9519ecead55a9f6cf6ef69675b8d6858`
  - `work_blend` `work\K2_006A01_greybox_g3_phys.blend` = `6287ef7918a1236900429972d95a8a5d3269974f8ee53ac253ad84512b92cb3c`
  - `keyframe_contact` `qa\keyframe_contact.png` = `ac82ccd524570cc04ee709de9eee72008af453dd449dd3d5a894474faf8b7dff`
  - `small_screen` `qa\small_screen_contact.png` = `a422fcb63b5721db5c6f2e98003918eae8d1d5c18a70ed257ae5d87439632795`

## 要做什么（Jarvis 2026-11-13 20:41 拍板，照办不扩范围）
G3_PHYS 官方 FAIL，27 项一致，只缺 `qa\g5_playback\end.png`。原因：ffplay 加了 `-autoexit`，16s 成片先退出，脚本要求媒体钟到 16.0s 且首截图后再等 16.0s 才采末图。本轮只补 G5。

1. 把上一轮 `qa\g5_playback\` 下已有文件（`start.png`、`result.json`、`ffplay_stderr.log` 等）和 `qa\g5_playback.json` 移到 `qa\g5_playback_g3_phys_fail\`（或带时间戳的备份目录），不要删除、不要改备份内容。官方脚本在该目录已有这些文件时会拒绝开跑。`qa\g5_failure_analysis.json` 可保留原处（只读）。
2. 确认 `W\ref\run_live_playback.py` 已是改后版本（SHA=`11a1773f7b05982c9b6d35b106a781914898ac984c7b312de32e37de6e9b92fb`）。**禁止**再改官方脚本的计时条件和阈值（媒体钟到 16.0s 且首截图后再等 16.0s 才采 `end.png`；`TIMEOUT_AFTER_WALL=60`）。采到 `end.png` 之后，用脚本已有的超时回收（`reap_ffplay`）关 ffplay。改前 SHA `16d52274fa11865673369bc8943995461edbdedec02f20f57476c390ffd052c3` 与改后 SHA `11a1773f7b05982c9b6d35b106a781914898ac984c7b312de32e37de6e9b92fb` 都必须写入 `qa\g5_playback.json`（字段 `script_sha256_before` / `script_sha256_after`）和 STATUS。脚本本身不会写这两个字段：在脚本写出 `qa\g5_playback.json` 之后，只追加这两个字段，不得改动回放事实、截图路径或 SHA。
3. 用该脚本对冻结成片做一次完整实时静音回放：
   `C:\Users\Administrator\AppData\Local\Programs\Python\Python312\python.exe W\ref\run_live_playback.py --expected-sha256 043a94f720d0a47fc7e5aa2752b910b60495c38da5d1c213a18822aa4579b39a --session-id <本 HEADER 真实 id>`
   ffplay 参数须含 `-an -volume 0 -sync video -noframedrop`，**不得**再带 `-autoexit`。可见窗口、静音、1.0x、不跳播。墙钟 ≥16.0s。`end.png` 必须由脚本按原条件真实采到，不许伪造，不得用解码帧、静帧或联系表冒充。
4. 播放前后重算成片与工作副本 SHA，必须仍是 `043a94f7…` / `6287ef79…`。母版、原 EXIT、原 validation 也必须未变。写本轮 `qa\base_sha_before.json` / `qa\base_sha_after.json`（须含母版 assembled/modules、成片、工作副本、原 EXIT、原 validation、改后脚本 SHA）。
5. 若更新 `STATUS.md`，先做带时间戳的备份。STATUS 必须是简体中文 UTF-8，回读无 `?`。先写本轮 G5 补跑结论；记录播放器/命令（确认无 `-autoexit`）、静音、墙钟起止与时长、改前改后脚本 SHA、全部 28 项路径与全长 SHA、冻结项未变。已知问题分 事实/假设/待验证。failures 计数。session 用本 HEADER 真实 id，禁止 `unknown`，禁止复用 `01a1d495-2825-7cf1-bef7-dd49dc2db98a`。官方校验器返回 PASS 之前，不要写「结论：PASS」。
6. 写出本轮 `EXIT_G3_PHYS_G5.json`（**新文件名**），不要改写原 `EXIT_G3_PHYS.json` 及其 validation。stage 必须是 `G3_PHYS_G5`。证据仍按 28 项（check 名与路径与原 G3_PHYS BRIEF §4 相同）：22 项冻结技术证据沿用上列锁定 SHA；本轮必须新鲜的 6 项是 `g5_playback`、`g5_start`、`g5_end`、`STATUS`、`base_sha_before`、`base_sha_after`。`g5_end` 必须有真实文件与全长 SHA。result 只按实际回放：完整实时静音回放完成且 `end.png` 真实采到、冻结项未变，才可 PASS；否则 FAIL。不要 Fin-only。合法 JSON 一次写成（UTF-8 无 BOM）。然后跑官方校验器：
   `powershell -NoProfile -ExecutionPolicy Bypass -File W\_runner\validate_exit.ps1 -Root W -Phase G3_PHYS_G5 -SessionStart <W\logs\SESSION_G3_PHYS_G5_START.txt 里的时间>`
   校验器只会备份/覆写 `EXIT_G3_PHYS_G5.json`，不会动原 EXIT。runner finally 会再跑一次同一校验器并覆写 `EXIT_G3_PHYS_G5.validation.json`，这是预期行为。

## 不要做
- 不要启动 Blender，不要占 MCP（不要监听 127.0.0.1:9876），不要重渲，不要改镜头或物理，不要改工作副本或成片。
- 不要开 007 L4、KOA_18149U01 r3、SCN01 MCP r2、拼 0–40s、Seedance。
- 不要杀外来进程（Codex 桌面 pid 20640/36816、ChatGPT、Echo、遗留）。
- 不要把解码或静帧重新标成实时回放。不要伪造 `end.png`。不要改官方脚本的计时条件和阈值。除删掉的 `-autoexit` 外不要再改脚本。
- 不要向浩洋或 K2 群发中间过程。不要改 `~/.codex/config.toml`。不要删除或改写本 runner 持有的 `RUNNING.lock`。
- 除真实回放等待外，会话内不要 sleep/轮询。将近 1.5 小时或约 150 次调用须在完整子交付处收尾；回放未完成不得写 PASS，不要 Fin-only。
