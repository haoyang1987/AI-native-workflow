---
name: personal-material-learning-loop
description: Run, continue, or review the user's personal material-learning workflow for K1, K2, or neo from market evidence through tag-level directions, concepts, asset production, test planning, measured results, and feedback. Use for an end-to-end learning loop or its recorded continuation; do not use for a one-off data lookup, material explanation, or isolated generation request.
---

# Personal Material Learning Loop

Treat Codex as the orchestrator, AdClaw as an evidence provider, Ignis as an asset/agent provider, and the user as the owner of project mapping, creative judgment, cost, rights, and external writes.

## Start safely

1. Read the repository `AGENTS.md`, the current branch `PROJECT.md`, and [references/run-contract.md](references/run-contract.md).
2. Refuse to run project work on `main`. Use only `project/K1`, `project/K2`, or `project/neo`.
3. Resolve the project from `PROJECT.md`. If `adclaw_project` is `null` and project data is required, use `adclaw-game-basic-info` to present registered choices and pause for the user's mapping; never invent it.
4. Initialize `runs/<run-id>/` from `templates/run/`. Freeze the goal, scope, CLI versions, project mapping, and known inputs before analysis.

## Run the loop

1. **Market evidence.** Call the narrowest relevant AdClaw read-only Skill. Record facts in `market-evidence.jsonl`, preserving source, observation time, scope, and uncertainty. Keep facts, inferences, and hypotheses separate.
2. **Directions.** Decompose candidates into weighted art style, theme, combat, and gameplay tags using structured fields before caption text. Classify each as mature, cross-boundary, or blank-space. Prefer a mature base with a cross-boundary or exclusive hook. State the product-acceptance hypothesis.
3. **Concepts.** Produce testable concepts with a three-second hook, audience, channel role, lifecycle, four-dimensional tag mix, success signal, and falsifier. Obtain human selection before production.
4. **Assets.** For direct generation, follow the local `ignis-cli` Skill and use `imagine` by default; use `ask` for platform Skills, business tasks, or multi-step Agent work. Use asynchronous execution when supported. Record Session, Turn, File, and Canvas IDs plus an input hash. Require rights and brand QC; generation success is not market validation.
5. **Test plan.** Define channel role, capped budget, stop loss, mature-cohort rule, same-source D30/D3 ratio, front-end metrics, retention, back-end acceptance, and product goal. Campaign naming may be prepared, but no campaign, upload, budget, or publish write is executed without explicit approval for that action.
6. **Results.** Record complete and failed outcomes. Do not use early ROI alone to reject slow-burn high-multiplier directions. Do not scale solely from front-end ROI.
7. **Learning.** Attribute results at tag level, update direction priority, define the next batch, and write one falsifiable learning candidate. Append personal workflow feedback. Never promote a candidate into `personal/POLICY.md` without human confirmation.

## Finish only when

- Every required run artifact exists and evidence is traceable.
- Unknowns and unverified claims remain labeled.
- Human decisions, external writes, costs, and QC status are explicit.
- The next iteration follows from results rather than from aesthetic preference alone.

