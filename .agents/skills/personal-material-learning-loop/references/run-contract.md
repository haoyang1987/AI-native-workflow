# Run Contract

Create one immutable directory per attempt:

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

Copy the matching files from `templates/run/`; do not link to the templates. Updates are append-oriented: correct an earlier claim by recording the correction and reason instead of silently erasing the history.

## Required identifiers

- `run_id`: stable and unique inside the project branch.
- `evidence_id`: stable reference used by direction and conclusion documents.
- `concept_id` and `asset_id`: stable across production, test, and result files.
- Ignis `session_id`, `turn_id`, `file_id`, and `canvas_id`: record when returned; never record credentials or signed/temporary access URLs.

## Status vocabulary

Use `draft`, `waiting_human`, `approved`, `running`, `complete`, `failed`, or `stopped`. A completed generation is only `asset_generated`; it is not `validated` until the declared test and back-end acceptance checks are complete.

## Learning boundary

Project conclusions stay in the project branch. A cross-project candidate must cite one or more runs, state scope and failure conditions, and remain `pending` until the user accepts or rejects it. Only accepted process preferences may be merged into `main`.

