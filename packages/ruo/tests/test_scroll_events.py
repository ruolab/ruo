"""Scroll events through the runtime and the headless backend."""

from __future__ import annotations

from ruo import Root, View
from ruo.events import ScrollEvent
from ruo_test import HeadlessBackend, Node


def makeRoot() -> tuple[Root, HeadlessBackend, Node]:
    backend = HeadlessBackend()
    container = backend.createRoot()
    return Root(backend, container), backend, container


def child(node: Node, index: int = 0) -> Node:
    found = node.children[index]
    assert isinstance(found, Node)
    return found


def test_scroll_payload_carries_offsets() -> None:
    root, backend, container = makeRoot()
    seen: list[tuple[float, float]] = []
    root.render(
        View(
            onScroll=lambda event: seen.append((event.scroll_x, event.scroll_y)),
            onScrollEnd=lambda event: seen.append((event.scroll_x, event.scroll_y)),
        )
    )
    node = child(container)

    backend.scroll(node, x=10, y=20)
    backend.scroll(node, x=10, y=20, eventType="scrollend")

    assert seen == [(10, 20), (10, 20)]


def test_scroll_does_not_bubble_but_capture_listeners_see_it() -> None:
    root, backend, container = makeRoot()
    calls: list[str] = []
    root.render(
        View(
            onScrollCapture=lambda event: calls.append("capture"),
            children=[View(onScroll=lambda event: calls.append("target"))],
        )
    )
    outer = child(container)
    inner = child(outer)

    backend.scroll(inner, x=1, y=2)

    assert calls == ["capture", "target"]
    assert ScrollEvent("scroll").bubbles is False
    assert ScrollEvent("scroll").cancelable is False
