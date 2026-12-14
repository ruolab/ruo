"""Tests for the style engine."""

from __future__ import annotations

import pytest

from ruo.style import AUTO, DEFAULT_THEME, Percent, Style, defineStyles, mergeStyles


def test_merge_styles_precedence() -> None:
    base = Style(padding=8, backgroundColor="surface")
    merged = mergeStyles(base, Style(padding=16))
    assert merged.padding == 16
    assert merged.backgroundColor == "surface"


def test_class_name_resolution_order() -> None:
    sheet = defineStyles(
        {
            "card": Style(padding=8, borderRadius="lg"),
            "elevated": Style(borderRadius="xl"),
        }
    )
    assert sheet.resolve("card elevated") == Style(padding=8, borderRadius="xl")
    assert sheet.resolve(None) == Style()


def test_unknown_class() -> None:
    sheet = defineStyles({})
    with pytest.raises(KeyError, match="missing"):
        sheet.resolve("missing")


def test_theme_lengths() -> None:
    assert DEFAULT_THEME.resolveLength("lg") == 16
    assert DEFAULT_THEME.resolveLength("50%") == Percent(50)
    assert DEFAULT_THEME.resolveLength(12) == 12.0
    assert DEFAULT_THEME.resolveLength("auto") is AUTO
    assert DEFAULT_THEME.resolveLength(None) is None


def test_theme_colors() -> None:
    assert DEFAULT_THEME.resolveColor("accent") == "#7C5CFF"
    assert DEFAULT_THEME.resolveColor("accent/50") == "#7C5CFF/50"
    assert DEFAULT_THEME.resolveColor("#123456") == "#123456"
    assert DEFAULT_THEME.resolveColor(None) is None


def test_style_equality_follows_every_field() -> None:
    from dataclasses import fields, replace
    from typing import Any

    from ruo.style import Style

    base = Style(flexDirection="row", gap=4)
    assert base == Style(flexDirection="row", gap=4)
    assert hash(base) == hash(Style(flexDirection="row", gap=4))
    for item in fields(Style):
        value: Any = "x" if getattr(base, item.name) != "x" else "y"
        changed = replace(base, **{item.name: value})
        assert changed != base, item.name


def test_fast_style_init_matches_the_dataclass_init() -> None:
    from dataclasses import fields
    from typing import Any

    import pytest

    from ruo.style import Style, _generatedStyleInit

    for item in fields(Style):
        value: dict[str, Any] = {item.name: "x"}
        fast = Style(**value)
        slow = object.__new__(Style)
        _generatedStyleInit(slow, **value)
        assert vars(fast) == vars(slow), item.name
        assert list(vars(fast)) == list(vars(slow))
    with pytest.raises(TypeError):
        Style(notAField=1)  # type: ignore[call-arg]
