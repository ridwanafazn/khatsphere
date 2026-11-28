# Decisions (ADR Log)

Architecture Decision Records for choices that affect scope, data, model,
evaluation, or repository structure.

**Format:** status · context · decision · consequences.

## ADR-001 — Notebook-first research repository

**Status:** Accepted (2026-11-28)

**Context:** The 2024 project mixed model training, API, and mobile code. The
original assets were lost, and a full-stack scaffold made the research harder to
inspect.

**Decision:** This repository is notebook-first. `notebooks/` is the execution
layer; `docs/` is the planning layer. API and app code will live in separate
repositories.

**Consequences:** The repo stays small and reviewable. Serving work is gated by a
model artifact. Cross-repo coordination is needed later.

## ADR-002 — Six khat styles, not artefact categories

**Status:** Accepted (2026-11-28)

**Context:** The 2024 README used naskah, mushaf, kontemporer, and dekorasi.
Those categories mix document type, period, and function, and they overlap: a
mushaf is a naskah, and a contemporary work can be decorative.

**Decision:** Classify six script styles: Naskh, Thuluth, Diwani, Kufic, Riq'ah,
Farisi (Nasta'liq).

**Consequences:** The classes are on the same taxonomic level and match the
"identify the khat style" goal. The dataset must be recollected.

## ADR-003 — Classification only, no R-CNN

**Status:** Accepted (2026-11-28)

**Context:** The 2024 proposal mentioned an R-CNN, but the app classifies one
image and the dataset has no bounding boxes.

**Decision:** Use a single-label image classifier. No object detection.

**Consequences:** Simpler data collection and evaluation. If the product later
needs to locate calligraphy in a cluttered scene, add a separate detection stage.

## ADR-004 — No horizontal flip

**Status:** Accepted (2026-11-28)

**Context:** Arabic script is read right-to-left; a horizontal flip creates
mirrored glyphs that do not occur naturally.

**Decision:** Exclude horizontal flipping from augmentation.

**Consequences:** Slightly less augmentation diversity; safer visual semantics.

## ADR-005 — Group split by artwork/source

**Status:** Accepted (2026-11-28)

**Context:** Manuscript collections often contain multiple photos of the same
page; random image-level splits leak near-duplicates.

**Decision:** Split by artwork/source, with a group ID in `splits.csv`.

**Consequences:** More realistic generalisation estimates; requires group
metadata and deduplication.

## ADR-006 — Keras 3 EfficientNetB0 API

**Status:** Accepted (2026-11-28)

**Context:** The local smoke test failed with
`TypeError: EfficientNetB0() got an unexpected keyword argument 'include_preprocessing'`
on TensorFlow 2.21 / Keras 3.15.

**Decision:** Remove `include_preprocessing`. Keras 3 already includes
`Rescaling` + `Normalization` in the EfficientNetB0 graph; feed raw 0–255 RGB.

**Consequences:** The notebook runs on current TensorFlow. The exported model
expects raw 0–255 RGB; the API must follow the same contract.

## ADR-007 — Clean source notebook plus executed snapshots

**Status:** Accepted (2026-11-28)

**Context:** Committing outputs in the source notebook makes it hard to tell
whether the results are current. Running locally is not always convenient.

**Decision:** Keep `01_khatsphere_ml.ipynb` clean. Commit execution snapshots as
`*.executed.ipynb` for viewing on GitHub.

**Consequences:** Outputs are viewable without running anything. The snapshot
must be updated after each real run.

## ADR-008 — Model artifacts are not committed

**Status:** Accepted (2026-11-28)

**Context:** `.keras`, `.h5`, and `.tflite` files are large and change frequently.

**Decision:** Do not commit model binaries. Publish them to Hugging Face Hub or a
GitHub Release, with `class_names.json` and the model card.

**Consequences:** The repo stays small. The API must download the artifact by
repository ID or release URL.

## ADR-009 — Only `main`; API and app are separate repositories

**Status:** Accepted (2026-11-28)

**Context:** Branch-separated API/app work made the landing page show only the ML
branch and created long-lived divergence.

**Decision:** Keep `main` as the only branch in this repo. Create
`khatsphere-api` and `khatsphere-app` as separate repositories when their gates
are reached.

**Consequences:** Clear boundaries and a clean landing page. Cross-repo links are
needed in the README and progress docs.

## ADR-010 — Documentation layer is allowed

**Status:** Accepted (2026-11-28)

**Context:** "Notebook-only" is about execution, not about forbidding planning
documents.

**Decision:** `docs/` is allowed for briefs, strategy, methodology, milestones,
roadmap, risks, decisions, progress, and glossary. It must not contain API/app
code.

**Consequences:** The plan is inspectable and versioned. Docs must be updated with
the phase status.

## ADR-011 — v0.1 uses historical manuscripts only

**Status:** Accepted (2026-11-28)

**Context:** Modern artworks are harder to license, and collecting them would
slow the first dataset. RQ3 compares historical scans with modern art, but that
comparison needs a stable historical baseline first.

**Decision:** v0.1 uses historical manuscripts and calligraphy objects only.
Modern art is deferred to v0.2.

**Consequences:** Licensing is simpler and the baseline is cleaner. RQ3 and the
domain-shift analysis are deferred. The roadmap must reserve time for modern-art
permissions in v0.2.

## ADR-012 — Self double-pass is intra-rater agreement

**Status:** Accepted (2026-11-28)

**Context:** No independent second annotator is available for the pilot. A
self double-pass is still useful for consistency, but it is not inter-rater
agreement.

**Decision:** The same annotator labels the 120-image pilot twice, at least 48
hours apart, blind to the first pass. Report **intra-rater Cohen's kappa**. Add a
second annotator for a 20% sample when available.

**Consequences:** The dataset card must state that label agreement is
intra-rater only. A high kappa measures self-consistency, not agreement between
people. Inter-rater validation remains an open limitation.

## Decision log

| ADR | Decision | Status | Date |
| --- | --- | --- | --- |
| 001 | Notebook-first research repo | Accepted | 2026-11-28 |
| 002 | Six khat styles | Accepted | 2026-11-28 |
| 003 | Classification only, no R-CNN | Accepted | 2026-11-28 |
| 004 | No horizontal flip | Accepted | 2026-11-28 |
| 005 | Group split by artwork/source | Accepted | 2026-11-28 |
| 006 | Keras 3 EfficientNetB0 fix | Accepted | 2026-11-28 |
| 007 | Clean source + executed snapshots | Accepted | 2026-11-28 |
| 008 | No model binaries in Git | Accepted | 2026-11-28 |
| 009 | Only `main`; separate API/app repos | Accepted | 2026-11-28 |
| 010 | Documentation layer allowed | Accepted | 2026-11-28 |
| 011 | v0.1 uses historical manuscripts only | Accepted | 2026-11-28 |
| 012 | Self double-pass is intra-rater agreement | Accepted | 2026-11-28 |

## Related documents

- [Strategy](01-strategy.md)
- [Architecture](03-architecture.md)
- [Milestones](04-milestones.md)
- [Risk register](08-risk-register.md)
