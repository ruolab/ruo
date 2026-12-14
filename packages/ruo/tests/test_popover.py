"""Tests for the Popover, Menu and Tooltip overlay primitives."""

from __future__ import annotations

from ruo import Menu, Popover, Root, Text, Tooltip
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


def test_popover_semantics_and_backdrop_close() -> None:
    closed: list[int] = []
    root, container = makeRoot()
    root.render(
        el(
            Popover,
            open=True,
            onClose=lambda: closed.append(1),
            x=10,
            y=20,
            children=[Text(children=["panel"])],
        )
    )
    outer = container.children[0]
    assert isinstance(outer, Node)
    assert outer.props["style"].position == "absolute"
    panel = next(node for node in allNodes(outer) if node.props.get("role") == "dialog")
    assert callable(panel.props["_onClose"])
    backdrop = next(
        node
        for node in allNodes(outer)
        if node is not panel and callable(node.props.get("onPress"))
    )
    backdrop.props["onPress"]()
    assert closed == [1]

    root.render(el(Popover, open=False, children=[Text(children=["x"])]))
    assert toDict(container)["children"] == []


def test_menu_selects_and_closes() -> None:
    selected: list[int] = []
    closed: list[int] = []
    root, container = makeRoot()
    root.render(
        el(
            Menu,
            open=True,
            onClose=lambda: closed.append(1),
            items=[
                ("One", lambda: selected.append(1)),
                ("Two", lambda: selected.append(2)),
            ],
        )
    )
    outer = container.children[0]
    buttons = [node for node in allNodes(outer) if node.kind == "Button"]
    buttons[1].props["onPress"]()
    assert selected == [2]
    assert closed == [1]


def test_tooltip_reveals_label_on_hover() -> None:
    root, container = makeRoot()
    root.render(el(Tooltip, label="help", children=[Text(children=["trigger"])]))
    outer = container.children[0]
    assert isinstance(outer, Node)
    panel = outer.children[-1]
    assert isinstance(panel, Node)
    assert panel.props["style"].display == "none"

    outer.props["onHover"](True)

    outer = container.children[0]
    assert isinstance(outer, Node)
    panel = outer.children[-1]
    assert isinstance(panel, Node)
    assert panel.props.get("_topLayer") is True
    assert "help" in repr(toDict(panel))


def test_menu_keyboard_navigation_activates_the_highlighted_item() -> None:
    selected: list[int] = []
    closed: list[int] = []
    root, container = makeRoot()
    root.render(
        el(
            Menu,
            open=True,
            onClose=lambda: closed.append(1),
            items=[("One", lambda: selected.append(1)), ("Two", lambda: selected.append(2))],
        )
    )

    def highlighted() -> str:
        button = next(
            node
            for node in allNodes(container.children[0])
            if node.kind == "Button"
            and node.props.get("style", None) is not None
            and node.props["style"].backgroundColor
        )
        return repr(toDict(button))

    assert "One" in highlighted()
    navigator = next(
        node for node in allNodes(container.children[0]) if callable(node.props.get("onKeyDown"))
    )
    navigator.props["onKeyDown"]("ArrowDown")
    assert "Two" in highlighted()
    navigator = next(
        node for node in allNodes(container.children[0]) if callable(node.props.get("onKeyDown"))
    )
    navigator.props["onKeyDown"]("Enter")
    assert selected == [2]
    assert closed == [1]
