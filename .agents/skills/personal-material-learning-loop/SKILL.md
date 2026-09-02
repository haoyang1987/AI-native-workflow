---
name: personal-material-learning-loop
description: Optimize the user's shared personal material-learning workflow on main, or run, continue, and review a K1, K2, or neo project loop from evidence through assets, results, and feedback. Use for shared workflow governance or an end-to-end project loop; not for a one-off lookup, material explanation, or isolated generation request.
---

# Personal Material Learning Loop

Treat Codex as the orchestrator, DataLens and AdClaw as separately auditable data/evidence providers, Ignis as an asset/agent provider, and the user as the owner of project mapping, creative judgment, cost, rights, and external writes.

## Select the operating mode

Read the repository `AGENTS.md` and [task contract](../../../docs/task-contract.md), then choose from the checked-out branch:

- On `main`, use **shared optimization**. Maintain reusable Skills, templates, capability contracts, and user-approved personal policy. Do not create a project run or import project facts.
- On `project/K1`, `project/K2`, or `project/neo`, use **project execution**. Read `PROJECT.md` and [run contract](references/run-contract.md); write project facts and artifacts only to `PROJECT.md` and `runs/`.
- On any other branch, stop and report the mismatch.

## Shared optimization

1. Separate confirmed user preferences, capability facts, and evidence-backed learning candidates.
2. Keep one source of truth on `main`; distribute a verified commit to project branches instead of copying prompts between tasks.
3. Accept project feedback only with source runs, scope, failure conditions, and a proposed scheduling change. Register it as pending; promote it only after explicit user confirmation.
4. Audit imported bot or historical memory before routing it: stable preferences become candidates, project facts stay on the matching project branch, and capability contracts go to `docs/`. Preserve conflicts and provenance; do not commit raw secrets or unrelated chat history.
5. Record external capability contracts without credentials. Mark unverified platform behavior, including Ignis self-evolution, as pending rather than inferring it.
6. Validate changed Skills and templates, then provide the shared baseline commit to each project task.

## Start project execution safely

1. Resolve the project from `PROJECT.md` and [project routing](../../../docs/project-routing.md). For K1, select AdClaw `koa` and require an explicit Global, Legion, PC, or other business scope. For K2, do not alias `gamecode=k2` to `koa`; only use KOA semantic material capabilities after ownership is verified, and keep AdClaw data queries blocked until registration. For neo, keep project-dependent AdClaw calls blocked until mapped. Never invent a mapping.
2. Initialize `runs/<run-id>/` from `templates/run/`. Freeze the shared baseline commit, goal, `business_scope`, CLI versions, project mapping, data routes, and known inputs before analysis.

## Run the loop

1. **Market evidence.** Call the narrowest authorized DataLens or AdClaw read-only route. When both providers can answer the same data question, align project, business scope, dates, timezone, attribution window, mature cohort, dimensions, and metric definitions before running them independently. Record facts in `market-evidence.jsonl`, preserving provider, source, observation time, scope, completeness, and uncertainty. Keep facts, inferences, and hypotheses separate.
2. **Directions.** Decompose candidates into weighted art style, theme, combat, and gameplay tags using structured fields before caption text. Classify each as mature, cross-boundary, or blank-space. Prefer a mature base with a cross-boundary or exclusive hook. State the product-acceptance hypothesis.
3. **Concepts.** Produce testable concepts with a three-second hook, audience, channel role, lifecycle, four-dimensional tag mix, success signal, and falsifier. Obtain human selection before production.
4. **Assets.** For direct generation, follow the local `ignis-cli` Skill and use `imagine` by default; use `ask` for platform Skills, business tasks, or multi-step Agent work. Use asynchronous execution when supported. Assign a workflow-local `asset_id`; record available generation, Session, Turn, provider file, and Canvas references plus an input hash. Store an Ignis `file_id` as `provider_file_ref`, not as the enterprise-stable `file_id`. After human selection and QC, record the stable file identity/checksum when available, then the automatic numbering system's `material_number` and `material_id`; never invent them. One `material_number` may contain multiple `material_id` variants, and one `material_id` may have multiple manifest rows for file roles or encodings. Generation success is not market validation.
5. **Test plan.** Define channel role, capped budget, stop loss, mature-cohort rule, same-source D30/D3 ratio, front-end metrics, retention, back-end acceptance, and product goal. Campaign naming may be prepared, but no campaign, upload, budget, or publish write is executed without explicit approval for that action.
6. **Results.** Record complete and failed outcomes. Treat DataLens/AdClaw agreement as cross-support only when both calls succeeded, were complete, and used the same scope and definitions. Preserve one-sided results and disagreements; diagnose definitions, latency, filters, permissions, pagination, and truncation instead of averaging. Do not use early ROI alone to reject slow-burn high-multiplier directions. Do not scale solely from front-end ROI.
7. **Learning.** Attribute results at tag level, update direction priority, define the next batch, and write one falsifiable learning candidate. Append personal workflow feedback with evidence, scope, failure conditions, and a proposed scheduling change. Leave cross-project registration and promotion to the shared optimization task; never edit `personal/POLICY.md` from a project task.

## Finish only when

- Every required run artifact exists and evidence is traceable.
- Unknowns and unverified claims remain labeled.
- Human decisions, external writes, costs, and QC status are explicit.
- The next iteration follows from results rather than from aesthetic preference alone.
