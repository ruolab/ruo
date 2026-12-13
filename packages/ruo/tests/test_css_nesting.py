"""CSS nesting: nested rules, the ``&`` selector and nested at-rules."""

from __future__ import annotations

from ruo.css import MatchNode, resolveStyleSheet, stylesheetFromCss
from ruo.layout import Size


def test_nested_rules_descendant_and_ampersand() -> None:
    sheet = stylesheetFromCss(
        """
        .card {
            color: red;
            .title { color: blue; }
            &:hover { opacity: .5; }
            &.active { font-weight: 700; }
        }
        """
    )
    card = MatchNode(kind="View", classes=frozenset({"card"}), root=True)
    title = MatchNode(kind="View", classes=frozenset({"title"}), parent=card)
    hover = MatchNode(
        kind="View",
        classes=frozenset({"card"}),
        pseudo=frozenset({"hover"}),
        root=True,
    )
    active = MatchNode(kind="View", classes=frozenset({"card", "active"}), root=True)

    assert resolveStyleSheet(sheet, "card", "View", matchNode=card).color == "red"
    assert resolveStyleSheet(sheet, "title", "View", matchNode=title).color == "blue"
    assert resolveStyleSheet(sheet, "card", "View", matchNode=hover).opacity == 0.5
    assert (
        str(resolveStyleSheet(sheet, "card active", "View", matchNode=active).fontWeight) == "700"
    )


def test_nested_at_rule_keeps_the_parent_selector() -> None:
    sheet = stylesheetFromCss(
        """
        .card {
            @media (min-width: 100px) {
                .wide { width: 10px; }
            }
        }
        """
    )
    card = MatchNode(kind="View", classes=frozenset({"card"}), root=True)
    wide = MatchNode(kind="View", classes=frozenset({"wide"}), parent=card)

    assert (
        resolveStyleSheet(sheet, "wide", "View", viewport=Size(200, 100), matchNode=wide).width
        == "10px"
    )
    assert (
        resolveStyleSheet(sheet, "wide", "View", viewport=Size(50, 100), matchNode=wide).width
        is None
    )
