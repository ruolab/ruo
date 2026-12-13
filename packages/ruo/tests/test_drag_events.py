"""HTML5 drag-and-drop events through the runtime and the headless backend."""

from __future__ import annotations

from ruo import Root, View
from ruo.events import DragEvent
from ruo_test import HeadlessBackend, Node


def makeRoot() -> tuple[Root, HeadlessBackend, Node]:
    backend = HeadlessBackend()
    container = backend.createRoot()
    return Root(backend, container), backend, container


def child(node: Node, index: int = 0) -> Node:
    found = node.children[index]
    assert isinstance(found, Node)
    return found


def test_drag_sequence_and_data_transfer_fields() -> None:
    root, backend, container = makeRoot()
    seen: list[tuple[str, str, str, str]] = []
    root.render(
        View(
            onDragStartEvent=lambda event: seen.append(
                (event.type, event.data, event.drop_effect, event.effect_allowed)
            ),
            onDragEvent=lambda event: seen.append(
                (event.type, event.data, event.drop_effect, event.effect_allowed)
            ),
            onDragEnter=lambda event: seen.append(
                (event.type, event.data, event.drop_effect, event.effect_allowed)
            ),
            onDragOver=lambda event: seen.append(
                (event.type, event.data, event.drop_effect, event.effect_allowed)
            ),
            onDragLeave=lambda event: seen.append(
                (event.type, event.data, event.drop_effect, event.effect_allowed)
            ),
            onDrop=lambda event: seen.append(
                (event.type, event.data, event.drop_effect, event.effect_allowed)
            ),
            onDragEndEvent=lambda event: seen.append(
                (event.type, event.data, event.drop_effect, event.effect_allowed)
            ),
        )
    )
    node = child(container)

    backend.drag(node, "dragstart", data="payload", types=("text/plain",), effectAllowed="copy")
    backend.drag(node, "drag", data="payload")
    backend.drag(node, "dragenter", data="payload")
    backend.drag(node, "dragover", data="payload", dropEffect="copy")
    backend.drag(node, "dragleave")
    backend.drag(node, "drop", data="payload", dropEffect="copy")
    backend.drag(node, "dragend")

    assert [item[0] for item in seen] == [
        "dragstart",
        "drag",
        "dragenter",
        "dragover",
        "dragleave",
        "drop",
        "dragend",
    ]
    assert seen[0] == ("dragstart", "payload", "", "copy")
    assert seen[3] == ("dragover", "payload", "copy", "")


def test_dragleave_and_dragend_are_not_cancelable() -> None:
    assert DragEvent("dragstart").cancelable is True
    assert DragEvent("dragover").cancelable is True
    assert DragEvent("dragleave").cancelable is False
    assert DragEvent("dragend").cancelable is False
