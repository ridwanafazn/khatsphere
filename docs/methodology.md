# Khatsphere — Research Methodology

**Status:** Draft v0.1 · Phase 0 (scaffold) · November 2026
**Author:** Ridwan Ahmad Fauzan
**Project:** Khatsphere — Arabic calligraphy style classification

## Abstract

Khatsphere investigates whether transfer learning can classify six Arabic
calligraphy styles — Naskh, Thuluth, Diwani, Kufic, Riq'ah, and Farisi
(Nasta'liq) — from a single photograph. The project builds a documented dataset
from public, license-compatible collections; trains and evaluates an
ImageNet-pretrained convolutional network; and deploys the model through a
FastAPI service consumed by a Flutter client. This document specifies the class
definitions, data collection and annotation protocol, preprocessing, training,
evaluation, and reproducibility rules. It is written to be executable by someone
who has only this repository.

## Abstrak

Khatsphere meneliti apakah transfer learning dapat mengklasifikasikan enam gaya
kaligrafi Arab — Naskh, Thuluth, Diwani, Kufic, Riq'ah, dan Farisi (Nasta'liq) —
dari satu foto. Proyek ini membangun dataset terdokumentasi dari koleksi publik
yang lisensinya kompatibel, melatih dan mengevaluasi CNN pretrained ImageNet,
lalu men-deploy model melalui API FastAPI yang dikonsumsi aplikasi Flutter.
Dokumen ini merinci definisi kelas, protokol pengumpulan dan anotasi data,
preprocessing, pelatihan, evaluasi, dan aturan reproduksibilitas.

---

## 1. Background

Arabic calligraphy is a family of scripts, not a single style. The differences
that matter are proportional: letter height, stroke contrast, baseline behaviour,
letter spacing, and the way curves are resolved. Beginners frequently confuse
styles that share a common ancestor, and available tools mostly target OCR
(reading the text) rather than style recognition (naming the visual tradition).

The original 2024 capstone attempted this task but mixed two taxonomies —
calligraphy styles (Naskh, Thuluth, ...) and artefact categories (naskah,
mushaf, kontemporer, dekorasi) — and its dataset, model, and notebook are no
longer available. This rebuild fixes the taxonomy first, then builds the data and
model around it.

## 2. Research questions

- **RQ1** — How accurately can transfer learning classify six Arabic
  calligraphy styles with a newly collected, modestly sized dataset?
- **RQ2** — Which styles are most frequently confused, and which visual cues
  drive those errors?
- **RQ3** — Does the classifier generalise across sources (museum manuscript
  scans vs. modern calligraphy artworks)?

**Hypotheses (provisional):**

- H1: Transfer learning with EfficientNetB0/MobileNetV3 will outperform a
  majority-class baseline by a large margin and reach macro-F1 ≥ 0.78.
- H2: The largest confusion will be between Naskh and Thuluth, and between
  Riq'ah and Diwani, because they share cursive rhythm and proportion.
- H3: Accuracy will drop on modern artworks compared with manuscript scans,
  because of differences in medium, lighting, and composition.

These hypotheses are stated before data collection and will be reported whether
supported or not.

## 3. Scope and class definitions

### 3.1 In scope

- One calligraphy artwork or manuscript page per image.
- The six styles listed below.
- Single-label classification: exactly one style per image.
- Photos taken with a phone, as well as scanned or photographed manuscript
  pages.

### 3.2 Out of scope

- OCR, translation, or authorship attribution.
- Object detection or bounding boxes.
- Multi-label images containing several styles.
- Style identification of non-Arabic calligraphy (e.g., Chinese, Latin).
- Dating or provenance of a manuscript.

### 3.3 Class definitions

| ID | Slug | Name | Arabic | Operational definition |
| --- | --- | --- | --- | --- |
| 0 | `naskh` | Naskh | نسخ | Clear, cursive, balanced script; short vertical strokes, rounded terminals, regular spacing; typical body text and Quranic text. |
| 1 | `thuluth` | Thuluth | ثلث | Monumental cursive script with strong thick–thin contrast, long sweeping curves, and stacked compositions; often headings, architecture, or standalone art. |
| 2 | `diwani` | Diwani | ديواني | Fluid Ottoman chancery script; dense interlocking letters, dramatic diagonal flow, and compact word shapes. |
| 3 | `kufic` | Kufic | كوفي | Angular, geometric script; straight horizontals, squared terminals, and a strong baseline; early Quranic manuscripts and architectural bands. |
| 4 | `riqah` | Riq'ah | رقعة | Compact, simplified everyday script; short strokes, small loops, and fast handwriting rhythm. |
| 5 | `farisi` | Farisi (Nasta'liq) | فارسي | Persian-derived hanging baseline; vertically stacked letter forms, flowing curves, and pronounced depth. |

> **Terminology note.** In Indonesian calligraphy practice, *Farisi* is the
> common category name; the underlying tradition is Nasta'liq. The dataset uses
> `farisi` as the slug and documents the equivalence.

### 3.4 Labeling rubric

Each image is labelled by its **dominant visual style**, not by its content or
format. A label is valid only when the annotator can point to at least two
diagnostic cues from the table above. The following rules resolve common
ambiguities:

1. **Format is not style.** A mushaf page is labelled by its script, not by
   being a mushaf. A decorative border does not make an image "dekorasi".
2. **Dominant style wins.** If an image mixes styles, label the style that
   occupies the largest visual area and is most legible. If the mix is balanced,
   exclude the image.
3. **Modern medium is allowed.** A contemporary acrylic or digital work is
   labelled by its script, not excluded for being modern.
4. **Calligraphy must be legible.** Exclude images where the script is too
   blurred, cropped, or stylised to identify.
5. **No OCR dependence.** Do not use the meaning of the text as a cue.
6. **Exclude reproductions of the same artwork.** Use perceptual hashing and
   manual review; near-duplicates stay in one split only.

### 3.5 Ambiguous cases

| Case | Decision |
| --- | --- |
| Naskh vs. Thuluth | Thuluth has stronger contrast and more stacked/ornate composition; Naskh is simpler and more regular. If still unclear, exclude. |
| Riq'ah vs. Diwani | Riq'ah is small, compact, and everyday; Diwani is denser, more diagonal, and ornamental. If still unclear, exclude. |
| Kufic vs. geometric modern | Kufic has historical letter proportions; a modern geometric logo is excluded unless it clearly follows Kufic conventions. |
| Farisi vs. Thuluth | Farisi has a hanging baseline and vertical stacking; Thuluth has a strong diagonal sweep and monumental contrast. |
| Heavily illuminated page | Label by script, not by illumination. If the script is obscured, exclude. |

## 4. Dataset protocol

### 4.1 Sources and licensing

Preferred sources, in order:

1. **Public domain / CC0:** Met Museum Open Access, Library of Congress,
   Wikimedia Commons (public-domain files), Internet Archive.
2. **Open scholarly collections:** Gallica BnF, Qatar Digital Library, Leiden
   University Libraries, digital collections of university libraries.
3. **CC BY / CC BY-SA:** allowed with attribution recorded in the manifest.
4. **Modern artworks:** only with explicit permission or a license that allows
   research and redistribution. If permission is unavailable, use the image for
   local evaluation only and do not publish it.

Every image gets a row in `metadata.csv`:

```csv
file_name,style,source_url,source_name,author,license,date_accessed,notes
naskh_0001.jpg,naskh,https://example.org/item/123,Met Museum,Unknown,CC0,2026-11-28,manuscript page
```

If the license is unclear, the image is excluded. "Mixed, documented" is the
project policy: there is no single dataset license, but every item has a
recorded license and attribution.

### 4.2 Inclusion and exclusion criteria

Include:

- A single, clearly visible calligraphy artwork or manuscript page.
- Sufficient resolution: the shortest side ≥ 512 px after cropping.
- The script is legible and occupies a meaningful part of the image.
- License permits research use and, where applicable, redistribution.

Exclude:

- Blurry, heavily cropped, or watermarked images.
- Images with multiple styles of equal prominence.
- Modern graphic design that merely imitates calligraphy.
- Screenshots of social media with overlays or UI.
- Near-duplicates of an image already in the dataset.

### 4.3 Collection procedure

1. Build a source list and record the license for each collection.
2. Download images at the highest available resolution.
3. Strip EXIF metadata that contains personal information.
4. Run a perceptual-hash deduplication pass (e.g., pHash, Hamming distance ≤ 6).
5. Manually review borderline duplicates and ambiguous styles.
6. Assign a provisional label and a confidence flag (`certain`, `probable`,
   `uncertain`).
7. Freeze a version (`v0.1`) and publish the manifest before training.

### 4.4 Annotation

- Two annotators independently label a pilot set of at least 120 images
  (20 per class).
- Compute Cohen's kappa. Target: **κ ≥ 0.70**.
- If κ < 0.70, refine the rubric, discuss disagreements, and re-annotate.
- The final dataset is labelled by one annotator with a second annotator
  reviewing a random 20% sample.
- Disagreements are resolved by discussion; unresolved images are excluded.

### 4.5 Deduplication

- Compute pHash for every image.
- Flag pairs with Hamming distance ≤ 6.
- Inspect flagged pairs manually.
- Keep one copy per artwork; variants (crop, color correction) count as the same
  artwork and must stay in the same split.

### 4.6 Splits

- **70% train / 15% validation / 15% test.**
- Stratified by class.
- **Grouped by artwork/source:** all images of the same artwork or manuscript
  page stay in one split. This prevents leakage from near-duplicates.
- The test set is locked before training and used once for the final report.
- A split manifest (`splits.csv`) records the assignment and the group ID.

### 4.7 Minimum size

- First stable baseline: **300 images per class** (1,800 total).
- Minimum viable pilot: 100 images per class, used only for pipeline testing and
  not for final claims.
- If a class cannot reach 100 images, merge or drop it and document the change
  before training.

## 5. Preprocessing and augmentation

- Resize to **224 × 224** (EfficientNetB0) or **224 × 224** (MobileNetV3),
  preserving aspect ratio with padding.
- Normalise with the backbone's `preprocess_input`.
- Training augmentation:
  - Rotation ±7°
  - Brightness ±10%
  - Contrast ±10%
  - Slight perspective transform
  - Random crop (90–100% of the image)
- **No horizontal flip.** Arabic script is direction-sensitive; flipping changes
  the reading direction and creates unnatural glyphs.
- Validation/test: deterministic resize and normalisation only.

## 6. Model and training

### 6.1 Baseline

- Majority-class classifier (predict the most frequent class).
- Optional: logistic regression on frozen backbone embeddings.
- The baseline is reported before any fine-tuning result.

### 6.2 Transfer learning

- Backbone: EfficientNetB0 or MobileNetV3, ImageNet weights.
- Head: global average pooling → dropout → softmax (6 classes).
- Stage 1: freeze the backbone, train the head for up to 30 epochs.
- Stage 2: unfreeze the top 20–30% of the backbone, fine-tune with a low learning
  rate (1e-5 to 1e-4).
- Loss: categorical cross-entropy with label smoothing (0.1).
- Class weights: inverse frequency if the dataset is imbalanced.
- Optimiser: AdamW.
- Early stopping on validation macro-F1, patience 7.
- Mixed precision if the GPU supports it.

### 6.3 Reproducibility

- Fixed seed (42) for Python, NumPy, and TensorFlow.
- Record `pip freeze` and the TensorFlow version.
- Record the dataset version and split manifest hash.
- Log training curves and the final confusion matrix.
- Do not tune on the test set.

## 7. Evaluation

Primary metric: **macro-F1** (equal weight per class). Secondary metrics:

- Accuracy
- Per-class precision, recall, F1
- Confusion matrix
- Top-2 accuracy
- Expected calibration error (optional)
- Cohen's kappa for inter-annotator agreement

Protocol:

- Stratified 5-fold cross-validation on train + validation for model selection.
- Final evaluation on the locked test set, once.
- Report mean ± standard deviation across folds.
- Error analysis: inspect the 20 most confident errors; use Grad-CAM to check
  whether the model attends to script geometry rather than page borders,
  illumination, or background.

## 8. Deployment and reproducibility

- Export the trained model to SavedModel and TFLite.
- Publish weights to Hugging Face Hub with a model card and version tag.
- The FastAPI service loads the weights from the Hub by repository ID and
  filename.
- The Flutter app calls `POST /predict` with a multipart image.
- API responses include the model version so predictions are traceable.
- CI runs lint and unit tests on every push; model training is manual and
  documented, not hidden in CI.

## 9. Risks and limitations

| Risk | Mitigation |
| --- | --- |
| Small dataset | Transfer learning, augmentation, class weights, and honest reporting of confidence intervals. |
| Label ambiguity | Rubric, pilot annotation, Cohen's kappa, exclusion of uncertain images. |
| Source leakage | Group splits by artwork/source; pHash deduplication. |
| Domain shift (manuscript vs. modern art) | Report per-source metrics; include both sources in the dataset. |
| Class imbalance | Class weights; macro-F1 as the primary metric. |
| Overfitting | Freeze/fine-tune schedule, early stopping, dropout, augmentation. |
| License risk | Per-image manifest; exclude unclear licenses. |
| Model overconfidence | Report calibration; show top-2 and confidence, not just the top label. |

The classifier is a **learning aid**, not an authority. The app should present
predictions as suggestions and encourage users to consult a teacher or a
catalogue for confirmation.

## 10. Timeline

| Phase | Deliverable | Target |
| --- | --- | --- |
| 0 | Scaffold, docs, CI | November 2026 |
| 1 | Dataset v0.1 + pilot kappa | December 2026 |
| 2 | Baseline + transfer learning | January 2027 |
| 3 | FastAPI + Railway deployment | February 2027 |
| 4 | Flutter MVP | February–March 2027 |
| 5 | Final evaluation + release | March 2027 |

## References

- Deng, J., Dong, W., Socher, R., Li, L.-J., Li, K., & Fei-Fei, L. (2009).
  ImageNet: A large-scale hierarchical image database. *CVPR*.
- He, K., Zhang, X., Ren, S., & Sun, J. (2016). Deep residual learning for image
  recognition. *CVPR*.
- Tan, M., & Le, Q. V. (2019). EfficientNet: Rethinking model scaling for
  convolutional neural networks. *ICML*.
- Howard, A., et al. (2019). Searching for MobileNetV3. *ICCV*.
- Cohen, J. (1960). A coefficient of agreement for nominal scales.
  *Educational and Psychological Measurement*.

---

## Appendix A: Design decisions

### ADR-001 — Classification only, no R-CNN

**Decision:** The model is a single-label image classifier, not an object
detector.

**Context:** The 2024 proposal mentioned an "R-CNN model", but the application
classifies a whole photo and the dataset has no bounding boxes. R-CNN is a
region-based object detector; using it here would add annotation cost and
complexity without serving the task.

**Consequences:** Simpler data collection, faster training, and an evaluation
that matches the product. If the product later needs to locate the calligraphy
inside a cluttered scene, a separate detection stage can be added.

### ADR-002 — No horizontal flip

**Decision:** Horizontal flipping is excluded from augmentation.

**Context:** Arabic script is read right-to-left. A horizontal flip produces
mirrored glyphs that do not occur naturally and can teach the model spurious
cues.

**Consequences:** Slightly less augmentation diversity; safer visual semantics.

### ADR-003 — Split by artwork/source

**Decision:** Splits are grouped by artwork or source, not by individual image.

**Context:** Manuscript collections often contain multiple photographs of the
same page, and modern artists often post variants of the same work. Random
image-level splits leak near-duplicates into the test set.

**Consequences:** More realistic generalisation estimates; requires group IDs in
the manifest.

### ADR-004 — Branch-based repository layout

**Decision:** `main` holds the ML pipeline and docs; `api` and `app` hold the
service and client.

**Context:** The maintainer prefers a single repository with branch-separated
components.

**Consequences:** The landing page shows `main`; API and app code are one click
away. Long-lived branches can drift. See
[`docs/branch-strategy.md`](branch-strategy.md) for the workflow and a migration
path.

## Appendix B: Labeling rubric template

For each image, record:

```yaml
file: naskh_0001.jpg
style: naskh
confidence: certain        # certain | probable | uncertain
cues:
  - short vertical strokes
  - rounded terminals
  - regular spacing
ambiguous_with: null       # e.g. thuluth
decision: include          # include | exclude
annotator: RA
reviewed_by: null
notes: "Quranic body text, clear Naskh."
```
