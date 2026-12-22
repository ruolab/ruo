"""The toolkit-free half of the UIKit host: paint, tap, scroll, reload."""

from __future__ import annotations

from typing import Any

import pytest

from ruo import Element, Style, Text, View, useState
from ruo.element import el
from ruo.layout import Size

pytest.importorskip("cairo")

from ruo_skia.uikit import Session


def _counter(log: list[str]) -> Element:
    def Counter() -> Element:
        count, setCount = useState(0)
        return View(
            style=Style(width=200, height=80, backgroundColor="#2244cc"),
            onPress=lambda: setCount(count + 1),
            onPointerDown=lambda event: log.append(event.pointer_type),
            children=[Text(style=Style(color="#ffffff"), children=[f"count {count}"])],
        )

    return el(Counter)


_PHONE = Size(390, 844)


def _session(build: Any, size: Size = _PHONE, **kwargs: Any) -> tuple[Session, list[int]]:
    requests: list[int] = []
    session = Session(build, size, requestFrame=lambda: requests.append(1), **kwargs)
    return session, requests


def test_first_frame_paints_at_scale_then_idles() -> None:
    session, _ = _session(lambda: View(style=Style(backgroundColor="#ff0000")), scale=2.0)
    result = session.frame()
    assert result is not None
    pixels, width, height = result
    assert (width, height) == (780, 1688)
    assert len(pixels) == width * height * 4
    # BGRA premultiplied: pure red is (0, 0, 255, 255).
    assert tuple(pixels[:4]) == (0, 0, 255, 255)
    assert session.frame() is None


def test_frame_requests_coalesce_until_painted() -> None:
    session, requests = _session(lambda: View())
    session.frame()
    requests.clear()
    session.requestFrame()
    session.requestFrame()
    assert requests == [1]
    session.frame()
    session.requestFrame()
    assert requests == [1, 1]


def test_tap_runs_pointer_listeners_and_on_press_then_repaints() -> None:
    log: list[str] = []
    session, requests = _session(lambda: _counter(log))
    before = session.frame()
    requests.clear()
    session.tap(20, 20)
    assert log == ["touch"]
    assert requests
    after = session.frame()
    assert before is not None and after is not None and before[0] != after[0]
    texts = [node.text for node in _walk(session.node) if node.text]
    assert "count 1" in texts


def test_tap_outside_does_nothing() -> None:
    log: list[str] = []
    session, _ = _session(lambda: _counter(log))
    session.frame()
    session.tap(300, 600)
    assert log == []
    assert "count 0" in [node.text for node in _walk(session.node) if node.text]


def test_scroll_is_clamped_to_the_content() -> None:
    session, _ = _session(
        lambda: View(children=[View(style=Style(height=2000, flexShrink=0))]),
        size=Size(390, 844),
    )
    session.frame()
    assert session.contentSize.height == 2000
    session.setScroll(0, 5000)
    assert session.scrollY == 2000 - 844
    session.setScroll(0, -10)
    assert session.scrollY == 0


def test_tap_hits_scrolled_content() -> None:
    log: list[str] = []

    def build() -> Element:
        return View(
            children=[
                View(style=Style(height=1000, flexShrink=0)),
                View(style=Style(height=100, flexShrink=0), onPress=lambda: log.append("below")),
            ]
        )

    session, _ = _session(build, size=Size(390, 844))
    session.frame()
    session.tap(10, 900 - 844 + 950 - 900)  # off screen before scrolling
    assert log == []
    session.setScroll(0, 300)
    session.tap(10, 1050 - 300)
    assert log == ["below"]


def test_safe_area_values_reach_env() -> None:
    session, requests = _session(
        lambda: View(style=Style(width="env(safe-area-inset-left, 10px)", height=10))
    )
    session.frame()
    app = _walk(session.node)[1]
    assert app.frame.width == 10.0
    requests.clear()
    session.setSafeArea(top=0, right=44, bottom=21, left=44)
    assert requests
    session.frame()
    assert app.frame.width == 44.0


def test_resize_relays_out_and_reload_rerenders() -> None:
    label = ["one"]
    session, _ = _session(lambda: View(children=[Text(children=[label[0]])]))
    session.frame()
    session.resize(Size(320, 480), scale=1.0)
    result = session.frame()
    assert result is not None and result[1:] == (320, 480)
    label[0] = "two"
    session.reload()
    session.frame()
    assert "two" in [node.text for node in _walk(session.node) if node.text]


def _walk(node: Any) -> list[Any]:
    found = [node]
    for child in node.children:
        found.extend(_walk(child))
    return found
