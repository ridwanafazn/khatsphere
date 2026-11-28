import pytest

from khatsphere_ml.classes import (
    CLASS_NAMES,
    CLASS_SLUGS,
    KHAT_STYLES,
    NUM_CLASSES,
    get_style,
)


def test_six_classes_are_defined() -> None:
    assert NUM_CLASSES == 6
    assert len(KHAT_STYLES) == 6


def test_ids_are_sequential() -> None:
    assert [style.id for style in KHAT_STYLES] == list(range(6))


def test_slugs_and_names_are_unique() -> None:
    assert len(set(CLASS_SLUGS)) == 6
    assert len(set(CLASS_NAMES)) == 6


def test_every_style_has_arabic_label_and_description() -> None:
    for style in KHAT_STYLES:
        assert style.arabic
        assert style.description
        assert style.name
        assert style.slug == style.slug.lower()


def test_get_style_by_id_slug_and_name() -> None:
    assert get_style(0).slug == "naskh"
    assert get_style("farisi").name == "Farisi"
    assert get_style("  NASKH  ").slug == "naskh"
    assert get_style("Riq'ah").slug == "riqah"


def test_get_style_rejects_unknown_values() -> None:
    with pytest.raises(KeyError):
        get_style(99)
    with pytest.raises(KeyError):
        get_style("dekorasi")
