# Progress

**Snapshot:** 2026-11-28
**Overall:** Milestone 0 complete · Milestone 1 in progress · 4 of 26 phases done · 1 in progress

> Phase count is not effort. Milestone 1 (dataset) is the largest part of the
> work and has only five phases.

## Status summary

| Milestone | Phases | Done | Status |
| --- | ---: | ---: | --- |
| M0 — Foundation and planning | 4 | 4 | **Done** |
| M1 — Dataset v0.1 | 5 | 0 | **In progress** |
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

## In progress

| ID | Phase | Evidence |
| --- | --- | --- |
| 1.1 | Source and license audit | 7 sources audited: 3 approved (Met, Wikimedia, Leiden), 4 limited (LOC, Gallica, QDL, IA). Riq'ah/Diwani coverage needs manual review. Sample access checks pending. |

### Source audit first pass

| Source | Status | Main finding |
| --- | --- | --- |
| Met Museum Open Access | Approved | CC0; old search API retired (410), use v1.1; 121 "Islamic calligraphy" hits |
| Wikimedia Commons | Approved | Per-file free license; search counts are unreliable: `Category:Riq'a style` has 370 files, while `Category:Diwani style` has 27. Manual review required. |
| Leiden University Libraries | Approved | CC-BY for non-copyrighted images; strong manuscript collection |
| Library of Congress | Limited | Per-item rights; JSON API 403; 10 requests/min |
| Gallica BnF | Limited | Mostly public domain; commercial reuse may require a fee; per-item check |
| Qatar Digital Library | Limited | Mixed / Crown copyright; per-item check |
| Internet Archive | Limited | Mixed; per-item rights |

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
- Working manifests created: `data/source-license-matrix.csv` (7 sources, first
  pass filled: 3 approved, 4 limited), `data/metadata.csv`, `data/splits.csv`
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

**1.1 Source and license audit** is in progress. License/access first pass is
complete; sample image verification and Riq'ah/Diwani coverage review remain.

## Blockers

| Blocker | Impact | Next step |
| --- | --- | --- |
| No real dataset | Cannot train or report real metrics | Finish 1.1, then start 1.2 |
| Riq'ah coverage | Search hits are 2–5, but the Commons category has 370 files | Manually verify ≥ 100 viable Riq'ah images |
| Diwani coverage | 222 search hits vs 27 category files; highest uncertainty | Confirm ≥ 100 viable images; add a source if needed |
| Sample access unverified | LOC/Gallica/QDL/IA may block automated access | Verify one sample image per source |
| License review | Cannot publish restricted images | Prefer PD/CC0; record per-image license |
| Label agreement | Self double-pass is intra-rater, not inter-rater | Run two passes ≥ 48h apart; add a second annotator for 20% later |
| Label rubric not piloted | Agreement unknown | Run the 120-image pilot in 1.3 |

## Next actions

1. **1.1** Verify one accessible sample image each from LOC, Gallica, QDL, and IA.
2. **1.1** Confirm Riq'ah and Diwani coverage on at least two sources.
3. **1.2** Collect at least 100 images per class for the pilot.
4. **1.3** Annotate 120 images twice (≥ 48h apart) and compute intra-rater kappa.

## Changelog

| Date | Change |
| --- | --- |
| 2026-11-28 | Foundation: public repo, MIT, notebook pipeline |
| 2026-11-28 | Local smoke test; found and fixed the Keras 3 `include_preprocessing` issue |
| 2026-11-28 | Committed executed smoke-test snapshot for output viewing |
| 2026-11-28 | Added the `docs/` planning layer and milestone plan |
| 2026-11-28 | Added dataset skill, license templates, manifest validator, and phase 1.1 plan |
| 2026-11-28 | Source audit first pass: 3 approved, 4 limited; Riq'ah coverage gap flagged |
| 2026-11-28 | Locked v0.1 decisions: HF namespace, CSV annotation, international sources, modern art excluded, self double-pass (intra-rater) |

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
