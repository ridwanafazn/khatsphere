#!/usr/bin/env python3
"""Compute Cohen's kappa from two Khatsphere annotation sheets.

Example:
    python cohen_kappa.py --a data/annotation/pass_a.csv \\
        --b data/annotation/pass_b.csv --column style
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
from collections import Counter
from pathlib import Path

ALIASES = {
    "tsuluts": "thuluth",
    "tsuluth": "thuluth",
    "kufi": "kufic",
    "riqah": "riqah",
    "riq'ah": "riqah",
    "ruqah": "riqah",
    "ruq'ah": "riqah",
    "nasta'liq": "farisi",
    "nastaliq": "farisi",
    "maghrebi": "maghribi",
}


def normalize(label: str) -> str:
    value = (label or "").strip().lower()
    return ALIASES.get(value, value)


def read_labels(
    path: Path, column: str, decision_column: str
) -> tuple[dict[str, str], int, list[str]]:
    labels: dict[str, str] = {}
    excluded = 0
    warnings: list[str] = []
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        if column not in (reader.fieldnames or []):
            raise SystemExit(f"{path}: missing column '{column}'")
        for index, row in enumerate(reader, start=2):
            name = (row.get("file_name") or "").strip()
            if not name:
                warnings.append(f"{path}: row {index} has no file_name")
                continue
            decision = (row.get(decision_column) or "include").strip().lower()
            if decision == "exclude":
                excluded += 1
                continue
            label = normalize(row.get(column) or "")
            if not label:
                warnings.append(f"{path}: row {index} has no label")
                continue
            labels[name] = label
    return labels, excluded, warnings


def cohen_kappa(a: dict[str, str], b: dict[str, str]) -> dict:
    common = sorted(set(a) & set(b))
    if not common:
        raise SystemExit("No overlapping file_name values between the two sheets.")

    n = len(common)
    matches = sum(1 for name in common if a[name] == b[name])
    observed = matches / n
    classes = sorted(set(a.values()) | set(b.values()))
    count_a = Counter(a[name] for name in common)
    count_b = Counter(b[name] for name in common)
    expected = sum((count_a[c] / n) * (count_b[c] / n) for c in classes)

    if expected >= 1.0:
        kappa = 1.0 if observed >= 1.0 else 0.0
    else:
        kappa = (observed - expected) / (1.0 - expected)

    matrix = {row: {col: 0 for col in classes} for row in classes}
    for name in common:
        matrix[a[name]][b[name]] += 1

    return {
        "n": n,
        "matches": matches,
        "observed_agreement": observed,
        "expected_agreement": expected,
        "kappa": kappa,
        "classes": classes,
        "count_a": dict(count_a),
        "count_b": dict(count_b),
        "matrix": matrix,
        "missing_a": sorted(set(b) - set(a)),
        "missing_b": sorted(set(a) - set(b)),
        "disagreements": [
            (name, a[name], b[name]) for name in common if a[name] != b[name]
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--a", type=Path, required=True)
    parser.add_argument("--b", type=Path, required=True)
    parser.add_argument("--column", default="style")
    parser.add_argument("--decision-column", default="decision")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    a, excluded_a, warnings_a = read_labels(args.a, args.column, args.decision_column)
    b, excluded_b, warnings_b = read_labels(args.b, args.column, args.decision_column)
    result = cohen_kappa(a, b)
    result["excluded_a"] = excluded_a
    result["excluded_b"] = excluded_b
    result["warnings"] = warnings_a + warnings_b

    if args.json:
        print(json.dumps(result, indent=2))
        return 0

    print(f"Overlap: {result['n']} files")
    print(f"Matches: {result['matches']}")
    print(f"Observed agreement: {result['observed_agreement']:.4f}")
    print(f"Expected agreement: {result['expected_agreement']:.4f}")
    print(f"Cohen's kappa: {result['kappa']:.4f}")
    print(f"Excluded: pass A {excluded_a}, pass B {excluded_b}")
    print(f"Missing in A: {len(result['missing_a'])} | missing in B: {len(result['missing_b'])}")
    if result["kappa"] < 0.70:
        print("WARNING: kappa < 0.70; refine the rubric and re-annotate.")
    if result["warnings"]:
        print("Warnings:")
        for warning in result["warnings"][:20]:
            print("  ", warning)

    print("\nConfusion matrix (rows = pass A, columns = pass B):")
    header = "".join(f"{c:>12s}" for c in result["classes"])
    print(f"{'':>14s}{header}")
    for row in result["classes"]:
        values = "".join(f"{result['matrix'][row][col]:>12d}" for col in result["classes"])
        print(f"{row:>14s}{values}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
