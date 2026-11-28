# Model Card — Khatsphere Khat Style Classifier

**Status:** Draft · model not yet trained
**Version:** TBD
**Last updated:** 2026-11-28

## Model details

| Item | Value |
| --- | --- |
| Task | 6-class single-label image classification |
| Architecture | Transfer learning: EfficientNetB0 or MobileNetV3 + softmax head |
| Input | 224 × 224 RGB |
| Output | Probability over `naskh`, `thuluth`, `diwani`, `kufic`, `riqah`, `farisi` |
| Framework | TensorFlow / Keras |
| Weights | Hugging Face Hub (TBD) |
| Owner | Ridwan Ahmad Fauzan |
| License | MIT (code); model weights license TBD |

## Intended use

- Educational and exploratory identification of Arabic calligraphy styles.
- A first-pass suggestion for learners, students, and educators.
- Research baseline for comparing transfer-learning approaches on a small,
  documented dataset.

## Out-of-scope use

- OCR, translation, or textual analysis.
- Authentication, provenance, or dating of manuscripts.
- Legal, commercial, or academic grading decisions without human review.
- Identification of styles outside the six trained classes.
- Images with multiple equally dominant styles or unreadable script.

## Training data

Planned dataset: Khatsphere Calligraphy Styles v0.1 (see
[`dataset-card.md`](dataset-card.md)). Target 300 images per class, 1,800 total,
split 70/15/15 by artwork/source.

The model has **not** been trained yet. No metrics are reported until training
and evaluation are complete.

## Evaluation

| Metric | Target | Result |
| --- | --- | --- |
| Accuracy | ≥ 0.80 | — |
| Macro-F1 | ≥ 0.78 | — |
| Minimum per-class recall | ≥ 0.70 | — |
| Top-2 accuracy | ≥ 0.92 | — |
| Cohen's kappa (labels) | ≥ 0.70 | — |

Evaluation protocol: locked test set, stratified 5-fold cross-validation on
train + validation, mean ± standard deviation, confusion matrix, per-class
precision/recall, and Grad-CAM error analysis. See
[`methodology.md`](methodology.md#7-evaluation).

## Limitations

- Small dataset; confidence intervals will be wide.
- Domain shift between manuscript scans and modern artworks.
- Visual ambiguity between related styles.
- The model may learn page borders or illumination instead of script geometry;
  Grad-CAM checks are required.
- No guarantee of calibration; confidence scores are not probabilities of
  correctness without calibration.

## Ethical considerations

- Calligraphy is a living cultural tradition; predictions should be presented as
  suggestions, not authority.
- Dataset images are used according to their licenses, with attribution.
- Modern artworks are included only with permission.
- The app should not claim to identify the artist, date, or provenance.
- Users should be informed that uploaded images are processed by a remote API.

## Deployment

- FastAPI service on Railway; weights loaded from Hugging Face Hub.
- Flutter client uploads an image to `POST /predict`.
- Responses include the model version for traceability.
- The API rejects files larger than 5 MB and unsupported MIME types.

## Versioning

- Model versions follow `vMAJOR.MINOR.PATCH`.
- Every release includes this card, the training configuration, the dataset
  version, and the evaluation report.
- A model is never promoted to production without a completed evaluation.

## Contact

Ridwan Ahmad Fauzan · [@ridwanafazn](https://github.com/ridwanafazn)
