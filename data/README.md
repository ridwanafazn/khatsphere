# Data

This folder holds **manifests**, not images.

## Files

| File | Status | Purpose |
| --- | --- | --- |
| `source-license-matrix.csv` | Working | One row per source; license and access audit (phase 1.1) |
| `metadata.csv` | Header only | One row per image (phase 1.2+) |
| `splits.csv` | Header only | Group-aware train/validation/test assignment (phase 1.4) |
| `annotation/` | Headers only | Pilot labeling sheets for phase 1.3 |
| `raw/<slug>/` | Gitignored | Downloaded images |
| `processed/` | Gitignored | Resized/derived images, if any |

## Rules

- Never commit images.
- Every image has a row in `metadata.csv`.
- Every row has a source URL and a license.
- `unknown` license = exclude from publication.
- Split by `group_id`, not by individual image.
- Keep the test split locked before training.

## Validate

```bash
python .opencode/skills/khatsphere-dataset/scripts/validate_manifest.py \
  --data data/raw \
  --metadata data/metadata.csv \
  --splits data/splits.csv
```

Exit code `1` means errors. Warnings are allowed for the pilot.

## Templates

The canonical templates live in
[`docs/templates/`](../docs/templates/). Copy them here when starting a phase.
