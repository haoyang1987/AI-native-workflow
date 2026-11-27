# 规则与 BRIEF 路径清单（2026-11-19 17:20 Asia/Shanghai）

本文件只登记路径和 SHA，不代替 START.md，不编写或更新任务状态，也不恢复任何任务。

## 中央规则包

目录：`/Users/zhaohaoyang/Documents/ChatGPT/AI 工作台/research/_company_rules/`

启动入口：`START.md`（sha256 `ffa600f057340a205d1ab87fc28aeef714576dd7f760b99d1ceffb1d549262ca`）

| 文件 | SHA256 |
|---|---|
| AGENTS.md | 96e8dd079231c590b9d494a7b146a2a330f23c538e1bf9edadc9d28e4b6ed733 |
| README.md | 07ab15dd9a4e9d3864fb4a3a044a8f09ed588b0c858e4fa5ebf19acf1894f19e |
| TRIAL_20261118.md | aaf4cd66fe44e664c3ca55658004a2a798a09aafe6629cac17ff2c37610b60e7 |
| K2.md | 6e0eb753a21f6647ee2fbc77847f207b21dfcc562028434f976cd2dfc40c6505 |
| NEO.md | 3b97c08c39ca65e590383871d8055ce3bf504ad4271097cdd2a8a8f04d020f1a |
| CHANGELOG.md | a341c2032a679e88e1690dd829e034faba4f1aae18d12d96ea833edcae661ab7 |
| START.md | ffa600f057340a205d1ab87fc28aeef714576dd7f760b99d1ceffb1d549262ca |

当前没有 `K1.md`。指针原文备份：`_backup/POINTER.md`（sha256 `3cd1f4738f14bcbbb23b0968cc5d798646f264488742258cd6dc9fb69f2d3162`）。

## 任务层 BRIEF（仅当前、本工作流范围内已有说明）

未复制 TASK 全文。

| 任务 | 本机路径 | SHA256 | 本轮动作 |
|---|---|---|---|
| SLG_CREATIVE_TREND S0 | `research/SLG_CREATIVE_TREND/BRIEF_S0.md` | c1595a8b8e2ab403f1650e98511a1141bbba3e4f01c6a584939c9904d4a8b022 | 已在且与权威一致，未改 |
| SLG_CREATIVE_TREND S1a | `research/SLG_CREATIVE_TREND/S1/BRIEF_S1a.md` | 417fa57a6e6f5dfb5fc196cd50328a0d3e3ab754f649c1ff2a3bea688392b451 | 已在且与权威一致，未改 |
| WWW_OVERSEAS_CREATIVE S0 | `research/WWW_OVERSEAS_CREATIVE/BRIEF_S0.md` | fd863da49b6c976de33296b3b6925aae31259c5138a3dd5ee765588b5f68a0a7 | 本轮按字节写入 |
| WWW_OVERSEAS_CREATIVE S1 | `research/WWW_OVERSEAS_CREATIVE/BRIEF_S1.md` | 62948563c31d32a7777a9cdd2ef037a7d26f9d6a64550b97301b08d6e8c85e74 | 本轮按字节写入 |
| K1_CLIP_WINRATE | 未写入本机 research。box 权威 ` /workspace/tasks/K1_CLIP_WINRATE/BRIEF.md `，sha256 `fe07c0db4eadf4342280e5c221843562ac2c2fe746873aad5a22ce78d47621eb` | 同上 | 仅列索引，不复制、不恢复 |

## 已确认会话接入

| 会话 | thread | 接入情况 |
|---|---|---|
| K1｜市场机会洞察 | 01a07190-b4f6-77d1-8dae-fec4f1f4e7c0 | 中央规则已落在主工作台 `research/_company_rules/`。该会话 cwd 为工作树 1727；因 rollout 在本轮仍写入，未改其 `AGENTS.md`（仍为 sha256 `f176ea70a49541676fd377c38c2351dc8536e2b2291682f211baf016889df14c`）。指针接入待空闲。文件落盘不等于会话已重读。 |
| K1｜素材与产品复盘迭代 | 01a07190-9f99-7d53-87b0-65b20da49559 | 中央规则已落主目录。已在工作树 de7d 的 `AGENTS.md` 末尾追加 POINTER 原文。备份 `_backup/de7d_AGENTS.md.bak_20261119_t1138u`（sha256 `f176ea70a49541676fd377c38c2351dc8536e2b2291682f211baf016889df14c`）。追加后 sha256 `7498ce1b3ba61de15f59111566e28aa82c0e6af226fb2a72fb1671f3d3918c4b`。 |

主工作台根 `/Users/zhaohaoyang/Documents/ChatGPT/AI 工作台/AGENTS.md` 已追加同一 POINTER。备份 `_backup/main_AGENTS.md.bak_20261119_t1138u`（sha256 `a01eaeba3e03e185eaf8564652fc19aaad7841d3fa89c0e171da771028f33f4c`）。追加后 sha256 `a1e57da2696a3a42a5098f489b52a183a501d17222343d2da0fad26b120bbdbc`。未改 `~/.codex/AGENTS.md`。未做 git 提交或推送。

## 会话判断四条落地同步事实（2026-11-19 21:18 Asia/Shanghai）

本轮按 t1152u 授权，把父端已落笔的 AGENTS.md / CHANGELOG.md / START.md 字节镜像到 box 活跃规则和 Mac 已接入中央包。未做 git 提交或推送，未改 GitHub，未发 queue、未启动 Codex、未中断研究。文件落盘不代表任何会话或模型已经重新读取这些规则。

三文件现行 sha256：
- AGENTS.md `9b2e4b358d05dcc5c557595fc87ab5e7f5a840a25aba8cef3320b2b79e764db6`
- CHANGELOG.md `855dc4b9b73c19b702fa37c9cbe2edf5779152aa726d41e32dfc6bd77f48196f`
- START.md `393939185d88cca92b943efd6a82991f8400960eb771a941e09293e5174453f4`

已写入并核验：`/workspace/tasks/_rules/` 上述三份（START.md 为本轮新增）；`/workspace/tasks/_sync_pack_rules_20261119/approved/START.md`；Mac `/Users/zhaohaoyang/Documents/ChatGPT/AI 工作台/research/_company_rules/` 同名三份。

备份：box `/workspace/ops-backups/session-policy-20261119-2112`（AGENTS/CHANGELOG 基线，approved_START 旧入口 `ffa600f057340a205d1ab87fc28aeef714576dd7f760b99d1ceffb1d549262ca`）；Mac `_company_rules/_backup/session-policy-20261119-2112`（同上三份旧内容）。未改 canonical/、notes 草稿、历史快照。

主工作台根与 de7d 根 AGENTS 指针未改，sha256 仍为 `a1e57da2696a3a42a5098f489b52a183a501d17222343d2da0fad26b120bbdbc` 与 `7498ce1b3ba61de15f59111566e28aa82c0e6af226fb2a72fb1671f3d3918c4b`。未写 1727，未改 `~/.codex/AGENTS.md`。
