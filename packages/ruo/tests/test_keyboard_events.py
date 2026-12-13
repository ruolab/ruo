"""Keyboard events through the runtime and the headless backend."""

from __future__ import annotations

from ruo import Root, View
from ruo.events import KeyboardEvent
from ruo_test import HeadlessBackend, Node


def makeRoot() -> tuple[Root, HeadlessBackend, Node]:
    backend = HeadlessBackend()
    container = backend.createRoot()
    return Root(backend, container), backend, container


def child(node: Node, index: int = 0) -> Node:
    found = node.children[index]
    assert isinstance(found, Node)
    return found


def test_keydown_and_keyup_carry_key_code_repeat_and_modifiers() -> None:
    root, backend, container = makeRoot()
    seen: list[tuple[str, str, str, bool, list[str]]] = []
    root.render(
        View(
            onKeyDown=lambda event: seen.append(
                (event.type, event.key, event.code, event.repeat, sorted(event.modifiers))
            ),
            onKeyUp=lambda event: seen.append(
                (event.type, event.key, event.code, event.repeat, sorted(event.modifiers))
            ),
        )
    )
    node = child(container)

    backend.key(node, "keydown", key="a", code="KeyA", repeat=True, modifiers={"Shift"})
    backend.key(node, "keyup", key="a", code="KeyA")

    assert seen == [
        ("keydown", "a", "KeyA", True, ["Shift"]),
        ("keyup", "a", "KeyA", False, []),
    ]


def test_keydown_bubbles_and_capture_runs_first() -> None:
    root, backend, container = makeRoot()
    calls: list[str] = []
    root.render(
        View(
            onKeyDownCapture=lambda event: calls.append("capture"),
            children=[View(onKeyDown=lambda event: calls.append("target"))],
        )
    )
    outer = child(container)
    inner = child(outer)

    backend.key(inner)

    assert calls == ["capture", "target"]


def test_keyboard_event_is_cancelable_and_defaults_to_bubbling() -> None:
    event = KeyboardEvent("keydown", key="Enter", code="Enter")

    assert event.bubbles is True
    assert event.cancelable is True
    event.preventDefault()
    assert event.default_prevented is True
