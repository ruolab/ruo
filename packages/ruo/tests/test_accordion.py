"""Tests for the Accordion primitive."""

from __future__ import annotations

from ruo import Accordion, Root, Text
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


def headers(container: Node) -> list[Node]:
    return [node for node in allNodes(container) if node.props.get("role") == "button"]


def test_accordion_toggle_and_roving_tabindex() -> None:
    changes: list[list[str]] = []
    root, container = makeRoot()
    root.render(
        el(
            Accordion,
            items=[
                ("One", Text(children=["first"])),
                ("Two", Text(children=["second"])),
                ("Three", Text(children=["third"])),
            ],
            onChange=changes.append,
        )
    )
    current = headers(container)
    assert current[0].props["aria-expanded"] == "true"
    assert (current[0].props["tabIndex"], current[1].props["tabIndex"]) == (0, -1)
    assert "first" in repr(toDict(container))
    assert "second" not in repr(toDict(container))

    current[0].props["onKeyDown"]("ArrowDown")
    current = headers(container)
    assert current[1].props["tabIndex"] == 0

    current[1].props["onKeyDown"]("Enter")
    output = repr(toDict(container))
    assert "second" in output
    assert "first" not in output
    assert changes[-1] == ["Two"]

    headers(container)[1].props["onPress"]()
    assert "second" not in repr(toDict(container))


def test_accordion_multiple_allows_several_open_panels() -> None:
    root, container = makeRoot()
    root.render(
        el(
            Accordion,
            multiple=True,
            items=[("A", Text(children=["alpha"])), ("B", Text(children=["beta"]))],
        )
    )
    headers(container)[1].props["onPress"]()
    output = repr(toDict(container))
    assert "alpha" in output
    assert "beta" in output
