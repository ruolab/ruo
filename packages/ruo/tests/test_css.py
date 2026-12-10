"""Tests for the CSS parser and cascade."""

from __future__ import annotations

from ruo import Root, StyleSheet, Text, View
from ruo.css import (
    parseCss,
    parseSelector,
    resolveStyleSheet,
    styleFromMapping,
    stylesheetFromCss,
)
from ruo.style import Style
from ruo_test import HeadlessBackend, Node


def test_style_from_mapping_expands_aliases_and_shorthands() -> None:
    style = styleFromMapping(
        {"style": {"background-color": "#FF0000", "margin": "8px 16px", "border": "1px solid red"}}
    )

    assert style is not None
    assert style.backgroundColor == "#FF0000"
    assert (style.marginTop, style.marginRight) == ("8px", "16px")
    assert style.borderWidth == "1px"
    assert style.borderStyle == "solid"
    assert style.borderColor == "red"


def test_parse_selector() -> None:
    compound = parseSelector("View.card#main")
    assert compound is not None
    assert compound.tag == "View"
    assert compound.classes == frozenset({"card"})
    assert compound.elementId == "main"
    assert compound.specificity == (1, 1, 1)

    assert parseSelector("*") is not None
    assert parseSelector(":root") is not None
    assert parseSelector(".a .b") is None
    assert parseSelector(":hover") is None


def test_parse_css_rules() -> None:
    rules = parseCss(
        """
        /* a comment */
        .card, View#main { color: red; margin: 4px; }
        @media (min-width: 600px) { .card { color: blue; } }
        .late { color: green !important; }
        """
    )

    assert len(rules) == 3
    assert rules[0].selector.classes == frozenset({"card"})
    assert rules[1].selector.tag == "View"
    assert rules[1].declarations["margin"] == "4px"
    assert rules[2].important == frozenset({"color"})


def test_specificity_decides_the_cascade() -> None:
    sheet = stylesheetFromCss(
        """
        View { color: red; }
        .card { color: blue; }
        #main { color: green; }
        """
    )

    assert resolveStyleSheet(sheet, kind="View").color == "red"
    assert resolveStyleSheet(sheet, "card", "View").color == "blue"
    assert resolveStyleSheet(sheet, "card", "View", "main").color == "green"


def test_source_order_breaks_specificity_ties() -> None:
    sheet = stylesheetFromCss(
        """
        .card { color: red; }
        .card { color: blue; }
        """
    )

    assert resolveStyleSheet(sheet, "card").color == "blue"


def test_important_beats_specificity() -> None:
    sheet = stylesheetFromCss(
        """
        #main { color: green; }
        .card { color: blue !important; }
        """
    )

    assert resolveStyleSheet(sheet, "card", None, "main").color == "blue"


def test_compound_selectors_require_every_class() -> None:
    sheet = stylesheetFromCss(".card.primary { color: gold; } .card { color: gray; }")

    assert resolveStyleSheet(sheet, "card primary").color == "gold"
    assert resolveStyleSheet(sheet, "card").color == "gray"


def test_custom_properties_and_var() -> None:
    sheet = stylesheetFromCss(
        """
        :root { --accent: #FF0000; }
        .card { color: var(--accent); background-color: var(--missing, #00FF00); }
        """
    )

    style = resolveStyleSheet(sheet, "card")
    assert style.color == "#FF0000"
    assert style.backgroundColor == "#00FF00"


def test_unsupported_selectors_are_skipped() -> None:
    rules = parseCss(".a .b { color: red; } .ok { color: blue; }")

    assert len(rules) == 1
    assert rules[0].selector.classes == frozenset({"ok"})


def test_root_applies_css_styles_to_elements() -> None:
    backend = HeadlessBackend()
    container = backend.createRoot()
    root = Root(
        backend,
        container,
        styles=stylesheetFromCss(".label { color: #ABCDEF; font-size: 18px; }"),
    )

    root.render(View(children=[Text(className="label", children=["hi"])]))

    page = container.children[0]
    assert isinstance(page, Node)
    text = page.children[0]
    assert isinstance(text, Node)
    assert text.props["style"].color == "#ABCDEF"
    assert text.props["style"].fontSize == 18


def test_legacy_class_map_and_css_rules_merge() -> None:
    sheet = StyleSheet(classes={"label": Style(color="#111111")})
    sheet = StyleSheet(
        classes=sheet.classes, rules=stylesheetFromCss(".label { fontSize: 20px; }").rules
    )

    style = resolveStyleSheet(sheet, "label")
    assert style.color == "#111111"
    assert style.fontSize == 20
