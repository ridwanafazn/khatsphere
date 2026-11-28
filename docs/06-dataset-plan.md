# Dataset Plan

**Status:** planned · no data collected yet
**Target version:** v0.1
**Storage:** Hugging Face Datasets (future); local/Drive during collection

## Classes and targets

| ID | Slug | Name | Arabic | Pilot minimum | Stable target |
| --- | --- | --- | --- | ---: | ---: |
| 0 | `naskh` | Naskh | نسخ | 100 | 300 |
| 1 | `thuluth` | Thuluth | ثلث | 100 | 300 |
| 2 | `diwani` | Diwani | ديواني | 100 | 300 |
| 3 | `kufic` | Kufic | كوفي | 100 | 300 |
| 4 | `riqah` | Riq'ah | رقعة | 100 | 300 |
| 5 | `farisi` | Farisi (Nasta'liq) | فارسي | 100 | 300 |
| 6 | `maghribi` | Maghribi | مغربي | 100 | 300 |

Pilot total: 700 images. Stable total: 2,100 images.

**1.2 collection result:** 703 candidates: 603 from Wikimedia Commons + 100
Riq'ah pages from the BYU manuscript `sharhsadralshari00ubai` (1713). All seven
classes have ≥ 100. The BYU item has no explicit IA license; it is marked
`PDM-1.0` by age and must be verified before public redistribution. The 344 MB
image pool is local and gitignored; curation/labeling happens in 1.3.

## Sources

| Source | Expected license | Use |
| --- | --- | --- |
| Met Museum Open Access | Public domain / CC0 | Manuscripts, calligraphy objects |
| Library of Congress | Public domain | Historical manuscripts |
| Wikimedia Commons | PD / CC BY / CC BY-SA | Broad coverage; verify per file |
| Internet Archive | Public domain / mixed | Scanned books and manuscripts |
| Gallica BnF | Public domain / mixed | Islamic manuscripts |
| Qatar Digital Library | Public domain / mixed | Arabic scientific manuscripts |
| Leiden University Libraries | Public domain / mixed | Islamic manuscripts |
| Modern artists | Permission required | Contemporary calligraphy |

Prefer public domain and CC0. CC BY / CC BY-SA are allowed with attribution.
Exclude anything with unclear terms.

**Audit result (1.1):** Met, Wikimedia, and Leiden are approved; LOC, Gallica,
QDL, and Internet Archive are limited. See
[`plans/1.1-source-audit.md`](plans/1.1-source-audit.md). Modern art is excluded
from v0.1; the dataset uses historical manuscripts and calligraphy objects.

## Sampling unit and diversity

One image = one artwork, manuscript page, panel, or inscription. The label is the
dominant khat style. We do **not** collect a 28-letter × positional-form grid;
that is a glyph-level task (ADR-014).

Track these dimensions while collecting:

| Dimension | Values |
| --- | --- |
| `artwork_type` | manuscript_page, calligraphic_panel, architectural_inscription, object, other |
| `composition` | dense_text, single_word, cartouche, illuminated_page, other |
| `period` / `region` | free text when metadata is available |
| Source | Commons, Met, Leiden, LOC, Gallica, QDL, IA |
| Quality | sharp, well-lit, ≥ 512 px shortest side |

1.2 collects a **candidate pool**. 1.3 curates and labels the pilot; candidates
are not final training data.

## Manifest

`metadata.csv`:

```csv
file_name,style,source_url,source_name,author,license,date_accessed,group_id,confidence,notes,artwork_type,composition,period,region,sha256,phash,width,height,license_name
naskh_0001.jpg,naskh,https://example.org/item/123,Met Museum,Unknown,CC0-1.0,2026-12-01,commons:123,probable,manuscript page,manuscript_page,dense_text,,,,,,,
```

The first ten fields are required. The rest are optional but recommended for
curation and deduplication.

`license` is an SPDX identifier (`CC0-1.0`, `CC-BY-4.0`, `PDM-1.0`, ...),
`permission`, or `unknown`. `unknown` images are excluded from publication.

## Collection workflow

1. Build the source list and record collection-level terms (phase 1.1).
2. Download the highest available resolution.
3. Strip personal EXIF metadata.
4. Verify the image opens and the shortest side is ≥ 512 px.
5. Assign a provisional class label and a confidence flag.
6. Compute pHash; flag near-duplicates.
7. Manual review of duplicates and ambiguous styles.
8. Freeze the manifest and version.
9. Publish to Hugging Face Datasets.

## Inclusion / exclusion

**Include**

- One clear artwork or manuscript page.
- Legible script occupying a meaningful part of the image.
- Shortest side ≥ 512 px after cropping.
- License compatible with research use and, where applicable, redistribution.

**Exclude**

- Blur, heavy crop, watermark, or UI overlays.
- Multiple equally dominant styles.
- Modern imitation without calligraphic structure.
- Unclear license.
- Near-duplicate of an existing image.

## Annotation

- Pilot: 140 images (20 per class × 7 classes).
- v0.1 uses a **self double-pass**: the same annotator labels twice, at least
  48 hours apart, blind to the first pass.
- Use the rubric in [`02-methodology.md`](02-methodology.md).
- Compute **intra-rater Cohen's kappa**. Target **κ ≥ 0.70**. This is not
  inter-rater agreement.
- If κ < 0.70: refine the rubric, re-annotate.
- Inter-rater kappa is deferred; add a second annotator for a 20% sample later.
- Unresolved images are excluded.

## Deduplication

- pHash for every image.
- Flag pairs with Hamming distance ≤ 6.
- Manual review.
- Keep one copy per artwork; variants share a group ID.
- No group crosses train/validation/test.

## Splits

| Split | Share | Rule |
| --- | --- | --- |
| Train | 70% | Stratified by class |
| Validation | 15% | Stratified by class |
| Test | 15% | Locked before training |

`image_dataset_from_directory(validation_split=0.2)` is acceptable for the
exploratory notebook. The final run must use `splits.csv` with group-aware
assignment.

## Storage

- Raw/processed images: not committed to Git.
- Local: `data/raw/<class>/`.
- Colab: Google Drive or Hugging Face Datasets.
- Published: `ridwanafazn/khatsphere-dataset` on Hugging Face Datasets.
- Manifests (`metadata.csv`, `splits.csv`) may be committed when frozen.

## Tools and templates

| Tool | Path | Purpose |
| --- | --- | --- |
| Dataset skill | [`.opencode/skills/khatsphere-dataset/SKILL.md`](../.opencode/skills/khatsphere-dataset/SKILL.md) | Agent workflow for source audit, collection, labeling, splits |
| Source matrix | [`templates/source-license-matrix.csv`](templates/source-license-matrix.csv) | One row per source with license and access details |
| Metadata manifest | [`templates/metadata.csv`](templates/metadata.csv) | One row per image |
| Annotation sheet | [`templates/annotation-sheet.csv`](templates/annotation-sheet.csv) | Two-annotator pilot |
| Validator | [`.opencode/skills/khatsphere-dataset/scripts/validate_manifest.py`](../.opencode/skills/khatsphere-dataset/scripts/validate_manifest.py) | Checks files, metadata, licenses, and group splits |
| Phase 1.1 plan | [`plans/1.1-source-audit.md`](plans/1.1-source-audit.md) | Execution checklist for the source audit |

## Quality gates

| Gate | Criterion |
| --- | --- |
| Counts | ≥ 100/class for pilot (703 collected); 300/class target (2,100 total) |
| Licenses | Every image has a source and license |
| Labels | Intra-rater κ ≥ 0.70 on the pilot; inter-rater deferred |
| Duplicates | No near-duplicate crosses splits |
| Balance | No class below 50% of the largest class in the pilot |
| Documentation | Dataset card complete |

## Open questions

1. Which sources have enough per-style coverage for Farisi and Diwani?
2. Modern art is excluded from v0.1; revisit licensing in v0.2.
3. Should uncertain images be excluded or kept with a flag?
4. Do we need a separate "unknown" rejection class? (Current scope: no.)
5. What is the minimum viable test set for a stable per-class recall estimate?

## Related documents

- [Methodology](02-methodology.md)
- [Evaluation plan](07-evaluation-plan.md)
- [Milestones](04-milestones.md)
- [Risk register](08-risk-register.md)
