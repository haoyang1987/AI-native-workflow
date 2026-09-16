---
name: ignis-cli
description: Create, continue, inspect, or automate creative work with the Ignis CLI, including Ignis assets, sessions, and async tasks. Use when Ignis is requested or already established as the task's provider.
metadata:
  source: https://ignis-cli-config.funplus-marketing.ai/skill.md
  source_sha256: 7814492f67d85ca7f6f3cb98a4751dcc116e1eca69cd9771394e64362cfee4bf
  local_adaptation: "2026-09-15: task-based references; scoped authorization and completion preserved"
---

# Ignis CLI

Use only when Ignis is requested or established as this task's provider. A creative request alone does not select Ignis. This is a local adaptation; metadata identifies the imported upstream, not this edited file's checksum.

Follow the current request and [workspace authorization](../../../AGENTS.md#外部动作授权). Reuse explicit scoped authorization; missing authorization pauses only the affected action. Reading this Skill does not authorize installation, upgrade, upload, generation, or replacement. Never read or expose raw credentials or temporary configuration links.

## Select the route

| Required outcome within Ignis | Route | Read when needed |
|---|---|---|
| Direct image/video/audio files, known model, no Agent planning or canvas | `imagine` | [Generation](references/generation.md) |
| Platform Skill, media analysis/tools, multi-step planning, session continuation or canvas | `ask` | [Sessions and Skills](references/sessions.md) |
| Observe or recover a submitted turn/task; retrieve completed results | Use saved IDs; do not resubmit | [Async results](references/async-results.md) |
| Upload/attach references, media roles, reuse files or inspect asset URLs | File workflow | [Files](references/files.md) |
| Authorized installation/upgrade, environment failure, less common flags | Relevant CLI help | [Maintenance](references/maintenance.md) |

Read only the references needed by the current operation. Generation or a slow `ask` also needs async results; media inputs need files. Inspection alone does not load generation or installation instructions. Do not read all references as a preflight.

## Execution invariants

- `ignis <command> --help` is the current argument contract. Read the relevant generation philosophy on first use or when version/input contracts change; reuse still-applicable observations within the task.
- Direct generation requires a model. Do not infer accepted resolution or input media from a model name, or probe capability with a paid trial.
- `imagine` bypasses platform Skills and has no session/canvas. `ask` runs the Agent with those capabilities. Discover a specific platform Skill only when needed and its availability is unknown; ordinary continuation and media tools do not require Skill discovery.
- Prefer existing `file_id`s. Local file attachment uploads data and needs that action's authorization. Freeze reference roles and inputs before submission.
- Reuse the known session for continuation. A session is single-flight; a cwd default is not proof of project ownership. Keep explicit session/turn IDs when multiple contexts exist.
- Prefer `--no-wait` for imagine and `--async` for slow ask operations. Save actual task/turn/session/file/canvas references as they arrive. An Agent turn may only have submitted a backend task.
- When completed assets are requested, track the actual backend task through terminal status and retrieve outputs; when submission alone is requested, its receipt is the completion boundary. A timeout is not evidence that submission failed: inspect the saved task before any retry. Keep waits bounded and provide meaningful progress.
- Record input and current authorization before generation. IDs unsupported by a route are N/A; expected but missing IDs are pending. Human QC remains pending until inspection; generation success does not establish creative or market effectiveness. Keep detailed IDs in the run record and present concise artifact links to the user.

## Completion

Deliver the requested inspection, submission, or completed assets with its actual limits. Do not add a full project loop, environment inventory, upgrade, or new session to a one-off request. Preserve these local boundaries when adapting a future upstream version.
