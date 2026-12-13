"""Logical properties, direction and display approximations."""

from __future__ import annotations

from ruo.css import STYLE_ALIASES, styleFromMapping
from ruo.style import Style


def styleOf(mapping: dict[str, object]) -> Style:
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
    assert (style.marginLeft, style.marginRight, style.marginTop, style.marginBottom) == (
        "1px",
        "2px",
        "3px",
        "4px",
    )
    assert (style.paddingLeft, style.paddingRight, style.paddingTop, style.paddingBottom) == (
        "5px",
        "6px",
        "7px",
        "8px",
    )
    assert (style.left, style.right, style.top, style.bottom) == (
        "9px",
        "10px",
        "11px",
        "12px",
    )
    assert (style.width, style.height, style.minWidth, style.maxHeight) == (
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
    assert (style.marginLeft, style.marginRight) == ("1px", "2px")
    assert (style.paddingTop, style.paddingBottom) == ("3px", "3px")
    assert (style.left, style.right) == ("4px", "5px")
    assert (style.borderLeftWidth, style.borderRightWidth) == ("6px", "6px")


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
    assert (style.marginLeft, style.marginRight) == ("2px", "1px")
    assert (style.paddingLeft, style.paddingRight) == ("4px", "3px")
    assert (style.borderTopLeftRadius, style.borderTopRightRadius) == (
        "6px",
        "5px",
    )


def test_every_style_field_has_a_kebab_case_alias() -> None:
    assert STYLE_ALIASES["border-top-left-radius"] == "borderTopLeftRadius"
    assert STYLE_ALIASES["animation-play-state"] == "animationPlayState"
    assert STYLE_ALIASES["column-count"] == "columnCount"
    assert STYLE_ALIASES["transition-behavior"] == "transitionBehavior"


def test_container_units_resolve_against_the_nearest_container() -> None:
    from ruo import Root, View
    from ruo_test import HeadlessBackend, Node

    backend = HeadlessBackend()
    container = backend.createRoot()
    root = Root(backend, container, size=__import__("ruo").layout.Size(400, 300))
    tree = View(
        style=Style(width=200, height=100, containerType="size"),
        children=[
            View(
                style=Style(
                    width="50cqw",
                    height="25cqh",
                    marginTop="10cqmin",
                    paddingLeft="10cqmax",
                )
            )
        ],
    )
    # Container units need the container's frame, known after its layout.
    root.render(tree)
    root.render(tree)
    outer = container.children[0]
    assert isinstance(outer, Node)
    inner = outer.children[0]
    assert isinstance(inner, Node)
    assert inner.frame is not None
    assert inner.frame.width == 100
    assert inner.frame.height == 25
    style = inner.props["style"]
    assert style.marginTop == "10px"
    assert style.paddingLeft == "20px"


def test_vertical_align_maps_table_cells_to_cross_axis_alignment() -> None:
    middle = styleOf({"display": "table-cell", "vertical-align": "middle"})
    assert middle.display == "block"
    assert middle.alignSelf == "center"
    top = styleOf({"display": "table-cell", "vertical-align": "top"})
    assert top.alignSelf == "flex-start"
    bottom = styleOf({"display": "table-cell", "vertical-align": "bottom"})
    assert bottom.alignSelf == "flex-end"
    plain = styleOf({"display": "table-cell"})
    assert plain.alignSelf is None


def test_inline_and_table_display_values_are_approximated() -> None:
    assert styleOf({"display": "inline-flex"}).display == "inline-flex"
    assert styleOf({"display": "inline-grid"}).display == "inline-grid"
    assert styleOf({"display": "inline-block"}).display == "inline-block"
    assert styleOf({"display": "table"}).display == "block"
    tableRow = styleOf({"display": "table-row"})
    assert tableRow.display == "flex"
    assert tableRow.flexDirection == "row"
    assert styleOf({"display": "list-item"}).display == "block"


def test_logical_border_properties_map_to_physical_sides() -> None:
    style = styleOf(
        {
            "border-inline-start-width": "2px",
            "border-inline-end-color": "#FF0000",
            "border-block-start-style": "dashed",
            "border-block-end-width": "4px",
        }
    )
    assert style.borderLeftWidth == "2px"
    assert style.borderRightColor == "#FF0000"
    assert style.borderTopStyle == "dashed"
    assert style.borderBottomWidth == "4px"


def test_border_shorthand_defaults_and_per_side() -> None:
    style = styleOf({"border": "2px solid black"})
    assert (style.borderWidth, style.borderStyle, style.borderColor) == (
        "2px",
        "solid",
        "black",
    )
    # Omitted sub-properties reset to their CSS initial values.
    defaulted = styleOf({"border": "solid black"})
    assert defaulted.borderWidth == "3px"
    colorless = styleOf({"border": "2px solid"})
    assert colorless.borderColor == "currentColor"

    side = styleOf({"border-top": "3px dotted blue"})
    assert (side.borderTopWidth, side.borderTopStyle, side.borderTopColor) == (
        "3px",
        "dotted",
        "blue",
    )
