# Khatsphere Documentation

Planning layer for the **notebook-first** Khatsphere research repository.

The execution layer is `notebooks/`. This folder holds the design, strategy,
methodology, milestones, roadmap, risks, decisions, and progress records.

## Start here

| Document | Purpose | Read when |
| --- | --- | --- |
| [`00-project-brief.md`](00-project-brief.md) | Problem, users, goals, scope, success criteria | You need the big picture |
| [`01-strategy.md`](01-strategy.md) | Research, data, model, evaluation, delivery strategy | You need the "why" and "how" |
| [`02-methodology.md`](02-methodology.md) | Operational protocol for data, training, evaluation | You are running the research |
| [`03-architecture.md`](03-architecture.md) | Notebook-first architecture and future API/app handoff | You need the system design |
| [`04-milestones.md`](04-milestones.md) | 6 milestones, 26 phases, acceptance criteria, progress table | You need the plan and status |
| [`05-roadmap.md`](05-roadmap.md) | Timeline, dependencies, critical path, release gates | You need sequencing |
| [`06-dataset-plan.md`](06-dataset-plan.md) | Classes, sources, licensing, annotation, splits | You are collecting data |
| [`07-evaluation-plan.md`](07-evaluation-plan.md) | Metrics, protocol, error analysis, reporting | You are evaluating a model |
| [`08-risk-register.md`](08-risk-register.md) | Risks, impact, mitigation, triggers | You are reviewing the project |
| [`09-decisions.md`](09-decisions.md) | ADR log and decision history | You need to know why something is the way it is |
| [`10-progress.md`](10-progress.md) | Current status, evidence, next actions | You need the latest update |
| [`11-glossary.md`](11-glossary.md) | Terms and definitions | A term is unclear |
| [`plans/1.1-source-audit.md`](plans/1.1-source-audit.md) | Execution plan for the source/license audit | You are starting 1.1 |
| [`plans/1.2-collection.md`](plans/1.2-collection.md) | Execution plan for image collection and candidate curation | You are starting 1.2 |
| [`plans/1.3-pilot-labeling.md`](plans/1.3-pilot-labeling.md) | Execution plan for the 140-image pilot and agreement | You are starting 1.3 |
| [`handover/2026-11-28-phase-1.2.md`](handover/2026-11-28-phase-1.2.md) | Session handover at the end of 1.2 | You are starting a new session |
| [`templates/source-license-matrix.csv`](templates/source-license-matrix.csv) | Source audit matrix | You are auditing a source |
| [`templates/metadata.csv`](templates/metadata.csv) | Per-image manifest | You are collecting images |
| [`templates/annotation-sheet.csv`](templates/annotation-sheet.csv) | Labeling sheet | You are annotating a pilot |

## Tooling

| Tool | Path | Purpose |
| --- | --- | --- |
| Dataset skill | [`.opencode/skills/khatsphere-dataset/SKILL.md`](../.opencode/skills/khatsphere-dataset/SKILL.md) | Source audit, collection, labeling, splits, validation |
| Manifest validator | [`.opencode/skills/khatsphere-dataset/scripts/validate_manifest.py`](../.opencode/skills/khatsphere-dataset/scripts/validate_manifest.py) | Checks files, metadata, licenses, and group splits |
| HF CLI skill | [`.opencode/skills/hf-cli/SKILL.md`](../.opencode/skills/hf-cli/SKILL.md) | Hugging Face Hub operations |
| Data manifests | [`data/README.md`](../data/README.md) | Working source matrix, metadata, and splits |
| Phase 1.1 plan | [`plans/1.1-source-audit.md`](plans/1.1-source-audit.md) | Execution checklist |

## Source of truth

- **Scope and success criteria:** `00-project-brief.md`
- **Plan and phase status:** `04-milestones.md`
- **Current status and evidence:** `10-progress.md`
- **Operational protocol:** `02-methodology.md` + `06-dataset-plan.md` +
  `07-evaluation-plan.md`
- **Why a decision was made:** `09-decisions.md`

If two documents disagree, the more specific document wins, then the decision
log, then the README.

## Status legend

| Status | Meaning |
| --- | --- |
| **Done** | Deliverable exists and meets its acceptance criteria |
| **In progress** | Work has started; acceptance criteria not met yet |
| **Planned** | Scoped but not started |
| **Blocked** | Cannot proceed without an external input |
| **Deferred** | Intentionally postponed; not in the current milestone |

## Update rules

1. Update `10-progress.md` after every phase.
2. Update the phase status in `04-milestones.md` in the same commit.
3. Add an ADR to `09-decisions.md` for any decision that changes scope, data,
   model, evaluation, or repository structure.
4. Do not commit notebook outputs to the source notebook. Commit an
   `*.executed.ipynb` snapshot instead.
5. Keep the source notebook clean and reproducible.

## Language

Documents are written in English for technical clarity. The README and the
milestone/progress summaries include Indonesian notes where useful.
