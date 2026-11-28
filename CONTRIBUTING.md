# Contributing

Thanks for your interest in Khatsphere. This project is a small research and
portfolio build; contributions should keep the scope narrow and the
documentation honest.

## Before you start

- Read the [methodology](docs/methodology.md) and the
  [branch strategy](docs/branch-strategy.md).
- Check the [roadmap](docs/roadmap.md) for the current phase.
- Open an issue before a large change so the scope can be agreed first.

## Branch workflow

| Branch | Use for |
| --- | --- |
| `main` | ML pipeline, docs, project landing |
| `api` | FastAPI service |
| `app` | Flutter client |

Create a feature branch from the relevant long-lived branch:

```bash
git checkout main
git pull origin main
git checkout -b feat/short-description
```

Use `fix/`, `docs/`, `chore/`, or `test/` prefixes as appropriate.

## Commit messages

Use [Conventional Commits](https://www.conventionalcommits.org/):

```text
feat(ml): add dataset validator
fix(api): return 415 for unsupported image types
docs: clarify class definitions
test(app): cover prediction parsing
```

## Tests

- ML: `cd ml && pytest -q`
- API: `cd services/api && pytest -q`
- App: `cd apps/mobile && flutter analyze && flutter test`

CI runs the relevant checks on every push and pull request.

## Data and privacy

- Do not commit images, model weights, datasets, or `.env` files.
- Do not add images with unclear licenses.
- Strip personal EXIF metadata before adding an image to the dataset.
- Do not log uploaded image bytes or personal data.

## Pull request checklist

- [ ] The change is scoped to one branch and one concern.
- [ ] Tests pass locally.
- [ ] Documentation is updated (README, methodology, dataset/model card).
- [ ] No secrets, data, or model weights are committed.
- [ ] New images have a license entry in `metadata.csv`.
- [ ] The PR description explains the why, not only the what.

## Code style

- Python: Ruff defaults, 100-character lines, type hints where practical.
- Dart: `flutter analyze` with `flutter_lints`.
- Markdown: one sentence per line is welcome; keep headings hierarchical.

## License

By contributing, you agree that your contribution is released under the
[MIT License](LICENSE).
