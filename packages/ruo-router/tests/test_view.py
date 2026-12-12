"""Tests that the router renders the active route through the core runtime."""

from __future__ import annotations

from pathlib import Path

from ruo import Root
from ruo.element import el
from ruo.layout import Size
from ruo_router import Router, RouterView, scanRoutes
from ruo_test import HeadlessBackend, Node, TextNode

HOME = """
from ruo import Text, component


@component
def Screen(params, router):
    return Text(children=["home"])
"""

ABOUT = """
from ruo import Text, component


@component
def Screen(params, router):
    return Text(children=["about"])
"""

POST = """
from ruo import Text, component


@component
def Screen(params, router):
    return Text(children=[f"post {params['id']}"])
"""

LAYOUT = """
from ruo import View, component


@component
def Layout(children, router):
    return View(children=children)
"""


def makeApp(tmp_path: Path) -> tuple[Router, Root, Node]:
    app = tmp_path / "app"
    files = {
        "_layout.py": LAYOUT,
        "index.py": HOME,
        "about.py": ABOUT,
        "blog/[id].py": POST,
    }
    for name, source in files.items():
        path = app / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(source)
    router = Router(scanRoutes(app))
    backend = HeadlessBackend()
    container = backend.createRoot()
    root = Root(backend, container, size=Size(200, 100))
    root.render(el(RouterView, router=router))
    return router, root, container


def textOf(node: Node | TextNode) -> str:
    if isinstance(node, TextNode):
        return node.text
    return "".join(textOf(child) for child in node.children)


def test_initial_route_renders(tmp_path: Path) -> None:
    _, _, container = makeApp(tmp_path)
    assert textOf(container) == "home"


def test_navigation_rerenders(tmp_path: Path) -> None:
    router, _, container = makeApp(tmp_path)
    router.push("/about")
    assert textOf(container) == "about"
    assert router.back()
    assert textOf(container) == "home"


def test_route_params(tmp_path: Path) -> None:
    router, _, container = makeApp(tmp_path)
    router.push("/blog/7")
    assert textOf(container) == "post 7"


def test_unknown_route(tmp_path: Path) -> None:
    router, _, container = makeApp(tmp_path)
    router.push("/nope")
    assert textOf(container) == "Not found: /nope"


def test_layout_wraps_screen(tmp_path: Path) -> None:
    _, _, container = makeApp(tmp_path)
    first = container.children[0]
    assert isinstance(first, Node)
    assert first.kind == "View"
    assert textOf(first) == "home"
