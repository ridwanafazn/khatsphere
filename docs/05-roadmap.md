# Roadmap

**Plan version:** 1.0 · **Last updated:** 2026-11-28
**Note:** dates are targets, not commitments. The phase list and acceptance
criteria are authoritative in [`04-milestones.md`](04-milestones.md).

## Timeline

| Window | Milestone | Key output | Gate |
| --- | --- | --- | --- |
| Nov 2026 | M0 — Foundation | Repo, notebook, docs, smoke test | — |
| Dec 2026 – Jan 2027 | M1 — Dataset v0.1 | 7 classes, licenses, agreement, splits | G1 |
| Jan – Feb 2027 | M2 — Baseline and model | CV metrics, artifact, model card | G2 |
| Feb – Mar 2027 | M3 — Evaluation and release | Locked test metrics, release v1.0 | G3, G4 |
| Mar – Apr 2027 | M4 — API handoff | Deployed inference API | G5 |
| Apr – May 2027 | M5 — App handoff | Flutter client | — |

## Gantt

```mermaid
gantt
    title Khatsphere roadmap (target)
    dateFormat  YYYY-MM-DD
    axisFormat  %b %Y
    section M0
    Foundation and planning      :done, m0, 2026-11-01, 2026-11-30
    section M1
    Dataset v0.1                 :m1, 2026-12-01, 2027-01-31
    section M2
    Baseline and model           :m2, 2027-01-15, 2027-02-28
    section M3
    Evaluation and release       :m3, 2027-02-15, 2027-03-31
    section M4
    API handoff                  :m4, 2027-03-15, 2027-04-30
    section M5
    App handoff                  :m5, 2027-04-15, 2027-05-31
```

## Critical path

```text
1.1 source audit
  → 1.2 collection
  → 1.3 labeling + kappa
  → 1.4 dedupe + split
  → 1.5 dataset v0.1
  → 2.2 transfer learning
  → 2.3 fine-tuning
  → 2.5 artifact
  → 3.1 locked test
  → 3.4 release
  → 4.2 inference service
  → 4.4 contract tests
  → 5.2 app integration
  → 5.4 app release
```

Everything else is supporting work. If the dataset slips, every later milestone
slips.

## Dependencies

| Dependency | Blocks | Mitigation |
| --- | --- | --- |
| Source licenses | 1.2 collection | Prefer PD/CC0; exclude unclear licenses |
| Label rubric | 1.3 agreement | Pilot + self double-pass + refinement; inter-rater later |
| Dataset size | 2.x training | Start with 100/class pilot; expand to 300/class |
| Compute | 2.2–2.3 training | Colab GPU; CPU for smoke tests |
| Model artifact | 4.x API | Publish `.keras` + `class_names.json` |
| API contract | 5.x app | Contract tests before app work |
| Time | All | Small phases; weekly review |

## Release gates

| Gate | Criterion | Owner | Evidence |
| --- | --- | --- | --- |
| G1 | Dataset ≥ 100/class, licenses, kappa ≥ 0.70 | Maintainer | Dataset card + manifest |
| G2 | CV macro-F1 ≥ 0.78 | Maintainer | Cross-validation report |
| G3 | Locked test evaluated once | Maintainer | Test metrics + confusion matrix |
| G4 | Artifact published | Maintainer | HF Hub/release link |
| G5 | API contract tests pass | Maintainer | CI + deployed `/predict` |

## Cadence

- **Weekly:** review phase status, blockers, and next action.
- **At each phase completion:** update `04-milestones.md` and `10-progress.md`.
- **At each gate:** write a short decision note in `09-decisions.md`.
- **Monthly:** review risks and timeline; adjust only with a recorded reason.

## Buffer

The target windows include roughly 20% buffer. The most likely slippage points
are data collection and licensing, not model training.

## Schedule risks

1. **Dataset collection** — the largest unknown; start with a pilot.
2. **License clearance** — some sources may not allow redistribution.
3. **Label ambiguity** — kappa may be below 0.70; refine the rubric.
4. **Compute** — CPU-only local training; use Colab for full runs.
5. **Scope creep** — no API/app work before the artifact exists.

## Related documents

- [Milestones and phases](04-milestones.md)
- [Risk register](08-risk-register.md)
- [Progress](10-progress.md)
