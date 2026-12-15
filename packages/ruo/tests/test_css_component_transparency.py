"""Components are transparent to CSS matching, like in the DOM."""

from __future__ import annotations

from typing import Any

from ruo import Root, View, createContext
from ruo.css import stylesheetFromCss
from ruo.element import Element, el
from ruo.layout import Size
from ruo_test import HeadlessBackend

_CSS = (
    ":root { --bg: #123456; } .app { background-color: var(--bg); } .card > .title { color: red; }"
)
_Context = createContext(0)


def Title() -> Element:
    return View(className="title")


def Shell() -> Element:
    return View(className="app", children=[View(className="card", children=[el(Title)])])


def Inner() -> Element:
    return el(Shell)


def Outer() -> Element:
    return el(Inner)


def WithProvider() -> Element:
    return _Context.provider(value=1, children=(el(Shell),))


def _render(tree: Element) -> Any:
    backend = HeadlessBackend()
    container = backend.createRoot()
    Root(backend, container, styles=stylesheetFromCss(_CSS), size=Size(100, 100)).render(tree)
    return container.children[0]


def test_root_variables_reach_through_nested_components_and_providers() -> None:
    for tree in (el(Shell), el(Outer), el(WithProvider)):
        app = _render(tree)
        assert app.props["style"].backgroundColor == "#123456"


def test_child_combinator_crosses_a_component() -> None:
    app = _render(el(Outer))
    title = app.children[0].children[0]
    assert title.props["style"].color == "red"

