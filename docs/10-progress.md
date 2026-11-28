# Progress

**Snapshot:** 2026-11-28
**Overall:** Milestone 0 complete · Milestone 1 in progress · 6 of 26 phases done · 0 in progress

> **Session paused at 1.2.** Handover:
> [`handover/2026-11-28-phase-1.2.md`](handover/2026-11-28-phase-1.2.md).
> The next session starts with **1.3 Pilot labeling and agreement**.

> Phase count is not effort. Milestone 1 (dataset) is the largest part of the
> work and has only five phases.

## Status summary

| Milestone | Phases | Done | Status |
| --- | ---: | ---: | --- |
| M0 — Foundation and planning | 4 | 4 | **Done** |
| M1 — Dataset v0.1 | 5 | 2 | **In progress** |
| M2 — Baseline and model | 5 | 0 | Planned |
| M3 — Final evaluation and release | 4 | 0 | Planned |
| M4 — API handoff | 4 | 0 | Planned |
| M5 — App handoff | 4 | 0 | Planned |
| **Total** | **26** | **6** | |

## Completed phases

| ID | Phase | Evidence |
| --- | --- | --- |
| 0.1 | Repository foundation | Public repo, MIT license, README, `.gitignore`, only `main` |
| 0.2 | Notebook pipeline | 25-cell notebook, valid nbformat 4.5, all code cells compile |
| 0.3 | Planning docs | `docs/` index + brief, strategy, methodology, architecture, milestones, roadmap, dataset/eval plans, risks, decisions, progress, glossary, phase 1.1 plan, CSV templates, dataset skill |
| 0.4 | Local smoke test | Executed snapshot, 15/15 code cells, 0 errors, 7-class artifacts, TFLite verified |
| 1.1 | Source and license audit | 7 sources: 3 approved (Met, Wikimedia, Leiden), 4 limited (LOC, Gallica, QDL, IA); coverage and access documented |
| 1.2 | Image collection | 703 candidates; all 7 classes ≥ 100; Riq'ah 100 from BYU 1713; manifest 0 errors/0 warnings |

## Collection result (1.2)

| Class | Candidates |
| --- | ---: |
| naskh | 103 |
| thuluth | 100 |
| diwani | 100 |
| kufic | 100 |
| riqah | **100** |
| farisi | 100 |
| maghribi | 100 |
| **Total** | **703** |

- Sources: 603 Wikimedia Commons + 100 Internet Archive / BYU (Riq'ah).
- Licenses: PDM 388, CC-BY-SA 4.0 126, CC-BY-SA 3.0 118, CC0 38, CC-BY 2.0
  12, CC-BY 4.0 11, others 10. No `unknown`.
- Artwork types: manuscript 205, panel 47, architectural 44, object 7, other 400
  (curation in 1.3).
- Validator: **0 errors**, **0 warnings**.
- Local size: 344 MB; images are gitignored.

### Riq'ah correction

The initial 71 Commons Riq'ah candidates were audited and found contaminated:
W.657/W.577/W.661 are primarily **Naskh** (Riq'ah only in headings), and the rest
included modern digital name calligraphy, a letter chart, and architecture
photos. All 71 were excluded (backup in the local archive) and replaced with 100
pages from the BYU Riq'ah manuscript `sharhsadralshari00ubai` (1713, 378 pages).
See ADR-016 and ADR-017. The BYU item has no explicit license; `PDM-1.0` is
assigned by age and must be verified before publication.

## Source audit result (1.1)

| Item | Evidence |
| --- | --- |
| Sources | 7 audited: 3 approved, 4 limited |
| Coverage | Riq'ah 370 Commons category files; Maghribi 142; Diwani 27 (highest risk) |
| Access | Met/Wikimedia verified; LOC/Gallica/QDL/IA documented for manual access |
| Decision | v0.1 uses 7 classes including Maghribi (ADR-013) |

### Source table

| Source | Status | Main finding |
| --- | --- | --- |
| Met Museum Open Access | Approved | CC0; old search API retired (410), use v1.1; 121 "Islamic calligraphy" hits |
| Wikimedia Commons | Approved | Per-file free license; search counts are unreliable: `Category:Riq'a style` 370, `Category:Maghrebi script` 142, `Category:Diwani style` 27. Manual review required. |
| Leiden University Libraries | Approved | CC-BY for non-copyrighted images; strong manuscript collection |
| Library of Congress | Limited | Per-item rights; JSON API 403; 10 requests/min |
| Gallica BnF | Limited | Mostly public domain; commercial reuse may require a fee; per-item check |
| Qatar Digital Library | Limited | Mixed / Crown copyright; per-item check |
| Internet Archive | Limited (used) | BYU Riq'ah manuscript 1713; 100 pages; public domain by age; no explicit IA license; verify |

## Smoke test result

This is **not** a real result. The data is synthetic.

| Item | Value |
| --- | --- |
| Images | 140 (7 classes × 20) |
| Split | 112 train / 28 validation |
| Epochs | 2 head + 1 fine-tune |
| Code cells | 15/15 executed |
| Errors | 0 |
| Validation accuracy | 0.7857 (synthetic, meaningless) |
| Macro-F1 | 0.74 (synthetic, meaningless) |
| Artifacts | `.keras` 29 MB, `.h5` 29 MB, `.tflite` 16 MB, `class_names.json` |
| TFLite check | Input `[1,224,224,3]`, output `[1,7]`, probabilities sum to 1.0 |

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
| HF CLI | 2.5.0 · authenticated as `ridwanafazn` |
| Validator | Pass + error-path test complete |
| Dataset skill | Installed and discovered |
| HF CLI skill | Installed and discovered |

## Current work

**Paused at 1.2.** The next phase is **1.3 Pilot labeling and agreement** on a
140-image sample (20 per class). Planning is ready in
[`plans/1.3-pilot-labeling.md`](plans/1.3-pilot-labeling.md).

## Human actions for the maintainer

| Action | When | Blocking? |
| --- | --- | --- |
| Spot-check 10–20 BYU Riq'ah pages | Before 1.3 | No |
| Verify BYU license with the library | Before public release | No for local work; yes for publication |
| Annotate the 140-image pilot twice (≥ 48h apart) | 1.3 | Yes, for 1.3 |
| Optional: second annotator for 20% sample | 1.3 or later | No; inter-rater is deferred |

## Blockers

| Blocker | Impact | Next step |
| --- | --- | --- |
| BYU license caveat | BYU item has no explicit IA license; PDM-1.0 by age | Verify with BYU before public redistribution |
| Artwork type "other" | 400 candidates need curation | Review in 1.3; remove non-calligraphy |
| Sample access | LOC/Gallica/QDL/IA were not used yet | Manual/browser collection if needed |
| License review | Mixed free licenses; no `unknown` | Keep the per-image manifest; publish attribution |
| Label agreement | Self double-pass is intra-rater, not inter-rater | Run two passes ≥ 48h apart; add a second annotator for 20% later |
| Label rubric not piloted | Agreement unknown | Run the 140-image pilot in 1.3 |

## Next actions

1. **1.3** Select 20 images/class (140) from the 703 candidates and annotate
   them twice (≥ 48h apart); compute intra-rater kappa.
2. **1.3** Curate the 400 "other" artwork-type candidates; remove
   non-calligraphy before training.
3. **Before release** Verify the BYU Riq'ah license and add attribution; keep
   the local archive of the excluded Commons candidates for review.

## Changelog

| Date | Change |
| --- | --- |
| 2026-11-28 | Foundation: public repo, MIT, notebook pipeline |
| 2026-11-28 | Local smoke test; found and fixed the Keras 3 `include_preprocessing` issue |
| 2026-11-28 | Committed executed smoke-test snapshot for output viewing |
| 2026-11-28 | Added the `docs/` planning layer and milestone plan |
| 2026-11-28 | Added dataset skill, license templates, manifest validator, and phase 1.1 plan |
| 2026-11-28 | Source audit first pass: 3 approved, 4 limited; coverage gaps documented |
| 2026-11-28 | Locked v0.1 decisions: HF namespace, CSV annotation, international sources, modern art excluded, self double-pass (intra-rater) |
| 2026-11-28 | Phase 1.1 done; adopted 7 classes including Maghribi (ADR-013) |
| 2026-11-28 | 7-class smoke test: 140 synthetic images, 0 errors, TFLite output `[1,7]` |
| 2026-11-28 | Phase 1.2 done: 703 candidates; all 7 classes ≥ 100; Riq'ah 100 from BYU 1713 (ADR-017) |
| 2026-11-28 | Riq'ah audit: 71 Commons candidates excluded as Naskh/modern contamination (ADR-016) |
| 2026-11-28 | Paused at 1.2; handover + 1.3 plan + kappa script prepared |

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
