# Rendered structure of the starter screens.

from pathlib import Path

from ruo import Element, Root
from ruo.element import el
from ruo.layout import Size
from ruo_lang.import_hook import install
from ruo_router import Router
from ruo_test import HeadlessBackend, Node, TextNode

ROOT = Path(__file__).resolve().parents[1]
install([ROOT])

from app.index import Home  # noqa: E402  (needs the JSX hook above)
from app.layout import Layout  # noqa: E402
from ruo.link import RouterContext  # noqa: E402


def render(element: Element, size: tuple[int, int] = (1024, 800)) -> Node:
    backend = HeadlessBackend()
    container = backend.createRoot()
    root = Root(backend, container, size=Size(*size))
    root.render(element)
    return container


def texts(node: Node | TextNode) -> str:
    if isinstance(node, TextNode):
        return node.text
    return "".join(texts(child) for child in node.children)


def findByClass(node: Node, class_name: str) -> Node | None:
    if class_name in str(node.props.get("className") or ""):
        return node
    for child in node.children:
        if isinstance(child, Node):
            found = findByClass(child, class_name)
            if found is not None:
                return found
    return None


def test_home_shows_the_dashboard() -> None:
    container = render(el(Home, params={}))
    page = texts(container)
    assert "Dashboard" in page
    assert "Visitors" in page


def test_shell_is_desktop_first() -> None:
    router = Router(())
    shell = RouterContext.provider(
        value=router,
        children=(el(Layout, children=()),),
    )
    desktop = findByClass(render(shell, (1024, 800)), "sidebar")
    mobile = findByClass(render(shell, (390, 844)), "sidebar")
    assert desktop is not None and mobile is not None
    assert desktop.props["style"].display != "none"
    # The sidebar model is hidden on mobile, where the bottom bar shows.
    assert mobile.props["style"].display == "none"
