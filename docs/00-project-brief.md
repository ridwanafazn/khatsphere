# Project Brief

**Project:** Khatsphere — Arabic calligraphy style classification
**Maintainer:** Ridwan Ahmad Fauzan
**Status:** Phase 0 complete; Phase 1 (dataset) is next
**Repository:** notebook-first research repo

## One-liner

Khatsphere identifies seven Arabic calligraphy styles from a single image using a
documented, reproducible transfer-learning pipeline.

## Problem

Arabic calligraphy is a family of scripts, not one style. Beginners struggle to
tell Naskh from Thuluth, or Riq'ah from Diwani, because the differences are in
proportion, rhythm, and stroke geometry. Most tools focus on reading Arabic text
(OCR), not on naming the visual style. Learning resources are scattered and
rarely provide a quick way to check an unknown artwork.

## Target users

| User | Need |
| --- | --- |
| Calligraphy hobbyists | A quick first reference for an unknown artwork |
| Students and researchers | A starting point for further reading and study |
| Educators | A classroom-friendly demonstration of visual classification |

## Goals

1. Build a documented seven-class dataset from public, license-compatible sources.
2. Train and evaluate a transfer-learning classifier with honest metrics.
3. Publish a reproducible notebook and model artifact.
4. Hand off serving to a separate API repository once the artifact exists.
5. Hand off the client to a separate app repository after the API is stable.
6. Produce a portfolio-quality record of the work.

## Non-goals

- OCR, translation, or authorship attribution.
- Object detection or bounding boxes.
- Multi-label classification of mixed-style images.
- Dating or provenance of manuscripts.
- A production API or mobile app inside this repository.
- A claim of authoritative attribution.

## Scope

| Item | Decision |
| --- | --- |
| Task | Single-label image classification |
| Classes | Naskh, Thuluth, Diwani, Kufic, Riq'ah, Farisi (Nasta'liq), Maghribi |
| Input | One clear photo of a calligraphy artwork or manuscript page |
| Output | Predicted style, confidence, top-k alternatives |
| Data | Public domain / CC sources with a per-image license manifest; historical manuscripts only in v0.1 |
| Model | Transfer learning (EfficientNetB0 or MobileNetV3) |
| Framework | TensorFlow / Keras |
| Execution | Google Colab or local Jupyter |
| Serving | Separate `khatsphere-api` repository (future) |
| Client | Separate `khatsphere-app` repository (future) |

## Success criteria

| Area | Criterion |
| --- | --- |
| Dataset | ≥ 100 images/class for the pilot; 300/class target. 703 collected; Riq'ah 100 from BYU 1713 (ADR-017) |
| Label quality | Intra-rater Cohen's kappa ≥ 0.70 on the pilot; inter-rater deferred |
| Evaluation | Macro-F1 ≥ 0.78 on cross-validation; locked test set reported once |
| Reproducibility | Clean source notebook, executed snapshot, fixed seed, recorded versions |
| Artifact | `.keras` + `class_names.json` published; `.h5`/`.tflite` optional |
| Documentation | Methodology, dataset card, model card, milestones, progress, risks |
| Portfolio | README explains problem, approach, results, and how to reproduce |

## Constraints

- Solo, part-time maintenance.
- The original 2024 dataset, model, and proposal assets are lost; this is a
  rebuild.
- CPU-only local machine; Colab may provide a GPU.
- Data collection must respect licenses and attribution.
- The repository stays notebook-first; docs are planning artifacts, not code.

## Deliverables

1. `notebooks/01_khatsphere_ml.ipynb` — clean source notebook.
2. `notebooks/*.executed.ipynb` — committed output snapshots.
3. `docs/` — this planning layer.
4. Dataset v0.1 at `ridwanafazn/khatsphere-dataset` on Hugging Face Datasets (future).
5. Model artifact on Hugging Face Hub or a GitHub Release (future).
6. `khatsphere-api` repository (future).
7. `khatsphere-app` repository (future).

## Elevator pitch

Khatsphere is a small, honest computer-vision project: seven calligraphy styles, a
documented dataset, a transfer-learning baseline, and a notebook you can open and
inspect. When the model is good enough, serving moves to its own repository. No
fake metrics, no hidden data, no API code in the research repo.

## Related documents

- [Strategy](01-strategy.md)
- [Methodology](02-methodology.md)
- [Milestones](04-milestones.md)
- [Progress](10-progress.md)
