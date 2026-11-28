# Architecture

## Current architecture

The repository is **notebook-first**. The notebook is the execution unit; docs
are the planning layer. There is no API or app in this repository.

```mermaid
flowchart LR
    A[(Raw images<br/>not in Git)] --> B[Notebook: dataset audit]
    B --> C[Train/validation split]
    C --> D[EfficientNetB0 transfer learning]
    D --> E[Fine-tuning]
    E --> F[Evaluation]
    F --> G[Artifacts]
    G --> H[Model registry<br/>HF Hub or release]
    G --> I[class_names.json<br/>index contract]
    G --> J[Executed notebook<br/>*.executed.ipynb]
```

## Artifact contract

| Artifact | Required | Purpose |
| --- | --- | --- |
| `khatsphere_model.keras` | Yes | Preferred Keras model |
| `class_names.json` | Yes | Ordered class list; index `i` = `class_names[i]` |
| `khatsphere_model.h5` | Optional | Legacy consumers |
| `khatsphere_model.tflite` | Optional | Mobile/edge inference |
| `*.executed.ipynb` | Yes | Evidence of the run, viewable on GitHub |
| Metrics report | Yes | Accuracy, macro-F1, per-class, confusion matrix |

Do not commit model binaries or datasets. Publish them to Hugging Face Hub or a
GitHub Release.

## Class order is a contract

`image_dataset_from_directory` sorts folders alphabetically. The notebook saves
`train_ds.class_names` to `class_names.json`. The future API must load that file
and map output index `i` to `class_names[i]`. Never assume the order is the same
as the README table.

## Repository boundaries

| Repository | Responsibility | Status |
| --- | --- | --- |
| `khatsphere` | Notebooks, docs, execution snapshots | Active |
| `khatsphere-api` | FastAPI, Docker, Railway, model loading | Future |
| `khatsphere-app` | Flutter client | Future |

The handoff is artifact-gated: API work starts only after a model artifact and
`class_names.json` exist. App work starts only after the API contract passes.

## Future serving architecture

```mermaid
flowchart LR
    A[Flutter app] -->|multipart image| B[FastAPI on Railway]
    B -->|load weights| C[(Hugging Face Hub)]
    B -->|load class order| D[class_names.json]
    B -->|prediction| A
```

The API will expose `GET /health`, `GET /classes`, and `POST /predict`. The
prediction response includes the model version for traceability. Uploads are
processed in memory and not persisted.

## Environment

| Component | Version used for the smoke test |
| --- | --- |
| Python | 3.12.16 |
| TensorFlow | 2.21.0 |
| Keras | 3.15.1 |
| scikit-learn | 1.9.1 |
| matplotlib | 3.11.2 |
| Pillow | 13.0.0 |
| nbconvert | 7.17.2 |

Keras 3 removed `include_preprocessing` from `EfficientNetB0`; the model already
contains `Rescaling` + `Normalization`. See
[`09-decisions.md`](09-decisions.md#adr-006).

## Failure modes

| Failure | Detection | Response |
| --- | --- | --- |
| Missing dataset | Notebook `FileNotFoundError` | Point `DATA_DIR` to the dataset |
| Missing class folder | Audit count = 0 | Fix the dataset before training |
| Class order mismatch | API predictions look wrong | Load `class_names.json` |
| Version drift | Import or API error | Pin versions; use a fresh venv |
| Artifact drift | Metrics differ from model card | Re-evaluate the exact artifact |
| Data leakage | Suspiciously high accuracy | Check group split and duplicates |

## Related documents

- [Methodology](02-methodology.md)
- [Milestones](04-milestones.md)
- [Decisions](09-decisions.md)
- [Risk register](08-risk-register.md)
