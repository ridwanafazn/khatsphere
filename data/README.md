# Data

Images and model weights are **not** committed to Git. This folder documents the
expected layout and the manifest format.

## Layout

```text
data/
  raw/
    naskh/
    thuluth/
    diwani/
    kufic/
    riqah/
    farisi/
  processed/
  splits/
    train.csv
    val.csv
    test.csv
  metadata.csv
```

`data/raw/`, `data/processed/`, and `data/splits/` are gitignored. The manifests
(`metadata.csv`, `splits.csv`) may be committed once the dataset is frozen,
provided they contain no personal data.

## Manifest format

`metadata.csv`:

```csv
file_name,style,source_url,source_name,author,license,date_accessed,notes
naskh_0001.jpg,naskh,https://example.org/item/123,Met Museum,Unknown,CC0,2026-11-28,manuscript page
```

`license` must be an SPDX identifier (`CC0-1.0`, `CC-BY-4.0`, `PDM-1.0`, ...),
`permission`, or `unknown`. Images with `unknown` are excluded from publication.

## Splits

- 70% train / 15% validation / 15% test.
- Stratified by class.
- Grouped by artwork/source to prevent leakage.
- The test split is locked before training.

## Hosting

The published dataset will live on Hugging Face Datasets (link TBD). The
repository stores only documentation and manifests.

See [`docs/dataset-card.md`](../docs/dataset-card.md) for the full policy.
