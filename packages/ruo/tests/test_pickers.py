"""Tests for the inline date picker."""

from __future__ import annotations

from ruo import DateField, DatePicker, Root, TimeField, TimePicker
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


def test_date_picker_selects_days_and_changes_month() -> None:
    changes: list[str] = []
    root, container = makeRoot()
    root.render(el(DatePicker, value="2026-12-13", onChange=changes.append))
    buttons = [node for node in allNodes(container.children[0]) if node.kind == "Button"]

    day13 = next(node for node in buttons if toDict(node)["children"] == ["13"])
    day13.props["onPress"]()
    assert changes == ["2026-12-13"]

    day5 = next(node for node in buttons if toDict(node)["children"] == ["5"])
    day5.props["onPress"]()
    assert changes[-1] == "2026-12-05"

    nextButton = next(node for node in buttons if toDict(node)["children"] == [">"])
    nextButton.props["onPress"]()
    assert "January 2027" in repr(toDict(container))


def test_time_picker_steppers_update_value() -> None:
    changes: list[str] = []
    root, container = makeRoot()
    root.render(el(TimePicker, value="10:30", onChange=changes.append))

    def plusButtons() -> list[Node]:
        return [
            node
            for node in allNodes(container.children[0])
            if node.kind == "Button" and toDict(node)["children"] == ["+"]
        ]

    plusButtons()[0].props["onPress"]()
    assert changes[-1] == "11:30"
    plusButtons()[1].props["onPress"]()
    assert changes[-1] == "11:31"


def test_time_picker_wraps_at_midnight() -> None:
    changes: list[str] = []
    root, container = makeRoot()
    root.render(el(TimePicker, value="23:59", onChange=changes.append))
    plus = [
        node
        for node in allNodes(container.children[0])
        if node.kind == "Button" and toDict(node)["children"] == ["+"]
    ]
    plus[0].props["onPress"]()
    assert changes[-1] == "00:59"
    plus = [
        node
        for node in allNodes(container.children[0])
        if node.kind == "Button" and toDict(node)["children"] == ["+"]
    ]
    plus[1].props["onPress"]()
    assert changes[-1] == "00:00"


def test_date_field_opens_the_calendar_and_reports_the_day() -> None:
    changes: list[str] = []
    root, container = makeRoot()
    root.render(el(DateField, value="2026-12-13", onChange=changes.append))
    inputNode = next(node for node in allNodes(container.children[0]) if node.kind == "Input")
    inputNode.props["onPress"]()
    buttons = [node for node in allNodes(container.children[0]) if node.kind == "Button"]
    day5 = next(node for node in buttons if toDict(node)["children"] == ["5"])
    day5.props["onPress"]()
    assert changes == ["2026-12-05"]
    assert not any(
        toDict(node)["children"] == ["5"]
        for node in allNodes(container.children[0])
        if node.kind == "Button"
    )


def test_time_field_opens_the_stepper_and_reports_the_time() -> None:
    changes: list[str] = []
    root, container = makeRoot()
    root.render(el(TimeField, value="10:30", onChange=changes.append))
    inputNode = next(node for node in allNodes(container.children[0]) if node.kind == "Input")
    inputNode.props["onPress"]()
    plus = [
        node
        for node in allNodes(container.children[0])
        if node.kind == "Button" and toDict(node)["children"] == ["+"]
    ]
    plus[0].props["onPress"]()
    assert changes == ["11:30"]
