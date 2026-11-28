# Progress

**Snapshot:** 2026-11-28
**Overall:** Milestone 0 complete · 4 of 26 phases done · Milestone 1 is next

> Phase count is not effort. Milestone 1 (dataset) is the largest part of the
> work and has only five phases.

## Status summary

| Milestone | Phases | Done | Status |
| --- | ---: | ---: | --- |
| M0 — Foundation and planning | 4 | 4 | **Done** |
| M1 — Dataset v0.1 | 5 | 0 | **Next** |
| M2 — Baseline and model | 5 | 0 | Planned |
| M3 — Final evaluation and release | 4 | 0 | Planned |
| M4 — API handoff | 4 | 0 | Planned |
| M5 — App handoff | 4 | 0 | Planned |
| **Total** | **26** | **4** | |

## Completed phases

| ID | Phase | Evidence |
| --- | --- | --- |
| 0.1 | Repository foundation | Public repo, MIT license, README, `.gitignore`, only `main` |
| 0.2 | Notebook pipeline | 25-cell notebook, valid nbformat 4.5, all code cells compile |
| 0.3 | Planning docs | `docs/` index + brief, strategy, methodology, architecture, milestones, roadmap, dataset/eval plans, risks, decisions, progress, glossary, phase 1.1 plan, CSV templates, dataset skill |
| 0.4 | Local smoke test | Executed snapshot, 15/15 code cells, 0 errors, artifacts, TFLite verified |

## Smoke test result

This is **not** a real result. The data is synthetic.

| Item | Value |
| --- | --- |
| Images | 120 (6 classes × 20) |
| Split | 96 train / 24 validation |
| Epochs | 2 head + 1 fine-tune |
| Code cells | 15/15 executed |
| Errors | 0 |
| Validation accuracy | 1.00 (synthetic, meaningless) |
| Macro-F1 | 1.00 (synthetic, meaningless) |
| Artifacts | `.keras` 28 MB, `.h5` 28 MB, `.tflite` 16 MB, `class_names.json` |
| TFLite check | Input `[1,224,224,3]`, output `[1,6]`, probabilities sum to 1.0 |

Evidence:
[`notebooks/01_khatsphere_ml.smoke-test.executed.ipynb`](../notebooks/01_khatsphere_ml.smoke-test.executed.ipynb)

## Pre-1.1 setup

Completed before starting phase 1.1:

- Custom skill `.opencode/skills/khatsphere-dataset/SKILL.md`
- License policy and labeling rubric references
- Source/license matrix, metadata, and annotation CSV templates
- Manifest validator (`validate_manifest.py`)
- Phase 1.1 execution plan (`docs/plans/1.1-source-audit.md`)
- Hugging Face CLI and `datasets` installed in the local notebook environment
- HF CLI skill installed at `.opencode/skills/hf-cli/SKILL.md`
- Working manifests created: `data/source-license-matrix.csv` (7 sources,
  status `todo`), `data/metadata.csv`, `data/splits.csv`
- Manifest validator tested with a passing fixture and a group-crossing error

### Tooling status

| Tool | Version / status |
| --- | --- |
| Python | 3.12.16 |
| TensorFlow | 2.21.0 |
| Keras | 3.15.1 |
| huggingface_hub | 2.5.0 |
| datasets | 5.2.0 |
| HF CLI | 2.5.0 · **not authenticated** (`hf auth login` needed) |
| Validator | Pass + error-path test complete |
| Dataset skill | Installed and discovered |
| HF CLI skill | Installed and discovered |

## Current work

No phase is in progress. The next phase is **1.1 Source and license audit**.

## Blockers

| Blocker | Impact | Next step |
| --- | --- | --- |
| No real dataset | Cannot train or report real metrics | Start 1.1 and 1.2 |
| License review | Cannot publish restricted images | Prefer PD/CC0; record per-image license |
| Label rubric not piloted | Kappa unknown | Run the 120-image pilot in 1.3 |

## Next actions

1. **1.1** Build the source list with license terms and expected counts.
2. **1.2** Collect at least 100 images per class for the pilot.
3. **1.3** Annotate 120 images with two annotators and compute kappa.

## Changelog

| Date | Change |
| --- | --- |
| 2026-11-28 | Foundation: public repo, MIT, notebook pipeline |
| 2026-11-28 | Local smoke test; found and fixed the Keras 3 `include_preprocessing` issue |
| 2026-11-28 | Committed executed smoke-test snapshot for output viewing |
| 2026-11-28 | Added the `docs/` planning layer and milestone plan |
| 2026-11-28 | Added dataset skill, license templates, manifest validator, and phase 1.1 plan |

## Update protocol

- After each phase: update this file and the status table in
  `04-milestones.md`.
- At each gate: add the evidence and, if scope changed, an ADR.
- Do not report metrics without the evaluation plan's acceptance criteria.
- Keep the source notebook clean; commit an `*.executed.ipynb` snapshot.

## Related documents

- [Milestones](04-milestones.md)
- [Roadmap](05-roadmap.md)
- [Risk register](08-risk-register.md)
- [Decisions](09-decisions.md)
