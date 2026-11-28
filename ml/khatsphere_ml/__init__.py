"""Khatsphere machine-learning package."""

from .classes import CLASS_NAMES, CLASS_SLUGS, KHAT_STYLES, NUM_CLASSES, KhatStyle, get_style
from .config import IMAGE_SIZE, SEED

__all__ = [
    "CLASS_NAMES",
    "CLASS_SLUGS",
    "IMAGE_SIZE",
    "KHAT_STYLES",
    "NUM_CLASSES",
    "SEED",
    "KhatStyle",
    "get_style",
]

__version__ = "0.1.0"
