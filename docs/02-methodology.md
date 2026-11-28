# Methodology

**Status:** v1.0 · planning complete · execution starts in Milestone 1
**Execution:** `notebooks/01_khatsphere_ml.ipynb`

## Research questions

- **RQ1** — How accurately can transfer learning classify seven Arabic calligraphy
  styles with a newly collected, modestly sized dataset?
- **RQ2** — Which styles are most frequently confused, and which visual cues
  drive those errors?
- **RQ3** — Does the classifier generalise across sources (museum scans vs.
  modern artworks)? *Deferred to v0.2; v0.1 uses historical manuscript sources
  only.*

## Hypotheses

- **H1:** Transfer learning will beat the majority-class baseline by a large
  margin and reach macro-F1 ≥ 0.78.
- **H2:** The largest confusion will be between Naskh/Thuluth and
  Riq'ah/Diwani.
- **H3:** Accuracy will drop on modern artworks compared with manuscript scans.
  *Deferred to v0.2.*

Hypotheses are reported whether supported or not.

## Class definitions

| ID | Slug | Name | Arabic | Operational definition |
| --- | --- | --- | --- | --- |
| 0 | `naskh` | Naskh | نسخ | Clear, cursive, balanced; short vertical strokes, rounded terminals, regular spacing; body text and Quranic text |
| 1 | `thuluth` | Thuluth | ثلث | Monumental cursive; strong thick–thin contrast, sweeping curves, stacked compositions |
| 2 | `diwani` | Diwani | ديواني | Fluid Ottoman chancery; dense interlocking letters, diagonal flow, compact words |
| 3 | `kufic` | Kufic | كوفي | Angular, geometric; straight horizontals, squared terminals, strong baseline |
| 4 | `riqah` | Riq'ah | رقعة | Compact, simplified everyday script; short strokes, small loops, fast rhythm |
| 5 | `farisi` | Farisi (Nasta'liq) | فارسي | Persian-derived hanging baseline; vertically stacked forms, flowing curves |
| 6 | `maghribi` | Maghribi | مغربي | North African/Andalusian script; round, wide curves, open counters, distinctive regional letter forms |

> **Taxonomy note.** The classical "six pens" are Thuluth, Naskh, Muhaqqaq,
> Rayhani, Tawqi', and Riq'ah. The seven-style list used here is a pragmatic,
> popular taxonomy that also includes Kufic, Diwani, Farisi, and Maghribi. It is a
> project taxonomy, not a canonical or exhaustive list.

### Sampling unit

One image = one artwork, manuscript page, calligraphic panel, or architectural
inscription. The label is the **dominant khat style** of that artwork.

We do **not** enumerate the 28 Arabic letters or their positional forms
(isolated, initial, medial, final). That is a glyph-level task and a v0.2
extension (ADR-014). Diversity is tracked across source, artwork type,
composition, period/region, and image quality instead.

**What we do not collect for v0.1:** letter grids, isolated glyphs without an
artwork context, multi-style images with no dominant script, and modern art
(ADR-011).

### Labeling rules

1. Label the **dominant script style**, not the format or decoration.
2. A mushaf page is labelled by its script, not by being a mushaf.
3. If styles are balanced and inseparable, exclude the image.
4. Modern media are allowed if the script is legible.
5. Do not use the meaning of the text as a cue.
6. Deduplicate; near-duplicates stay in one split.
7. Record `certain`, `probable`, or `uncertain`; exclude `uncertain` from the
   final training set unless reviewed.

## Data protocol

### Sources

Public domain / CC0 first: Met Museum Open Access, Library of Congress,
Wikimedia Commons, Internet Archive. Open scholarly collections: Gallica BnF,
Qatar Digital Library, Leiden University Libraries. CC BY / CC BY-SA allowed
with attribution. Modern artworks are **excluded from v0.1**; the dataset uses
historical manuscripts and calligraphy objects. Modern art is a v0.2 extension.

### Manifest

Every image gets a row:

```csv
file_name,style,source_url,source_name,author,license,date_accessed,notes
```

`license` is an SPDX identifier (`CC0-1.0`, `CC-BY-4.0`, `PDM-1.0`, ...),
`permission`, or `unknown`. `unknown` images are excluded.

### Inclusion / exclusion

Include one clear artwork or manuscript page, shortest side ≥ 512 px after
cropping, legible script, license compatible. Exclude blur, heavy crop,
watermark, multiple equally dominant styles, modern imitation without
calligraphic structure, and unclear license.

### Annotation

- Pilot: 140 images (20 per class × 7 classes).
- v0.1 uses a **self double-pass**: the same annotator labels the pilot twice,
  at least 48 hours apart, blind to the first pass.
- Report **intra-rater Cohen's kappa**; target **κ ≥ 0.70**. This is not
  inter-rater agreement.
- If κ < 0.70, refine the rubric and re-annotate.
- Inter-rater kappa is deferred; add a second annotator for a 20% sample when
  available.
- Unresolved images are excluded.

### Deduplication

pHash with Hamming distance ≤ 6, then manual review. Variants of the same artwork
count as one group.

### Splits

- 70% train / 15% validation / 15% test.
- Stratified by class.
- **Grouped by artwork/source**; never split variants across sets.
- The test set is locked before training.
- `splits.csv` records the assignment and group ID.

## Preprocessing and augmentation

- Resize 224 × 224 with aspect-ratio padding.
- EfficientNetB0 in Keras 3 includes `Rescaling` + `Normalization`; feed raw
  0–255 RGB.
- Training augmentation: rotation ±7°, brightness ±10%, contrast ±10%, slight
  perspective/zoom, random crop.
- **No horizontal flip.**
- Validation/test: deterministic resize only.
- Augmentation is applied to the training dataset, not baked into the exported
  model.

## Model and training

1. **Baseline:** majority class; optional logistic regression on frozen
   embeddings.
2. **Head training:** EfficientNetB0 frozen; global average pooling → dropout →
   softmax; Adam 1e-3; up to 30 epochs.
3. **Fine-tuning:** unfreeze top 20–30%; Adam 1e-5–1e-4; up to 15 epochs.
4. **Regularisation:** class weights, label smoothing 0.1, early stopping on
   validation macro-F1, patience 5–7.
5. **Selection:** stratified 5-fold cross-validation on train + validation.
6. **Final:** one evaluation on the locked test set.

## Evaluation

Primary metric: **macro-F1**. Secondary: accuracy, per-class precision/recall,
confusion matrix, top-2 accuracy, optional calibration error.

Report mean ± standard deviation across folds. Inspect the most confident errors
and use Grad-CAM to check whether the model attends to script geometry rather
than borders or illumination.

Full protocol: [`07-evaluation-plan.md`](07-evaluation-plan.md).

## Reproducibility

- Seed 42 for Python, NumPy, TensorFlow.
- Record `pip freeze` and the TensorFlow/Keras versions.
- Record the dataset version and split manifest hash.
- Clean source notebook; outputs committed as `*.executed.ipynb`.
- No test-set tuning.
- A clean clone must be able to rerun the pipeline with the documented data.

## Limitations

- Small dataset; wide confidence intervals.
- Label ambiguity between related styles.
- Label agreement is intra-rater only; no independent second annotator in v0.1.
- Domain shift between manuscript scans and modern art is deferred to v0.2.
- Class imbalance.
- The model may learn layout or illumination shortcuts.
- The classifier is a learning aid, not an authority.

## Related documents

- [Dataset plan](06-dataset-plan.md)
- [Evaluation plan](07-evaluation-plan.md)
- [Decisions](09-decisions.md)
- [Risk register](08-risk-register.md)
