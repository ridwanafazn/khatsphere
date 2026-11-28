# Evaluation Plan

**Status:** planned
**Primary metric:** macro-F1
**Test set:** locked before training

## Metrics and targets

| Metric | Target | Why |
| --- | --- | --- |
| Macro-F1 | ≥ 0.78 | Equal weight per class; primary |
| Accuracy | ≥ 0.80 | Intuitive summary |
| Minimum per-class recall | ≥ 0.70 | No class is ignored |
| Top-2 accuracy | ≥ 0.92 | Useful for a suggestion UI |
| Intra-rater Cohen's kappa | ≥ 0.70 | Self double-pass; inter-rater deferred |
| Calibration error | Report only | Confidence should be interpretable |

Targets are provisional until the dataset exists. Report confidence intervals,
not just point estimates.

## Protocol

**Evaluation unit:** one artwork/page. We do not evaluate isolated letters or
positional forms in v0.1 (ADR-014).

### 1. Baseline

- Majority-class classifier.
- Optional logistic regression on frozen backbone embeddings.

The baseline uses the same folds as the model.

### 2. Cross-validation

- Stratified 5-fold on train + validation.
- Group-aware: all images of one artwork/source stay in one fold.
- Report mean ± standard deviation for every metric.
- Select the model configuration on cross-validation, not on the test set.

### 3. Final test

- Lock the test set before training.
- Evaluate exactly once after model selection.
- Report accuracy, macro-F1, per-class precision/recall/F1, confusion matrix, and
  top-2 accuracy.
- Save the exact model version and `class_names.json` used.

### 4. Error analysis

- Inspect the 20 most confident errors.
- Inspect the largest confusion pairs (expected: Naskh/Thuluth,
  Riq'ah/Diwani).
- Grad-CAM: does the model attend to script geometry or to borders,
  illumination, or background?
- Slice by manuscript collection/source; modern-art domain shift is deferred to
  v0.2.

## Reporting template

```text
Dataset: khatsphere-v0.1 (hash: ...)
Model: EfficientNetB0, fine-tuned top 30 layers
Seed: 42
CV: 5-fold group-stratified

Accuracy:      0.00 ± 0.00
Macro-F1:      0.00 ± 0.00
Min recall:    0.00
Top-2 acc:     0.00

Per-class:
  naskh    P 0.00  R 0.00  F1 0.00
  thuluth  P 0.00  R 0.00  F1 0.00
  ...
  maghribi P 0.00  R 0.00  F1 0.00

Confusion matrix: <link/image>
Top errors: <3 examples>
Limitations: <short list>
```

No placeholder numbers in a release. Use `TBD` until the evaluation is run.

## Leakage checks

- [ ] No near-duplicate across splits (pHash review)
- [ ] No group crosses splits
- [ ] No test image used for augmentation or model selection
- [ ] Class order matches `class_names.json`
- [ ] Test set untouched until the final run
- [ ] Dataset version and split hash recorded

## Reproducibility checklist

- [ ] Fixed seed 42
- [ ] Package versions recorded
- [ ] TensorFlow/Keras versions recorded
- [ ] Dataset version and split manifest hash recorded
- [ ] Clean source notebook; executed snapshot committed
- [ ] Artifact and metrics linked in the release notes

## Acceptance criteria

A model result is publishable only when:

1. The dataset card is complete.
2. The test set is locked and evaluated once.
3. Macro-F1 and per-class metrics are reported with a confusion matrix.
4. The exact artifact and `class_names.json` are published.
5. Label agreement is reported as intra-rater; inter-rater is deferred.
6. Limitations are stated.
7. The run is reproducible from a clean clone.

## Related documents

- [Methodology](02-methodology.md)
- [Dataset plan](06-dataset-plan.md)
- [Model card template](03-architecture.md#artifact-contract)
- [Milestones](04-milestones.md)
