# 派活附加裁定说明 · K2_007A01 SEAM_R1 hop=2（只读）

- 来源：Jarvis 2026-11-29 约 15:45 Asia/Shanghai 总控派活；父端 15:47 复算后交素材制作开全新会话。本文件只放在工作目录供本轮只读，不得改盒上或 W 内 `BRIEF_SEAM_R1.md` / `INPUT_LOCKS_SEAM_R1.json` 的字节。
- Jarvis 已独立核收 hop1 官方 EXIT=FAIL（runner_gate=PASS）。hop1 因当时按 BRIEF 第 6 条原文把「公司 PC 仍锁屏」写成机位 ASK 而在预检停住；无全片，out 为空，工作副本仍是 11-28 起点 `604f8211f606f8e18186d7c94e66f8eee4e672e288e15c4e6c91aaf3e987ea43`。
- 本裁定覆盖 BRIEF 第 6 条在「已经开制并 HEADER_OK」之后再因同一锁屏停住的适用。11:25 换路与 11:55 HEADER_OK 已在仍锁屏的公司 PC 后台开制；锁屏禁的是抢前台和解锁，不是禁后台 CLI。本轮不得再因同一锁屏 ASK 机位，不得改派 Mac，不得改到家里电脑，不得叫醒浩洋，不得解锁，不得抢前台。
- 必须在仍锁屏的公司 PC BJQJPC-0853 后台继续完成：接缝修复（只改 S07：全片 781–960 / RG6 0.000s–6.000s，180 帧；后半开头迁就已冻前半；S08–S10 从已锁 RG6 成片流拷，切点 6.000s，不用 BRIEF_RG6 的 6.5s）+ 官方拼全片 + G5。接缝段未过门禁止拼全片。若 6.000s 不够自然过渡则 ASK 停，不得自行延长到 S08。穿插=0 优先于装饰性过渡，冲突 ASK 停。G5 用 ffplay 静音 1.0x，禁止 `-autoexit`。
- 本轮是 hop=2 全新会话，禁止 `--resume`（含 hop1 `01a22570-c9e8-7b61-b4ff-96a72da44129`、探查 `01a2255e-93b2-77f3-b4e0-71dc168bf903` 及更早禁名单会话）。W 仍是 `C:\Users\Administrator\k2_replica\K2_007A01_seam_r1`。可复用仍活的官方 5.2.4 宿主；不要杀他任务或抢无关端口。不改已通过的 0–26s，不开上色 / Seedance / 发布。官方 EXIT + G5 一次交回；FAIL/ASK 不要自行再开一轮。
- hop1 ASK 磁盘 SHA 以 `93390ce1ddba4d2463bbb7636412e2143bfe8294e9b9329507bf0446c6cd7c7b` 为准；不要「修正」hop1 原件（EXIT.evidence / STATUS 文末的 `edac803b…` 与磁盘不一致，保持原样）。
