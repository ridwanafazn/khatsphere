---
name: Khatsphere Dataset
description: Audit sources, verify licenses, collect and label seven khat styles, build metadata and group-aware splits, and validate the Khatsphere dataset before training.
---

# Khatsphere Dataset

Use this skill whenever the task involves sources, images, licenses, labels,
manifests, deduplication, or splits for Khatsphere.

## Non-negotiables

- Six classes only: `naskh`, `thuluth`, `diwani`, `kufic`, `riqah`, `farisi`.
- Every image has a source URL and a license.
- `unknown` license means **exclude from publication**.
- Images are never committed to Git.
- Split by artwork/source (`group_id`), not by individual image.
- No horizontal flip. No test-set tuning.
- The test split is locked before training.

## Read first

1. [`docs/02-methodology.md`](../../../docs/02-methodology.md)
2. [`docs/06-dataset-plan.md`](../../../docs/06-dataset-plan.md)
3. [`docs/plans/1.1-source-audit.md`](../../../docs/plans/1.1-source-audit.md)
4. [`references/license-policy.md`](references/license-policy.md)
5. [`references/labeling-rubric.md`](references/labeling-rubric.md)

## Workflow

### A. Source audit (phase 1.1)

1. Copy `docs/templates/source-license-matrix.csv` to
   `data/source-license-matrix.csv`.
2. Fill one row per source/collection. Record the license URL, attribution
   requirement, redistribution permission, access method, expected classes, and
   expected counts.
3. Set `status` to `todo`, `approved`, `limited`, or `rejected`.
4. Reject unclear licenses. Prefer public domain and CC0.
5. Summarise viable sources per class, gaps, and risks.

### B. Collection (phase 1.2)

1. Create `data/raw/<slug>/`.
2. For Wikimedia Commons candidates, run
   `scripts/collect_commons.py --per-class 100` (it records license, author,
   source, hashes, and rejects unclear licenses).
3. Otherwise, download the highest available resolution.
3. Strip personal EXIF metadata.
4. Name files `<slug>_<source>_<zero-padded-id>.<ext>`.
5. Add a row to `data/metadata.csv` for every image.
6. Run the validator:

   ```bash
   python .opencode/skills/khatsphere-dataset/scripts/validate_manifest.py \
     --data data/raw \
     --metadata data/metadata.csv
   ```

7. Fix errors before continuing.

### C. Annotation (phase 1.3)

1. Copy `docs/templates/annotation-sheet.csv`.
2. The same annotator labels a 140-image pilot twice, at least 48 hours apart,
   blind to the first pass. Inter-rater agreement is deferred.
3. Record confidence (`certain`, `probable`, `uncertain`) and visual cues.
4. Compute Cohen's kappa. Target **κ ≥ 0.70**.
5. If kappa is below target, refine the rubric and re-annotate.
6. Exclude unresolved images.

### D. Dedupe and split (phase 1.4)

1. Compute pHash; flag Hamming distance ≤ 6.
2. Manually review flagged pairs; keep one copy per artwork.
3. Assign `group_id`; no group may cross splits.
4. Create `data/splits.csv` with `file_name,split,group_id`.
5. Run the validator with `--splits data/splits.csv`.

### E. Dataset card and publish (phase 1.5)

1. Complete `docs/06-dataset-plan.md` with actual counts and sources.
2. Update `docs/10-progress.md`.
3. Publish to Hugging Face Datasets (ask the user for namespace and
   authentication).
4. Never commit images or model binaries.

## Validation contract

- Exit code `1` means errors; fix them.
- Warnings are acceptable for the pilot, not for a release.
- A manifest is valid only when every image has a row and every row has a file.

## Outputs

- `data/source-license-matrix.csv`
- `data/metadata.csv`
- `data/splits.csv`
- `data/raw/<slug>/...` (gitignored)
- annotation sheets
- dataset card / Hugging Face dataset card

## Guardrails

- Respect robots.txt, terms of service, and rate limits.
- Do not bypass paywalls or login walls.
- Do not use images with unclear licenses.
- Do not publish personal data from EXIF.
- Do not claim real metrics before the dataset and evaluation exist.

## References

- [`references/license-policy.md`](references/license-policy.md)
- [`references/labeling-rubric.md`](references/labeling-rubric.md)
- [`scripts/validate_manifest.py`](scripts/validate_manifest.py)
