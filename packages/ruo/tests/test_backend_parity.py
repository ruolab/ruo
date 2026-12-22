"""Cross-backend consistency: the same app renders the same semantic tree.

Every backend must expose the same logical structure for the same app: a
View is a View, a Text holds the same text, in the same order. These tests
mount one app on each backend and compare a normalized ``(kind, text)``
pre-order walk, before and after pressing the same button, so a divergence
between platforms fails here instead of being found by a user.

The Toga backend renders native GTK widgets rather than a Ruo-shaped tree,
so only the visible text sequence is compared for it.

Run with:

    uv run pytest packages/ruo/tests/test_backend_parity.py
"""

from __future__ import annotations

from typing import Any

import pytest

from ruo import Element, Text, View, useState
from ruo.element import el
from ruo.layout import Size
from ruo.runtime import Root
from ruo.style import Style
from ruo_test import HeadlessBackend

WINDOW = Size(400, 300)


def App() -> Element:
    """The app under test: nested views, texts and a stateful value."""
    count, _setCount = useState(0)
    return View(
        style=Style(padding=8, gap=4),
        children=[
            Text(children=["title"]),
            View(children=[Text(children=[f"count {count}"]), Text(children=["sub"])]),
        ],
    )


def PressableApp() -> Element:
    """A stateful app with one pressable button, for the event parity test."""
    count, setCount = useState(0)
    return View(
        style=Style(padding=8),
        children=[
            el("Button", onPress=lambda: setCount(count + 1)),
            Text(children=[f"count {count}"]),
        ],
    )


# -- mounting ---------------------------------------------------------------


def _mount(backend: Any, container: Any, app: Any = App) -> Root:
    root = Root(backend, container, size=WINDOW)
    root.render(el(app))
    return root


def _mountHeadless(app: Any = App) -> tuple[Any, Any]:
    backend = HeadlessBackend()
    container = backend.createRoot()
    _mount(backend, container, app)
    return backend, container


def _mountWeb(app: Any = App) -> tuple[Any, Any]:
    from ruo_web import WebBackend

    backend = WebBackend()
    container = backend.createInstance("Root", {})
    _mount(backend, container, app)
    return backend, container


def _mountSkia(app: Any = App) -> tuple[Any, Any]:
    pytest.importorskip("skia")
    from ruo_skia import SkiaBackend

    backend = SkiaBackend()
    container = backend.createInstance("View", {})
    _mount(backend, container, app)
    return backend, container


def _mountToga(app: Any = App) -> tuple[Any, Any]:
    pytest.importorskip("toga")
    from ruo_toga import TogaBackend

    backend = TogaBackend()
    container = backend.createInstance("View", {})
    _mount(backend, container, app)
    return backend, container


# -- semantic extraction ----------------------------------------------------


def _semanticTree(node: Any) -> list[tuple[str, str]]:
    """Pre-order ``(kind, text)`` walk shared by the tree-shaped backends."""
    kind = getattr(node, "kind", None)
    if kind == "#text" or (kind is None and hasattr(node, "text")):
        return [("#text", node.text)]
    entries = [(kind or type(node).__name__, "")]
    for child in getattr(node, "children", []):
        entries.extend(_semanticTree(child))
    return entries


def _childrenTree(container: Any) -> list[tuple[str, str]]:
    return [entry for child in container.children for entry in _semanticTree(child)]


def _togaText(container: Any) -> list[str]:
    toga = pytest.importorskip("toga")

    def walk(widget: Any) -> list[str]:
        texts: list[str] = []
        if isinstance(widget, toga.Label):
            texts.append(widget.text)
        for child in getattr(widget, "children", []):
            texts.extend(walk(child))
        return texts

    return walk(container)


# -- pressing ---------------------------------------------------------------


def _findPressable(node: Any) -> Any:
    """First node whose props carry an onPress handler, depth-first."""
    props = getattr(node, "props", None)
    if isinstance(props, dict) and callable(props.get("onPress")):
        return node
    for child in getattr(node, "children", []):
        found = _findPressable(child)
        if found is not None:
            return found
    return None


def _pressHeadless(_backend: Any, container: Any) -> None:
    # onPress is intercepted by the runtime, not a DOM event listener, so the
    # headless backend has no press() entry point: call the handler a backend
    # press would invoke (the web backend below does the real dispatch).
    node = _findPressable(container)
    assert node is not None, "no pressable node in the tree"
    node.props["onPress"]()


def _pressWeb(backend: Any, container: Any) -> None:
    node = _findPressable(container)
    assert node is not None, "no pressable node in the tree"
    assert backend.press(node.id), "the web backend refused the press"


def _pressSkia(_backend: Any, container: Any) -> None:
    # Skia has no public in-process event entry point: call the handler the
    # native widget would call (the widget wiring is covered by its own tests).
    node = _findPressable(container)
    assert node is not None, "no pressable node in the tree"
    node.props["onPress"]()


def _pressToga(_backend: Any, container: Any) -> None:
    def find(widget: Any) -> Any:
        if callable(getattr(widget, "on_press", None)):
            return widget
        for child in getattr(widget, "children", []):
            found = find(child)
            if found is not None:
                return found
        return None

    widget = find(container)
    assert widget is not None, "no pressable Toga widget"
    widget.on_press()


# -- parity tests -----------------------------------------------------------


def test_semantic_tree_matches_across_tree_backends() -> None:
    """Headless, web and Skia expose the same (kind, text) tree."""
    headless = _childrenTree(_mountHeadless()[1])
    assert headless, "the app did not render on the headless backend"
    assert [kind for kind, _text in headless] == [
        "View",
        "Text",
        "#text",
        "View",
        "Text",
        "#text",
        "Text",
        "#text",
    ]
    assert _childrenTree(_mountWeb()[1]) == headless
    assert _childrenTree(_mountSkia()[1]) == headless


def test_visible_text_matches_across_backends() -> None:
    """Toga shows the same text sequence as the tree-shaped backends."""
    headlessText = [text for kind, text in _childrenTree(_mountHeadless()[1]) if kind == "#text"]
    assert headlessText == ["title", "count 0", "sub"]
    assert _togaText(_mountToga()[1]) == headlessText


def test_pressed_tree_matches_across_tree_backends() -> None:
    """Pressing the same button changes the tree identically on every backend."""
    results: dict[str, list[tuple[str, str]]] = {}
    for name, mount, press in (
        ("headless", _mountHeadless, _pressHeadless),
        ("web", _mountWeb, _pressWeb),
        ("skia", _mountSkia, _pressSkia),
    ):
        backend, container = mount(PressableApp)
        press(backend, container)
        results[name] = _childrenTree(container)

    headless = results["headless"]
    assert ("#text", "count 1") in headless, "the press did not update the tree"
    assert results["web"] == headless, f"web diverged: {results['web']!r}"
    assert results["skia"] == headless, f"skia diverged: {results['skia']!r}"


def test_pressed_text_matches_on_toga() -> None:
    """Toga shows the same updated counter text after the press."""
    backend, container = _mountToga(PressableApp)
    _pressToga(backend, container)
    counter = [text for text in _togaText(container) if text.startswith("count")]
    assert counter == ["count 1"]


# -- router parity ------------------------------------------------------------


def _routerApp() -> tuple[Any, Any]:
    """A router-backed app: a home screen and an about screen."""
    from ruo_router import Router, RouterView
    from ruo_router.routes import Route, Segment

    def home(params: dict[str, Any] | None = None) -> Element:
        return View(children=[Text(children=["home page"])])

    def about(params: dict[str, Any] | None = None) -> Element:
        return View(children=[Text(children=["about page"])])

    router = Router(
        (
            Route(segments=(), component=home),
            Route(segments=(Segment(kind="static", value="about"),), component=about),
        )
    )

    def app() -> Element:
        return el(RouterView, router=router)

    return router, app


def _routerStates(mount: Any, extract: Any) -> dict[str, Any]:
    """The extracted tree before, after push('/about'), and after back()."""
    router, app = _routerApp()
    _backend, container = mount(app)
    states = {"initial": extract(container)}
    router.push("/about")
    states["pushed"] = extract(container)
    router.back()
    states["backed"] = extract(container)
    return states


def test_router_push_and_back_matches_across_tree_backends() -> None:
    """Push and back repaint the same screen on headless, web and Skia."""
    results = {
        name: _routerStates(mount, _childrenTree)
        for name, mount in (
            ("headless", _mountHeadless),
            ("web", _mountWeb),
            ("skia", _mountSkia),
        )
    }

    headless = results["headless"]
    assert ("#text", "home page") in headless["initial"], headless["initial"]
    assert ("#text", "about page") in headless["pushed"], headless["pushed"]
    assert headless["backed"] == headless["initial"]

    for name in ("web", "skia"):
        assert results[name]["initial"] == headless["initial"], f"{name} initial diverged"
        assert results[name]["pushed"] == headless["pushed"], f"{name} push diverged"
        assert results[name]["backed"] == headless["backed"], f"{name} back diverged"


def test_router_push_and_back_matches_on_toga() -> None:
    """Toga shows the same screen sequence through push and back."""
    states = _routerStates(_mountToga, _togaText)
    assert states["initial"] == ["home page"]
    assert states["pushed"] == ["about page"]
    assert states["backed"] == ["home page"]
