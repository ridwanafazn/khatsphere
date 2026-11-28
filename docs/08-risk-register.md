# Risk Register

**Scoring:** likelihood (L) and impact (I) from 1–5; score = L × I.
**Review:** monthly, and at every milestone gate.

## Register

| ID | Risk | L | I | Score | Mitigation | Trigger |
| --- | --- | ---: | ---: | ---: | --- | --- |
| R1 | Dataset cannot reach 100 images/class | 4 | 5 | 20 | Start with a pilot; use multiple sources; allow 50/class for a temporary baseline only | Two sources exhausted with < 50/class |
| R2 | License blocks publication | 3 | 5 | 15 | Prefer PD/CC0; per-image manifest; exclude unclear licenses; use local-only evaluation for restricted images | A source's terms are unclear |
| R3 | Label ambiguity lowers kappa | 4 | 4 | 16 | Rubric, self double-pass, pilot, exclude uncertain images; add a second annotator later | Kappa < 0.70 |
| R4 | Class imbalance | 3 | 4 | 12 | Class weights; macro-F1; balanced sampling | One class < 50% of the largest |
| R5 | Domain shift (scans vs. modern art) | 4 | 3 | 12 | Include both sources; report per-source metrics | Test accuracy drops by > 15 points on one source |
| R6 | Overfitting on a small dataset | 3 | 4 | 12 | Transfer learning, augmentation, early stopping, dropout | Train/val gap > 15 points |
| R7 | Compute limits on CPU | 3 | 3 | 9 | Colab GPU; reduced epochs for smoke tests; cache datasets | Training exceeds 60 minutes |
| R8 | Version drift (TF/Keras/API changes) | 3 | 3 | 9 | Pin versions; record `pip freeze`; test on a fresh venv | Import error or changed API |
| R9 | Scope creep (API/app too early) | 3 | 4 | 12 | Artifact-gated handoff; no API/app code in this repo | A PR adds serving code before G4 |
| R10 | Solo maintainer availability | 3 | 4 | 12 | Small phases; weekly review; buffer in schedule | Two weeks without progress |
| R11 | Artifact drift (metrics/model mismatch) | 2 | 4 | 8 | Version artifacts; link metrics to the exact file; model card | Metrics differ from the model card |
| R12 | Privacy/security in the future API | 2 | 4 | 8 | No image persistence; size limits; HTTPS; rate limiting | API handles user images |
| R13 | Riq'ah class has insufficient images | 5 | 4 | 20 | Search manuscript collections; add a source; consider deferring or merging Riq'ah | Fewer than 50 viable Riq'ah images |

## Top five

1. **R1 — dataset size** (20). The project cannot produce a credible model
   without enough per-class data.
2. **R13 — Riq'ah coverage** (20). Wikimedia shows only 2 file hits; this class
   may be infeasible without an additional source.
3. **R3 — label ambiguity** (16). The six styles overlap; the rubric is the
   control.
4. **R2 — licensing** (15). A public dataset with unclear licenses is not
   publishable.
5. **R4, R5, R6, R9, R10** (12 each). Balance, domain shift, overfitting, scope
   creep, and availability are the secondary cluster.

## Risk response rules

- A score ≥ 15 requires a written mitigation before the milestone starts.
- A triggered risk is recorded in `10-progress.md` with a date and action.
- A risk that changes scope becomes an ADR in `09-decisions.md`.
- Risks are not deleted; they are closed with evidence.

## Related documents

- [Milestones](04-milestones.md)
- [Roadmap](05-roadmap.md)
- [Progress](10-progress.md)
- [Decisions](09-decisions.md)
