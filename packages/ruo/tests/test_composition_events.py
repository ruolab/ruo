"""IME composition events through the runtime and the headless backend."""

from __future__ import annotations

from ruo import Root, View
from ruo.events import CompositionEvent
from ruo_test import HeadlessBackend, Node


def makeRoot() -> tuple[Root, HeadlessBackend, Node]:
    backend = HeadlessBackend()
    container = backend.createRoot()
    return Root(backend, container), backend, container


def child(node: Node, index: int = 0) -> Node:
    found = node.children[index]
    assert isinstance(found, Node)
    return found


def test_composition_sequence_carries_provisional_text() -> None:
    root, backend, container = makeRoot()
    seen: list[tuple[str, str]] = []
    root.render(
        View(
            onCompositionStart=lambda event: seen.append((event.type, event.data)),
            onCompositionUpdate=lambda event: seen.append((event.type, event.data)),
            onCompositionEnd=lambda event: seen.append((event.type, event.data)),
        )
    )
    node = child(container)

    backend.composition(node, "compositionstart", data="")
    backend.composition(node, "compositionupdate", data="に")
    backend.composition(node, "compositionend", data="日本")

    assert seen == [
        ("compositionstart", ""),
        ("compositionupdate", "に"),
        ("compositionend", "日本"),
    ]


def test_composition_defaults_follow_the_dom() -> None:
    assert CompositionEvent("compositionstart").cancelable is True
    assert CompositionEvent("compositionupdate").cancelable is False
    assert CompositionEvent("compositionend").cancelable is False
    assert CompositionEvent("compositionend").bubbles is True
