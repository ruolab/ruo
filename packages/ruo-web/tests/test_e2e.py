"""End-to-end test of the web backend in a real browser (Playwright).

Runs the real dev server, loads the page in headless Chromium and verifies a
full event round-trip:

    click -> POST /event -> handler -> re-render -> SSE -> DOM update

This is the closest thing to a device test that runs in CI: the same DOM
client a phone browser uses, driven by a real browser engine.

Run with:

    uv run playwright install chromium   # once
    uv run pytest packages/ruo-web/tests/test_e2e.py -m e2e -v

The test skips when Playwright's browser is not installed.
"""

from __future__ import annotations

import re
import threading
import time
from collections.abc import Callable, Iterator
from contextlib import contextmanager
from typing import Any

import pytest

from ruo import Element, Input, Text, View, useState
from ruo.element import el
from ruo.style import Style

playwright_sync = pytest.importorskip("playwright.sync_api", reason="playwright is not installed")

e2e = pytest.mark.e2e


def _startServer(app: object, styles: Any = None) -> str:
    """Serve *app* on a random port in a daemon thread; return its URL."""
    from ruo_web.server import serve

    url_holder: list[str] = []
    thread = threading.Thread(
        target=serve,
        kwargs={"app": app, "port": 0, "onReady": url_holder.append, "styles": styles},
        daemon=True,
    )
    thread.start()
    deadline = time.monotonic() + 5
    while not url_holder:
        if time.monotonic() > deadline:
            raise TimeoutError("the web server did not start")
        time.sleep(0.01)
    return url_holder[0]


@contextmanager
def _browser() -> Iterator[Any]:
    """Launch headless Chromium; skip when the browser is missing."""
    with playwright_sync.sync_playwright() as playwright:
        try:
            browser = playwright.chromium.launch()
        except playwright_sync.Error as error:  # browser binary missing
            pytest.skip(f"playwright browser not installed: {error}")
        try:
            yield browser
        finally:
            browser.close()


@contextmanager
def _page(url: str) -> Iterator[Any]:
    """Open *url* in headless Chromium; skip when the browser is missing."""
    with _browser() as browser:
        page = browser.new_page()
        page.goto(url, wait_until="load")
        yield page


@e2e
def test_click_round_trip_updates_the_dom() -> None:
    """A click in the browser reaches the handler and the new tree is painted."""
    presses: list[int] = []

    def App() -> Element:
        count, setCount = useState(0)

        def press() -> None:
            presses.append(count)
            setCount(count + 1)

        return View(
            children=[
                View(onPress=press, children=[Text(children=[f"count {count}"])]),
            ]
        )

    url = _startServer(el(App))

    with _page(url) as page:
        # The SSE tree is rendered by the DOM client.
        page.wait_for_function("() => document.body.innerText.includes('count 0')", timeout=5000)
        page.click("[data-ruo-press]")
        # The handler ran, the tree re-rendered and SSE pushed the update.
        page.wait_for_function("() => document.body.innerText.includes('count 1')", timeout=5000)
        assert presses == [0]


@e2e
def test_input_round_trip_updates_the_dom() -> None:
    """Typing in an Input reaches onChange and the new value is painted."""
    values: list[str] = []

    def App() -> Element:
        text, setText = useState("")

        def change(value: str) -> None:
            values.append(value)
            setText(value)

        return View(
            children=[
                Input(value=text, onChange=change),
                Text(children=[f"typed: {text}"]),
            ]
        )

    url = _startServer(el(App))

    with _page(url) as page:
        page.wait_for_selector("input", timeout=5000)
        page.fill("input", "hello")
        page.wait_for_function(
            "() => document.body.innerText.includes('typed: hello')", timeout=5000
        )
        assert values[-1] == "hello"


@e2e
def test_typing_keeps_focus_and_the_full_value() -> None:
    """Typing character by character keeps focus and accumulates the value.

    Each keystroke triggers a server round-trip and an SSE update. If the
    update rebuilds the DOM, the focused input is destroyed and the next
    keystrokes are dropped: this is the "typing keeps dropping" bug.
    """
    values: list[str] = []

    def App() -> Element:
        text, setText = useState("")

        def change(value: str) -> None:
            values.append(value)
            setText(value)

        return View(
            children=[
                Input(value=text, onChange=change),
                Text(children=[f"typed: {text}"]),
            ]
        )

    url = _startServer(el(App))

    with _page(url) as page:
        page.wait_for_selector("input", timeout=5000)
        page.click("input")
        # One keystroke at a time, each followed by a round-trip.
        page.keyboard.type("hello", delay=80)
        page.wait_for_function(
            "() => document.body.innerText.includes('typed: hello')", timeout=5000
        )
        assert page.evaluate("() => document.activeElement === document.querySelector('input')"), (
            "the input lost focus while typing"
        )
        assert page.eval_on_selector("input", "el => el.value") == "hello"
        assert values[-1] == "hello"


@e2e
def test_router_push_and_back_round_trip() -> None:
    """Router push/back navigation updates the painted screen through SSE."""
    from ruo_router import Router, RouterView
    from ruo_router.routes import Route, Segment

    def home(params: dict[str, Any] | None = None) -> Element:
        return View(
            children=[
                View(
                    onPress=lambda: router.push("/about"),
                    children=[Text(children=["go about"])],
                ),
                Text(children=["home page"]),
            ]
        )

    def about(params: dict[str, Any] | None = None) -> Element:
        return View(
            children=[
                View(onPress=lambda: router.back(), children=[Text(children=["go back"])]),
                Text(children=["about page"]),
            ]
        )

    router = Router(
        (
            Route(segments=(), component=home),
            Route(segments=(Segment(kind="static", value="about"),), component=about),
        )
    )
    url = _startServer(el(RouterView, router=router))

    with _page(url) as page:
        page.wait_for_function("() => document.body.innerText.includes('home page')", timeout=5000)
        page.click("text=go about")
        page.wait_for_function("() => document.body.innerText.includes('about page')", timeout=5000)
        page.click("text=go back")
        page.wait_for_function("() => document.body.innerText.includes('home page')", timeout=5000)


@e2e
def test_sse_reconnection_after_reload_shows_current_state() -> None:
    """A reload drops the EventSource; the new connection re-syncs the current tree.

    The app state lives in the Python process, so after a reload the fresh
    SSE connection must receive the *current* tree (count 1), not the initial
    one (count 0): that is what proves the client reconnects and re-syncs.
    """

    def App() -> Element:
        count, setCount = useState(0)
        return View(
            children=[
                View(onPress=lambda: setCount(count + 1), children=[Text(children=["increment"])]),
                Text(children=[f"count {count}"]),
            ]
        )

    url = _startServer(el(App))

    with _page(url) as page:
        page.wait_for_function("() => document.body.innerText.includes('count 0')", timeout=5000)
        page.click("text=increment")
        page.wait_for_function("() => document.body.innerText.includes('count 1')", timeout=5000)

        page.reload(wait_until="load")
        page.wait_for_function("() => document.body.innerText.includes('count 1')", timeout=5000)


@e2e
def test_two_browsers_receive_the_same_update() -> None:
    """Two connected clients: one click updates both pages (SSE fan-out)."""

    def App() -> Element:
        count, setCount = useState(0)
        return View(
            children=[
                View(onPress=lambda: setCount(count + 1), children=[Text(children=["increment"])]),
                Text(children=[f"count {count}"]),
            ]
        )

    url = _startServer(el(App))

    with _browser() as browser:
        first = browser.new_page()
        second = browser.new_page()
        for page in (first, second):
            page.goto(url, wait_until="load")
            page.wait_for_function(
                "() => document.body.innerText.includes('count 0')", timeout=5000
            )

        first.click("text=increment")

        first.wait_for_function("() => document.body.innerText.includes('count 1')", timeout=5000)
        # The second client never clicked: its update can only come from SSE.
        second.wait_for_function("() => document.body.innerText.includes('count 1')", timeout=5000)


@e2e
def test_page_recovers_after_server_restart() -> None:
    """After the server restarts on the same port, the page reconnects and updates.

    The browser's EventSource retries by itself. The test stops the HTTP
    server keeping the same ``WebApp`` (so state survives), restarts it on the
    same port, then clicks until the page shows an update: once the
    EventSource is back, the pushed tree carries the latest count.
    """
    from http.server import ThreadingHTTPServer

    from ruo_web import server as web_server

    def App() -> Element:
        count, setCount = useState(0)
        return View(
            children=[
                View(onPress=lambda: setCount(count + 1), children=[Text(children=["increment"])]),
                Text(children=[f"count {count}"]),
            ]
        )

    webApp = web_server.WebApp(el(App))
    webApp.render()

    httpd = ThreadingHTTPServer(("127.0.0.1", 0), web_server._makeHandler(webApp, None))
    port = httpd.server_address[1]
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    url = f"http://127.0.0.1:{port}/"

    with _page(url) as page:
        page.wait_for_function("() => document.body.innerText.includes('count 0')", timeout=5000)

        # Stop the server: the page's EventSource drops.
        httpd.shutdown()
        httpd.server_close()
        thread.join(timeout=5)

        # Restart on the same port, with the same app state.
        restarted = ThreadingHTTPServer(("127.0.0.1", port), web_server._makeHandler(webApp, None))
        restartedThread = threading.Thread(target=restarted.serve_forever, daemon=True)
        restartedThread.start()
        try:
            # Click until the page shows any count above 1: each click that
            # reaches the restarted server re-renders, and once the
            # EventSource has reconnected the pushed tree is painted.
            deadline = time.monotonic() + 20
            while time.monotonic() < deadline:
                page.click("text=increment")
                try:
                    page.wait_for_function(
                        "() => { const m = document.body.innerText.match(/count (\\d+)/);"
                        " return m !== null && Number(m[1]) > 1; }",
                        timeout=1500,
                    )
                    break
                except playwright_sync.TimeoutError:
                    continue
            else:
                raise AssertionError("the page did not recover after the server restart")
        finally:
            restarted.shutdown()
            restarted.server_close()
            restartedThread.join(timeout=5)


#: Walk the painted DOM into the same ``[kind, text]`` shape as the
#: headless semantic tree (kinds are lowercased by the DOM client).
_DOM_TREE_JS = """
() => {
  const out = [];
  const walk = (node) => {
    if (node.nodeType === Node.TEXT_NODE) { out.push(["#text", node.textContent]); return; }
    if (node.nodeType !== Node.ELEMENT_NODE) return;
    out.push([(node.dataset && node.dataset.ruoKind) || "", ""]);
    for (const child of node.childNodes) walk(child);
  };
  for (const child of document.body.childNodes) walk(child);
  return out;
}
"""


@e2e
def test_painted_dom_matches_the_headless_tree() -> None:
    """The browser paints exactly the semantic tree the headless backend builds."""
    from ruo.layout import Size
    from ruo.runtime import Root
    from ruo.style import Style
    from ruo_test import HeadlessBackend

    def App() -> Element:
        return View(
            style=Style(padding=8, gap=4),
            children=[
                Text(children=["title"]),
                View(children=[Text(children=["a"]), Text(children=["b"])]),
                View(onPress=lambda: None),
            ],
        )

    # The reference tree, from the headless backend.
    backend = HeadlessBackend()
    container = backend.createRoot()
    Root(backend, container, size=Size(400, 300)).render(el(App))

    def walk(node: Any) -> list[list[str]]:
        kind = getattr(node, "kind", None)
        if kind == "#text" or (kind is None and hasattr(node, "text")):
            return [["#text", node.text]]
        entries = [[(kind or "").lower(), ""]]
        for child in getattr(node, "children", []):
            entries.extend(walk(child))
        return entries

    expected = [entry for child in container.children for entry in walk(child)]

    url = _startServer(el(App))
    with _page(url) as page:
        page.wait_for_function(
            "() => document.querySelector('[data-ruo-kind]') !== null", timeout=5000
        )
        painted = page.evaluate(_DOM_TREE_JS)

    # The DOM client maps the app root View onto <body> itself, so the painted
    # children of body are the children of the headless root View: drop it.
    assert painted == expected[1:]


#: Every painted element's border box, in document order.
_DOM_RECTS_JS = """
() => Array.from(document.querySelectorAll('[data-ruo-kind]')).map(e => {
  const r = e.getBoundingClientRect();
  return [r.x, r.y, r.width, r.height];
})
"""

#: Geometry invariants: the engine's frames must equal the browser's CSS
#: layout. Text is excluded: the headless text measurement is an estimate,
#: while the browser shapes real fonts.
_GEOMETRY_CASES: dict[str, Callable[[], Element]] = {
    "flex-grow-min-height": lambda: View(
        style=Style(padding=10, gap=6),
        children=[
            View(style=Style(width=100, height=40)),
            View(
                style=Style(flexGrow=1, height=50),
                children=[View(style=Style(width="50%", height=20))],
            ),
            View(
                style=Style(flexDirection="row", gap=4, padding=4),
                children=[
                    View(style=Style(width=30, height=30)),
                    View(style=Style(flexGrow=1, height=30)),
                ],
            ),
        ],
    ),
    "border-box": lambda: View(
        style=Style(width=100, padding=10, borderWidth=2),
        children=[View(style=Style(width=10, height=10))],
    ),
    "content-box": lambda: View(
        style=Style(width=100, padding=10, borderWidth=2, boxSizing="content-box"),
        children=[View(style=Style(width=10, height=10))],
    ),
    "margin-auto": lambda: View(
        style=Style(width=300),
        children=[View(style=Style(width=100, height=40, marginHorizontal="auto"))],
    ),
    "grid-stretch": lambda: View(
        style=Style(display="grid", width=300, gridTemplateColumns="1fr 1fr", gap=10),
        children=[
            View(style=Style(height=20)),
            View(style=Style(height=30)),
            View(style=Style(height=40)),
        ],
    ),
    "nested-percent": lambda: View(
        style=Style(width=300, height=200),
        children=[
            View(
                style=Style(width="50%", height="50%"),
                children=[View(style=Style(width="50%", height="50%"))],
            )
        ],
    ),
    "absolute-in-relative": lambda: View(
        style=Style(width=300, height=200, position="relative"),
        children=[View(style=Style(position="absolute", top=10, left=20, width=50, height=40))],
    ),
    "relative-offset": lambda: View(
        style=Style(width=300, height=100),
        children=[
            View(style=Style(width=50, height=20)),
            View(style=Style(position="relative", top=5, left=10, width=50, height=20)),
        ],
    ),
    "grid-with-flex-children": lambda: View(
        style=Style(display="grid", width=300, gridTemplateColumns="1fr 1fr", gap=10),
        children=[
            View(
                style=Style(flexDirection="column", gap=4),
                children=[View(style=Style(height=10)), View(style=Style(height=10))],
            ),
            View(
                style=Style(flexDirection="row", gap=6),
                children=[
                    View(style=Style(width=10, height=10)),
                    View(style=Style(flexGrow=1, height=10)),
                ],
            ),
        ],
    ),
    "flex-with-grid-child": lambda: View(
        style=Style(width=300, flexDirection="row", gap=8),
        children=[
            View(
                style=Style(display="grid", flexGrow=1, gridTemplateColumns="1fr 1fr", gap=4),
                children=[
                    View(style=Style(height=10)),
                    View(style=Style(height=20)),
                    View(style=Style(height=30)),
                ],
            ),
            View(style=Style(width=50, height=40)),
        ],
    ),
    "fixed-position": lambda: View(
        style=Style(width=300, height=200),
        children=[
            View(style=Style(position="fixed", top=10, left=20, width=60, height=30)),
            View(style=Style(width=40, height=20)),
        ],
    ),
    "sticky-at-top": lambda: View(
        style=Style(width=300, height=200),
        children=[
            View(style=Style(width=40, height=20)),
            View(style=Style(position="sticky", top=0, width=50, height=20)),
        ],
    ),
    "flex-wrap": lambda: View(
        style=Style(width=200, flexDirection="row", flexWrap="wrap", gap=8),
        children=[
            View(style=Style(width=90, height=30)),
            View(style=Style(width=90, height=30)),
            View(style=Style(width=90, height=30)),
            View(style=Style(width=90, height=30)),
        ],
    ),
    "align-self": lambda: View(
        style=Style(width=200, flexDirection="row", alignItems="flex-start", height=120),
        children=[
            View(style=Style(width=40, height=20)),
            View(style=Style(width=40, height=20, alignSelf="flex-end")),
            View(style=Style(width=40, height=20, alignSelf="center")),
            View(style=Style(width=40, height=20, alignSelf="stretch")),
        ],
    ),
    "flex-align-content": lambda: View(
        style=Style(
            width=200,
            height=200,
            flexDirection="row",
            flexWrap="wrap",
            alignContent="center",
            gap=8,
        ),
        children=[View(style=Style(width=90, height=30)) for _ in range(4)],
    ),
    "order": lambda: View(
        style=Style(width=200),
        children=[
            View(style=Style(height=20, order=2)),
            View(style=Style(height=30, order=1)),
            View(style=Style(height=10)),
        ],
    ),
    "aspect-ratio": lambda: View(
        style=Style(width=200, flexDirection="row"),
        children=[
            View(style=Style(width=80, aspectRatio=2)),
            View(style=Style(height=50, aspectRatio=2)),
        ],
    ),
    "min-max-clamp": lambda: View(
        style=Style(width=200, flexDirection="row"),
        children=[
            View(style=Style(width=80, minWidth=120, height=20)),
            View(style=Style(width=80, maxWidth=40, height=20)),
        ],
    ),
    "direction-rtl": lambda: View(
        children=[
            View(
                style=Style(width=200, direction="rtl"),
                children=[
                    View(style=Style(width=50, height=20)),
                    View(style=Style(width=30, height=20)),
                ],
            )
        ],
    ),
    "writing-mode-vertical": lambda: View(
        children=[
            View(
                style=Style(width=200, height=100, display="block", writingMode="vertical-rl"),
                children=[
                    View(style=Style(width=40, height=20)),
                    View(style=Style(width=30, height=20)),
                ],
            )
        ],
    ),
    "multi-column": lambda: View(
        style=Style(width=200, columnCount=2, columnWidth=0),
        children=[
            View(style=Style(height=40)),
            View(style=Style(height=40)),
            View(style=Style(height=40)),
            View(style=Style(height=40)),
        ],
    ),
    "float-clear": lambda: View(
        style=Style(display="block", width=200),
        children=[
            View(style=Style(float="left", width=50, height=40)),
            View(style=Style(height=20)),
            View(style=Style(clear="left", height=10)),
        ],
    ),
    "padding-percent": lambda: View(
        style=Style(width=200, padding="5%"),
        children=[View(style=Style(height=20))],
    ),
    "margin-percent": lambda: View(
        style=Style(width=200, flexDirection="row"),
        children=[
            View(style=Style(width=50, height=20, marginLeft="10%")),
            View(style=Style(width=50, height=20)),
        ],
    ),
    "gap-percent": lambda: View(
        style=Style(width=200, flexDirection="row", gap="5%"),
        children=[
            View(style=Style(width=40, height=20)),
            View(style=Style(width=40, height=20)),
        ],
    ),
    "visibility-hidden": lambda: View(
        style=Style(width=200),
        children=[
            View(style=Style(height=20)),
            View(style=Style(height=30, visibility="hidden")),
            View(style=Style(height=10)),
        ],
    ),
    "grid-align-content-center": lambda: View(
        style=Style(
            display="grid",
            width=200,
            height=200,
            gridTemplateColumns="90px 90px",
            alignContent="center",
            gap=6,
        ),
        children=[View(style=Style(height=30)) for _ in range(4)],
    ),
    "column-wrap": lambda: View(
        style=Style(height=100, flexDirection="column", flexWrap="wrap", gap=4),
        children=[View(style=Style(width=30, height=50)) for _ in range(4)],
    ),
    "row-column-gap": lambda: View(
        style=Style(width=200, flexDirection="row", flexWrap="wrap", rowGap=10, columnGap=2),
        children=[View(style=Style(width=90, height=20)) for _ in range(4)],
    ),
}


@e2e
@pytest.mark.parametrize("case", sorted(_GEOMETRY_CASES))
def test_layout_geometry_matches_the_browser(case: str) -> None:
    """The Ruo layout engine computes the geometry the browser actually paints.

    The web backend paints with CSS while every native backend uses Ruo's
    layout engine: if the two disagree, the same app looks different on web
    and native. Same tree, same viewport, 1 px tolerance.
    """
    from ruo.layout import Size
    from ruo.runtime import Root
    from ruo_test import HeadlessBackend

    width, height = 400, 300

    def App() -> Element:
        return _GEOMETRY_CASES[case]()

    backend = HeadlessBackend()
    container = backend.createRoot()
    Root(backend, container, size=Size(width, height)).render(el(App))

    def walk(node: Any, out: list[tuple[float, float, float, float]]) -> None:
        frame = getattr(node, "frame", None)
        if getattr(node, "kind", None) is not None and frame is not None:
            out.append((frame.x, frame.y, frame.width, frame.height))
        for child in getattr(node, "children", []):
            walk(child, out)

    engine: list[tuple[float, float, float, float]] = []
    for child in container.children:
        walk(child, engine)
    engine = engine[1:]  # the app root maps onto <body>

    url = _startServer(el(App))
    with _browser() as browser:
        page = browser.new_page(viewport={"width": width, "height": height})
        page.goto(url, wait_until="load")
        page.wait_for_function(
            "() => document.querySelector('[data-ruo-kind]') !== null", timeout=5000
        )
        painted = [tuple(rect) for rect in page.evaluate(_DOM_RECTS_JS)]

    assert len(painted) == len(engine), f"node count differs: {len(engine)} vs {len(painted)}"
    for index, (expected, actual) in enumerate(zip(engine, painted, strict=True)):
        for axis, (a, b) in enumerate(zip(expected, actual, strict=True)):
            assert abs(a - b) <= 1.0, (
                f"node {index} axis {axis}: engine {expected} vs browser {actual}"
            )


@e2e
@pytest.mark.parametrize("textWidth", [80, 120, 200, 300])
def test_text_metrics_match_the_browser(textWidth: int) -> None:
    """The web backend measures text with the font the browser shapes.

    ``ruo_web.metrics`` reads the advance widths (and GPOS kerning) of the
    served font: the wrapped height must be the one the browser paints at
    every width, or a text block sizes differently on web and native.
    """
    from ruo_web import WebBackend

    from ruo.layout import Size
    from ruo.runtime import Root

    def App() -> Element:
        return View(
            style=Style(width=textWidth),
            children=[
                Text(children=["the quick brown fox jumps over the lazy dog again and again"])
            ],
        )

    backend = WebBackend()
    container = backend.createInstance("Root", {})
    Root(backend, container, size=Size(400, 300)).render(el(App))

    def findText(node: Any) -> Any:
        if getattr(node, "kind", "") == "Text":
            return node
        for child in getattr(node, "children", []):
            found = findText(child)
            if found is not None:
                return found
        return None

    textNode = findText(container)
    assert textNode is not None and textNode.frame is not None
    engineHeight = textNode.frame.height

    url = _startServer(el(App))
    with _browser() as browser:
        page = browser.new_page(viewport={"width": 400, "height": 300})
        page.goto(url, wait_until="load")
        page.wait_for_function(
            "() => document.querySelector('[data-ruo-kind]') !== null", timeout=5000
        )
        # The text is measured with the served webfont: wait until it is ready,
        # or the browser measures with its fallback font.
        page.evaluate("() => document.fonts.ready")
        browserHeight = page.evaluate(
            "() => document.querySelector('[data-ruo-kind=text]').getBoundingClientRect().height"
        )

    assert abs(engineHeight - browserHeight) <= 2.0, (
        f"text height: engine {engineHeight} vs browser {browserHeight}"
    )


# -- style conformance --------------------------------------------------------

#: (browser property, Ruo style kwargs, the value the browser must compute).
_STYLE_CASES: list[tuple[str, dict[str, Any], str]] = [
    ("background-color", {"backgroundColor": "#FF0000"}, "rgb(255, 0, 0)"),
    ("border-top-color", {"borderWidth": 2, "borderColor": "#00FF00"}, "rgb(0, 255, 0)"),
    ("border-top-width", {"borderWidth": 2}, "2px"),
    ("border-top-left-radius", {"borderRadius": 8}, "8px"),
    ("box-shadow", {"boxShadow": "0 2px 4px #00000033"}, "rgba(0, 0, 0, 0.2) 0px 2px 4px 0px"),
    ("transform", {"transform": "translate(10px, 5px)"}, "matrix(1, 0, 0, 1, 10, 5)"),
    ("opacity", {"opacity": 0.5}, "0.5"),
    ("clip-path", {"clipPath": "inset(10px)"}, "inset(10px)"),
    ("animation-name", {"animationName": "spin", "animationDuration": "1s"}, "spin"),
    ("transition-duration", {"transitionDuration": "0.3s"}, "0.3s"),
    ("z-index", {"zIndex": 3}, "3"),
    (
        "background-image",
        {"backgroundImage": "linear-gradient(#FF0000, #0000FF)"},
        "linear-gradient(rgb(255, 0, 0), rgb(0, 0, 255))",
    ),
    ("filter", {"filter": "blur(2px)"}, "blur(2px)"),
    # Per-side border overrides.
    (
        "border-top-color",
        {"borderWidth": 1, "borderColor": "#000000", "borderTopColor": "#FF0000"},
        "rgb(255, 0, 0)",
    ),
    (
        "border-left-color",
        {"borderWidth": 1, "borderColor": "#000000", "borderTopColor": "#FF0000"},
        "rgb(0, 0, 0)",
    ),
    # Text decoration.
    (
        "text-decoration-line",
        {"textDecorationLine": "underline", "textDecorationColor": "#FF0000"},
        "underline",
    ),
    (
        "text-decoration-color",
        {"textDecorationLine": "underline", "textDecorationColor": "#FF0000"},
        "rgb(255, 0, 0)",
    ),
    # Outline.
    ("outline-width", {"outlineWidth": 2, "outlineStyle": "solid"}, "2px"),
    ("outline-color", {"outlineWidth": 2, "outlineColor": "#00FF00"}, "rgb(0, 255, 0)"),
    # Several gradients in one background-image.
    (
        "background-image",
        {
            "backgroundImage": (
                "linear-gradient(#FF0000, #0000FF), radial-gradient(#00FF00, #000000)"
            )
        },
        "linear-gradient(rgb(255, 0, 0), rgb(0, 0, 255)), "
        "radial-gradient(rgb(0, 255, 0), rgb(0, 0, 0))",
    ),
    ("text-shadow", {"textShadow": "1px 1px 2px #000000"}, "rgb(0, 0, 0) 1px 1px 2px"),
    ("background-size", {"backgroundSize": "cover"}, "cover"),
    (
        "border-image-source",
        {"borderImage": "linear-gradient(#FF0000, #0000FF) 30"},
        "linear-gradient(rgb(255, 0, 0), rgb(0, 0, 255))",
    ),
    ("border-image-slice", {"borderImage": "linear-gradient(#FF0000, #0000FF) 30"}, "30"),
    ("outline-offset", {"outlineWidth": 2, "outlineStyle": "solid", "outlineOffset": 3}, "3px"),
    ("cursor", {"cursor": "pointer"}, "pointer"),
    ("pointer-events", {"pointerEvents": "none"}, "none"),
    ("user-select", {"userSelect": "none"}, "none"),
    ("visibility", {"visibility": "hidden"}, "hidden"),
    ("text-overflow", {"textOverflow": "ellipsis"}, "ellipsis"),
    ("object-fit", {"objectFit": "cover"}, "cover"),
    ("object-position", {"objectPosition": "top left"}, "0% 0%"),
    ("-webkit-line-clamp", {"lineClamp": 3}, "3"),
]

_COLOR_RE = re.compile(r"rgba?\(([^)]+)\)")
_HEX_COLOR_RE = re.compile(r"#(?:[0-9a-fA-F]{8}|[0-9a-fA-F]{6}|[0-9a-fA-F]{3,4})\b")
_ANY_COLOR_RE = re.compile(r"rgba?\([^)]+\)|#(?:[0-9a-fA-F]{8}|[0-9a-fA-F]{6}|[0-9a-fA-F]{3,4})\b")


def _normalizeColor(value: str) -> tuple[float, ...]:
    match = _COLOR_RE.search(value)
    if match is not None:
        parts = [part.strip() for part in match.group(1).split(",")]
        numbers = [float(part) for part in parts]
        while len(numbers) < 4:
            numbers.append(1.0)
        return tuple(round(number, 2) for number in numbers)
    hexMatch = _HEX_COLOR_RE.search(value)
    assert hexMatch is not None, f"not a color: {value!r}"
    digits = hexMatch.group(0)[1:]
    if len(digits) in (3, 4):
        digits = "".join(char * 2 for char in digits)
    red, green, blue = (int(digits[index : index + 2], 16) for index in (0, 2, 4))
    alpha = int(digits[6:8], 16) / 255 if len(digits) == 8 else 1.0
    return (float(red), float(green), float(blue), round(alpha, 2))


#: Properties whose computed value is compared as a normalized string.
_STRING_PROPS = frozenset(
    {
        "animation-name",
        "background-size",
        "clip-path",
        "cursor",
        "filter",
        "object-fit",
        "object-position",
        "outline-style",
        "pointer-events",
        "text-decoration-line",
        "text-decoration-style",
        "text-overflow",
        "user-select",
        "visibility",
    }
)


def _normalize(prop: str, value: str) -> Any:
    """Comparable form: colors as rgba, lengths as floats, matrices as tuples."""
    value = value.strip()
    if prop in _STRING_PROPS:
        return " ".join(value.split())
    if prop == "filter":
        return " ".join(value.split())
    if prop == "background-image":
        colors = tuple(_normalizeColor(match.group(0)) for match in _ANY_COLOR_RE.finditer(value))
        return (value.split("(")[0], colors)
    if prop.endswith("duration"):
        return float(value.rstrip("s"))
    if prop.endswith("color") or prop.endswith("shadow"):
        if prop in ("box-shadow", "text-shadow"):
            color = _normalizeColor(value)
            lengths = [float(part.rstrip("px")) for part in re.findall(r"-?[\d.]+px", value)]
            return (color, tuple(lengths))
        return _normalizeColor(value)
    if prop == "border-image-source":
        colors = tuple(_normalizeColor(match.group(0)) for match in _ANY_COLOR_RE.finditer(value))
        return (value.split("(")[0], colors)
    if prop == "transform":
        numbers = re.findall(r"-?[\d.]+", value)
        return tuple(float(number) for number in numbers)
    if prop == "opacity":
        return float(value)
    return float(value.rstrip("px"))


@e2e
@pytest.mark.parametrize("prop,style,expected", _STYLE_CASES, ids=[c[0] for c in _STYLE_CASES])
def test_style_property_matches_the_browser(
    prop: str, style: dict[str, Any], expected: str
) -> None:
    """A Ruo style property paints as the same computed CSS value in the browser."""

    def App() -> Element:
        return View(children=[View(style=Style(width=100, height=60, **style))])

    url = _startServer(el(App))
    with _browser() as browser:
        page = browser.new_page(viewport={"width": 400, "height": 300})
        page.goto(url, wait_until="load")
        page.wait_for_function(
            "() => document.querySelector('[data-ruo-kind]') !== null", timeout=5000
        )
        computed = page.evaluate(
            """(prop) => {
                const el = document.querySelectorAll('[data-ruo-kind]')[0];
                return getComputedStyle(el).getPropertyValue(prop);
            }""",
            prop,
        )

    assert _normalize(prop, computed) == _normalize(prop, expected), (
        f"{prop}: browser computed {computed!r}, expected {expected!r}"
    )


@e2e
def test_transform_is_visual_only() -> None:
    """A transform shifts the painted rect but never the layout, on both sides.

    The engine keeps the frame at the layout position (CSS semantics); the
    browser's bounding rect is shifted by exactly the transform, and the
    sibling does not move.
    """
    from ruo.layout import Size
    from ruo.runtime import Root
    from ruo_test import HeadlessBackend

    def App(transformed: bool) -> Element:
        return View(
            style=Style(width=300, height=100),
            children=[
                View(
                    style=Style(
                        width=50,
                        height=30,
                        transform="translate(20px, 10px)" if transformed else None,
                    )
                ),
                View(style=Style(width=40, height=20)),
            ],
        )

    def frames(transformed: bool) -> list[tuple[float, float, float, float]]:
        backend = HeadlessBackend()
        container = backend.createRoot()
        Root(backend, container, size=Size(400, 300)).render(el(App, transformed=transformed))
        out: list[tuple[float, float, float, float]] = []

        def walk(node: Any) -> None:
            frame = getattr(node, "frame", None)
            if getattr(node, "kind", None) is not None and frame is not None:
                out.append((frame.x, frame.y, frame.width, frame.height))
            for child in getattr(node, "children", []):
                walk(child)

        for child in container.children:
            walk(child)
        return out[1:]

    assert frames(True) == frames(False), "the engine let transform change the layout"

    def browserRects(transformed: bool) -> list[tuple[float, ...]]:
        url = _startServer(el(App, transformed=transformed))
        with _browser() as browser:
            page = browser.new_page(viewport={"width": 400, "height": 300})
            page.goto(url, wait_until="load")
            page.wait_for_function(
                "() => document.querySelector('[data-ruo-kind]') !== null", timeout=5000
            )
            return [tuple(rect) for rect in page.evaluate(_DOM_RECTS_JS)]

    plain = browserRects(False)
    shifted = browserRects(True)
    # The transformed node paints 20px/10px further; the sibling does not move.
    assert shifted[0][0] - plain[0][0] == pytest.approx(20, abs=0.5)
    assert shifted[0][1] - plain[0][1] == pytest.approx(10, abs=0.5)
    assert shifted[0][2:] == plain[0][2:]
    assert shifted[1] == plain[1]


@e2e
def test_browser_reports_its_environment_to_the_server() -> None:
    """The DOM client sends its media environment and viewport over SSE.

    The server adopts what the browser observes (color scheme, viewport), so
    @media rules resolve the same on both sides. Verified on the live WebApp
    instance the page connected to.
    """
    from http.server import ThreadingHTTPServer

    from ruo_web import server as web_server

    def App() -> Element:
        return View(children=[Text(children=["env"])])

    webApp = web_server.WebApp(el(App))
    webApp.render()

    httpd = ThreadingHTTPServer(("127.0.0.1", 0), web_server._makeHandler(webApp, None))
    port = httpd.server_address[1]
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    url = f"http://127.0.0.1:{port}/"
    try:
        with _browser() as browser:
            page = browser.new_page(viewport={"width": 400, "height": 300})
            page.emulate_media(color_scheme="dark", reduced_motion="reduce")
            page.goto(url, wait_until="load")
            deadline = time.monotonic() + 5
            while not webApp.subscribers:
                if time.monotonic() > deadline:
                    raise TimeoutError("the page never connected over SSE")
                time.sleep(0.01)

            environment = webApp.root.environment
            assert environment.colorScheme == "dark"
            assert environment.reducedMotion is True
            assert (webApp.root.size.width, webApp.root.size.height) == (400, 300)
    finally:
        httpd.shutdown()
        httpd.server_close()
        thread.join(timeout=5)


@e2e
def test_pseudo_elements_match_the_browser() -> None:
    """A ::before rule generates the same content in the engine and the browser.

    The runtime creates a real Text child for a generated pseudo-element; the
    browser paints a ::before pseudo. Both must carry the same content, or a
    design relying on ::before lays out differently on web and native.
    """
    from ruo_web import WebNode
    from ruo_web.server import WebApp

    from ruo.css import stylesheetFromCss

    css = '.card::before { content: "PS"; }'
    sheet = stylesheetFromCss(css)

    def App() -> Element:
        return View(children=[View(className="card", style=Style(width=80, height=40))])

    webApp = WebApp(el(App), sheet, (400, 300))
    webApp.render()

    def texts(node: Any) -> list[str]:
        found: list[str] = []
        if isinstance(node, str):
            return [node]
        text = getattr(node, "text", None)
        if isinstance(text, str) and text:
            found.append(text)
        for child in getattr(node, "children", []):
            found.extend(texts(child))
        return found

    root = webApp.container.children[0]
    assert isinstance(root, WebNode)
    engineTexts = texts(root.children[0])
    assert "PS" in engineTexts, f"no generated pseudo content: {engineTexts}"

    url = _startServer(el(App), styles=sheet)
    with _browser() as browser:
        page = browser.new_page(viewport={"width": 400, "height": 300})
        page.goto(url, wait_until="load")
        page.wait_for_function(
            "() => document.querySelector('[data-ruo-kind]') !== null", timeout=5000
        )
        page.add_style_tag(content=css)
        content = page.evaluate(
            "() => getComputedStyle(document.querySelectorAll('[data-ruo-kind]')[0],"
            " '::before').content"
        )

    assert content == '"PS"', f"browser ::before content: {content!r}"


@e2e
def test_content_size_matches_the_browser_scroll_extent() -> None:
    """The engine's content size equals the browser's scrollable extent.

    ``Root.contentSize`` drives scrolling and scrollbars on native backends;
    the browser computes it from the painted boxes. A mismatch means a native
    app scrolls differently from the same app on the web.
    """
    from ruo_web.server import WebApp

    def App() -> Element:
        return View(
            style=Style(width=300),
            children=[View(style=Style(height=500))],
        )

    webApp = WebApp(el(App))
    webApp.render()
    # The live page reports its viewport over SSE: adopt it here too.
    webApp.adoptBrowserEnvironment({"w": ["400"], "h": ["300"]})
    engineHeight = webApp.root.contentSize.height

    url = _startServer(el(App))
    with _browser() as browser:
        page = browser.new_page(viewport={"width": 400, "height": 300})
        page.goto(url, wait_until="load")
        page.wait_for_function(
            "() => document.querySelector('[data-ruo-kind]') !== null", timeout=5000
        )
        browserHeight = page.evaluate("() => document.scrollingElement.scrollHeight")

    assert engineHeight == pytest.approx(browserHeight, abs=2), (
        f"content height: engine {engineHeight} vs browser {browserHeight}"
    )


@e2e
def test_overflow_hidden_still_reports_the_content_extent() -> None:
    """An overflow:hidden box keeps its full content extent, like the browser.

    Clipping is visual: the content is still there for scrolling and hit
    testing, so the engine's content size must equal the browser's
    ``scrollHeight`` even when the box hides the overflow.
    """
    from ruo_web.server import WebApp

    def App() -> Element:
        return View(
            style=Style(width=300, height=200, overflow="hidden"),
            children=[View(style=Style(height=500, flexShrink=0))],
        )

    webApp = WebApp(el(App))
    webApp.render()
    webApp.adoptBrowserEnvironment({"w": ["400"], "h": ["300"]})
    engineHeight = webApp.root.contentSize.height

    url = _startServer(el(App))
    with _browser() as browser:
        page = browser.new_page(viewport={"width": 400, "height": 300})
        page.goto(url, wait_until="load")
        page.wait_for_function(
            "() => document.querySelector('[data-ruo-kind]') !== null", timeout=5000
        )
        browserHeight = page.evaluate(
            "() => document.querySelectorAll('[data-ruo-kind]')[0].scrollHeight"
        )

    assert engineHeight == pytest.approx(browserHeight, abs=2), (
        f"content extent: engine {engineHeight} vs browser {browserHeight}"
    )


@e2e
def test_z_index_decides_the_paint_order_not_the_document_order() -> None:
    """The stacking order the browser applies is the one Ruo declares.

    Two overlapping absolute boxes: the z-index 2 one is painted on top even
    though it comes first in the document, so a design that relies on
    z-index behaves the same on web and native (where the engine sorts by
    z-index too).
    """

    def App() -> Element:
        return View(
            style=Style(width=300, height=200, position="relative"),
            children=[
                View(
                    style=Style(
                        position="absolute",
                        top=0,
                        left=0,
                        width=100,
                        height=100,
                        zIndex=2,
                        backgroundColor="#FF0000",
                    )
                ),
                View(
                    style=Style(
                        position="absolute",
                        top=0,
                        left=0,
                        width=100,
                        height=100,
                        zIndex=1,
                        backgroundColor="#0000FF",
                    )
                ),
            ],
        )

    url = _startServer(el(App))
    with _browser() as browser:
        page = browser.new_page(viewport={"width": 400, "height": 300})
        page.goto(url, wait_until="load")
        page.wait_for_function(
            "() => document.querySelector('[data-ruo-kind]') !== null", timeout=5000
        )
        topmost = page.evaluate(
            """() => {
                const el = document.elementFromPoint(50, 50);
                return getComputedStyle(el).backgroundColor;
            }"""
        )

    # z-index 2 (red) wins over z-index 1 (blue), whatever the DOM order.
    assert topmost == "rgb(255, 0, 0)", f"topmost at the overlap: {topmost}"


@e2e
def test_cascade_specificity_matches_the_browser() -> None:
    """The most specific rule wins, like the browser's cascade.

    Specificity is compared on classes: a type selector (``View.card``) is a
    Ruo extension the browser can never match (the DOM element is a div, not
    a View - React Native has no type selectors either), so portable styles
    use classes.
    """
    from ruo_web import WebNode
    from ruo_web.server import WebApp

    from ruo.css import stylesheetFromCss

    css = ".card { width: 50px; } .card.primary { width: 120px; }"
    sheet = stylesheetFromCss(css)

    def App() -> Element:
        return View(children=[View(className="card primary", style=Style(height=40))])

    webApp = WebApp(el(App), sheet, (400, 300))
    webApp.render()
    root = webApp.container.children[0]
    assert isinstance(root, WebNode)
    card = root.children[0]
    assert isinstance(card, WebNode)
    engineWidth = card.props["style"].width

    url = _startServer(el(App), styles=sheet)
    with _browser() as browser:
        page = browser.new_page(viewport={"width": 400, "height": 300})
        page.goto(url, wait_until="load")
        page.wait_for_function(
            "() => document.querySelector('[data-ruo-kind]') !== null", timeout=5000
        )
        page.add_style_tag(content=css)
        browserWidth = page.evaluate(
            "() => getComputedStyle(document.querySelectorAll('[data-ruo-kind]')[0]).width"
        )

    assert engineWidth == "120px", f"engine resolved {engineWidth!r}"
    assert browserWidth == "120px", f"browser resolved {browserWidth!r}"


@e2e
def test_line_clamp_limits_the_painted_height() -> None:
    """A clamped text block is exactly as tall as the browser's clamped box.

    The engine must size the box from the visible lines (lineClamp), not from
    the full text, or a clamped card is taller on native than on the web.
    """
    from ruo_web import WebBackend

    from ruo.layout import Size
    from ruo.runtime import Root

    longText = "the quick brown fox jumps over the lazy dog again and again and again"

    def App() -> Element:
        return View(
            style=Style(width=100),
            children=[Text(style=Style(lineClamp=2), children=[longText])],
        )

    backend = WebBackend()
    container = backend.createInstance("Root", {})
    Root(backend, container, size=Size(400, 300)).render(el(App))

    def findText(node: Any) -> Any:
        if getattr(node, "kind", "") == "Text":
            return node
        for child in getattr(node, "children", []):
            found = findText(child)
            if found is not None:
                return found
        return None

    textNode = findText(container)
    assert textNode is not None and textNode.frame is not None
    engineHeight = textNode.frame.height

    url = _startServer(el(App))
    with _browser() as browser:
        page = browser.new_page(viewport={"width": 400, "height": 300})
        page.goto(url, wait_until="load")
        page.wait_for_function(
            "() => document.querySelector('[data-ruo-kind]') !== null", timeout=5000
        )
        page.evaluate("() => document.fonts.ready")
        browserHeight = page.evaluate(
            "() => document.querySelector('[data-ruo-kind=text]').getBoundingClientRect().height"
        )

    assert abs(engineHeight - browserHeight) <= 2.0, (
        f"clamped height: engine {engineHeight} vs browser {browserHeight}"
    )
