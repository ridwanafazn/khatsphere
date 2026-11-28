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

**Status:** Superseded by ADR-013 (2026-11-28)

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

**Decision:** The same annotator labels the 140-image pilot twice, at least 48
hours apart, blind to the first pass. Report **intra-rater Cohen's kappa**. Add a
second annotator for a 20% sample when available.

**Consequences:** The dataset card must state that label agreement is
intra-rater only. A high kappa measures self-consistency, not agreement between
people. Inter-rater validation remains an open limitation.

## ADR-013 — Seven classes including Maghribi

**Status:** Accepted (2026-11-28)

**Context:** The initial build used six classes. The maintainer's working list and
a popular Indonesian reference (PahamWeb, "Mengenal 7 Gaya Khat Kaligrafi Arab",
2026, https://pahamweb.com/blog_read?slug=gaya-khat-kaligrafi-arab) include
Maghribi as a seventh major style. Maghribi is a recognised North African/Andalusian script, not merely
a variant of Kufic or Naskh. `Category:Maghrebi script` on Wikimedia Commons has
142 files, enough for the pilot, though the 300/class stable target may need more
sources.

**Decision:** v0.1 classifies seven styles: Naskh, Thuluth, Diwani, Kufic,
Riq'ah, Farisi, Maghribi. This supersedes ADR-002.

**Consequences:** The notebook, docs, validator, and targets move to seven
classes. Pilot: 700 images (100/class); stable: 2,100 (300/class). Maghribi
coverage is a risk for the stable target. The popular seven-style list is a
pragmatic taxonomy, not the classical six pens; the methodology must state that
distinction.

## ADR-014 — Whole-image style classification, not letter/position enumeration

**Status:** Accepted (2026-11-28)

**Context:** Arabic has **28 letters**, not 26. Most letters have up to four
positional forms (isolated, initial, medial, final), but not every letter has
every form; non-connectors have only isolated/final forms, and ligatures
(lam-alif), harakat, and stylistic variants add more cases. A letter-level
dataset (28 letters × positions × 7 styles) would exceed 700 combinations,
require segmentation and position labels, and change the task from artwork-level
style classification to glyph-level style recognition.

**Decision:** v0.1 samples **whole artworks, manuscript pages, panels, and
inscriptions**. The label is the dominant khat style. We do **not** enumerate
letters or positional forms. We track diversity across source, artwork type, and
composition instead.

**Consequences:** The dataset is aligned with the product and feasible for a
pilot. We cannot claim glyph-level robustness. A letter-level or multi-task
dataset (style + letter + position) is a v0.2 research extension.

## ADR-015 — Accept Riq'ah 71/100 for the pilot

**Status:** Superseded by ADR-016 (2026-11-28)

**Context:** The Commons collector exhausted the eligible full-artwork pool for
Riq'ah. The `Category:Riq'a style` set is dominated by images smaller than 512 px
or by SVG/PDF letter charts; manuscript subcategories added the rest. Final
count: **71 Riq'ah candidates**. The other six classes reached 100+.

**Decision:** Accept 71 Riq'ah candidates for the pilot. Use class weights and
macro-F1. Document the gap in the dataset card. Add a targeted Riq'ah supplement
before the final model or in v0.2; do not lower the target for the other classes.

**Consequences:** Riq'ah is underrepresented; the pilot is still usable for
pipeline validation and 20-image annotation. Gate G1 (100/class) remains open for
Riq'ah until the supplement is collected.

## ADR-016 — Commons Riq'ah category is contaminated

**Status:** Accepted (2026-11-28)

**Context:** The 71 "Riq'ah" candidates collected from Wikimedia Commons were
audited against the Walters manuscript descriptions. W.657 and W.577 are written
in **Naskh**; their titles/headings are in Riq'ah. W.661 is an Ottoman manuscript
whose page-level script is not verified as Riq'ah. Of the 71 candidates, 56 are
Walters manuscript pages (W.657/W.577 Naskh, W.661/other unverified), 9 are
modern 800×800 digital name calligraphy, 1 is a letter chart, 2 are architecture
photos, and 3 are other/uncertain. The Commons category
`Riq'a style` is therefore not a reliable Riq'ah class source.

**Decision:** Exclude all 71 Commons Riq'ah candidates from training. Keep them
in the local archive for review. Do not use `Category:Riq'a style` as a Riq'ah
source without page-level script verification.

**Consequences:** ADR-015 is superseded. Riq'ah needs a dedicated manuscript
source; the 7-class model cannot be trained from the Commons Riq'ah set.

## ADR-017 — Use the BYU Riq'ah manuscript for the Riq'ah class

**Status:** Accepted (2026-11-28)

**Context:** Internet Archive item `sharhsadralshari00ubai` is a 378-page
manuscript copied in 1713, described as written in Riq'ah, from Brigham Young
University / Harold B. Lee Library. Page images are available at 1024 px. The IA
item has no explicit license; the underlying manuscript is public domain by age.

**Decision:** Use pages 10–109 (100 images) as the Riq'ah class. Mark them
`license=PDM-1.0` with `license_name="Public domain by age (1713); no explicit IA
license"`. Record the caveat in the manifest and dataset card. Verify with BYU
before any redistribution.

**Consequences:** Riq'ah reaches 100 clean manuscript pages. The dataset is 703
candidates (603 Commons + 100 IA/BYU). The license determination is documented
and must be re-checked before publication.

## Decision log

| ADR | Decision | Status | Date |
| --- | --- | --- | --- |
| 001 | Notebook-first research repo | Accepted | 2026-11-28 |
| 002 | Six khat styles | Superseded by ADR-013 | 2026-11-28 |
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
| 013 | Seven classes including Maghribi | Accepted | 2026-11-28 |
| 014 | Whole-image classification, no letter/position enumeration | Accepted | 2026-11-28 |
| 015 | Accept Riq'ah 71/100 for the pilot | Superseded by ADR-016 | 2026-11-28 |
| 016 | Commons Riq'ah category is contaminated | Accepted | 2026-11-28 |
| 017 | Use the BYU Riq'ah manuscript for Riq'ah | Accepted | 2026-11-28 |

## Related documents

- [Strategy](01-strategy.md)
- [Architecture](03-architecture.md)
- [Milestones](04-milestones.md)
- [Risk register](08-risk-register.md)
