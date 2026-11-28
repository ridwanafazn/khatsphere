# Labeling Rubric

## Classes

| ID | Slug | Name | Arabic | Positive cues |
| --- | --- | --- | --- | --- |
| 0 | `naskh` | Naskh | نسخ | Clear cursive, short vertical strokes, rounded terminals, regular spacing, body-text rhythm |
| 1 | `thuluth` | Thuluth | ثلث | Monumental, strong thick–thin contrast, long sweeping curves, stacked composition |
| 2 | `diwani` | Diwani | ديواني | Dense interlocking letters, dramatic diagonal flow, compact word shapes, Ottoman chancery feel |
| 3 | `kufic` | Kufic | كوفي | Angular, geometric, straight horizontals, squared terminals, strong baseline |
| 4 | `riqah` | Riq'ah | رقعة | Compact, simplified, small loops, fast everyday handwriting rhythm |
| 5 | `farisi` | Farisi (Nasta'liq) | فارسي | Hanging baseline, vertically stacked forms, flowing Persian-derived curves |
| 6 | `maghribi` | Maghribi | مغربي | Round, wide curves, open counters, distinctive North African/Andalusian letter forms |

## Rules

1. Label the **dominant script style**, not the format.
2. A mushaf page is labelled by its script, not by being a mushaf.
3. Decoration and illumination are not labels.
4. If two styles are equally dominant, exclude the image.
5. If the script is unreadable, exclude the image.
6. Modern media are allowed if the script is legible.
7. Do not use the meaning of the text as a cue.
8. Near-duplicates share a `group_id` and stay in one split.

## Ambiguity guide

| Pair | Distinguishing cue | If unclear |
| --- | --- | --- |
| Naskh vs. Thuluth | Thuluth has stronger contrast and stacked/ornate composition | Exclude |
| Riq'ah vs. Diwani | Riq'ah is small and simple; Diwani is dense and diagonal | Exclude |
| Kufic vs. modern geometric | Kufic follows historical proportions and baseline | Exclude the modern logo |
| Farisi vs. Thuluth | Farisi hangs from the baseline; Thuluth sweeps diagonally | Exclude |
| Maghribi vs. Kufic/Naskh | Maghribi has round, wide curves and Maghribi letter conventions; Kufic is angular, Naskh is regular cursive | Exclude |
| Decorated manuscript vs. style | Label the script, not the illumination | If the script is obscured, exclude |

## Confidence flags

| Flag | Meaning | Use |
| --- | --- | --- |
| `certain` | At least two diagnostic cues are visible | Include |
| `probable` | One strong cue; some ambiguity | Include with review |
| `uncertain` | Ambiguous or unreadable | Exclude unless reviewed |

## Annotation procedure

1. Work independently; do not discuss individual images during the pilot.
2. Record the cues that support the label.
3. Record `ambiguous_with` when another class is plausible.
4. Record `decision` as `include` or `exclude`.
5. After the pilot, compare labels and compute Cohen's kappa.
6. Discuss disagreements, refine the rubric, and re-annotate if needed.

## Kappa interpretation

| Kappa | Interpretation |
| --- | --- |
| < 0.40 | Poor; the rubric is not usable |
| 0.40–0.59 | Fair; refine and re-pilot |
| 0.60–0.69 | Moderate; below the project target |
| ≥ 0.70 | Acceptable for the project |

The target is **κ ≥ 0.70** on the 140-image pilot (20 per class × 7 classes).
