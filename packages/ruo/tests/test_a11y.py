"""Tests for the semantic layer exposed to assistive technologies."""

from __future__ import annotations

from ruo import Button, Text, View
from ruo.a11y import Semantics, semanticsOf, webAria
from ruo.element import el


def childrenOf(element):
    return element.children


def test_text_and_button_get_default_roles() -> None:
    text = Text(children=["Hello"])
    semantics = semanticsOf("Text", text.props, text.children)
    assert semantics is not None
    assert (semantics.role, semantics.label) == ("text", "Hello")

    button = Button(children=["Delete"])
    semantics = semanticsOf("Button", button.props, button.children)
    assert semantics is not None
    assert (semantics.role, semantics.label) == ("button", "Delete")


def test_explicit_props_win() -> None:
    button = el("Button", accessibilityLabel="Delete the file", children=["Delete"])
    semantics = semanticsOf("Button", button.props, button.children)
    assert semantics is not None
    assert semantics.label == "Delete the file"

    heading = Text(children=["Title"], role="heading")
    semantics = semanticsOf("Text", heading.props, heading.children)
    assert semantics is not None
    assert semantics.role == "heading"


def test_input_roles_follow_the_type() -> None:
    search = el("Input", type="search", placeholder="Search")
    semantics = semanticsOf("Input", search.props, search.children)
    assert semantics is not None
    assert semantics.role == "searchbox"
    assert semantics.value == "Search"

    number = el("Input", type="number", value="3")
    semantics = semanticsOf("Input", number.props, number.children)
    assert semantics is not None
    assert semantics.role == "spinbutton"
    assert semantics.value == "3"


def test_state_flags_and_display_none() -> None:
    button = el("Button", disabled=True, checked=True, children=["Toggle"])
    semantics = semanticsOf("Button", button.props, button.children)
    assert semantics is not None
    assert semantics.disabled and semantics.checked is True

    hidden = el("View", role="dialog", display="none")
    semantics = semanticsOf("View", hidden.props, hidden.children)
    assert semantics is not None
    assert semantics.hidden


def test_plain_views_are_not_exposed() -> None:
    view = View(children=[Text(children=["x"])])
    assert semanticsOf("View", view.props, view.children) is None
    assert semanticsOf("View", el("View", role="main").props, ()) == Semantics(role="main")


def test_web_aria_attributes() -> None:
    semantics = Semantics(role="button", label="Save", disabled=True, checked=False, expanded=True)
    assert webAria(semantics) == {
        "role": "button",
        "aria-label": "Save",
        "aria-disabled": "true",
        "aria-checked": "false",
        "aria-expanded": "true",
    }
