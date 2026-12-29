# Run Contract

For a new authorized project attempt, create one directory with a stable identity. Continue that directory for follow-up work on the same attempt. The full loop can use the files below; record authorized stages and completion criteria in `run.md`, and create the other files only when their stages apply:

```text
runs/<YYYYMMDD-HHMM-short-goal>/
├── run.md
├── market-evidence.jsonl
├── directions.md
├── concepts.md
├── asset-manifest.csv
├── rights-ledger.csv
├── test-plan.md
├── results.md
├── insight.md
└── personal-feedback.md
```

Copy the matching files from `templates/run/`; do not link to the templates. Record stages outside the request as not started or not applicable in `run.md`, rather than creating empty result files. Updates are append-oriented: correct an earlier claim by recording the correction and reason instead of silently erasing the history.

## Required identifiers

- `run_id`: stable and unique inside the project branch.
- `project_key` and `business_scope`: freeze the project and package/data boundary before any project-dependent call. Record the selected DataLens/AdClaw route and why any route is blocked.
- `evidence_id`: stable reference used by direction and conclusion documents.
- `concept_id`: stable across concept, production, test, and result files.
- `asset_id`: workflow-local identity assigned before formal material numbering. One concept can produce multiple assets.
- Provider generation/task IDs plus Ignis `session_id`, `turn_id`, provider file reference, and `canvas_id`: record actual values when returned. Mark unsupported fields N/A and expected fields not yet returned as pending; `imagine` does not acquire session/canvas IDs merely to fill this manifest. Record inputs and authorization before submission, then human QC after the generated media can be inspected; until then QC is pending. Never record credentials or signed/temporary access URLs. An Ignis `file_id` is stored as `provider_file_ref` in this cross-system contract.
- Enterprise `file_id` and checksum: record only when a stable file service assigns them; never infer them from a filename or provider handle.
- `material_number` and `material_id`: record only after the automatic numbering system assigns them. `material_number` is the work container; each `material_id` is a deployable variant and becomes the downstream aggregate key. One `material_id` may map to multiple file roles or encodings represented by multiple manifest rows.

Identity continuity is `concept_id → asset_id / generation_id / provider_file_ref → file_id → material_number / material_id`. Preserve the pre-number identifiers after `material_id` exists so results remain traceable to the producing concept and generation.

For data evidence, record provider, query or request hash, observation cutoff, timezone, attribution window, dimensions, filters, row count, pagination/truncation state, and success/failure separately for DataLens and AdClaw. A comparison is not a cross-check unless both sides are successful, complete, and definition-aligned.

## Status vocabulary

Use `draft`, `waiting_human`, `approved`, `running`, `complete`, `failed`, or `stopped`. A completed generation is only `asset_generated`; it is not `validated` until the declared test and back-end acceptance checks are complete.

## Learning boundary

Project conclusions stay in the project branch. A cross-project candidate must cite one or more runs, state scope and failure conditions, and remain in project feedback until the shared optimization task reviews it. Only user-accepted process preferences may be registered and promoted on `main`.
