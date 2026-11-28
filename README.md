# Khatsphere

**Notebook-first research for seven Arabic calligraphy styles.**

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ridwanafazn/khatsphere/blob/main/notebooks/01_khatsphere_ml.ipynb)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![TensorFlow](https://img.shields.io/badge/TensorFlow-2.x-FF6F00?logo=tensorflow&logoColor=white)](https://www.tensorflow.org/)
[![Keras](https://img.shields.io/badge/Keras-3.x-D00000?logo=keras&logoColor=white)](https://keras.io/)

> **Status: Paused at 1.2 — 703 candidates, all 7 classes ≥ 100. The next session starts with 1.3.**
> The execution layer is **notebooks**; the planning layer is **docs**. There is
> no API, no mobile app, and no trained model yet. Every metric in the notebook is
> a placeholder until the dataset is collected.

> **Plan:** 6 milestones · 26 phases · **6 done · 0 in progress**. See
> [`docs/04-milestones.md`](docs/04-milestones.md) and
> [`docs/10-progress.md`](docs/10-progress.md).

> **Smoke test:** the notebook pipeline was executed locally with Python 3.12,
> TensorFlow 2.21.0, Keras 3.15.1, and nbconvert 7.17.2 using a synthetic
> 140-image dataset (2 + 1 epochs). It completed without cell errors and produced
> `.keras`, `.h5`, `.tflite`, and `class_names.json`. The metrics from that run
> are meaningless; real results require the actual dataset.

> **View outputs without running:** open
> [`notebooks/01_khatsphere_ml.smoke-test.executed.ipynb`](notebooks/01_khatsphere_ml.smoke-test.executed.ipynb).
> That file is a committed execution snapshot; the source notebook stays clean.

## What this repo is

A clean research workspace for classifying Arabic calligraphy into seven styles
with transfer learning. The entire workflow lives in one notebook:

**[`notebooks/01_khatsphere_ml.ipynb`](notebooks/01_khatsphere_ml.ipynb)**

The notebook covers:

1. Dataset audit — counts, class balance, sample images
2. Train/validation split
3. Transfer learning with EfficientNetB0
4. Fine-tuning
5. Evaluation — classification report and confusion matrix
6. Export — `.keras`, `.h5`, `.tflite`, and `class_names.json`

When the notebook produces a model artifact, serving moves to a **new**
repository. The execution layer stays notebook-only; `docs/` is the planning
layer.

## Documentation

| Document | Purpose |
| --- | --- |
| [Docs index](docs/README.md) | Map of all planning documents |
| [Project brief](docs/00-project-brief.md) | Problem, users, scope, success criteria |
| [Strategy](docs/01-strategy.md) | Research, data, model, evaluation, delivery strategy |
| [Methodology](docs/02-methodology.md) | Operational protocol for data and training |
| [Architecture](docs/03-architecture.md) | Notebook-first architecture and future handoff |
| [Milestones and phases](docs/04-milestones.md) | 6 milestones, 26 phases, progress table |
| [Roadmap](docs/05-roadmap.md) | Timeline, dependencies, critical path |
| [Dataset plan](docs/06-dataset-plan.md) | Classes, sources, licensing, annotation |
| [Evaluation plan](docs/07-evaluation-plan.md) | Metrics, protocol, reporting |
| [Risk register](docs/08-risk-register.md) | Risks, impact, mitigation |
| [Decisions](docs/09-decisions.md) | ADR log |
| [Progress](docs/10-progress.md) | Current status and evidence |
| [Glossary](docs/11-glossary.md) | Terms and definitions |
| [Phase 1.1 plan](docs/plans/1.1-source-audit.md) | Source and license audit checklist |
| [Phase 1.2 plan](docs/plans/1.2-collection.md) | Whole-artwork collection and candidate curation |
| [Phase 1.3 plan](docs/plans/1.3-pilot-labeling.md) | 140-image pilot, agreement, curation |
| [Handover 1.2](docs/handover/2026-11-28-phase-1.2.md) | Session handover and next-step guidance |
| [Dataset skill](.opencode/skills/khatsphere-dataset/SKILL.md) | Agent workflow for dataset work |

## Open in Colab

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ridwanafazn/khatsphere/blob/main/notebooks/01_khatsphere_ml.ipynb)

In Colab:

1. Mount Google Drive.
2. Point `DATA_DIR` to your raw dataset folder.
3. Run the cells from top to bottom.

For local Jupyter:

```bash
pip install tensorflow scikit-learn matplotlib pillow jupyter
jupyter notebook notebooks/01_khatsphere_ml.ipynb
```

## Smoke test output

The exact outputs from the local synthetic-data run are in
[`notebooks/01_khatsphere_ml.smoke-test.executed.ipynb`](notebooks/01_khatsphere_ml.smoke-test.executed.ipynb).

That run used 140 synthetic images (7 classes × 20), 2 head epochs, and 1
fine-tuning epoch. It completed without cell errors and produced `.keras`,
`.h5`, `.tflite`, and `class_names.json`. **The metrics are not real**; the
synthetic images are colour-coded, so the model can cheat.

The cleaned notebook at the top of this README has no outputs and the full
15 + 10 epoch schedule. Run that one with the real dataset.

### Notebook output convention

- `01_khatsphere_ml.ipynb` — clean source, no outputs. This is the file to run.
- `*.executed.ipynb` — committed execution snapshot. Open this on GitHub to see
  the outputs without running anything locally.
- After every real run, the executed snapshot is updated and linked here.

## The seven styles

| # | Style | Arabic | Main visual cues |
| --- | --- | --- | --- |
| 0 | Naskh | نسخ | Clear, cursive, balanced; body text and Quranic manuscripts. |
| 1 | Thuluth | ثلث | Monumental, ornate; strong contrast and sweeping curves. |
| 2 | Diwani | ديواني | Fluid Ottoman chancery; dense, interlocking, diagonal. |
| 3 | Kufic | كوفي | Angular, geometric; strong horizontal rhythm. |
| 4 | Riq'ah | رقعة | Compact, simplified everyday handwriting. |
| 5 | Farisi (Nasta'liq) | فارسي | Persian-derived hanging baseline; vertically stacked. |
| 6 | Maghribi | مغربي | North African/Andalusian; round, wide curves, open counters, distinctive regional letter forms. |

> The seven-style list is a pragmatic, popular taxonomy. The classical "six pens"
> are different (Thuluth, Naskh, Muhaqqaq, Rayhani, Tawqi', Riq'ah); Kufic,
> Diwani, Farisi, and Maghribi are major styles outside that set.

The class order is read from `train_ds.class_names` and saved to
`class_names.json`. The API must use the same order when it is built.

## Dataset layout

```text
data/raw/
  naskh/
  thuluth/
  diwani/
  kufic/
  riqah/
  farisi/
  maghribi/
```

The dataset is **not** committed to Git. Keep it in Google Drive, a local folder,
or a Hugging Face Dataset. The notebook counts only `.jpg`, `.jpeg`, `.png`, and
`.webp` files.

**Sampling unit:** one image = one artwork/page/panel. We do **not** enumerate
the 28 Arabic letters or their positional forms; that is a glyph-level task and a
v0.2 extension (ADR-014).

Planned sources: Wikimedia Commons, Met Museum Open Access, Library of Congress,
Gallica BnF, Qatar Digital Library, Leiden University Libraries, and Internet
Archive. Prefer public domain / CC0; record the license and source for every
image.

**Audit first pass:** Met, Wikimedia, and Leiden are approved; LOC, Gallica, QDL,
and Internet Archive are limited. Commons category counts are inconsistent;
Riq'ah, Diwani, and Maghribi need manual coverage review. See
[`docs/plans/1.1-source-audit.md`](docs/plans/1.1-source-audit.md).

**Pilot collection:** 703 candidates — 603 Wikimedia Commons + 100 Riq'ah pages
from the BYU manuscript `sharhsadralshari00ubai` (1713). All seven classes have
≥ 100; the manifest has 0 errors and 0 warnings. The BYU item has no explicit IA
license; it is marked `PDM-1.0` by age and must be verified before public
redistribution. See [`docs/plans/1.2-collection.md`](docs/plans/1.2-collection.md).

## Outputs

The notebook writes:

| File | Purpose |
| --- | --- |
| `khatsphere_model.keras` | Preferred Keras format |
| `khatsphere_model.h5` | Legacy format, if you specifically need it |
| `khatsphere_model.tflite` | Mobile-friendly export |
| `class_names.json` | Class order contract for the API |

Do **not** commit these artifacts. Publish them to Hugging Face Hub or a GitHub
Release, then point the API repository at that artifact.

## Methodology notes

- **Split by artwork/source.** The notebook's 80/20 split is for exploration
  only. Multiple photos of the same manuscript page must stay in one split.
- **No horizontal flip.** Arabic script is direction-sensitive; a mirrored image
  is not a valid sample.
- **No test-set tuning.** Lock the test set before the final run.
- **Macro-F1 is the primary metric**, not accuracy alone.
- **License manifest.** Every image needs a source URL and a license entry.
- **Small data is a risk.** Use transfer learning, augmentation, class weights,
  and report confidence intervals.

## When the notebook is done

1. Evaluate once on the locked test set.
2. Record accuracy, macro-F1, per-class recall, and the confusion matrix.
3. Publish the model artifact and `class_names.json`.
4. Create a new repository **`khatsphere-api`** for FastAPI + Docker + Railway.
5. Create a new repository **`khatsphere-app`** for the Flutter client.

This repository should not grow an API or an app. Its job is the experiment.

## Roadmap

- [x] Notebook scaffold (dataset audit, training, evaluation, export)
- [ ] Dataset v0.1 — 7 classes, license manifest, pilot annotation
- [ ] Baseline and transfer-learning results
- [ ] Final held-out evaluation
- [ ] Publish model artifact
- [ ] `khatsphere-api` repository
- [ ] `khatsphere-app` repository

## Project history

Khatsphere started in 2024 as a capstone project by four students in
*Pembelajaran Mesin D*. The original dataset, model, notebook, APK, and paper
are no longer accessible. This 2026 rebuild starts from a clean notebook and a
documented dataset plan instead of pretending the old results can be reproduced.

## Credits

Original 2024 capstone team:

| Name | Role |
| --- | --- |
| Ridwan Ahmad Fauzan | Machine Learning Engineer and Back-end Developer |
| Sami Irhamnillah | Mobile Developer |
| Wildan Fathu Rijan | Team member |
| Yuda Ristian Asgari | Machine Learning Engineer |

2026 rebuild and maintenance: **Ridwan Ahmad Fauzan**.

## License

Released under the [MIT License](LICENSE). Copyright (c) 2026 Ridwan Ahmad
Fauzan.

---

## Bahasa Indonesia

**Khatsphere** adalah riset klasifikasi gaya kaligrafi Arab (khat) dengan
pendekatan **notebook-first**. Repo ini sengaja hanya berisi notebook; tidak ada
API, tidak ada aplikasi mobile, dan belum ada model terlatih.

Notebook utama:
**[`notebooks/01_khatsphere_ml.ipynb`](notebooks/01_khatsphere_ml.ipynb)**

Isi notebook:

1. Audit dataset — jumlah gambar per kelas dan visualisasi sampel
2. Split train/validation
3. Transfer learning EfficientNetB0
4. Fine-tuning
5. Evaluasi — classification report dan confusion matrix
6. Export — `.keras`, `.h5`, `.tflite`, dan `class_names.json`

### Tujuh gaya

Naskh, Thuluth, Diwani, Kufic, Riq'ah, Farisi (Nasta'liq), Maghribi.

### Struktur data

```text
data/raw/
  naskh/
  thuluth/
  diwani/
  kufic/
  riqah/
  farisi/
  maghribi/
```

Dataset tidak di-commit. Simpan di Google Drive, folder lokal, atau Hugging Face
Datasets. Notebook hanya menghitung file `.jpg`, `.jpeg`, `.png`, dan `.webp`.

### Setelah model selesai

Kalau notebook sudah menghasilkan `.keras`/`.h5`/`.pkl`:

1. Evaluasi sekali pada test set yang dikunci.
2. Publikasikan artefak model + `class_names.json`.
3. Buat repo baru **`khatsphere-api`** untuk FastAPI + Docker + Railway.
4. Buat repo baru **`khatsphere-app`** untuk Flutter.

Repo ini tetap fokus ke notebook. API dan app tidak ditaruh di sini.

### Catatan metodologi

- Split berdasarkan karya/sumber, bukan per gambar
- Jangan horizontal flip untuk teks Arab
- Jangan tuning di test set
- Macro-F1 sebagai metrik utama
- Catat lisensi dan sumber setiap gambar

### Lisensi

MIT License, Copyright (c) 2026 Ridwan Ahmad Fauzan.
