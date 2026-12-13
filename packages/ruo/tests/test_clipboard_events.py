"""Clipboard events through the runtime and the headless backend."""

from __future__ import annotations

from ruo import Root, View
from ruo.events import ClipboardEvent
from ruo_test import HeadlessBackend, Node


def makeRoot() -> tuple[Root, HeadlessBackend, Node]:
    backend = HeadlessBackend()
    container = backend.createRoot()
    return Root(backend, container), backend, container


def child(node: Node, index: int = 0) -> Node:
    found = node.children[index]
    assert isinstance(found, Node)
    return found


def test_copy_cut_and_paste_payloads() -> None:
    root, backend, container = makeRoot()
    seen: list[tuple[str, str, tuple[str, ...]]] = []
    root.render(
        View(
            onCopy=lambda event: seen.append((event.type, event.data, event.types)),
            onCut=lambda event: seen.append((event.type, event.data, event.types)),
            onPaste=lambda event: seen.append((event.type, event.data, event.types)),
        )
    )
    node = child(container)

    backend.clipboard(node, "copy", data="copied", types=("text/plain",))
    backend.clipboard(node, "cut", data="cut", types=("text/plain",))
    backend.clipboard(node, "paste", data="pasted", types=("text/plain", "text/html"))

    assert seen == [
        ("copy", "copied", ("text/plain",)),
        ("cut", "cut", ("text/plain",)),
        ("paste", "pasted", ("text/plain", "text/html")),
    ]


def test_clipboard_is_cancelable_so_the_handler_can_replace_data() -> None:
    event = ClipboardEvent("copy", data="selection")

    assert event.bubbles is True
    assert event.cancelable is True
    event.preventDefault()
    assert event.default_prevented is True
