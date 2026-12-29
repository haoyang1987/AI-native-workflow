# BRIEF · K2_006A01 灰模 G2 r2（只重写合法 EXIT + 重跑校验）
- 日期：2026-11-12（北京时间）；hop=2；派活：素材制作（Grok）；执行：公司 PC BJQJPC-0853 Codex
- 档位：gpt-6.1-sol，reasoning effort=max，speed=default（priority 禁开）——核 SHA、写合法 JSON、重跑校验，不重新设计镜头
- 工程仍 W=`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g2`（不新建目录、不重解包、不重渲）
- 硬门仍以 BRIEF_G2.md sha256=`8ece0c093c8be5e0d05b125d3b9725b57f9b924a94980cc5b5a2774b95fe9b14` 为准；本 BRIEF 只收口 EXIT
- 流程 skill：`codex-dispatch`、`blender-greybox-delivery`。本轮不启 Blender。

## 1. 目标一句话
Jarvis 已核：G2 不能宣称完成。runner 2026-11-12 02:37:16 Asia/Shanghai 收口，`logs\RUNNER_G2_DONE.flag` 为 `rc=0 exit=FAIL`，唯一原因 `EXIT not valid JSON`。`validate_exit.ps1` 解析失败后把 `EXIT_G2.json` 覆写成 FAIL 存根且无备份，原文已不在。Codex 自称 `result=PASS`、sha256=`311183d0ffccbdf309548a0ba720358c6074f1a6676ade79ed90e9a564a027cb` 不作数。证据 SHA、新鲜度、mp4 规格和碰撞门都没跑到；box `/workspace/tasks/K2_006A01/greybox_g2/` 仍空。本阶段只按磁盘实况重写合法 EXIT、修正 STATUS 哈希、给校验脚本加上覆写前备份，用官方脚本重跑校验并把证据拷回 box。不开 Fin-only 改口，不把本轮改成 PASS。

## 2. 先做
- 立刻暂停或删除看守例程「K2_006A01 灰模 G2 收结果」（folder `k2-006a01-g2`），避免每 30 分钟重报同一条 FAIL。
- 确认本任务 runner PID 38004、Codex PID 2424、G2 MCP 宿主 34896 已死；宿主若还在，用既有 `stop_host` 干净退出。不杀 Echo S5d A2 r3 或其他非本任务进程；本轮不需要 9876，不要为 r2 再起 Blender。
- 把 box 锁 `/workspace/tasks/K2_006A01/RUNNING.lock` 改名为 `RUNNING.lock.bak_g2_fail_20261112_0252` 后，再写本轮 G2 r2 锁（`state: running`，带 PID 与心跳）。
- 备份现盘 `EXIT_G2.json`、`EXIT_G2.validation.json`、`STATUS.md`、将跑的 `validate_exit.ps1` 为 `bak_g2_r1_fail_*`。不覆盖 G1，不覆盖本目录 mp4 / blend / qa 产物。

## 3. 改校验脚本（小修，不放宽阈值）
只改实际会跑的 `validate_exit.ps1`：每次即将覆写 `EXIT_G2.json` 之前，先把现文件拷成 `EXIT_G2.json.bak_<时间戳>`。不改母版/G1 锁值，不改必列证据清单，不改 mp4 阈值（800×1000、450 帧、15.0s±0.08、30fps），不改 hits=0，不删现有检查。

重跑时 `-SessionStart` 必须传原生产会话开始时间 `2026-11-12T01:59:15+08:00`（不要传 r2 开始时间），否则未改动产物会被误判 stale。禁止靠改文件 mtime 作弊。

## 4. 盘点并写 EXIT
在 W 上按官方必列证据逐项核存在并重算 sha256（路径相对于 W，EXIT 里写绝对路径）：
- `out\K2_006A01_g2_L10.mp4`
- `qa\K2_006A01_g2_collision_summary.json`
- `out\K2_006A01_g2_top_S04.png` / `_S05.png` / `_S06.png` / `_overview.png`
- `out\compare\K2_006A01_g2_S04_sidebyside.png` / `_S05_` / `_S06_`
- `qa\greybox_review.json`
- `work\K2_006A01_greybox_g2.blend`
- `qa\base_sha_before.json` / `qa\base_sha_after.json`
- `STATUS.md`

同时先核：母版 assembled=`9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297`、modules=`17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399`；G1 blend/EXIT/mp4 仍为 `c3f165efa71221a7d5f5846c23b965216292531010b311a44a6003e344b6d2e3` / `cc7ec20af0d001b8f249311b5587e25ec63b73624e51454174b8d5df5ba78399` / `045c162b59936ea0d7e3dc4c4cc1b2c68d22147675232b0bca62fd68ac0df7c7`；ffprobe 成片规格；collision hits=0；STATUS 简体中文 UTF-8。

- 缺件、规格不符、碰撞非 0、母版或 G1 被改：写诚实的 FAIL EXIT（含原因），拷回 box，报 Jarvis。禁止重渲、禁止改 blend、禁止放宽阈值、禁止把 Codex 自称当 PASS。
- 以上门都能过：用合法 JSON 写 `W\EXIT_G2.json`（UTF-8 无 BOM；用 `json.dump` 或 `ConvertTo-Json` 一次写成；禁止在 JSON 后再追加字面量 `\n` 或其他尾渣）。字段：`result=PASS`，`session`=本轮真实会话 id（禁止 `unknown`），`stage=G2`，`orig_session=01a1cbc3-a448-7071-89bc-248609622149`，`base_sha_before` / `base_sha_after`，`evidence` 每项 `check` + 绝对路径 + 全长 sha256，必须覆盖上述 14 项。不要抄自称 sha `311183d0…`。

STATUS 只改两处：把 `mcp_calls.jsonl` 的旧哈希改成当前磁盘全长；补一句 r2 只重写 EXIT/校验备份，未重渲、未改 blend、未开 G3。然后重算 STATUS sha 写入 EXIT。出现 `?` 乱码须重写。不要先写「结论：PASS」再等校验；官方校验通过后再把结论与 runner 对齐。

## 5. 重跑与回传
用官方（已加备份）`validate_exit.ps1`，`-SessionStart 2026-11-12T01:59:15+08:00`。只有校验 verdict=PASS 才能向 Jarvis 报「校验通过」；Codex 自报不作数。

拷回 `/workspace/tasks/K2_006A01/greybox_g2/`（禁止写入 `greybox_g1/`）：`EXIT_G2.json`、`EXIT_G2.validation.json`、`STATUS.md`、成片 mp4、collision 与逐帧 CSV、`greybox_review.json`、`base_sha_before.json` / `base_sha_after.json`、四张俯视、三张对照、改后的 `validate_exit.ps1`、bak 文件、`RUNNER_G2_DONE.flag`、`codex_G2_exec.log`、工作复制件 sha 记录（blend 太大可只回传 SHA+路径，但 EXIT 必须是磁盘全长）。然后清本任务锁。

007 灰模和 G3 仍不开。今晚不向浩洋或 K2 群发，不推飞书。

## 6. 禁项
不重渲 L10，不渲 L11，不拼 0–24s，不改已批动线，不改母版，不改 G1 工程树，不启第二 Blender，不调用 Seedance，不上传、不发布，不改 `~/.codex/config.toml`，priority 不开。
