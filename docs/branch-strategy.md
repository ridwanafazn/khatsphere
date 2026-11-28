# Branch Strategy

## Decision

Khatsphere uses **one repository with three long-lived branches**:

| Branch | Focus | Main paths |
| --- | --- | --- |
| `main` | ML pipeline, research docs, project landing | `ml/`, `docs/`, `data/` |
| `api` | FastAPI inference service | `services/api/` |
| `app` | Flutter mobile client | `apps/mobile/` |

`main` is the default branch and the public landing page. The API and app are
developed on their own branches, each with its own CI workflow.

## Why this layout

- One repository keeps issues, discussions, and releases in one place.
- Each component has a clear home and a dedicated CI pipeline.
- The ML work stays close to the documentation that explains it.
- The API and app can evolve without mixing dependencies in the root.

## Trade-offs

| Advantage | Cost |
| --- | --- |
| Clear separation of concerns | The GitHub landing page shows only `main`; API/app code is one click away |
| Independent CI per branch | Long-lived branches can drift from `main` |
| Simple mental model for a solo maintainer | Cross-cutting changes require cherry-picks or merges |
| No monorepo tooling | Shared docs/types must be duplicated or referenced |

### Known risks

1. **Discoverability** — visitors may not realise the API and app exist. The
   README branch map and repository topics mitigate this.
2. **Drift** — the API may fall behind class definitions in `ml/`. Keep class
   metadata in one place and copy it deliberately, or import it as a package.
3. **Merge conflicts** — avoid editing the same files on multiple branches.
   Keep component-specific files on their own branch.

## Workflow

### Working on ML

```bash
git checkout main
git pull origin main
# edit ml/ or docs/
pytest -q
git add .
git commit -m "feat(ml): add dataset validator"
git push origin main
```

### Working on the API

```bash
git checkout api
git pull origin api
# edit services/api/
pytest -q
git add .
git commit -m "feat(api): add predict endpoint"
git push origin api
```

### Working on the app

```bash
git checkout app
git pull origin app
# edit apps/mobile/
flutter analyze
flutter test
git add .
git commit -m "feat(app): add image picker"
git push origin app
```

### Syncing a branch with `main`

When `main` changes something the API/app needs (e.g., class metadata):

```bash
git checkout api
git merge main
# resolve conflicts, run tests
git push origin api
```

Do this deliberately, not on every commit.

## CI

| Branch | Workflow | Checks |
| --- | --- | --- |
| `main` | `.github/workflows/ml-ci.yml` | Ruff + pytest for `ml/` |
| `api` | `.github/workflows/api-ci.yml` | Ruff + pytest for `services/api/` |
| `app` | `.github/workflows/app-ci.yml` | `flutter analyze` + `flutter test` |

## Migration path

If the branch layout becomes painful, migrate to a **monorepo folder layout** on
`main`:

```text
apps/mobile/       # Flutter
services/api/      # FastAPI
ml/                # training and evaluation
docs/              # research and architecture
```

Then keep `api` and `app` as short-lived feature branches, not long-lived
component branches. This preserves the single-repository benefit while making
all code visible on the landing page.

The migration is mechanical:

1. Merge `api` into `main` (keep `services/api/`).
2. Merge `app` into `main` (keep `apps/mobile/`).
3. Delete the long-lived branches.
4. Update CI path filters.
5. Update the README branch map.

No code needs to be rewritten; only the branch topology changes.

## FAQ

**Why not separate repositories?**
A solo project benefits from one issue tracker, one release page, and one set of
docs. Separate repos add overhead without a team boundary.

**Why not put everything on `main` now?**
The maintainer chose branch separation for this iteration. This document records
the trade-off and the migration path so the decision can be revisited with
evidence.

**Where do shared class definitions live?**
On `main` in `ml/khatsphere_ml/classes.py`. The API copies the six class records
into its own response schema; if the class list changes, update both branches in
the same release.
