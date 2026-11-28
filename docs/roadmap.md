# Roadmap

Status legend: `[x]` done · `[ ]` planned · `[~]` in progress

## Phase 0 — Scaffold (done, November 2026)

- [x] Public repository and MIT license
- [x] Bilingual README
- [x] Research methodology
- [x] Dataset card and model card templates
- [x] ML package with six class definitions
- [x] Unit tests for classes and dataset validation
- [x] GitHub Actions ML CI
- [x] `api` branch: FastAPI skeleton, tests, Dockerfile
- [x] `app` branch: Flutter skeleton

**Acceptance criteria:** `main` CI passes; API `/health` and `/classes` work
without TensorFlow; Flutter app analyzes cleanly.

## Phase 1 — Dataset (next)

- [ ] Finalise source list and license audit
- [ ] Collect at least 100 images per class for the pilot
- [ ] Annotate 120 images with two annotators
- [ ] Compute Cohen's kappa; target ≥ 0.70
- [ ] Refine the rubric if kappa is below target
- [ ] Deduplicate with pHash and manual review
- [ ] Freeze dataset `v0.1` and publish to Hugging Face Datasets
- [ ] Write `metadata.csv` and `splits.csv`

**Acceptance criteria:** Dataset card is complete; every image has a license and
source; splits are grouped by artwork; kappa is reported.

## Phase 2 — Baseline and model

- [ ] Majority-class baseline
- [ ] Transfer-learning baseline (EfficientNetB0 or MobileNetV3)
- [ ] 5-fold cross-validation; report mean ± std
- [ ] Confusion matrix and per-class metrics
- [ ] Grad-CAM error analysis
- [ ] Export SavedModel and TFLite
- [ ] Publish weights to Hugging Face Hub

**Acceptance criteria:** Macro-F1 ≥ 0.78 on cross-validation; test set evaluated
once; model card updated with real numbers.

## Phase 3 — API

- [ ] Load weights from Hugging Face Hub
- [ ] Implement `/predict` with preprocessing and top-k response
- [ ] Add request validation and error handling
- [ ] Docker image builds and runs locally
- [ ] Deploy to Railway with environment variables
- [ ] Add API tests and CI
- [ ] Document the deployed base URL

**Acceptance criteria:** `/predict` returns a real prediction for a sample image;
`/health` reports `model_loaded: true`; CI passes.

## Phase 4 — Flutter app

- [ ] Image picker (camera and gallery)
- [ ] Upload to `/predict` with progress and error states
- [ ] Result screen: style, confidence, top-2, description
- [ ] Style explorer with the six classes
- [ ] Configure `API_BASE_URL` per environment
- [ ] Widget and unit tests
- [ ] CI with `flutter analyze` and `flutter test`

**Acceptance criteria:** App runs on an Android emulator and a physical device;
a sample image returns a prediction from the deployed API.

## Phase 5 — Evaluation and release

- [ ] Final held-out evaluation
- [ ] Update model card and dataset card
- [ ] Add screenshots and demo link to README
- [ ] Tag `v1.0.0`
- [ ] Publish release notes

**Acceptance criteria:** Reproducible from a clean clone; README matches the
released artifacts; no placeholder metrics remain.

## Dependencies and risks

| Dependency | Risk | Mitigation |
| --- | --- | --- |
| Dataset licenses | Some sources may not allow redistribution | Prefer public domain/CC0; exclude unclear licenses |
| Label quality | Ambiguous styles | Rubric, pilot, kappa, exclusion |
| Model accuracy | Small dataset | Transfer learning, augmentation, honest reporting |
| Hosting | Railway/HF limits | Document limits; keep a local fallback |
| Time | Part-time maintenance | Small, demoable increments per phase |
