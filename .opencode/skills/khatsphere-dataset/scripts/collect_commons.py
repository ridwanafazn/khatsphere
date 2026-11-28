#!/usr/bin/env python3
"""Collect candidate Khatsphere images from Wikimedia Commons.

This collector downloads 1024 px thumbnails, records license/author/source
metadata, and rejects unclear licenses. It is a candidate collector: manual
curation happens in phase 1.3.

Examples:
    python collect_commons.py --per-class 100 --dry-run
    python collect_commons.py --per-class 100
    python collect_commons.py --style diwani maghribi --per-class 100
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import io
import re
import sys
import time
from collections import Counter
from datetime import date
from pathlib import Path
from urllib.parse import quote

import imagehash
import requests
from PIL import Image

API = "https://commons.wikimedia.org/w/api.php"
USER_AGENT = (
    "KhatsphereResearch/0.1 "
    "(https://github.com/ridwanafazn/khatsphere; research use)"
)

SOURCES: dict[str, dict[str, list[str]]] = {
    "naskh": {
        "categories": ["Category:Naskh (script)"],
        "search": ["Naskh calligraphy"],
    },
    "thuluth": {
        "categories": ["Category:Thuluth style"],
        "search": ["Thuluth calligraphy"],
    },
    "diwani": {
        "categories": ["Category:Diwani style"],
        "search": ["Divani calligraphy", "Diwani calligraphy", "Diwani script"],
    },
    "kufic": {
        "categories": ["Category:Kufic style", "Category:Kufic"],
        "search": ["Kufic calligraphy"],
    },
    "riqah": {
        "categories": [
            "Category:Nizami and Amir Khusraw, Poems (Walters MS 657)",
            "Category:Qur'an, 19th century (Walters MS 577)",
            "Category:Book on Horses by Ahmed 'Ata Tayyarzade (Walters MS 661)",
            "Category:Riq'a style",
        ],
        "search": [
            "Riq'ah calligraphy",
            "Riq'a calligraphy",
            "Ruq'ah calligraphy",
            "Ottoman Riq'a",
            "Riq'a",
            "Ruq'ah",
            "Ruqaa",
        ],
    },
    "farisi": {
        "categories": ["Category:Nastaliq", "Category:Nastaliq works"],
        "search": ["Nasta'liq calligraphy", "Nastaliq calligraphy"],
    },
    "maghribi": {
        "categories": ["Category:Maghrebi script"],
        "search": ["Maghribi calligraphy", "Maghrebi calligraphy"],
    },
}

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

ALLOWED_MIME = {"image/jpeg", "image/png", "image/webp", "image/tiff"}

session = requests.Session()
session.headers.update({"User-Agent": USER_AGENT})


def api(params: dict, retries: int = 5) -> dict:
    payload = {"format": "json", "formatversion": "2", **params}
    for attempt in range(retries):
        try:
            response = session.post(API, data=payload, timeout=30)
            if response.status_code == 429:
                wait = 5 * (attempt + 1)
                print(f"  rate limited; sleeping {wait}s")
                time.sleep(wait)
                continue
            response.raise_for_status()
            return response.json()
        except requests.RequestException as exc:
            if attempt == retries - 1:
                raise
            wait = 2 ** attempt
            print(f"  request failed ({exc}); retrying in {wait}s")
            time.sleep(wait)
    raise RuntimeError("API retries exhausted")


def category_files(category: str, limit: int = 500) -> list[str]:
    titles: list[str] = []
    cont: dict = {}
    while len(titles) < limit:
        data = api(
            {
                "action": "query",
                "list": "categorymembers",
                "cmtitle": category,
                "cmtype": "file",
                "cmlimit": "500",
                **cont,
            }
        )
        members = data.get("query", {}).get("categorymembers", [])
        titles.extend(member["title"] for member in members if member.get("title"))
        cont = data.get("continue") or {}
        if not cont or not members:
            break
    return titles[:limit]


def search_files(term: str, limit: int = 300) -> list[str]:
    titles: list[str] = []
    offset = 0
    while len(titles) < limit:
        data = api(
            {
                "action": "query",
                "list": "search",
                "srsearch": term,
                "srnamespace": "6",
                "srlimit": "50",
                "sroffset": str(offset),
            }
        )
        results = data.get("query", {}).get("search", [])
        titles.extend(result["title"] for result in results if result.get("title"))
        if "continue" in data:
            offset = data["continue"]["sroffset"]
        else:
            break
    return titles[:limit]


def gather_titles(style: str, limit: int) -> list[str]:
    config = SOURCES[style]
    titles: list[str] = []
    for category in config["categories"]:
        print(f"[{style}] category: {category}")
        titles.extend(category_files(category))
        if len(titles) >= limit:
            break
    if len(titles) < limit:
        for term in config["search"]:
            print(f"[{style}] search: {term}")
            titles.extend(search_files(term))
            if len(titles) >= limit:
                break
    seen: set[str] = set()
    unique: list[str] = []
    for title in titles:
        if title not in seen:
            seen.add(title)
            unique.append(title)
    return unique[:limit]


def fetch_imageinfo(titles: list[str], width: int) -> dict[str, dict]:
    pages: dict[str, dict] = {}
    for index in range(0, len(titles), 50):
        batch = titles[index : index + 50]
        data = api(
            {
                "action": "query",
                "titles": "|".join(batch),
                "prop": "imageinfo",
                "iiprop": "url|extmetadata|size|mime",
                "iiurlwidth": str(width),
            }
        )
        for page in data.get("query", {}).get("pages", []):
            if page.get("imageinfo"):
                pages[page["title"]] = page
        time.sleep(0.2)
    return pages


def strip_html(value: str | None) -> str:
    return re.sub(r"<[^>]+>", "", value or "").strip()


def normalize_license(raw: str) -> str:
    value = (raw or "").strip().lower()
    if not value:
        return "unknown"
    if "cc0" in value:
        return "CC0-1.0"
    if "public domain" in value or value in {"pd", "pdm"}:
        return "PDM-1.0"
    match = re.search(r"cc\s*by-sa\s*([0-9.]+)", value)
    if match:
        return f"CC-BY-SA-{match.group(1)}"
    match = re.search(r"cc\s*by\s*([0-9.]+)", value)
    if match:
        return f"CC-BY-{match.group(1)}"
    if "gfdl" in value or "free art" in value or value == "fal":
        return "other-free"
    if any(
        marker in value
        for marker in ["noncommercial", "no derivative", "fair use", "copyright"]
    ):
        return "unknown"
    return "unknown"


def infer_artwork_type(title: str) -> str:
    lowered = title.lower()
    if any(
        key in lowered
        for key in ["quran", "qur'an", "mushaf", "manuscript", "leaf", "folio", "page", "koran"]
    ):
        return "manuscript_page"
    if any(
        key in lowered
        for key in ["mosque", "mihrab", "inscription", "wall", "tile", "portal", "tomb", "minaret"]
    ):
        return "architectural_inscription"
    if any(
        key in lowered
        for key in ["bowl", "plate", "ceramic", "metal", "coin", "textile", "astrolabe", "casket"]
    ):
        return "object"
    if any(
        key in lowered
        for key in ["panel", "plaque", "hilye", "levha", "calligraphy", "album"]
    ):
        return "calligraphic_panel"
    return "other"


def download(url: str, retries: int = 4) -> bytes:
    for attempt in range(retries):
        response = session.get(url, timeout=60)
        if response.status_code == 429:
            wait = 5 * (attempt + 1)
            print(f"  download rate limited; sleeping {wait}s")
            time.sleep(wait)
            continue
        response.raise_for_status()
        return response.content
    raise RuntimeError(f"Download retries exhausted: {url}")


def load_manifest(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        return []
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
    parser.add_argument("--per-class", type=int, default=100)
    parser.add_argument("--output", type=Path, default=Path("data/raw"))
    parser.add_argument("--manifest", type=Path, default=Path("data/metadata.csv"))
    parser.add_argument("--width", type=int, default=1024)
    parser.add_argument("--date", default=date.today().isoformat())
    parser.add_argument("--style", nargs="*", choices=sorted(SOURCES), default=None)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    styles = args.style or list(SOURCES)
    args.output.mkdir(parents=True, exist_ok=True)
    args.manifest.parent.mkdir(parents=True, exist_ok=True)

    existing = load_manifest(args.manifest)
    existing_names = {row.get("file_name", "") for row in existing}
    seen_hashes = {row.get("sha256", "") for row in existing if row.get("sha256")}
    existing_counts = Counter(row.get("style", "") for row in existing)
    write_manifest(args.manifest, existing)
    print(f"Existing manifest rows: {len(existing)}")

    kept = Counter({style: existing_counts.get(style, 0) for style in styles})
    skipped = Counter()
    total_target = args.per_class * len(styles)

    for style in styles:
        print(f"\n=== {style} ===")
        if kept[style] >= args.per_class:
            print(f"[{style}] already at target: {kept[style]}/{args.per_class}")
            continue
        titles = gather_titles(style, limit=args.per_class * 10)
        print(f"[{style}] candidates found: {len(titles)}")
        if args.dry_run:
            continue

        info = fetch_imageinfo(titles, args.width)
        print(f"[{style}] imageinfo resolved: {len(info)}")

        for title in titles:
            if kept[style] >= args.per_class:
                break
            page = info.get(title)
            if not page:
                skipped["no_imageinfo"] += 1
                continue

            image = page["imageinfo"][0]
            mime = image.get("mime", "")
            width = int(image.get("width") or 0)
            height = int(image.get("height") or 0)
            thumb = image.get("thumburl") or image.get("url")
            if mime not in ALLOWED_MIME:
                skipped["mime"] += 1
                continue
            if width < 512 or height < 512:
                skipped["small"] += 1
                continue
            if not thumb:
                skipped["no_thumb"] += 1
                continue

            metadata = image.get("extmetadata", {})
            license_name = strip_html(
                metadata.get("LicenseShortName", {}).get("value", "")
            )
            license_value = normalize_license(license_name)
            if license_value == "unknown":
                skipped["license"] += 1
                continue

            pageid = page["pageid"]
            suffix = Path(thumb.split("?")[0]).suffix.lower()
            if suffix not in {".jpg", ".jpeg", ".png", ".webp"}:
                suffix = ".jpg"
            filename = f"{style}_{pageid}{suffix}"
            relative = f"{style}/{filename}"
            if relative in existing_names:
                skipped["already"] += 1
                continue

            try:
                content = download(thumb)
            except (requests.RequestException, RuntimeError) as exc:
                print(f"  download failed: {title}: {exc}")
                skipped["download"] += 1
                continue
            if len(content) < 1000:
                skipped["empty"] += 1
                continue

            target = args.output / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(content)

            try:
                digest = hashlib.sha256(content).hexdigest()
                phash = str(imagehash.phash(Image.open(io.BytesIO(content))))
            except (OSError, ValueError):
                digest = hashlib.sha256(content).hexdigest()
                phash = ""

            if digest in seen_hashes:
                target.unlink(missing_ok=True)
                skipped["duplicate"] += 1
                continue

            author = strip_html(metadata.get("Artist", {}).get("value", "")) or "Unknown"
            row = {
                "file_name": relative,
                "style": style,
                "source_url": "https://commons.wikimedia.org/wiki/"
                + quote(title.replace(" ", "_"), safe=":/()'"),
                "source_name": "Wikimedia Commons",
                "author": author,
                "license": license_value,
                "license_name": license_name,
                "date_accessed": args.date,
                "group_id": f"commons:{pageid}",
                "confidence": "probable",
                "artwork_type": infer_artwork_type(title),
                "composition": "unknown",
                "period": "",
                "region": "",
                "sha256": digest,
                "phash": phash,
                "width": str(width),
                "height": str(height),
                "notes": "Commons candidate; manual review required.",
            }
            append_row(args.manifest, row)
            existing.append(row)
            existing_names.add(relative)
            seen_hashes.add(digest)
            kept[style] += 1
            if kept[style] % 10 == 0:
                print(f"[{style}] kept {kept[style]}/{args.per_class}")
            time.sleep(0.1)

        print(f"[{style}] final kept: {kept[style]}")

    print("\n=== SUMMARY ===")
    for style in styles:
        print(f"{style:10s} {kept[style]:4d} / {args.per_class}")
    print(f"total      {sum(kept.values()):4d} / {total_target}")
    if skipped:
        print("skipped:", dict(skipped))
    print(f"manifest: {args.manifest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
