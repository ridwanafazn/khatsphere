#!/usr/bin/env python3
"""Validate the Khatsphere dataset manifest, folder layout, and splits.

Examples:
    python validate_manifest.py --data data/raw --metadata data/metadata.csv
    python validate_manifest.py --data data/raw --metadata data/metadata.csv \\
        --splits data/splits.csv --json

Exit code 0 means no errors. Warnings are allowed for the pilot.
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

STYLES = ("naskh", "thuluth", "diwani", "kufic", "riqah", "farisi", "maghribi")
REQUIRED_COLUMNS = (
    "file_name",
    "style",
    "source_url",
    "source_name",
    "author",
    "license",
    "date_accessed",
    "group_id",
    "confidence",
    "notes",
)
def is_allowed_license(value: str) -> bool:
    if value in {"permission", "unknown", "CC0-1.0", "PDM-1.0", "other-free"}:
        return True
    return bool(re.fullmatch(r"CC-BY(-SA)?-\d\.\d", value))
IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp"}
PILOT_MINIMUM = 100


def read_csv(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        rows = list(reader)
        return list(reader.fieldnames or []), rows


def normalize_name(value: str) -> str:
    return value.strip().replace("\\", "/").lstrip("./")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=Path("data/raw"))
    parser.add_argument("--metadata", type=Path, default=Path("data/metadata.csv"))
    parser.add_argument("--splits", type=Path, default=None)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    errors: list[str] = []
    warnings: list[str] = []

    if not args.data.exists():
        errors.append(f"Data directory not found: {args.data}")
    if not args.metadata.exists():
        errors.append(f"Metadata file not found: {args.metadata}")
    if errors:
        return report(errors, warnings, args.json)

    columns, rows = read_csv(args.metadata)
    missing_columns = [column for column in REQUIRED_COLUMNS if column not in columns]
    if missing_columns:
        errors.append(f"Missing metadata columns: {', '.join(missing_columns)}")
        return report(errors, warnings, args.json)

    seen: set[str] = set()
    metadata_files: set[str] = set()
    counts: Counter[str] = Counter()
    groups_by_split: dict[str, set[str]] = defaultdict(set)

    for index, row in enumerate(rows, start=2):
        file_name = normalize_name(row.get("file_name") or "")
        style = (row.get("style") or "").strip().lower()
        license_name = (row.get("license") or "").strip()
        group_id = (row.get("group_id") or "").strip()
        confidence = (row.get("confidence") or "").strip().lower()

        if not file_name:
            errors.append(f"Row {index}: empty file_name")
            continue
        if file_name in seen:
            errors.append(f"Row {index}: duplicate file_name {file_name}")
        seen.add(file_name)
        metadata_files.add(file_name)

        if style not in STYLES:
            errors.append(f"Row {index}: invalid style '{style}'")
        else:
            counts[style] += 1

        if not (row.get("source_url") or "").strip():
            warnings.append(f"Row {index}: missing source_url")
        if not (row.get("source_name") or "").strip():
            warnings.append(f"Row {index}: missing source_name")
        if not (row.get("author") or "").strip():
            warnings.append(f"Row {index}: missing author")

        if not license_name:
            errors.append(f"Row {index}: missing license")
        elif not is_allowed_license(license_name):
            warnings.append(f"Row {index}: non-standard license '{license_name}'")
        elif license_name == "unknown":
            warnings.append(f"Row {index}: unknown license; exclude from publication")

        if not group_id:
            warnings.append(f"Row {index}: missing group_id; group split is not possible")

        if confidence not in {"certain", "probable", "uncertain"}:
            warnings.append(f"Row {index}: non-standard confidence '{confidence}'")

        if not (args.data / file_name).is_file():
            errors.append(f"Row {index}: file not found: {args.data / file_name}")

    actual_files = {
        path.relative_to(args.data).as_posix()
        for path in args.data.rglob("*")
        if path.is_file() and path.suffix.lower() in IMAGE_EXTENSIONS
    }
    missing_rows = sorted(actual_files - metadata_files)
    for file_name in missing_rows[:20]:
        errors.append(f"Image has no metadata row: {file_name}")
    if len(missing_rows) > 20:
        errors.append(f"... and {len(missing_rows) - 20} more images without metadata")

    for style in STYLES:
        if counts[style] < PILOT_MINIMUM:
            warnings.append(
                f"Class '{style}' has {counts[style]} images "
                f"(pilot minimum: {PILOT_MINIMUM})"
            )

    if args.splits:
        if not args.splits.exists():
            errors.append(f"Splits file not found: {args.splits}")
        else:
            split_columns, split_rows = read_csv(args.splits)
            required = {"file_name", "split", "group_id"}
            if not required.issubset(set(split_columns)):
                errors.append(
                    f"Splits file needs columns: {', '.join(sorted(required))}"
                )
            else:
                for index, row in enumerate(split_rows, start=2):
                    name = normalize_name(row.get("file_name") or "")
                    split = (row.get("split") or "").strip().lower()
                    group = (row.get("group_id") or "").strip()

                    if name and name not in metadata_files:
                        warnings.append(f"Splits row {index}: unknown file {name}")
                    if split not in {"train", "val", "test"}:
                        errors.append(f"Splits row {index}: invalid split '{split}'")
                    if not group:
                        errors.append(f"Splits row {index}: empty group_id")
                    else:
                        groups_by_split[group].add(split)

                for group, splits in groups_by_split.items():
                    if len(splits) > 1:
                        errors.append(
                            f"Group '{group}' crosses splits: "
                            f"{', '.join(sorted(splits))}"
                        )

                split_files = {
                    normalize_name(row.get("file_name") or "") for row in split_rows
                }
                missing_splits = sorted(metadata_files - split_files)
                if missing_splits:
                    warnings.append(
                        f"{len(missing_splits)} metadata files are not in the split file"
                    )

    return report(errors, warnings, args.json, counts=counts, total=len(rows))


def report(
    errors: list[str],
    warnings: list[str],
    as_json: bool,
    counts: Counter[str] | None = None,
    total: int = 0,
) -> int:
    payload = {
        "ok": not errors,
        "total_rows": total,
        "counts": dict(counts or {}),
        "errors": errors,
        "warnings": warnings,
    }
    if as_json:
        print(json.dumps(payload, indent=2))
    else:
        print(f"Rows: {total}")
        for style, count in (counts or Counter()).items():
            print(f"  {style:10s} {count:5d}")
        print(f"Errors: {len(errors)}")
        for error in errors:
            print(f"  ERROR   {error}")
        print(f"Warnings: {len(warnings)}")
        for warning in warnings:
            print(f"  WARN    {warning}")
        print("RESULT:", "FAIL" if errors else "PASS")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
