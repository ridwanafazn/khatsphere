# License Policy

This is a project policy, not legal advice. When in doubt, exclude the image or
ask the rights holder.

## Allowed licenses

| License | Publish dataset | Attribution | Notes |
| --- | --- | --- | --- |
| Public domain (PDM-1.0) | Yes | Usually not required | Preferred |
| CC0-1.0 | Yes | Not required | Preferred |
| CC-BY-4.0 | Yes | Required | Record author and source |
| CC-BY-SA-4.0 | Yes, with share-alike | Required | Document the share-alike obligation |
| Explicit permission | Yes, within the permission | Per agreement | Keep the permission text/date |
| Unknown | **No** | — | Exclude from publication |
| All rights reserved | **No** | — | Local evaluation only, if at all |

## Decision rules

1. Prefer public domain and CC0.
2. A source page saying "free to use" is not enough; find the actual license.
3. Record the license URL, not only the license name.
4. Record the author/creator when known.
5. If the license differs per item, record it per item.
6. If the license is unclear, exclude the image.
7. Do not scrape behind a login or paywall.
8. Do not redistribute an image whose license forbids it.

## Per-source notes

| Source | Default expectation | Check |
| --- | --- | --- |
| Met Museum Open Access | CC0 for Open Access images | Confirm the object is marked Open Access |
| Library of Congress | Public domain for many items | Check the item's rights statement |
| Wikimedia Commons | Per-file license | Open the file page, not the article |
| Internet Archive | Mixed | Check the item metadata |
| Gallica BnF | Public domain / mixed | Check the item's conditions |
| Qatar Digital Library | Public domain / mixed | Check the item page |
| Leiden University Libraries | Public domain / mixed | Check the item page |
| Modern artists | Permission required | Keep written permission |

## Manifest fields

| Field | Required | Notes |
| --- | --- | --- |
| `source_url` | Yes | Canonical item page |
| `source_name` | Yes | Institution or collection |
| `author` | Yes | `Unknown` is allowed |
| `license` | Yes | SPDX id, `permission`, or `unknown` |
| `date_accessed` | Yes | ISO date |
| `group_id` | Yes | Artwork/source group for splitting |

## Attribution

When attribution is required, include at least:

```text
Author. Title. Source institution. License. Source URL. Accessed YYYY-MM-DD.
```

Store attribution in the dataset card and, where practical, in the metadata.

## Exclusion log

Record excluded images and the reason:

```text
file/source | reason | date | reviewer
```

This prevents re-adding the same problematic item later.
