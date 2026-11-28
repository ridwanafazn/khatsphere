# Dataset Card — Khatsphere Calligraphy Styles

**Status:** Draft · dataset not yet collected
**Version:** TBD
**Last updated:** 2026-11-28

## Overview

Khatsphere Calligraphy Styles is a planned image dataset for six-class Arabic
calligraphy style classification. Each example is a single image of a
calligraphy artwork or manuscript page, labelled by its dominant script style.

The dataset does not yet exist. This card documents the collection plan so that
the resulting dataset is auditable, license-compatible, and reproducible.

## Classes

| ID | Slug | Name | Arabic | Target count |
| --- | --- | --- | --- | --- |
| 0 | `naskh` | Naskh | نسخ | 300 |
| 1 | `thuluth` | Thuluth | ثلث | 300 |
| 2 | `diwani` | Diwani | ديواني | 300 |
| 3 | `kufic` | Kufic | كوفي | 300 |
| 4 | `riqah` | Riq'ah | رقعة | 300 |
| 5 | `farisi` | Farisi (Nasta'liq) | فارسي | 300 |

Operational definitions and ambiguity rules are in
[`methodology.md`](methodology.md#3-scope-and-class-definitions).

## Sources

Planned sources:

- Met Museum Open Access
- Library of Congress
- Wikimedia Commons (public-domain and CC-licensed files)
- Gallica BnF
- Qatar Digital Library
- Leiden University Libraries
- Internet Archive

Source selection prioritises public domain and CC0. CC BY and CC BY-SA are
allowed when attribution is recorded. Modern artworks require explicit
permission.

## Licensing policy

This is a **mixed-license dataset with per-item documentation**. There is no
single license for the image collection.

Every image has a row in `metadata.csv`:

| Field | Meaning |
| --- | --- |
| `file_name` | Relative path in the dataset |
| `style` | One of the six slugs |
| `source_url` | Canonical item URL |
| `source_name` | Collection or institution |
| `author` | Creator, if known |
| `license` | SPDX identifier or `permission` / `unknown` |
| `date_accessed` | ISO date |
| `notes` | Provenance or ambiguity notes |

Images with `unknown` license are excluded from publication.

## Collection

1. Build the source list and record collection-level license terms.
2. Download the highest available resolution.
3. Strip personal EXIF metadata.
4. Compute pHash and flag near-duplicates (Hamming distance ≤ 6).
5. Manually review duplicates and ambiguous styles.
6. Assign a provisional label and confidence (`certain`, `probable`,
   `uncertain`).
7. Freeze a version and publish the manifest before training.

Exclusion criteria: blur, heavy crop, watermark, multiple equally dominant
styles, modern imitation without calligraphic structure, and unclear license.

## Annotation

- Pilot: 120 images (20 per class), two annotators.
- Agreement: Cohen's kappa, target **κ ≥ 0.70**.
- If κ < 0.70, refine the rubric and re-annotate.
- Final labels: one annotator, with a second reviewer on a random 20% sample.
- Unresolved disagreements are excluded.

## Splits

| Split | Share | Rule |
| --- | --- | --- |
| Train | 70% | Stratified by class |
| Validation | 15% | Stratified by class |
| Test | 15% | Locked before training |

Splits are grouped by artwork/source, not by individual image. A split manifest
(`splits.csv`) records the assignment and group ID.

## Preprocessing

- Resize to 224 × 224 with aspect-ratio padding.
- Backbone-specific normalisation at training time.
- No horizontal flip.
- Raw images are preserved; preprocessing is reproducible from code.

## Known limitations and biases

- **Source bias:** museum scans differ from phone photos of modern artworks.
- **Class imbalance:** some styles are better represented in public collections.
- **Label ambiguity:** Naskh/Thuluth and Riq'ah/Diwani boundaries can be subtle.
- **Coverage:** the dataset does not represent every regional calligraphic
  tradition.
- **License coverage:** some modern works will be excluded, which may skew the
  dataset toward historical manuscripts.

## Maintenance

- Dataset versions follow `vMAJOR.MINOR`.
- Every release includes this card, `metadata.csv`, `splits.csv`, and a changelog.
- The dataset is hosted on Hugging Face Datasets (link TBD).
- Images are not committed to Git.

## Contact

Ridwan Ahmad Fauzan · [@ridwanafazn](https://github.com/ridwanafazn)

## Changelog

| Version | Date | Change |
| --- | --- | --- |
| — | 2026-11-28 | Plan documented; no data collected yet. |
