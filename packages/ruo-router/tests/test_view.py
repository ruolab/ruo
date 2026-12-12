"""Tests that the router renders the active route through the core runtime."""

from __future__ import annotations

from pathlib import Path

from ruo import Root
from ruo.element import el
from ruo.layout import Size
from ruo_router import Router, RouterView, scanApp, scanRoutes
from ruo_test import HeadlessBackend, Node, TextNode

HOME = """
from ruo import Text, component


def Screen(params, router):
    return Text(children=["home"])
"""

ABOUT = """
from ruo import Text, component


def Screen(params, router):
    return Text(children=["about"])
"""

POST = """
from ruo import Text, component


def Screen(params, router):
    return Text(children=[f"post {params['id']}"])
"""

LAYOUT = """
from ruo import View, component


def Layout(children, router):
    return View(children=children)
"""


def makeApp(tmp_path: Path) -> tuple[Router, Root, Node]:
    app = tmp_path / "app"
    files = {
        "layout.py": LAYOUT,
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


def test_parallel_named_slots_render_in_shared_layout(tmp_path: Path) -> None:
    app = tmp_path / "app"
    files = {
        "layout.py": """
from ruo import Text, View


def Layout(children, router, team=None, analytics=None):
    return View(
        children=[
            children[0],
            team or Text(children=["no team"]),
            analytics or Text(children=["no analytics"]),
        ]
    )
""",
        "index.py": """
from ruo import Text


def Screen(router, params):
    return Text(children=["home"])
""",
        "members/[id].py": """
from ruo import Text


def Screen(router, params):
    return Text(children=["page " + params["id"]])
""",
        "@team/members/[id].py": """
from ruo import Text


def Screen(router, params):
    return Text(children=["team " + params["id"]])
""",
        "@analytics/members/[id].py": """
from ruo import Text


def Screen(router, params):
    return Text(children=["analytics " + params["id"]])
""",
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
    router.push("/members/7")

    output = textOf(container)
    assert "page 7" in output
    assert "team 7" in output
    assert "analytics 7" in output
    assert "no team" not in output
    assert "no analytics" not in output


def test_parallel_slot_can_have_its_own_layout(tmp_path: Path) -> None:
    app = tmp_path / "app"
    files = {
        "layout.py": """
from ruo import View


def Layout(children, router, team=None):
    return View(children=[children[0], team or View(children=[])])
""",
        "index.py": """
from ruo import Text


def Screen(router, params):
    return Text(children=["home"])
""",
        "@team/layout.py": """
from ruo import Text, View


def Layout(children, router):
    return View(children=[Text(children=["team layout"]), children[0]])
""",
        "@team/index.py": """
from ruo import Text


def Screen(router, params):
    return Text(children=["team home"])
""",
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

    output = textOf(container)
    assert "team layout" in output
    assert "team home" in output


def test_parallel_slot_default_is_used_when_no_slot_route_matches(tmp_path: Path) -> None:
    app = tmp_path / "app"
    files = {
        "layout.py": """
from ruo import Text, View


def Layout(children, router, team=None):
    return View(children=[children[0], team or Text(children=["no team"])])
""",
        "index.py": """
from ruo import Text


def Screen(router, params):
    return Text(children=["home"])
""",
        "about.py": """
from ruo import Text


def Screen(router, params):
    return Text(children=["about"])
""",
        "@team/default.py": """
from ruo import Text


def Screen(router, params):
    return Text(children=["team default"])
""",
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
    router.push("/about")

    output = textOf(container)
    assert "about" in output
    assert "team default" in output
    assert "no team" not in output


def test_not_found_screen_is_rendered(tmp_path: Path) -> None:
    app = tmp_path / "app"
    app.mkdir()
    (app / "index.py").write_text(HOME)
    (app / "notfound.py").write_text(
        """
from ruo import Text


def NotFound(params, router):
    return Text(children=["404 page"])
"""
    )
    scanned = scanApp(app)
    router = Router(scanned.routes, notFound=scanned.notfound)
    backend = HeadlessBackend()
    container = backend.createRoot()
    root = Root(backend, container, size=Size(200, 100))
    root.render(el(RouterView, router=router))

    router.push("/missing")
    assert textOf(container) == "404 page"
