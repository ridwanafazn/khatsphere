# Scripts

Command-line entry points for the ML pipeline. These will be added in Phase 2.

| Script | Purpose |
| --- | --- |
| `train.py` | Train a transfer-learning model from a YAML config |
| `evaluate.py` | Evaluate a checkpoint on the locked test split |
| `export.py` | Export SavedModel and TFLite artifacts |
| `predict.py` | Run a single-image prediction for debugging |

Design rules:

- Configuration lives in YAML, not hard-coded constants.
- Every run writes a JSON report with metrics, seed, dataset version, and
  package versions.
- Scripts must fail loudly on missing classes or empty splits.
- No script may write to the test split during training.
