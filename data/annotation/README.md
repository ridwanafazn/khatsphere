# Annotation

Pilot annotation workspace for phase 1.3. The images are local; these CSV files
contain labels, not images.

## Files

| File | Purpose |
| --- | --- |
| `pass_a.csv` | First labeling pass |
| `pass_b.csv` | Second labeling pass, completed ≥ 48 hours later and blind to A |
| `sample.csv` | 140 selected images (created in 1.3) |
| `exclusions.csv` | Curation/exclusion log |

## Rules

- Do not look at pass A while doing pass B.
- Label the **dominant script style**, not the format or decoration.
- Use the rubric in
  [`docs/02-methodology.md`](../../docs/02-methodology.md#labeling-rules) and
  [`.opencode/skills/khatsphere-dataset/references/labeling-rubric.md`](../../.opencode/skills/khatsphere-dataset/references/labeling-rubric.md).
- `confidence`: `certain`, `probable`, or `uncertain`.
- `decision`: `include` or `exclude`.
- Excluded rows are not counted in kappa.
- This is an **intra-rater** double-pass; it is not inter-rater agreement.

## Kappa

```bash
python .opencode/skills/khatsphere-dataset/scripts/cohen_kappa.py \
  --a data/annotation/pass_a.csv \
  --b data/annotation/pass_b.csv \
  --column style
```

Target: **κ ≥ 0.70**. If lower, refine the rubric and re-annotate.
