"""Tests for the Tabs primitive."""

from __future__ import annotations

from ruo import Root, Tabs, Text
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


def test_tabs_arrow_navigation_and_panel_switch() -> None:
    changes: list[str] = []
    root, container = makeRoot()
    root.render(
        el(
            Tabs,
            items=[
                ("One", Text(children=["first"])),
                ("Two", Text(children=["second"])),
                ("Three", Text(children=["third"])),
            ],
            onChange=changes.append,
        )
    )
    assert "first" in repr(toDict(container))
    assert "second" not in repr(toDict(container))

    tablist = next(
        node for node in allNodes(container.children[0]) if node.props.get("role") == "tablist"
    )
    tablist.props["onKeyDown"]("ArrowRight")
    assert "second" in repr(toDict(container))
    assert changes == ["Two"]

    tablist = next(
        node for node in allNodes(container.children[0]) if node.props.get("role") == "tablist"
    )
    tablist.props["onKeyDown"]("End")
    assert "third" in repr(toDict(container))
    assert changes[-1] == "Three"

    tabs = [node for node in allNodes(container.children[0]) if node.props.get("role") == "tab"]
    assert tabs[2].props["aria-selected"] == "true"
    tabs[0].props["onPress"]()
    assert "first" in repr(toDict(container))
    assert changes[-1] == "One"
