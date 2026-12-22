"""Real GTK widget tests for the GSK event wiring.

They need an actual display and are skipped otherwise; on this machine run
them with ``GDK_BACKEND=x11 DISPLAY=:0``.
"""

from __future__ import annotations

import os
from typing import Any

import pytest

if os.environ.get("DISPLAY") and not os.environ.get("GDK_BACKEND"):
    # Prefer X11 when an X server is the only display available.
    os.environ["GDK_BACKEND"] = "x11"

pytestmark = pytest.mark.skipif(
    not (os.environ.get("DISPLAY") or os.environ.get("WAYLAND_DISPLAY")),
    reason="needs a real display",
)


@pytest.fixture(scope="module")
def gtk() -> Any:
    gi = pytest.importorskip("gi")
    gi.require_version("Gtk", "4.0")
    from gi.repository import Gtk

    try:
        Gtk.init()
    except Exception as error:  # pragma: no cover - depends on the machine
        pytest.skip(f"GTK cannot open a display: {error}")
    return Gtk


def spin(rounds: int = 100) -> None:
    """Drain the default main context so GTK allocates and paints."""
    from gi.repository import GLib

    context = GLib.MainContext.default()
    for _ in range(rounds):
        while context.iteration(False):
            pass


def test_real_view_realizes_in_a_window(gtk: Any) -> None:
    from ruo_skia.gsk import _make_view_class

    view = _make_view_class()()
    window = gtk.Window()
    window.set_default_size(200, 150)
    window.set_child(view)
    window.present()
    try:
        spin()
        assert view.get_realized()
        assert view.get_mapped()
    finally:
        window.destroy()


def test_real_ime_context_commit(gtk: Any) -> None:
    from ruo_skia.gsk import _Ime, _make_view_class

    view = _make_view_class()()
    commits: list[str] = []
    ime = _Ime(view, commits.append, lambda _text: None)

    ime.commit("é")

    assert commits == ["é"]


def test_ime_commit_reaches_runtime_listeners(gtk: Any) -> None:
    from ruo import Root, View
    from ruo.events import CompositionEvent, InputEvent
    from ruo_skia import SkiaBackend
    from ruo_skia.gsk import _Ime, _imeEvents, _make_view_class

    backend = SkiaBackend()
    container = backend.createInstance("View", {})
    root = Root(backend, container)
    seen: list[tuple[str, str]] = []
    root.render(
        View(
            onInput=lambda event: seen.append((event.type, event.data or "")),
            onCompositionStart=lambda event: seen.append((event.type, event.data or "")),
            onCompositionUpdate=lambda event: seen.append((event.type, event.data or "")),
            onCompositionEnd=lambda event: seen.append((event.type, event.data)),
        )
    )
    node = container.children[0]
    state = {"composing": False}

    def applyIme(kind: str, text: str) -> None:
        composing, events = _imeEvents(kind, text, state["composing"])
        state["composing"] = composing
        for eventType, data in events:
            event = (
                InputEvent(eventType, data=data)
                if eventType == "input"
                else CompositionEvent(eventType, data=data)
            )
            root.dispatch(event, [str(id(node)), str(id(container))])

    view = _make_view_class()()
    ime = _Ime(
        view,
        lambda text: applyIme("commit", text),
        lambda text: applyIme("preedit", text),
    )

    ime.preedit("に")
    ime.commit("日本")

    # The real Gtk.IMContextSimple emitted the signals; the runtime delivered
    # the DOM events to the mounted View, in DOM order.
    assert seen == [
        ("compositionstart", ""),
        ("compositionupdate", "に"),
        ("compositionend", "日本"),
        ("input", "日本"),
    ]


def test_real_gesture_zoom_and_rotate_signals(gtk: Any) -> None:
    from ruo_skia.gsk import _make_view_class

    view = _make_view_class()()
    seen: list[tuple[str, float]] = []
    zoom = gtk.GestureZoom()
    zoom.connect("scale-changed", lambda _gesture, scale: seen.append(("pinch", scale)))
    view.add_controller(zoom)
    rotate = gtk.GestureRotate()
    rotate.connect(
        "angle-changed",
        lambda _gesture, angle, _delta: seen.append(("rotate", angle)),
    )
    view.add_controller(rotate)

    zoom.emit("scale-changed", 1.5)
    rotate.emit("angle-changed", 1.0, 0.25)

    assert seen == [("pinch", 1.5), ("rotate", 1.0)]


def test_gdk_axes_exposed_for_touch(gtk: Any) -> None:
    from gi.repository import Gdk

    assert hasattr(Gdk.AxisUse, "PRESSURE")
    assert hasattr(Gdk.AxisUse, "ROTATION")
    # GDK has no contact-radius axis, so radiusX/radiusY stay 0.
    assert not hasattr(Gdk.AxisUse, "RADIUS")
