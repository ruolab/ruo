"""Tests for the Disclosure primitive."""

from __future__ import annotations

from ruo import Disclosure, Root, Text
from ruo.element import el
from ruo_test import HeadlessBackend, Node, toDict


def makeRoot() -> tuple[Root, Node]:
    backend = HeadlessBackend()
    container = backend.createRoot()
    return Root(backend, container), container


def allNodes(node: Node | object) -> list[Node]:
    if not isinstance(node, Node):
        return []
    found = [node]
    for child in node.children:
        found.extend(allNodes(child))
    return found


def test_disclosure_toggles_with_press_and_keyboard() -> None:
    toggles: list[bool] = []
    root, container = makeRoot()
    root.render(
        el(
            Disclosure,
            summary="Details",
            children=[Text(children=["hidden body"])],
            onToggle=toggles.append,
        )
    )
    trigger = next(n for n in allNodes(container) if n.props.get("role") == "button")
    assert trigger.props["aria-expanded"] == "false"
    assert "hidden body" not in repr(toDict(container))

    trigger.props["onPress"]()
    trigger = next(n for n in allNodes(container) if n.props.get("role") == "button")
    assert trigger.props["aria-expanded"] == "true"
    assert "hidden body" in repr(toDict(container))
    assert toggles == [True]

    trigger.props["onKeyDown"]("Enter")
    trigger = next(n for n in allNodes(container) if n.props.get("role") == "button")
    assert trigger.props["aria-expanded"] == "false"
    assert toggles == [True, False]
