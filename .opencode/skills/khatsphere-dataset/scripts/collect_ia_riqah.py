#!/usr/bin/env python3
"""Replace the contaminated Commons Riq'ah candidates with pages from the
BYU Riq'ah manuscript on Internet Archive.

Item: sharhsadralshari00ubai
Title: Sharh Sadr al-Shari'a (Riq'ah manuscript, copied 1713)
Source: Brigham Young University / Internet Archive
License: public domain by age; no explicit IA license (documented caveat)
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import io
import shutil
import sys
import time
from datetime import date
from pathlib import Path

import imagehash
import requests
from PIL import Image

IA_ID = "sharhsadralshari00ubai"
SOURCE_NAME = "Internet Archive / Brigham Young University"
AUTHOR = "ʻUbaid Allah ibn Masʻud"
LICENSE = "PDM-1.0"
LICENSE_NAME = "Public domain by age (1713); no explicit IA license"

MANIFEST_FIELDS = [
    "file_name",
    "style",
    "source_url",
    "source_name",
    "author",
    "license",
    "license_name",
    "date_accessed",
    "group_id",
    "confidence",
    "artwork_type",
    "composition",
    "period",
    "region",
    "sha256",
    "phash",
    "width",
    "height",
    "notes",
]

session = requests.Session()
session.headers.update(
    {"User-Agent": "KhatsphereResearch/0.1 (https://github.com/ridwanafazn/khatsphere)"}
)


def page_url(page: int) -> str:
    return f"https://archive.org/download/{IA_ID}/page/n{page}_w1024.jpg"


def detail_url(page: int) -> str:
    return f"https://archive.org/details/{IA_ID}/page/n{page}"


def download(url: str, retries: int = 4) -> bytes:
    for attempt in range(retries):
        response = session.get(url, timeout=60)
        if response.status_code == 429:
            wait = 5 * (attempt + 1)
            print(f"  rate limited; sleeping {wait}s")
            time.sleep(wait)
            continue
        response.raise_for_status()
        return response.content
    raise RuntimeError(f"Download retries exhausted: {url}")


def load_manifest(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig") as handle:
        return list(csv.DictReader(handle))


def write_manifest(path: Path, rows: list[dict[str, str]]) -> None:
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=MANIFEST_FIELDS, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def append_row(path: Path, row: dict[str, str]) -> None:
    with path.open("a", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=MANIFEST_FIELDS, extrasaction="ignore")
        writer.writerow(row)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", type=Path, default=Path("data/metadata.csv"))
    parser.add_argument("--output", type=Path, default=Path("data/raw/riqah"))
    parser.add_argument("--start", type=int, default=10)
    parser.add_argument("--count", type=int, default=100)
    args = parser.parse_args()

    existing = load_manifest(args.manifest)
    kept = [row for row in existing if row.get("style") != "riqah"]
    removed = len(existing) - len(kept)
    print(f"Existing rows: {len(existing)}; removing Riq'ah rows: {removed}")
    write_manifest(args.manifest, kept)

    if args.output.exists():
        shutil.rmtree(args.output)
    args.output.mkdir(parents=True, exist_ok=True)

    seen_hashes = {row.get("sha256", "") for row in kept if row.get("sha256")}
    saved = 0
    for page in range(args.start, args.start + args.count):
        url = page_url(page)
        try:
            content = download(url)
        except Exception as exc:
            print(f"  page {page}: download failed: {exc}")
            continue
        if len(content) < 1000:
            print(f"  page {page}: too small")
            continue

        try:
            image = Image.open(io.BytesIO(content))
            width, height = image.size
            phash = str(imagehash.phash(image))
        except Exception as exc:
            print(f"  page {page}: image error: {exc}")
            continue

        digest = hashlib.sha256(content).hexdigest()
        if digest in seen_hashes:
            print(f"  page {page}: duplicate hash")
            continue

        filename = f"riqah_ia_{page:04d}.jpg"
        relative = f"riqah/{filename}"
        target = args.output / filename
        target.write_bytes(content)

        row = {
            "file_name": relative,
            "style": "riqah",
            "source_url": detail_url(page),
            "source_name": SOURCE_NAME,
            "author": AUTHOR,
            "license": LICENSE,
            "license_name": LICENSE_NAME,
            "date_accessed": date.today().isoformat(),
            "group_id": f"ia:{IA_ID}:n{page}",
            "confidence": "probable",
            "artwork_type": "manuscript_page",
            "composition": "dense_text",
            "period": "1713",
            "region": "Saudi Arabia",
            "sha256": digest,
            "phash": phash,
            "width": str(width),
            "height": str(height),
            "notes": (
                "Riq'ah manuscript from Brigham Young University; public domain by "
                "age (1713); no explicit Internet Archive license; verify before "
                "redistribution."
            ),
        }
        append_row(args.manifest, row)
        seen_hashes.add(digest)
        saved += 1
        if saved % 10 == 0:
            print(f"  saved {saved}/{args.count}")
        time.sleep(0.1)

    print(f"\nSaved {saved} Riq'ah pages")
    print(f"Manifest: {args.manifest}")
    print(f"Output: {args.output}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
