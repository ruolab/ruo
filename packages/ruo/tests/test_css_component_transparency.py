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


def test_root_element_height_percent_fills_the_viewport() -> None:
    from ruo import Style

    backend = HeadlessBackend()
    container = backend.createRoot()
    root = Root(backend, container, size=Size(390, 844))
    root.render(View(style=Style(height="100%"), children=[View(style=Style(height=10))]))
    frame = container.children[0].frame
    assert frame is not None
    assert frame.height == 844
    # Taller content still scrolls.
    # flexShrink 0: overflow content keeps its size, as on the web.
    root.render(View(children=[View(style=Style(height=2000, flexShrink=0))]))
    assert root.contentSize.height == 2000
