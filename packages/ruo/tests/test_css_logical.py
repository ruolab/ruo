"""Logical properties, direction and display approximations."""

from __future__ import annotations

from ruo.css import STYLE_ALIASES, styleFromMapping


def styleOf(mapping: dict[str, object]) -> object:
    style = styleFromMapping(mapping)
    assert style is not None
    return style


def test_logical_single_properties_map_to_physical_fields() -> None:
    style = styleOf(
        {
            "margin-inline-start": "1px",
            "margin-inline-end": "2px",
            "margin-block-start": "3px",
            "margin-block-end": "4px",
            "padding-inline-start": "5px",
            "padding-inline-end": "6px",
            "padding-block-start": "7px",
            "padding-block-end": "8px",
            "inset-inline-start": "9px",
            "inset-inline-end": "10px",
            "inset-block-start": "11px",
            "inset-block-end": "12px",
            "inline-size": "13px",
            "block-size": "14px",
            "min-inline-size": "15px",
            "max-block-size": "16px",
        }
    )
    assert (style.marginLeft, style.marginRight, style.marginTop, style.marginBottom) == (  # type: ignore[attr-defined]
        "1px",
        "2px",
        "3px",
        "4px",
    )
    assert (style.paddingLeft, style.paddingRight, style.paddingTop, style.paddingBottom) == (  # type: ignore[attr-defined]
        "5px",
        "6px",
        "7px",
        "8px",
    )
    assert (style.left, style.right, style.top, style.bottom) == (  # type: ignore[attr-defined]
        "9px",
        "10px",
        "11px",
        "12px",
    )
    assert (style.width, style.height, style.minWidth, style.maxHeight) == (  # type: ignore[attr-defined]
        "13px",
        "14px",
        "15px",
        "16px",
    )


def test_logical_shorthands_expand() -> None:
    style = styleOf(
        {
            "margin-inline": "1px 2px",
            "padding-block": "3px",
            "inset-inline": "4px 5px",
            "border-inline-width": "6px",
        }
    )
    assert (style.marginLeft, style.marginRight) == ("1px", "2px")  # type: ignore[attr-defined]
    assert (style.paddingTop, style.paddingBottom) == ("3px", "3px")  # type: ignore[attr-defined]
    assert (style.left, style.right) == ("4px", "5px")  # type: ignore[attr-defined]
    assert (style.borderLeftWidth, style.borderRightWidth) == ("6px", "6px")  # type: ignore[attr-defined]


def test_rtl_direction_swaps_inline_sides() -> None:
    style = styleOf(
        {
            "direction": "rtl",
            "margin-inline-start": "1px",
            "margin-inline-end": "2px",
            "padding-left": "3px",
            "padding-right": "4px",
            "border-top-left-radius": "5px",
            "border-top-right-radius": "6px",
        }
    )
    assert (style.marginLeft, style.marginRight) == ("2px", "1px")  # type: ignore[attr-defined]
    assert (style.paddingLeft, style.paddingRight) == ("4px", "3px")  # type: ignore[attr-defined]
    assert (style.borderTopLeftRadius, style.borderTopRightRadius) == (  # type: ignore[attr-defined]
        "6px",
        "5px",
    )


def test_every_style_field_has_a_kebab_case_alias() -> None:
    assert STYLE_ALIASES["border-top-left-radius"] == "borderTopLeftRadius"
    assert STYLE_ALIASES["animation-play-state"] == "animationPlayState"
    assert STYLE_ALIASES["column-count"] == "columnCount"
    assert STYLE_ALIASES["transition-behavior"] == "transitionBehavior"


def test_inline_and_table_display_values_are_approximated() -> None:
    assert styleOf({"display": "inline-flex"}).display == "flex"  # type: ignore[attr-defined]
    assert styleOf({"display": "inline-grid"}).display == "grid"  # type: ignore[attr-defined]
    assert styleOf({"display": "inline-block"}).display == "block"  # type: ignore[attr-defined]
    assert styleOf({"display": "table"}).display == "block"  # type: ignore[attr-defined]
    tableRow = styleOf({"display": "table-row"})
    assert tableRow.display == "flex"  # type: ignore[attr-defined]
    assert tableRow.flexDirection == "row"  # type: ignore[attr-defined]
    assert styleOf({"display": "list-item"}).display == "block"  # type: ignore[attr-defined]
