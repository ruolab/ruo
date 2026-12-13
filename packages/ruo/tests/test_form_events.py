"""Form family events (input, beforeinput, change, submit, reset, invalid)."""

from __future__ import annotations

from ruo import Root, View
from ruo.events import Event, InputEvent
from ruo_test import HeadlessBackend, Node


def makeRoot() -> tuple[Root, HeadlessBackend, Node]:
    backend = HeadlessBackend()
    container = backend.createRoot()
    return Root(backend, container), backend, container


def child(node: Node, index: int = 0) -> Node:
    found = node.children[index]
    assert isinstance(found, Node)
    return found


def test_input_and_beforeinput_payloads() -> None:
    root, backend, container = makeRoot()
    seen: list[tuple[str, str | None, str, bool]] = []
    root.render(
        View(
            onInput=lambda event: seen.append(
                (event.type, event.data, event.input_type, event.is_composing)
            ),
            onBeforeInput=lambda event: seen.append(
                (event.type, event.data, event.input_type, event.is_composing)
            ),
        )
    )
    node = child(container)

    backend.input(node, data="a", inputType="insertText")
    backend.input(node, data="b", inputType="insertCompositionText", eventType="beforeinput")

    assert seen == [
        ("input", "a", "insertText", False),
        ("beforeinput", "b", "insertCompositionText", False),
    ]


def test_change_submit_reset_and_invalid_reach_handlers() -> None:
    root, backend, container = makeRoot()
    seen: list[tuple[str, str | None]] = []
    root.render(
        View(
            onChangeEvent=lambda event: seen.append((event.type, event.data)),
            onSubmitEvent=lambda event: seen.append((event.type, None)),
            onReset=lambda event: seen.append((event.type, None)),
            onInvalid=lambda event: seen.append((event.type, None)),
        )
    )
    node = child(container)

    backend.input(node, data="done", eventType="change")
    for kind in ("submit", "reset", "invalid"):
        backend.dispatch(node, Event(kind))

    assert seen == [
        ("change", "done"),
        ("submit", None),
        ("reset", None),
        ("invalid", None),
    ]


def test_input_is_not_cancelable_but_beforeinput_is() -> None:
    plain = InputEvent("input")
    plain.preventDefault()
    assert plain.default_prevented is False

    editable = InputEvent("beforeinput")
    editable.preventDefault()
    assert editable.default_prevented is True
