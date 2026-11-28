# Milestones and Phases

**Plan version:** 1.0 · **Last updated:** 2026-11-28
**Total:** 6 milestones · 26 phases · **6 done** · **0 in progress** · **20 planned**

A **milestone** is an outcome. A **phase** is a deliverable with acceptance
criteria. A phase is done only when it has evidence.

> Phase completion is not effort completion. Milestone 1 (dataset) is the
> heaviest part of the project, even though it has only five phases.

## Summary

| Milestone | Focus | Phases | Done | Status | Target window |
| --- | --- | ---: | ---: | --- | --- |
| **M0** | Foundation and planning | 4 | 4 | **Done** | Nov 2026 |
| **M1** | Dataset v0.1 | 5 | 2 | **In progress** | Dec 2026 – Jan 2027 |
| **M2** | Baseline and model | 5 | 0 | Planned | Jan – Feb 2027 |
| **M3** | Final evaluation and release | 4 | 0 | Planned | Feb – Mar 2027 |
| **M4** | API handoff | 4 | 0 | Planned | Mar – Apr 2027 |
| **M5** | App handoff | 4 | 0 | Planned | Apr – May 2027 |
| **Total** | | **26** | **6** | | |

## Status counts

| Status | Count |
| --- | ---: |
| Done | 6 |
| In progress | 0 |
| Planned | 20 |
| Blocked | 0 |
| Deferred | 0 |
| **Total** | **26** |

## Milestone 0 — Foundation and planning (Done)

**Outcome:** a public, notebook-first repository with a working pipeline, a
planning layer, and a verified smoke test.

| Phase | Deliverable | Acceptance criteria | Status |
| --- | --- | --- | --- |
| **0.1** Repository foundation | Public repo, MIT license, README, `.gitignore`, notebook-only structure | Repo is public; license detected as MIT; only `main` | **Done** |
| **0.2** Notebook pipeline | 25-cell notebook: audit → split → train → fine-tune → evaluate → export | Notebook valid nbformat 4.5; all code cells compile | **Done** |
| **0.3** Planning docs | `docs/` layer: brief, strategy, methodology, architecture, milestones, roadmap, dataset/eval plans, risks, decisions, progress, glossary, phase 1.1 plan, templates, dataset skill, HF CLI skill, validator | Every doc linked from `docs/README.md`; plan counts consistent; validator tested | **Done** |
| **0.4** Local smoke test | Executed snapshot on synthetic data, 2 + 1 epochs | 15/15 code cells; 0 errors; `.keras`, `.h5`, `.tflite`, `class_names.json`; TFLite inference verified | **Done** |

**Evidence**

- Notebook: [`notebooks/01_khatsphere_ml.ipynb`](../notebooks/01_khatsphere_ml.ipynb)
- Executed snapshot:
  [`notebooks/01_khatsphere_ml.smoke-test.executed.ipynb`](../notebooks/01_khatsphere_ml.smoke-test.executed.ipynb)
- Smoke-test result: 140 synthetic images, 7 classes, 112 train / 28 validation.

## Milestone 1 — Dataset v0.1 (In progress)

**Outcome:** a documented seven-class dataset with licenses, pilot agreement, and
a group-aware split.

| Phase | Deliverable | Acceptance criteria | Status |
| --- | --- | --- | --- |
| **1.1** Source and license audit | Source list with license terms, expected counts, and access method | 7 sources audited: 3 approved, 4 limited; Riq'ah/Diwani/Maghribi coverage flagged; blocked sources documented for manual access | **Done** |
| **1.2** Image collection | Candidate images in `data/raw/<class>/` + manifest | 703 candidates: all 7 classes ≥ 100; Riq'ah 100 from BYU 1713; manifest 0 errors/0 warnings | **Done** |
| **1.3** Pilot labeling and agreement | 140-image pilot, two passes by the same annotator ≥ 48h apart, rubric v1 | Intra-rater Cohen's kappa ≥ 0.70; inter-rater deferred | Planned |
| **1.4** Dedupe and group split | pHash pass, manual review, `splits.csv` | No near-duplicate across splits; groups recorded | Planned |
| **1.5** Dataset card and publish v0.1 | Metadata, splits, dataset card, Hugging Face Dataset | Every image has a license; card complete; version tagged | Planned |

**Gate G1:** all seven classes ≥ 100 images, licenses recorded, intra-rater
agreement ≥ 0.70 (inter-rater deferred). Dataset count is met (703 candidates;
Riq'ah 100 from BYU 1713, ADR-017). Agreement is pending 1.3. The BYU license
caveat must be verified before publication.

## Milestone 2 — Baseline and model (Planned)

**Outcome:** a reproducible transfer-learning model that beats the baseline on
cross-validation.

| Phase | Deliverable | Acceptance criteria | Status |
| --- | --- | --- | --- |
| **2.1** Baseline | Majority-class and embedding baseline | Baseline metrics reported with the same folds | Planned |
| **2.2** Transfer-learning head | EfficientNetB0 frozen, head trained | 5-fold CV macro-F1 reported; training curves saved | Planned |
| **2.3** Fine-tuning | Top 30% unfrozen, low learning rate | Fine-tuned model compared with head-only | Planned |
| **2.4** Error analysis and ablation | Confusion pairs, Grad-CAM, backbone/augmentation ablation | Top errors explained; at least two ablations | Planned |
| **2.5** Model card and artifact | `.keras`, `class_names.json`, model card | Artifact published; card includes metrics and limits | Planned |

**Gate G2:** cross-validation macro-F1 ≥ 0.78.

## Milestone 3 — Final evaluation and release (Planned)

**Outcome:** one honest test-set evaluation and a tagged research release.

| Phase | Deliverable | Acceptance criteria | Status |
| --- | --- | --- | --- |
| **3.1** Locked test evaluation | One-time test metrics | Accuracy, macro-F1, per-class recall, confusion matrix | Planned |
| **3.2** Reproducibility audit | Clean-clone run | Dataset version, seeds, package versions, split hash match | Planned |
| **3.3** Executed snapshot | `01_khatsphere_ml.executed.ipynb` | Outputs viewable on GitHub; source notebook clean | Planned |
| **3.4** Release v1.0 | Git tag, release notes, artifact links | Release references the exact model and metrics | Planned |

**Gate G3:** test set locked and evaluated once. **Gate G4:** artifact published.

## Milestone 4 — API handoff (Planned)

**Outcome:** a separate `khatsphere-api` repository serving the published model.

| Phase | Deliverable | Acceptance criteria | Status |
| --- | --- | --- | --- |
| **4.1** API repo scaffold | FastAPI project, contract, tests skeleton | Repo created; `/health` and `/classes` pass | Planned |
| **4.2** Inference service | Model loader, preprocessing, `/predict` | Real artifact returns top-k predictions | Planned |
| **4.3** Deployment | Docker, Railway, HF Hub weights | Public HTTPS endpoint; health check green | Planned |
| **4.4** Contract and load tests | pytest, sample images, latency/error cases | Contract tests pass; 400/413/415/503 covered | Planned |

**Gate G5:** `/predict` passes contract tests against the deployed API.

## Milestone 5 — App handoff (Planned)

**Outcome:** a separate `khatsphere-app` Flutter client connected to the API.

| Phase | Deliverable | Acceptance criteria | Status |
| --- | --- | --- | --- |
| **5.1** App repo scaffold | Flutter project, theme, navigation | App builds; analyze/test pass | Planned |
| **5.2** API integration | Image picker, multipart upload, result screen | Sample image returns a real prediction | Planned |
| **5.3** UX and error states | Loading, 503, 400, network errors, confidence | All states are user-visible and tested | Planned |
| **5.4** App release | APK/AAB, screenshots, README, demo link | Installable build; screenshots in README | Planned |

## Phase progression table

| ID | Milestone | Phase | Status | Evidence / next action |
| --- | --- | --- | --- | --- |
| 0.1 | M0 | Repository foundation | Done | Public repo, MIT, only `main` |
| 0.2 | M0 | Notebook pipeline | Done | 25-cell notebook, valid nbformat |
| 0.3 | M0 | Planning docs | Done | `docs/` index and 12 documents |
| 0.4 | M0 | Local smoke test | Done | Executed snapshot, 0 cell errors |
| 1.1 | M1 | Source and license audit | **Done** | 7 sources: 3 approved, 4 limited; Riq'ah/Diwani/Maghribi coverage documented; blocked sources manual |
| 1.2 | M1 | Image collection | **Done** | 703 candidates; all 7 classes ≥ 100; Riq'ah 100 BYU; manifest 0 errors/0 warnings |
| 1.3 | M1 | Pilot labeling and agreement | Planned | Needs 1.2 |
| 1.4 | M1 | Dedupe and group split | Planned | Needs 1.3 |
| 1.5 | M1 | Dataset card and publish v0.1 | Planned | Needs 1.4 |
| 2.1 | M2 | Baseline | Planned | Needs 1.5 |
| 2.2 | M2 | Transfer-learning head | Planned | Needs 2.1 |
| 2.3 | M2 | Fine-tuning | Planned | Needs 2.2 |
| 2.4 | M2 | Error analysis and ablation | Planned | Needs 2.3 |
| 2.5 | M2 | Model card and artifact | Planned | Needs 2.4 |
| 3.1 | M3 | Locked test evaluation | Planned | Needs 2.5 |
| 3.2 | M3 | Reproducibility audit | Planned | Needs 3.1 |
| 3.3 | M3 | Executed snapshot | Planned | Needs 3.2 |
| 3.4 | M3 | Release v1.0 | Planned | Needs 3.3 |
| 4.1 | M4 | API repo scaffold | Planned | Needs 3.4 |
| 4.2 | M4 | Inference service | Planned | Needs 4.1 |
| 4.3 | M4 | Deployment | Planned | Needs 4.2 |
| 4.4 | M4 | Contract and load tests | Planned | Needs 4.3 |
| 5.1 | M5 | App repo scaffold | Planned | Needs 4.4 |
| 5.2 | M5 | API integration | Planned | Needs 5.1 |
| 5.3 | M5 | UX and error states | Planned | Needs 5.2 |
| 5.4 | M5 | App release | Planned | Needs 5.3 |

## Current next action

> **Pause point:** 1.2 is complete. Do not start 1.3 in this session; use
> [`handover/2026-11-28-phase-1.2.md`](handover/2026-11-28-phase-1.2.md) and
> [`plans/1.3-pilot-labeling.md`](plans/1.3-pilot-labeling.md) in the new
> session.

Start **1.3 Pilot labeling and agreement** with the 140-image sample. Riq'ah is
now 100 (BYU 1713); verify the BYU license caveat before any public release.

## Change control

- Add a phase only with an ADR or an explicit milestone change.
- Renaming a phase requires updating `10-progress.md` and `05-roadmap.md`.
- A phase cannot be marked Done without evidence (commit, artifact, or report).
- Target dates are planning aids, not commitments.
- If a gate fails, fix the cause before starting the next milestone.

## Related documents

- [Roadmap](05-roadmap.md)
- [Progress](10-progress.md)
- [Risk register](08-risk-register.md)
- [Decisions](09-decisions.md)
