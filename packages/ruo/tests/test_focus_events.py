"""Focus family events through the runtime and the headless backend."""

from __future__ import annotations

from ruo import Root, View
from ruo.events import FocusEvent
from ruo_test import HeadlessBackend, Node


def makeRoot() -> tuple[Root, HeadlessBackend, Node]:
    backend = HeadlessBackend()
    container = backend.createRoot()
    return Root(backend, container), backend, container


def child(node: Node, index: int = 0) -> Node:
    found = node.children[index]
    assert isinstance(found, Node)
    return found


def test_focus_family_carries_related_target() -> None:
    root, backend, container = makeRoot()
    seen: list[tuple[str, str | None]] = []
    root.render(
        View(
            onFocusEvent=lambda event: seen.append((event.type, event.related_target)),
            onBlur=lambda event: seen.append((event.type, event.related_target)),
            onFocusIn=lambda event: seen.append((event.type, event.related_target)),
            onFocusOut=lambda event: seen.append((event.type, event.related_target)),
        )
    )
    node = child(container)

    backend.focus(node, "focus", related="previous")
    backend.focus(node, "focusin", related="previous")
    backend.focus(node, "blur", related="next")
    backend.focus(node, "focusout", related="next")

    assert seen == [
        ("focus", "previous"),
        ("focusin", "previous"),
        ("blur", "next"),
        ("focusout", "next"),
    ]


def test_focus_does_not_bubble_but_capture_listeners_see_it() -> None:
    root, backend, container = makeRoot()
    calls: list[str] = []
    root.render(
        View(
            onFocusEventCapture=lambda event: calls.append("capture"),
            children=[
                View(
                    onFocusEvent=lambda event: calls.append("target"),
                    onBlur=lambda event: calls.append("blur"),
                )
            ],
        )
    )
    outer = child(container)
    inner = child(outer)

    backend.focus(inner, "focus")
    backend.focus(inner, "blur")

    # focus does not bubble, so the parent target listener never runs; the
    # capture listener does. blur is only on the target.
    assert calls == ["capture", "target", "blur"]


def test_capture_listener_on_the_target_runs_before_its_focus_listener() -> None:
    root, backend, container = makeRoot()
    calls: list[str] = []
    root.render(
        View(
            onFocusEventCapture=lambda event: calls.append("capture"),
            onFocusEvent=lambda event: calls.append("target"),
        )
    )
    node = child(container)

    backend.focus(node, "focus")

    assert calls == ["capture", "target"]


def test_focus_event_defaults_match_the_dom() -> None:
    focus = FocusEvent("focus")
    focusin = FocusEvent("focusin")

    assert (focus.bubbles, focus.cancelable) == (False, False)
    assert (focusin.bubbles, focusin.cancelable) == (True, False)
