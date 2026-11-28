# Khatsphere ML

Training and evaluation code for the six-class Arabic calligraphy classifier.

## Requirements

- Python **3.11 or 3.12** (TensorFlow wheels may lag behind 3.13)
- TensorFlow 2.16+
- A GPU is helpful but not required for the pilot

## Setup

```bash
cd ml
python -m venv .venv
.venv\Scripts\activate        # Windows
# source .venv/bin/activate   # macOS / Linux
pip install -r requirements.txt
pytest -q
```

The unit tests do **not** import TensorFlow, so they run quickly in CI.

## Package layout

```text
ml/
  khatsphere_ml/
    __init__.py
    classes.py      # canonical six-class definitions
    config.py       # image size, seed, splits, paths
    data.py         # dataset audit utilities
  tests/
  notebooks/        # exploration and training notebooks (to be added)
  scripts/          # train / evaluate / export scripts (to be added)
```

## Dataset layout

```text
data/raw/
  naskh/
  thuluth/
  diwani/
  kufic/
  riqah/
  farisi/
```

Raw data is gitignored. The dataset will be published on Hugging Face Datasets;
see [`docs/dataset-card.md`](../docs/dataset-card.md).

## Dataset audit

```python
from pathlib import Path
from khatsphere_ml.data import validate_dataset

report = validate_dataset(Path("../data/raw"))
print(report["counts"], report["total"], report["warnings"])
```

## Planned commands

These scripts will be added in Phase 2:

```bash
python -m khatsphere_ml.train --config configs/efficientnet_b0.yaml
python -m khatsphere_ml.evaluate --checkpoint models/best.keras
python -m khatsphere_ml.export --checkpoint models/best.keras --format tflite
```

Until then, the package provides the class definitions and dataset validation
used by the tests and documentation.

## Reproducibility

- Fixed seed (`SEED = 42`).
- Record `pip freeze` and the TensorFlow version.
- Record the dataset version and split manifest hash.
- Never tune on the test split.

See [`docs/methodology.md`](../docs/methodology.md) for the full protocol.
