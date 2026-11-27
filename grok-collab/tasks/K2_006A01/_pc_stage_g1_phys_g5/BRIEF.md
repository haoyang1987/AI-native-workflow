# K2_006A01 G1_PHYS · G5 补实时静音回放

只读本 BRIEF + `/workspace/tasks/_rules/AGENTS.md` + `K2.md`。不要读 TASK 历史。一会话只做本阶段。

## 档位与宿主
- 档位：`gpt-6.1-sol max`；priority 一律不开。
- 公司 PC BJQJPC-0853。本轮**不启动 Blender、不连接 MCP、不重渲、不改 mix、不改工作副本 .blend**。
- 新会话。hop 记 1。HEADER 写出后报 Jarvis。
- 截止时间：HEADER_OK 后 90 分钟。只允许建一条一次性兜底例程，到点若 EXIT 未收则报 Jarvis「超时未见 EXIT」后自删，禁止续期或改成周期看守。

## 锁定 SHA（开工前重算，任一不对就停）
- AGENTS.md：`0b557dc3de500a39318b863997141d89a509b2423734806f58363bfa5723acfc`
- 母版 assembled：`9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297`
- 母版 modules：`17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399`
- G1_PHYS 成片 `out\K2_006A01_g1_phys_L7.mp4`：`80e3d7eefd240f2b9fa8b24a11d86195be183ce3fe0f1e820a5a8bf39a0b8823`
- G1_PHYS 工作副本：`3ad2ac9b571f0cf181189b59293a002b5a73c6cf2080002a43cc7e7582387c23`
- 原官方 EXIT（只读，禁止改写）：`db41eebb640054f05cb5fbf47adba8cb6e2fa798f39a41a3cd74fe0588f86f3c`（`greybox_g1_phys` 内原 EXIT 文件）

工程目录（已有，不要新建、不要覆盖旧 G1/G2/G3 树）：`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_phys`

## 要做什么
G1_PHYS 官方已 PASS，但当时 G5 只记了 PARTIAL_BEST_EFFORT。本轮只补「可见播放器、正常速度、完整、静音」的实时回放证据。

1. 用已验证的 ffplay 方法（`-an -volume 0 -sync video -noframedrop`，可见窗口，不跳播、不加速）完整播放上述成片一次。
2. 证据写入该树 `qa/`（建议 `qa/g5_playback.json` + `qa/g5_playback/` 下首尾窗口截图与 stderr 日志）。记录墙钟秒数、丢帧、muted、attempt。
3. 播放前后重算成片 SHA，必须仍是 `80e3d7ee…`。母版与工作副本 SHA 也必须未变。
4. 写出本轮 `EXIT_G1_PHYS_G5.json`（新文件名），不要改写原 EXIT、validation、成片、工作副本。result 只按实际回放：完整实时静音回放完成才可 PASS，否则 FAIL，不要 Fin-only。
5. runner 校验通过后把本轮新证据拷回 `/workspace/tasks/K2_006A01/greybox_g1_phys/qa/` 和本轮 EXIT，报 Jarvis。锁清掉。

## 不要做
- 不要启动 Blender / 不要占 MCP。
- 不要重渲、不要改镜头或物理、不要开 G2_PHYS / 拼接 / Seedance / 007 任何阶段。
- 不要把解码或静帧重新标成实时回放。
- 不要向浩洋或 K2 群发中间过程。
