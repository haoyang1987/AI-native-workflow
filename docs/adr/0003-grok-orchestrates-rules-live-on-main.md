---
status: accepted
date: 2026-12-22
---

# Grok 日常统筹，业务规则只在 main

日常统筹交给 Grok Bot，重活交公司 PC 和 Mac 上的 Codex，Opus 只做不定期评审。以前业务规则分散在 `main` 的 `AGENTS.md`/`docs/` 和 Grok box 的 `_rules/` 两处，内部有冲突（例如试玩默认栈）。现在业务规则只在 `main` 维护，经 PR 由浩洋合并；box 规则只留 Grok 的运维内容并指向 `main`。代价是 Grok 改业务规则要走 PR，换来一个可审阅、可回退的单一来源，任何模型接手都读同一套规则。
