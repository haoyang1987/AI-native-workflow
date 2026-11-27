# 各层文件 SHA 与既有差异（2026-11-19 17:15 Asia/Shanghai）

## 现行权威（box，已打进本同步包 canonical/）

| 层 | 文件 | SHA256 | 大小 | 权威 mtime (UTC+8) |
|---|---|---|---|---|
| 通用架构 | `_rules/README.md` | 07ab15dd9a4e9d3864fb4a3a044a8f09ed588b0c858e4fa5ebf19acf1894f19e | 10730 | 2026-11-18 17:24 |
| 通用 | `_rules/AGENTS.md` | 96e8dd079231c590b9d494a7b146a2a330f23c538e1bf9edadc9d28e4b6ed733 | 24088 | 2026-11-18 17:23 |
| 通用试用 | `_rules/TRIAL_20261118.md` | aaf4cd66fe44e664c3ca55658004a2a798a09aafe6629cac17ff2c37610b60e7 | 7476 | 2026-11-18 17:24 |
| 项目 | `_rules/K2.md` | 6e0eb753a21f6647ee2fbc77847f207b21dfcc562028434f976cd2dfc40c6505 | 2884 | 2026-10-30 15:37 |
| 项目 | `_rules/NEO.md` | 3b97c08c39ca65e590383871d8055ce3bf504ad4271097cdd2a8a8f04d020f1a | 1442 | 2026-11-02 10:12 |
| 通用变更记录 | `_rules/CHANGELOG.md` | a341c2032a679e88e1690dd829e034faba4f1aae18d12d96ea833edcae661ab7 | 12324 | 2026-11-18 17:24 |
| 任务 BRIEF | `SLG_CREATIVE_TREND/BRIEF_S0.md` | c1595a8b8e2ab403f1650e98511a1141bbba3e4f01c6a584939c9904d4a8b022 | 2899 | 2026-11-12 14:25 |
| 任务 BRIEF | `SLG_CREATIVE_TREND/BRIEF_S1a.md` | 417fa57a6e6f5dfb5fc196cd50328a0d3e3ab754f649c1ff2a3bea688392b451 | 6903 | 2026-11-13 19:01 |
| 任务 BRIEF | `WWW_OVERSEAS_CREATIVE/BRIEF_S0.md` | fd863da49b6c976de33296b3b6925aae31259c5138a3dd5ee765588b5f68a0a7 | 7475 | 2026-11-18 21:52 |
| 任务 BRIEF | `WWW_OVERSEAS_CREATIVE/BRIEF_S1.md` | 62948563c31d32a7777a9cdd2ef037a7d26f9d6a64550b97301b08d6e8c85e74 | 1545 | 2026-11-18 22:52 |
| 任务 BRIEF | `K1_CLIP_WINRATE/BRIEF.md` | fe07c0db4eadf4342280e5c221843562ac2c2fe746873aad5a22ce78d47621eb | 5217 | 2026-11-10 14:26 |

没有现行 `_rules/K1.md`。不得编造项目规则。

## Mac 上已有、名称相近但不是同一文件（禁止覆盖）

| 路径 | SHA256 | 大小 | mtime (UTC+8) | 说明 |
|---|---|---|---|---|
| `~/.codex/AGENTS.md` | 36e311323c36f36565a95db6a88516683f69e7c3c1af6131b7b892cbbca933e9 | 9475 | 2026-09-11 00:00:50 | 全局用户规则《全局协作规则》。本轮明确禁止覆盖 |
| `~/Documents/ChatGPT/AI 工作台/AGENTS.md` | a01eaeba3e03e185eaf8564652fc19aaad7841d3fa89c0e171da771028f33f4c | 7952 | 2026-09-20 11:32:16 | 工作台既有定制（Taskboard 工作流等），且相对 HEAD 已有本地修改 |
| `~/Documents/ChatGPT/AI 工作台/README.md` | 2ab46bf12c8e1302c6e2bf883d515e957c1eb48536cfff0b20b3c28b5da668e1 | 4747 | 2026-09-20 11:50:35 | 工作台既有 README，与规则层 README 不是同一文件，已有本地修改 |
| 工作树 1727/de7d/bff3 的 `AGENTS.md` | f176ea70a49541676fd377c38c2351dc8536e2b2291682f211baf016889df14c | 5978 | 2026-09-05 | 更旧的工作台 AGENTS，与主 checkout 和现行 `_rules/AGENTS.md` 都不同 |
| 上述工作树 `README.md` | 7257fae74488e8fc8e1fc00e6593c32c4884e92e4f058e68c6d2c6e7416a00ca | 3569 | 2026-09-05 | 同上，更旧定制 |

冲突策略：这些文件一律停止，不覆盖、不合并。若要加指针，必须由父端/Jarvis 审过精确补丁后再落。

## 已在 Mac 且与权威精确一致（无需再写）

| 路径 | SHA256 | 结果 |
|---|---|---|
| `~/Documents/ChatGPT/AI 工作台/research/SLG_CREATIVE_TREND/BRIEF_S0.md` | c1595a8b… 与权威一致 | 已同步，本轮未改 |
| `~/Documents/ChatGPT/AI 工作台/research/SLG_CREATIVE_TREND/S1/BRIEF_S1a.md` | 417fa57a… 与权威一致 | 已同步，本轮未改 |

注意：这只存在于主工作台 `research/`（未入库）。三个相关 Codex 工作树里没有 `research/` 目录，因此「K1｜市场机会洞察」当前 cwd（1727）默认看不到这两份 BRIEF，除非另加路径或再复制。

## 未在目标工作区出现的权威文件

现行 `_rules/*`、`WWW_OVERSEAS_CREATIVE` 的 BRIEF、`K1_CLIP_WINRATE/BRIEF.md` 均未出现在主工作台或三个工作树中。市场会话工作树仅有产物目录 `runs/20261118-wild-water-world-overseas/`（无 BRIEF）。把这些作为新入口写入，属于新增规则入口，须父端先审。
