"""Tests for the Select listbox."""

from __future__ import annotations

from ruo import Root, Select
from ruo.element import el
from ruo_test import HeadlessBackend, Node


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


def byRole(container: Node, role: str) -> list[Node]:
    return [node for node in allNodes(container) if node.props.get("role") == role]


def test_select_keyboard_navigation_and_selection() -> None:
    changes: list[str] = []
    root, container = makeRoot()
    root.render(el(Select, options=[("A", 1), ("B", 2), ("C", 3)], onChange=changes.append))
    trigger = byRole(container, "combobox")[0]
    assert trigger.props["aria-expanded"] == "false"

    trigger.props["onKeyDown"]("ArrowDown")
    trigger = byRole(container, "combobox")[0]
    assert trigger.props["aria-expanded"] == "true"

    listbox = byRole(container, "listbox")[0]
    listbox.props["onKeyDown"]("ArrowDown")
    options = byRole(container, "option")
    assert options[1].props["aria-selected"] == "true"

    listbox = byRole(container, "listbox")[0]
    listbox.props["onKeyDown"]("Enter")
    assert changes == ["B"]
    assert byRole(container, "listbox") == []


def test_select_home_end_and_escape() -> None:
    root, container = makeRoot()
    root.render(el(Select, options=[("A", 1), ("B", 2), ("C", 3)]))
    byRole(container, "combobox")[0].props["onKeyDown"]("ArrowUp")
    byRole(container, "listbox")[0].props["onKeyDown"]("End")
    assert byRole(container, "option")[2].props["aria-selected"] == "true"
    byRole(container, "listbox")[0].props["onKeyDown"]("Home")
    assert byRole(container, "option")[0].props["aria-selected"] == "true"
    byRole(container, "listbox")[0].props["onKeyDown"]("Escape")
    assert byRole(container, "listbox") == []


def test_combobox_filters_and_selects_with_the_keyboard() -> None:
    from ruo import Combobox

    changes: list[str] = []
    root, container = makeRoot()
    root.render(
        el(
            Combobox,
            options=[("Apple", 1), ("Banana", 2), ("Cherry", 3)],
            onChange=changes.append,
        )
    )
    field = next(node for node in allNodes(container.children[0]) if node.kind == "Input")
    assert field.props["aria-expanded"] == "false"

    field.props["onKeyDown"]("ArrowDown")
    field = next(node for node in allNodes(container.children[0]) if node.kind == "Input")
    assert field.props["aria-expanded"] == "true"
    assert len(byRole(container, "option")) == 3

    field.props["onChange"]("Ban")
    options = byRole(container, "option")
    assert len(options) == 1
    assert options[0].props["aria-selected"] == "true"

    byRole(container, "listbox")[0].props["onKeyDown"]("Enter")
    assert changes == ["Banana"]
    assert byRole(container, "listbox") == []
