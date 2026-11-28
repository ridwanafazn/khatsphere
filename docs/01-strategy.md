# Strategy

## Strategy in one page

Khatsphere follows a **notebook-first, artifact-gated** strategy:

1. Fix the taxonomy before collecting data.
2. Build a documented dataset before training a model.
3. Establish a baseline before transfer learning.
4. Evaluate on a locked test set before claiming results.
5. Publish the artifact before writing serving code.
6. Move serving and client work to separate repositories.

The research repository stays small: notebooks, docs, and committed execution
snapshots. API and app code do not live here.

## Principles

| Principle | Consequence |
| --- | --- |
| Taxonomy first | Six script styles, not mixed artefact categories |
| Data before model | No training claims without a documented dataset |
| Baseline first | Majority-class and embedding baselines before transfer learning |
| Locked test set | No tuning on the test split |
| Macro-F1 primary | Accuracy alone hides class imbalance |
| Reproducibility | Fixed seeds, recorded versions, clean source notebook |
| Honest reporting | No fabricated metrics, no placeholder results presented as real |
| Small scope | One image, one label, seven classes |

## Research strategy

- **RQ1:** How accurately can transfer learning classify seven Arabic calligraphy
  styles with a newly collected, modestly sized dataset?
- **RQ2:** Which styles are most frequently confused, and which visual cues
  drive those errors?
- **RQ3:** Does the classifier generalise across sources (museum scans vs. modern
  artworks)? *Deferred to v0.2; v0.1 uses historical manuscript sources only.*

Hypotheses are stated in [`02-methodology.md`](02-methodology.md). They are
reported whether supported or not.

## Data strategy

- Prefer public domain and CC0 sources.
- Record source URL, author, license, and access date for every image.
- Exclude unclear licenses.
- Deduplicate with perceptual hashing and manual review.
- Split **by artwork/source**, not by individual image.
- Target 300 images/class for the stable baseline; 100/class for the pilot.
- v0.1 uses **historical manuscripts and calligraphy objects only**; modern art is
  deferred to v0.2.
- The sampling unit is **one artwork/page/panel**, not a 28-letter × positional
  grid (ADR-014).
- Publish the dataset to `ridwanafazn/khatsphere-dataset`; never commit images to
  Git.

Details: [`06-dataset-plan.md`](06-dataset-plan.md).

## Model strategy

- Transfer learning with EfficientNetB0 or MobileNetV3.
- Freeze the backbone, train the head, then fine-tune the top blocks.
- No R-CNN; this is classification, not detection.
- No horizontal flip; Arabic script is direction-sensitive.
- Export `.keras` (preferred), `.h5` (legacy), `.tflite` (mobile), and
  `class_names.json` (index contract).
- Do not commit model artifacts; publish them to Hugging Face Hub or a release.

## Evaluation strategy

- Stratified 5-fold cross-validation on train + validation for model selection.
- One final evaluation on a locked test set.
- Primary metric: macro-F1. Secondary: accuracy, per-class precision/recall,
  confusion matrix, top-2 accuracy.
- Error analysis with visual inspection and Grad-CAM.
- Report mean ± standard deviation across folds.
- Label agreement is **intra-rater** in v0.1 (self double-pass); inter-rater
  kappa is deferred.

Details: [`07-evaluation-plan.md`](07-evaluation-plan.md).

## Delivery strategy

- Work is organised into **6 milestones** and **26 phases**.
- A phase is complete only when its acceptance criteria are met.
- Every phase updates `10-progress.md` and the status table in
  `04-milestones.md`.
- Executed notebooks are committed as `*.executed.ipynb` snapshots so outputs can
  be viewed on GitHub without running anything locally.
- The source notebook stays clean.

Details: [`04-milestones.md`](04-milestones.md) and
[`05-roadmap.md`](05-roadmap.md).

## Repository strategy

| Repository | Responsibility | Status |
| --- | --- | --- |
| `khatsphere` | Notebooks + docs + artifact references | Active |
| `khatsphere-api` | FastAPI serving, Docker, Railway | Future |
| `khatsphere-app` | Flutter client | Future |

The handoff is **artifact-gated**: the API repository starts only after a model
artifact and `class_names.json` exist.

## Guardrails

- No API or app code in this repository.
- No dataset or model binaries in Git.
- No metrics without a documented evaluation.
- No new class without a rubric update and a dataset version bump.
- No scope expansion before Milestone 3 is complete.

## Decision gates

| Gate | Question | If no |
| --- | --- | --- |
| G1 — Dataset readiness | Are all seven classes ≥ 100 images with licenses and agreement ≥ 0.70? Riq'ah is 71 (pilot exception, ADR-015); supplement before the final model | Do not train the final model until Riq'ah ≥ 100 or an approved exception |
| G2 — Model readiness | Is macro-F1 ≥ 0.78 on cross-validation? | Improve data/augmentation before release |
| G3 — Evaluation readiness | Is the test set locked and evaluated once? | Do not publish metrics |
| G4 — Artifact readiness | Are `.keras` + `class_names.json` published? | Do not start the API repo |
| G5 — API readiness | Does `/predict` pass contract tests? | Do not start the app repo |

## Related documents

- [Project brief](00-project-brief.md)
- [Methodology](02-methodology.md)
- [Milestones](04-milestones.md)
- [Risk register](08-risk-register.md)
- [Decisions](09-decisions.md)
