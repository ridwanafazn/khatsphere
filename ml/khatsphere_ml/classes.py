"""Canonical class definitions for the six Khatsphere styles."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class KhatStyle:
    """A single calligraphy style supported by the classifier."""

    id: int
    slug: str
    name: str
    arabic: str
    description: str


KHAT_STYLES: tuple[KhatStyle, ...] = (
    KhatStyle(
        id=0,
        slug="naskh",
        name="Naskh",
        arabic="نسخ",
        description=(
            "Clear, cursive, balanced script; short vertical strokes, rounded "
            "terminals, and regular spacing. Typical body text and Quranic text."
        ),
    ),
    KhatStyle(
        id=1,
        slug="thuluth",
        name="Thuluth",
        arabic="ثلث",
        description=(
            "Monumental cursive script with strong thick-thin contrast, long "
            "sweeping curves, and stacked compositions; often headings or "
            "standalone art."
        ),
    ),
    KhatStyle(
        id=2,
        slug="diwani",
        name="Diwani",
        arabic="ديواني",
        description=(
            "Fluid Ottoman chancery script; dense interlocking letters, dramatic "
            "diagonal flow, and compact word shapes."
        ),
    ),
    KhatStyle(
        id=3,
        slug="kufic",
        name="Kufic",
        arabic="كوفي",
        description=(
            "Angular, geometric script; straight horizontals, squared terminals, "
            "and a strong baseline. Associated with early Quranic manuscripts."
        ),
    ),
    KhatStyle(
        id=4,
        slug="riqah",
        name="Riq'ah",
        arabic="رقعة",
        description=(
            "Compact, simplified everyday script; short strokes, small loops, and "
            "a fast handwriting rhythm."
        ),
    ),
    KhatStyle(
        id=5,
        slug="farisi",
        name="Farisi",
        arabic="فارسي",
        description=(
            "Persian-derived Nasta'liq style with a hanging baseline, vertically "
            "stacked letter forms, and flowing curves."
        ),
    ),
)

CLASS_NAMES: tuple[str, ...] = tuple(style.name for style in KHAT_STYLES)
CLASS_SLUGS: tuple[str, ...] = tuple(style.slug for style in KHAT_STYLES)
NUM_CLASSES: int = len(KHAT_STYLES)


def get_style(key: str | int) -> KhatStyle:
    """Return a style by numeric id, slug, or case-insensitive name."""
    if isinstance(key, int):
        for style in KHAT_STYLES:
            if style.id == key:
                return style
        raise KeyError(f"Unknown style id: {key}")

    normalized = key.strip().lower()
    for style in KHAT_STYLES:
        if normalized in {style.slug, style.name.lower()}:
            return style
    raise KeyError(f"Unknown style: {key}")
