"""Tests for the DOM-like event model."""

from __future__ import annotations

from ruo.events import Event, MouseEvent, PointerEvent, dispatch


def test_dispatch_bubbles_from_target_to_root() -> None:
    calls: list[str] = []
    listeners = {
        "child": {"click": lambda event: calls.append("child")},
        "parent": {"click": lambda event: calls.append("parent")},
        "root": {"click": lambda event: calls.append("root")},
    }

    result = dispatch(MouseEvent("click"), ["child", "parent", "root"], listeners)

    assert calls == ["child", "parent", "root"]
    assert result.calls == 3


def test_capture_runs_root_first_then_target_and_stops_bubbling() -> None:
    calls: list[str] = []

    def stop(event: Event) -> None:
        calls.append("child")
        event.stopPropagation()

    listeners = {
        "root": {"capture:click": lambda event: calls.append("capture")},
        "parent": {"click": lambda event: calls.append("parent")},
        "child": {"click": stop},
    }

    dispatch(MouseEvent("click"), ["child", "parent", "root"], listeners)

    assert calls == ["capture", "child"]


def test_prevent_default_is_reported() -> None:
    event = MouseEvent("click")
    result = dispatch(event, ["a"], {"a": {"click": lambda item: item.preventDefault()}})

    assert result.default_prevented is True
    assert event.default_prevented is True


def test_non_bubbling_event_stays_on_target() -> None:
    calls: list[str] = []
    listeners = {
        "a": {"focus": lambda event: calls.append("a")},
        "b": {"focus": lambda event: calls.append("b")},
    }

    dispatch(Event("focus", bubbles=False), ["a", "b"], listeners)

    assert calls == ["a"]


def test_pointer_event_carries_local_coordinates() -> None:
    event = PointerEvent("pointerdown", x=10, y=20, button=1, pointer_type="touch")

    assert (event.x, event.y, event.button, event.pointer_type) == (10, 20, 1, "touch")


def test_pointer_event_carries_page_coordinates() -> None:
    event = PointerEvent("pointermove", x=4, y=6, page_x=104, page_y=206)

    assert (event.x, event.y) == (4, 6)
    assert (event.page_x, event.page_y) == (104, 206)
    assert PointerEvent("pointermove").page_x == 0


def test_touch_event_carries_points() -> None:
    from ruo.events import TouchEvent, TouchPoint

    event = TouchEvent(
        "touchstart",
        touches=(TouchPoint(identifier=1, x=4, y=8),),
        changed_touches=(TouchPoint(identifier=1, x=4, y=8),),
    )

    assert event.touches[0].x == 4
    assert event.changed_touches[0].identifier == 1


def test_focus_and_form_events_carry_dom_fields() -> None:
    from ruo.events import FocusEvent, InputEvent

    assert FocusEvent("focusin", related_target="field").related_target == "field"
    assert InputEvent("input", data="a", input_type="insertText").data == "a"
