"""Tests for the checkbox, radio and switch controls."""

from __future__ import annotations

from typing import Any

from ruo import Element, Root
from ruo.controls import Checkbox, Radio, Switch
from ruo_test import HeadlessBackend, Node, toDict


def makeRoot() -> tuple[Root, Node]:
    backend = HeadlessBackend()
    container = backend.createRoot()
    return Root(backend, container), container


def firstHost(container: Node) -> Node:
    child = container.children[0]
    assert isinstance(child, Node)
    return child


def pressable(node: Node) -> Node:
    """The first host node with an onPress handler."""
    if callable(node.props.get("onPress")):
        return node
    for child in node.children:
        if isinstance(child, Node):
            found = pressable(child)
            if found is not None:
                return found
    raise AssertionError("no pressable node")


def render(root: Root, element: Element) -> None:
    root.render(element)


def test_checkbox_shows_check_mark_only_when_checked() -> None:
    root, container = makeRoot()
    render(root, Checkbox(checked=False))
    box = firstHost(container)
    assert box.props["style"].backgroundColor == "transparent"
    assert box.children == []

    render(root, Checkbox(checked=True))
    box = firstHost(container)
    assert box.props["style"].backgroundColor == "#7C5CFF"
    assert toDict(box)["children"][0]["children"] == ["\u2713"]


def test_checkbox_press_reports_the_next_value() -> None:
    values: list[bool] = []
    root, container = makeRoot()
    render(root, Checkbox(checked=False, onChange=values.append))

    pressable(container).props["onPress"]()
    assert values == [True]

    render(root, Checkbox(checked=True, onChange=values.append))
    pressable(container).props["onPress"]()
    assert values == [True, False]


def test_disabled_controls_ignore_presses() -> None:
    values: list[bool] = []
    root, container = makeRoot()
    render(root, Checkbox(checked=False, onChange=values.append, disabled=True))

    pressable(container).props["onPress"]()
    assert values == []


def test_radio_has_a_round_frame_and_inner_dot() -> None:
    root, container = makeRoot()
    render(root, Radio(checked=True))

    box = firstHost(container)
    assert box.props["style"].borderRadius == 9
    dot = box.children[0]
    assert isinstance(dot, Node)
    assert dot.props["style"].borderRadius == 4


def test_switch_moves_its_thumb_with_the_state() -> None:
    root, container = makeRoot()
    render(root, Switch(checked=False))
    assert firstHost(container).props["style"].justifyContent == "flex-start"

    render(root, Switch(checked=True))
    assert firstHost(container).props["style"].justifyContent == "flex-end"


def test_label_wraps_the_control_in_a_pressable_row() -> None:
    values: list[bool] = []
    root, container = makeRoot()
    render(root, Checkbox(checked=False, onChange=values.append, label="Remember me"))

    row: Any = firstHost(container)
    assert row.props["style"].flexDirection == "row"
    assert toDict(row)["children"][1]["children"] == ["Remember me"]
    row.props["onPress"]()
    assert values == [True]
