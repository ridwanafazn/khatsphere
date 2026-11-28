# Khatsphere

**Identify six Arabic calligraphy styles from a single image.**

[![ML CI](https://github.com/ridwanafazn/khatsphere/actions/workflows/ml-ci.yml/badge.svg?branch=main)](https://github.com/ridwanafazn/khatsphere/actions/workflows/ml-ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.11+](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![TensorFlow](https://img.shields.io/badge/TensorFlow-2.x-FF6F00?logo=tensorflow&logoColor=white)](https://www.tensorflow.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.115%2B-009688?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![Flutter](https://img.shields.io/badge/Flutter-3.x-02569B?logo=flutter&logoColor=white)](https://flutter.dev/)

> **Project status: Phase 0 — scaffold (November 2026).**
> The dataset is being rebuilt from scratch and no model has been trained yet.
> Every number labelled *TBD* or *—* is a placeholder, not a result.

## Table of contents

- [Overview](#overview)
- [The problem](#the-problem)
- [The solution](#the-solution)
- [The six khat styles](#the-six-khat-styles)
- [Demo](#demo)
- [Architecture](#architecture)
- [Tech stack](#tech-stack)
- [Repository and branch map](#repository-and-branch-map)
- [Dataset](#dataset)
- [Model](#model)
- [Evaluation](#evaluation)
- [Getting started](#getting-started)
- [Research and methodology](#research-and-methodology)
- [Roadmap](#roadmap)
- [Project history](#project-history)
- [Credits](#credits)
- [License](#license)
- [Bahasa Indonesia](#bahasa-indonesia)

## Overview

Khatsphere is a computer-vision project for **Arabic calligraphy style
recognition**. A user takes or uploads a photo of a calligraphy artwork; a
TensorFlow/Keras classifier predicts which *khat* style it belongs to; a Flutter
app shows the predicted style, a confidence score, and a short explainer.

This repository is the **2026 rebuild** of the original 2024 capstone project.
The original dataset, model, and proposal assets are no longer available, so
this version starts from a documented, reproducible baseline instead of trying
to reconstruct files that no longer exist.

**Scope of the classifier**

- Input: one clear photo of a calligraphy artwork or manuscript page.
- Output: one of six styles, with confidence and top-k alternatives.
- Not OCR: the app does not read or translate the text.
- Not object detection: the whole image is classified. There is no bounding-box
  branch (see [ADR-001](docs/methodology.md#appendix-a-design-decisions)).

## The problem

Arabic calligraphy is one of the most distinctive visual traditions in Islamic
art, but its styles are hard to tell apart without training. Beginners often
confuse Naskh with Thuluth, or Riq'ah with Diwani, because the differences are
in proportion, rhythm, and stroke geometry rather than in obvious features.

Most available tools focus on **reading** Arabic text (OCR), not on **naming
the style**. Learning resources are scattered across books, museum catalogues,
and social media, and they rarely provide a quick way to check an unknown
artwork. Khatsphere is a small step toward filling that gap: a mobile-first
classifier that gives learners an immediate, explainable first answer.

Primary users:

- Calligraphy hobbyists who want a quick reference.
- Students and researchers who need a starting point for further reading.
- Educators who want a classroom-friendly demonstration tool.

## The solution

1. The user captures or selects an image.
2. The Flutter app uploads it to the FastAPI service.
3. The service preprocesses the image and runs the trained classifier.
4. The app displays the predicted style, confidence, and top-2 alternatives,
   together with a short description of the style's visual cues.

The app is deliberately narrow: **classification only**, six classes, one
artwork per photo. This keeps the evaluation honest and the scope achievable.

## The six khat styles

| # | Style | Arabic | Main visual cues |
| --- | --- | --- | --- |
| 0 | Naskh | نسخ | Clear, cursive, balanced; the workhorse script for body text and Quranic manuscripts. |
| 1 | Thuluth | ثلث | Monumental and ornate; long sweeping curves, heavy contrasts, often used for headings and architecture. |
| 2 | Diwani | ديواني | Fluid Ottoman chancery script; dense interlocking letters and dramatic diagonal flow. |
| 3 | Kufic | كوفي | Angular and geometric; strong horizontal rhythm, associated with early Quranic manuscripts. |
| 4 | Riq'ah | رقعة | Compact and quick; simplified strokes, widely used for everyday handwriting. |
| 5 | Farisi (Nasta'liq) | فارسي | Persian-derived hanging baseline; flowing, vertically stacked letter forms. |

Class definitions are operationalised in
[`docs/methodology.md`](docs/methodology.md#3-scope-and-class-definitions) and
implemented in [`ml/khatsphere_ml/classes.py`](ml/khatsphere_ml/classes.py).

## Demo

The public demo will be published after the Flutter MVP (Phase 4). Planned flow:

```mermaid
sequenceDiagram
    actor User
    participant App as Flutter app (branch: app)
    participant API as FastAPI (branch: api, Railway)
    participant Model as TensorFlow model (HF Hub)

    User->>App: Pick or capture a calligraphy image
    App->>API: POST /predict (multipart/form-data)
    API->>Model: Preprocess + inference
    Model-->>API: Class probabilities
    API-->>App: Top-k classes + confidence
    App-->>User: Style, confidence, short explainer
```

| Screen | Status |
| --- | --- |
| Home / image picker | Planned |
| Result / confidence | Planned |
| Style explorer | Planned |

Screenshots and a live link will be added when the app is available. No mock
metrics or fabricated screenshots are used in this README.

## Architecture

```mermaid
flowchart LR
    subgraph Client
        A[Flutter mobile app<br/>branch: app]
    end
    subgraph Serving
        B[FastAPI inference service<br/>branch: api<br/>Railway]
        C[(Model weights<br/>Hugging Face Hub)]
    end
    subgraph Training
        D[(Dataset<br/>Hugging Face Datasets)]
        E[Training and evaluation<br/>branch: main]
    end
    A -->|HTTPS multipart| B
    B -->|load and cache| C
    E -->|publish| C
    E -->|read| D
```

- **Client** — Flutter app, image picker + result screen.
- **Serving** — FastAPI, `POST /predict`, `GET /classes`, `GET /health`.
- **Model registry** — Hugging Face Hub, versioned weights.
- **Data registry** — Hugging Face Datasets, versioned and documented.
- **Training** — Python 3.11+, TensorFlow/Keras, reproducible splits and seeds.

More detail: [`docs/architecture.md`](docs/architecture.md) and
[`docs/api-contract.md`](docs/api-contract.md).

## Tech stack

| Layer | Choice | Why |
| --- | --- | --- |
| Machine learning | TensorFlow / Keras | Continuity with the original project; mature export path (SavedModel/TFLite). |
| Model approach | Transfer learning (EfficientNetB0 / MobileNetV3) | Strong accuracy with a small, newly collected dataset. |
| API | FastAPI | Typed request/response models, async, easy container deployment. |
| Mobile | Flutter | Single codebase for Android and iOS; fast iteration. |
| Data | Hugging Face Datasets | Versioned, public, and independent of Git history. |
| Weights | Hugging Face Hub | Versioned artifacts without bloating the repository. |
| API hosting | Railway | Simple Docker deployment with environment variables. |
| CI | GitHub Actions + pytest | Lint and test on every push and pull request. |

## Repository and branch map

This repository uses **one repository with three long-lived branches**:

| Branch | Purpose | Start here |
| --- | --- | --- |
| `main` | ML pipeline, research docs, project landing page | [`ml/`](ml/) · [`docs/`](docs/) |
| `api` | FastAPI inference service | `services/api/` |
| `app` | Flutter mobile client | `apps/mobile/` |

```bash
git clone https://github.com/ridwanafazn/khatsphere.git
cd khatsphere

git checkout main   # ML + docs
git checkout api    # FastAPI
git checkout app    # Flutter
```

> The branch layout is intentional but has trade-offs: the GitHub landing page
> shows `main`, so the API and app are one click away rather than visible in the
> file tree. Long-lived branches also drift over time. See
> [`docs/branch-strategy.md`](docs/branch-strategy.md) for the rationale, the
> workflow, and a migration path to a monorepo folder layout if the project
> grows.

## Dataset

The original 2024 dataset is gone. This rebuild collects a new, documented
dataset from public, license-compatible sources.

| Item | Plan |
| --- | --- |
| Classes | 6 (`naskh`, `thuluth`, `diwani`, `kufic`, `riqah`, `farisi`) |
| Target size | 300 images per class (1,800 total) for the first stable baseline |
| Sources | Wikimedia Commons, Met Museum Open Access, Library of Congress, Gallica BnF, Qatar Digital Library, Leiden University Libraries, Internet Archive |
| Licensing | Mixed, documented per image in `metadata.csv` (source URL, author, license) |
| Deduplication | Perceptual hash + manual review; no near-duplicates across splits |
| Splits | 70% train / 15% validation / 15% test, stratified **by artwork/source** |
| Annotation | Two annotators on a pilot set; Cohen's kappa target ≥ 0.70 |
| Storage | Hugging Face Datasets (link TBD) |

The dataset is **not** committed to Git. Raw and processed images are ignored by
`.gitignore`; only manifests, documentation, and code live here.

Full template: [`docs/dataset-card.md`](docs/dataset-card.md). Data layout:
[`data/README.md`](data/README.md).

## Model

| Item | Plan |
| --- | --- |
| Task | 6-class single-label image classification |
| Backbone | EfficientNetB0 or MobileNetV3 (ImageNet pretrained) |
| Input | 224 × 224 RGB |
| Training | Freeze backbone → train head → fine-tune top blocks |
| Regularisation | Class weights, label smoothing, early stopping |
| Augmentation | Rotation ±7°, brightness/contrast, slight perspective, random crop. **No horizontal flip** (it changes Arabic reading direction). |
| Export | SavedModel and TFLite (mobile-friendly) |
| Registry | Hugging Face Hub (link TBD) |

The model is **not** an R-CNN and does not predict bounding boxes. The original
proposal mentioned R-CNN; that was a mismatch between the stated method and the
actual task. See [ADR-001](docs/methodology.md#appendix-a-design-decisions).

Full template: [`docs/model-card.md`](docs/model-card.md).

## Evaluation

| Metric | Target | Status |
| --- | --- | --- |
| Accuracy | ≥ 0.80 | — |
| Macro-F1 (primary) | ≥ 0.78 | — |
| Per-class recall (min) | ≥ 0.70 | — |
| Top-2 accuracy | ≥ 0.92 | — |
| Cohen's kappa (labels) | ≥ 0.70 | — |

Protocol:

- A held-out test set that is **never** used for tuning.
- Stratified 5-fold cross-validation on train + validation for model selection.
- Report mean ± standard deviation across folds.
- Confusion matrix and per-class precision/recall, not just accuracy.
- Majority-class baseline for reference.
- Error analysis on misclassified examples (visual inspection + Grad-CAM).

No results are reported until the dataset and model exist. This is deliberate:
the previous version of the project could not be reproduced because its data,
splits, and training configuration were not documented.

## Getting started

### 1. Clone

```bash
git clone https://github.com/ridwanafazn/khatsphere.git
cd khatsphere
```

### 2. Machine learning (branch `main`)

```bash
git checkout main
cd ml
python -m venv .venv

# Windows
.venv\Scripts\activate
# macOS / Linux
# source .venv/bin/activate

pip install -r requirements.txt
pytest -q
```

Training, evaluation, and export scripts will be added in Phase 2. The package
layout and class definitions are already in place.

### 3. API (branch `api`)

```bash
git checkout api
cd services/api
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt -r requirements-dev.txt
uvicorn app.main:app --reload
```

Open `http://127.0.0.1:8000/docs`. Until model weights are published,
`POST /predict` returns **503** with a clear message; `GET /health` and
`GET /classes` work without TensorFlow.

### 4. Flutter app (branch `app`)

```bash
git checkout app
cd apps/mobile
flutter pub get

# Android emulator: 10.0.2.2 points to the host machine
flutter run --dart-define=API_BASE_URL=http://10.0.2.2:8000
```

Use your machine's LAN IP when running on a physical device.

## Research and methodology

The project is also a small research exercise. The core questions are:

- **RQ1** — How accurately can transfer learning classify six Arabic
  calligraphy styles with a newly collected, modestly sized dataset?
- **RQ2** — Which styles are most frequently confused, and which visual cues
  drive those errors?
- **RQ3** — Does the classifier generalise across sources (museum manuscript
  scans vs. modern calligraphy artworks)?

The full protocol — class definitions, labeling rubric, data collection,
splits, augmentation, training, evaluation, and limitations — is in
[`docs/methodology.md`](docs/methodology.md).

Reproducibility rules:

- Fixed random seeds and recorded package versions.
- Dataset version and split manifests committed as metadata, not images.
- A baseline before any transfer-learning result.
- No test-set tuning.
- Model card and dataset card updated with every release.

## Roadmap

- [x] **Phase 0 — Scaffold** (November 2026)
  Repository, MIT license, README, methodology, dataset/model cards, ML package,
  CI.
- [ ] **Phase 1 — Dataset**
  Collect and document the six classes; annotate a pilot set; measure kappa;
  publish to Hugging Face Datasets.
- [ ] **Phase 2 — Baseline model**
  Train a transfer-learning baseline; report cross-validation metrics; run
  error analysis.
- [ ] **Phase 3 — API**
  Implement FastAPI inference, Docker image, Railway deployment, model loading
  from Hugging Face Hub.
- [ ] **Phase 4 — Flutter app**
  Image picker, upload, result screen, style explainer; connect to the deployed
  API.
- [ ] **Phase 5 — Evaluation and release**
  Final held-out evaluation, model card, demo link, screenshots, and a tagged
  release.

Detailed acceptance criteria: [`docs/roadmap.md`](docs/roadmap.md).

## Project history

Khatsphere started in 2024 as a capstone project by four students in
*Pembelajaran Mesin D*. The original plan covered Arabic calligraphy style
classification, a Flask API, and an Android app.

The 2024 Google Drive assets (dataset, model, notebook, APK, and paper) are no
longer accessible, and the repositories contain only skeletons. Rather than
pretending the old results can be reproduced, this repository documents a clean
rebuild: a new dataset, a new training pipeline, and a new client.

## Credits

Original 2024 capstone team:

| Name | Role |
| --- | --- |
| Ridwan Ahmad Fauzan | Machine Learning Engineer and Back-end Developer |
| Sami Irhamnillah | Mobile Developer |
| Wildan Fathu Rijan | Team member |
| Yuda Ristian Asgari | Machine Learning Engineer |

2026 rebuild and maintenance: **Ridwan Ahmad Fauzan**.

The original proposal, Canva deck, and design assets are intentionally **not**
included in this repository. The code and documentation here are new work; the
project direction and the six-style taxonomy are credited to the original team.

## License

Released under the [MIT License](LICENSE). Copyright (c) 2026 Ridwan Ahmad
Fauzan.

---

## Bahasa Indonesia

**Khatsphere** adalah proyek computer vision untuk **mengenali gaya kaligrafi
Arab (khat)** dari satu gambar. Pengguna memotret atau mengunggah karya
kaligrafi, lalu model TensorFlow/Keras memprediksi gayanya, dan aplikasi Flutter
menampilkan hasil beserta tingkat keyakinan dan penjelasan singkat.

Ini adalah **rebuild 2026** dari proyek capstone 2024. Dataset, model, notebook,
APK, dan paper versi lama sudah tidak tersedia, jadi versi ini dimulai dari
nol dengan dokumentasi yang bisa direproduksi.

### Enam gaya khat

| # | Gaya | Arab | Ciri utama |
| --- | --- | --- | --- |
| 0 | Naskh | نسخ | Jelas, kursif, seimbang; dipakai untuk teks utama dan mushaf. |
| 1 | Thuluth | ثلث | Monumental dan ornamental; lengkung panjang, kontras tebal-tipis. |
| 2 | Diwani | ديواني | Kursif kantor Ottoman; rapat, mengalir, diagonal dramatis. |
| 3 | Kufic | كوفي | Angular dan geometris; ritme horizontal kuat, manuskrip Qur'an awal. |
| 4 | Riq'ah | رقعة | Ringkas dan cepat; goresan sederhana untuk tulisan sehari-hari. |
| 5 | Farisi (Nasta'liq) | فارسي | Baseline menggantung khas Persia; mengalir dan vertikal. |

### Stack

- **ML:** TensorFlow/Keras, transfer learning EfficientNetB0/MobileNetV3
- **API:** FastAPI, deploy di Railway
- **Mobile:** Flutter (Android/iOS)
- **Dataset:** Hugging Face Datasets
- **Model weights:** Hugging Face Hub
- **CI:** GitHub Actions + pytest

### Status

**Phase 0 — scaffold.** Dataset belum dikumpulkan dan model belum dilatih. Semua
angka evaluasi di README ini masih placeholder (—/TBD), bukan hasil.

### Struktur branch

| Branch | Fokus |
| --- | --- |
| `main` | ML, dokumentasi, landing page proyek |
| `api` | FastAPI inference service |
| `app` | Flutter mobile app |

### Cara menjalankan

```bash
# ML
git checkout main
cd ml
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
pytest -q

# API
git checkout api
cd services/api
pip install -r requirements.txt -r requirements-dev.txt
uvicorn app.main:app --reload

# Flutter
git checkout app
cd apps/mobile
flutter pub get
flutter run --dart-define=API_BASE_URL=http://10.0.2.2:8000
```

`POST /predict` mengembalikan **503** sampai model dipublikasikan. Endpoint
`/health` dan `/classes` sudah bisa dipakai tanpa TensorFlow.

### Roadmap

- [x] Phase 0 — scaffold, README, MIT, CI
- [ ] Phase 1 — dataset 6 kelas + pilot labeling + kappa
- [ ] Phase 2 — baseline transfer learning + evaluasi
- [ ] Phase 3 — API FastAPI + Docker + Railway
- [ ] Phase 4 — Flutter app + koneksi API
- [ ] Phase 5 — evaluasi final + rilis

Dokumen lengkap:

- [Metodologi](docs/methodology.md)
- [Dataset card](docs/dataset-card.md)
- [Model card](docs/model-card.md)
- [Arsitektur](docs/architecture.md)
- [Kontrak API](docs/api-contract.md)
- [Roadmap](docs/roadmap.md)
- [Strategi branch](docs/branch-strategy.md)

### Lisensi

MIT License, Copyright (c) 2026 Ridwan Ahmad Fauzan. Kredit tim capstone 2024
tetap dicantumkan di README.
