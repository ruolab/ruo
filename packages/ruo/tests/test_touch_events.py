"""Touch events through the runtime and the headless backend."""

from __future__ import annotations

from ruo import Root, View
from ruo.events import TouchEvent, TouchPoint
from ruo_test import HeadlessBackend, Node


def makeRoot() -> tuple[Root, HeadlessBackend, Node]:
    backend = HeadlessBackend()
    container = backend.createRoot()
    return Root(backend, container), backend, container


def child(node: Node, index: int = 0) -> Node:
    found = node.children[index]
    assert isinstance(found, Node)
    return found


def test_touch_points_and_changed_touches() -> None:
    root, backend, container = makeRoot()
    seen: list[tuple[str, int, int, int]] = []
    root.render(
        View(
            onTouchStart=lambda event: seen.append(
                ("start", len(event.touches), len(event.changed_touches), len(event.target_touches))
            ),
            onTouchMove=lambda event: seen.append(
                ("move", len(event.touches), len(event.changed_touches), len(event.target_touches))
            ),
            onTouchEnd=lambda event: seen.append(
                ("end", len(event.touches), len(event.changed_touches), len(event.target_touches))
            ),
            onTouchCancel=lambda event: seen.append(
                (
                    "cancel",
                    len(event.touches),
                    len(event.changed_touches),
                    len(event.target_touches),
                )
            ),
        )
    )
    node = child(container)
    first = TouchPoint(identifier=1, x=4, y=8, force=0.7)
    second = TouchPoint(identifier=2, x=10, y=12)

    backend.touch(node, "touchstart", touches=(first, second), changedTouches=(first,))
    backend.touch(node, "touchmove", touches=(first,), changedTouches=(first,))
    backend.touch(node, "touchend", changedTouches=(first,))
    backend.touch(node, "touchcancel", touches=())

    assert seen == [
        ("start", 2, 1, 0),
        ("move", 1, 1, 0),
        ("end", 0, 1, 0),
        ("cancel", 0, 0, 0),
    ]
    assert first.force == 0.7


def test_touch_event_defaults_and_payload() -> None:
    point = TouchPoint(identifier=3, x=1, y=2)
    event = TouchEvent("touchmove", touches=(point,), changed_touches=(point,))

    assert event.touches[0].identifier == 3
    assert event.bubbles is True
    assert TouchEvent("touchcancel").cancelable is False
