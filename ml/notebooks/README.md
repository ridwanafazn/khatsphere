# Notebooks

Notebooks are for exploration, not production. Every notebook must be
reproducible from the documented dataset version.

Planned notebooks:

1. `01_data_audit.ipynb` — class counts, image size distribution, duplicates.
2. `02_baseline.ipynb` — majority-class and embedding baselines.
3. `03_transfer_learning.ipynb` — training and fine-tuning.
4. `04_error_analysis.ipynb` — confusion pairs and Grad-CAM inspection.

Rules:

- Clear outputs before committing if they contain large images or personal data.
- Do not commit datasets or model weights.
- Record the dataset version and package versions at the top.
- Prefer moving stable logic into `khatsphere_ml/` and keeping notebooks thin.
