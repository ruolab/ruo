"""Tests for the semantic layer exposed to assistive technologies."""

from __future__ import annotations

from typing import Any

from ruo import Button, Text, View
from ruo.a11y import Semantics, semanticsOf, webAria
from ruo.element import el


def childrenOf(element: Any) -> Any:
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


def test_input_widget_roles() -> None:
    checkbox = semanticsOf("Input", {"type": "checkbox", "checked": True}, ())
    assert checkbox is not None
    assert checkbox.role == "checkbox"
    assert webAria(checkbox)["aria-checked"] == "true"
    slider = semanticsOf("Input", {"type": "range", "value": "5"}, ())
    assert slider is not None
    assert slider.role == "slider"


def test_live_regions_are_exposed() -> None:
    polite = semanticsOf("View", {"aria-live": "polite"}, ())
    assert polite is not None
    assert polite.role == "status"
    assert polite.live == "polite"
    assert webAria(polite)["aria-live"] == "polite"
    assertive = semanticsOf("View", {"aria-live": "assertive"}, ())
    assert assertive is not None
    assert assertive.role == "alert"


def test_aria_labelledby_resolves_the_referenced_text() -> None:
    from ruo.a11y import accessibleName
    from ruo.element import Element

    title = Element("View", {"id": "title"}, ("Hello",))
    assert accessibleName({"aria-labelledby": "title"}, (title,)) == "Hello"
    assert accessibleName({"aria-label": "Direct"}, (title,)) == "Direct"
    assert accessibleName({}, ("Fallback",)) == "Fallback"
    region = semanticsOf("View", {"role": "region", "aria-labelledby": "title"}, (title,))
    assert region is not None
    assert region.label == "Hello"


def test_accessible_description_from_describedby_and_errormessage() -> None:
    from ruo.a11y import accessibleDescription
    from ruo.element import Element

    hint = Element("View", {"id": "hint"}, ("Enter a valid email",))
    assert accessibleDescription({"aria-describedby": "hint"}, (hint,)) == "Enter a valid email"
    assert accessibleDescription({"aria-errormessage": "hint"}, (hint,)) == "Enter a valid email"
    assert accessibleDescription({"title": "Fallback"}, ()) == "Fallback"
    semantics = semanticsOf("Input", {"role": "textbox", "aria-describedby": "hint"}, (hint,))
    assert semantics is not None
    assert semantics.description == "Enter a valid email"
    assert webAria(semantics)["aria-description"] == "Enter a valid email"
