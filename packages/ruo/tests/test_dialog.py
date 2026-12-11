"""Tests for the Dialog and Sheet primitives."""

from __future__ import annotations

from typing import Any

from ruo import Root, Text
from ruo.dialog import Dialog, Sheet
from ruo_test import HeadlessBackend, Node, TextNode


def makeRoot() -> tuple[Root, Node]:
    backend = HeadlessBackend()
    container = backend.createRoot()
    return Root(backend, container), container


def nodes(container: Node) -> list[Node]:
    found: list[Node] = []

    def walk(node: Any) -> None:
        if isinstance(node, Node):
            found.append(node)
        for child in getattr(node, "children", []):
            walk(child)

    walk(container)
    return found


def texts(container: Node) -> list[str]:
    found: list[str] = []

    def walk(node: Any) -> None:
        if isinstance(node, TextNode):
            found.append(node.text)
        for child in getattr(node, "children", []):
            walk(child)

    walk(container)
    return found


def test_dialog_closed_renders_no_scope() -> None:
    root, container = makeRoot()
    root.render(Dialog(open=False))

    assert not any(node.props.get("_focusScope") for node in nodes(container))


def test_dialog_open_renders_scope_header_and_closes() -> None:
    closed: list[int] = []
    root, container = makeRoot()
    root.render(
        Dialog(
            open=True,
            onClose=lambda: closed.append(1),
            title="Hi",
            children=Text(children=["body"]),
        )
    )

    allNodes = nodes(container)
    scope = next(node for node in allNodes if node.props.get("_focusScope"))
    assert scope.props["role"] == "dialog"
    assert callable(scope.props["_onClose"])
    assert "Hi" in texts(container)
    assert "body" in texts(container)

    close = next(node for node in allNodes if callable(node.props.get("onPress")))
    close.props["onPress"]()
    assert closed == [1]


def test_sheet_positions_by_side() -> None:
    root, container = makeRoot()
    root.render(Sheet(open=True, side="right"))

    scope = next(node for node in nodes(container) if node.props.get("_focusScope"))
    style = scope.props["style"]
    assert style.position == "absolute"
    assert style.right == 0
    assert style.width == "85%"
