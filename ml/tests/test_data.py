from pathlib import Path

import pytest

from khatsphere_ml.classes import CLASS_SLUGS
from khatsphere_ml.data import validate_dataset


def _make_dataset(root: Path, per_class: int = 2) -> Path:
    for slug in CLASS_SLUGS:
        class_dir = root / slug
        class_dir.mkdir(parents=True)
        for index in range(per_class):
            (class_dir / f"{slug}_{index}.jpg").write_bytes(b"placeholder")
    return root


def test_validate_dataset_counts_images(tmp_path: Path) -> None:
    root = _make_dataset(tmp_path, per_class=2)

    report = validate_dataset(root)

    assert report["total"] == 12
    assert report["missing_classes"] == []
    assert all(report["counts"][slug] == 2 for slug in CLASS_SLUGS)


def test_validate_dataset_flags_missing_class(tmp_path: Path) -> None:
    root = _make_dataset(tmp_path, per_class=1)
    (root / "farisi").rename(root / "farisi_moved")

    report = validate_dataset(root)

    assert "farisi" in report["missing_classes"]
    assert any("farisi" in warning for warning in report["warnings"])


def test_validate_dataset_ignores_unsupported_files(tmp_path: Path) -> None:
    root = _make_dataset(tmp_path, per_class=1)
    (root / "naskh" / "notes.txt").write_text("not an image", encoding="utf-8")

    report = validate_dataset(root)

    assert report["counts"]["naskh"] == 1


def test_validate_dataset_rejects_missing_root(tmp_path: Path) -> None:
    with pytest.raises(FileNotFoundError):
        validate_dataset(tmp_path / "missing")
