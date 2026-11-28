"""Dataset audit utilities.

These helpers intentionally avoid TensorFlow so they can run in lightweight CI.
They validate structure and file counts, not image contents.
"""

from __future__ import annotations

from collections import Counter
from collections.abc import Iterator
from pathlib import Path

from .classes import CLASS_SLUGS
from .config import SUPPORTED_EXTENSIONS


def iter_images(root: Path) -> Iterator[Path]:
    """Yield supported image files under ``root`` in deterministic order."""
    if not root.exists():
        return
    for path in sorted(root.rglob("*")):
        if path.is_file() and path.suffix.lower() in SUPPORTED_EXTENSIONS:
            yield path


def validate_dataset(root: Path) -> dict:
    """Audit a class-folder dataset and return counts and warnings.

    Expected layout::

        root/
          naskh/
          thuluth/
          diwani/
          kufic/
          riqah/
          farisi/
    """
    root = Path(root)
    if not root.exists():
        raise FileNotFoundError(f"Dataset root does not exist: {root}")

    missing_classes = [slug for slug in CLASS_SLUGS if not (root / slug).is_dir()]

    counts: Counter[str] = Counter()
    for slug in CLASS_SLUGS:
        class_dir = root / slug
        if class_dir.is_dir():
            counts[slug] = sum(1 for _ in iter_images(class_dir))

    total = sum(counts.values())
    warnings: list[str] = []

    if missing_classes:
        warnings.append(f"Missing class directories: {', '.join(missing_classes)}")
    if total == 0:
        warnings.append("No supported image files found.")

    for slug, count in counts.items():
        if count == 0:
            warnings.append(f"Class '{slug}' has no images.")
        elif count < 100:
            warnings.append(
                f"Class '{slug}' has only {count} images (pilot minimum: 100)."
            )

    return {
        "root": str(root),
        "counts": dict(counts),
        "total": total,
        "missing_classes": missing_classes,
        "warnings": warnings,
    }
