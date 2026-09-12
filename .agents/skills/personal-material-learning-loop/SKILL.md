---
name: personal-material-learning-loop
description: Optimize the user's shared personal material-learning workflow on main, or run, continue, and review a K1, K2, or neo project loop from evidence through assets, results, and feedback. Use for shared workflow governance or an end-to-end project loop; not for a one-off lookup, material explanation, or isolated generation request.
---

# Personal Material Learning Loop

Treat Codex as the orchestrator, DataLens and AdClaw as separately auditable data/evidence providers, Ignis as an asset/agent provider, and the user as the owner of project mapping, creative judgment, cost, rights, and external writes.

## Select the operating mode

Choose the mode from the checked-out branch and apply the repository `AGENTS.md` and relevant [task contract](../../../docs/task-contract.md) sections. The user's current request determines the authorized stages and deliverable; selecting this Skill does not start the whole loop.

- On `main`, use **shared optimization**. Maintain reusable Skills, templates, capability contracts, and user-approved personal policy. Do not create a project run or import project facts.
- On `project/K1`, `project/K2`, or `project/neo`, use **project execution**. Read `PROJECT.md`, then [project execution](references/project-execution.md) before project-dependent work. That reference supplies the stages and run contract. Write project facts and artifacts only to `PROJECT.md` and `runs/`.
- On another branch, continue authorized read-only review. Pause project-dependent calls and writes until project identity and branch responsibilities are resolved; do not switch branches or bypass project isolation to satisfy the Skill.

## Shared optimization

1. Separate confirmed user preferences, capability facts, and evidence-backed learning candidates.
2. Keep one source of truth on `main`. When publication is authorized, distribute a verified commit under the task contract instead of copying prompts between tasks.
3. Accept project feedback only with source runs, scope, failure conditions, and a proposed scheduling change. Register it as pending; promote it only after explicit user confirmation.
4. Audit imported bot or historical memory before routing it: stable preferences become candidates, project facts stay on the matching project branch, and capability contracts go to `docs/`. Preserve conflicts and provenance; do not commit raw secrets or unrelated chat history.
5. Record external capability contracts without credentials. Mark unverified platform behavior, including Ignis self-evolution, as pending rather than inferring it.
6. Validate the changed Skills, templates, and references with targeted checks. Commit and distribute a shared baseline only when the user has authorized publication under the [distribution contract](../../../docs/task-contract.md#下发契约); otherwise deliver the requested review or local changes and state their status.

## Completion by mode

- **Shared optimization:** deliver the requested review or local shared-file changes, with applicable validation and any remaining limits. Project run artifacts, production QC, and market results are not required for this mode. Commit and distribution status must match what actually happened.
- **Project execution:** the artifacts required for the authorized stages exist and their evidence is traceable. Mark stages outside the request as not started or not applicable in `run.md`; do not create empty results to complete the full-loop file list. Report any unfinished required stage and its actual blocker.
- **Both modes:** label unknowns and unverified claims; report human decisions, external writes, costs, and QC status when applicable. A generation result can be delivered as generated and awaiting QC without claiming market validity. When results and iteration are within scope, derive the next iteration from those results.
