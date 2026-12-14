"""Gesture recognition fed by synthetic pointer/touch events (no display)."""

from __future__ import annotations

from ruo.events import PointerEvent, TouchEvent, TouchPoint
from ruo.gestures import GestureDetector


def pointer(pointerId: int, x: float, y: float) -> PointerEvent:
    return PointerEvent("pointermove", x=x, y=y, pointer_id=pointerId)


def down(pointerId: int, x: float, y: float) -> PointerEvent:
    return PointerEvent("pointerdown", x=x, y=y, pointer_id=pointerId, button=0)


def move(pointerId: int, x: float, y: float) -> PointerEvent:
    return pointer(pointerId, x, y)


def up(pointerId: int, x: float, y: float) -> PointerEvent:
    return PointerEvent("pointerup", x=x, y=y, pointer_id=pointerId)


def touch(kind: str, *points: TouchPoint) -> TouchEvent:
    return TouchEvent(kind, touches=points, changed_touches=points)


def test_tap_and_double_tap() -> None:
    detector = GestureDetector()

    assert detector.feed(down(1, 10, 10), now=0.0) == []
    tap = detector.feed(up(1, 10, 10), now=0.1)
    assert [event.type for event in tap] == ["tap"]
    assert (tap[0].x, tap[0].y) == (10, 10)

    detector.feed(down(1, 11, 10), now=0.2)
    second = detector.feed(up(1, 11, 10), now=0.3)
    assert [event.type for event in second] == ["tap", "doubletap"]


def test_taps_too_far_apart_are_not_a_double_tap() -> None:
    detector = GestureDetector()
    detector.feed(down(1, 0, 0), now=0.0)
    detector.feed(up(1, 0, 0), now=0.1)
    detector.feed(down(1, 100, 100), now=0.2)
    events = detector.feed(up(1, 100, 100), now=0.3)
    assert [event.type for event in events] == ["tap"]


def test_long_press_fires_while_held_and_cancels_the_tap() -> None:
    detector = GestureDetector(long_press=0.5)
    detector.feed(down(1, 4, 5), now=0.0)

    assert detector.tick(now=0.4) == []
    pressed = detector.tick(now=0.6)
    assert [event.type for event in pressed] == ["longpress"]
    assert (pressed[0].x, pressed[0].y) == (4, 5)
    # Only once.
    assert detector.tick(now=0.9) == []
    assert detector.feed(up(1, 4, 5), now=1.0) == []


def test_moving_cancels_long_press() -> None:
    detector = GestureDetector(long_press=0.5)
    detector.feed(down(1, 0, 0), now=0.0)
    detector.feed(move(1, 20, 0), now=0.1)
    assert detector.tick(now=0.6) == []


def test_pan_reports_deltas_and_velocity() -> None:
    detector = GestureDetector(tap_slop=10)
    detector.feed(down(1, 0, 0), now=0.0)
    assert detector.feed(move(1, 5, 5), now=0.1) == []

    first = detector.feed(move(1, 20, 5), now=0.2)
    assert [event.type for event in first] == ["pan"]
    assert (first[0].delta_x, first[0].delta_y) == (20, 5)
    assert first[0].velocity_x == 150

    second = detector.feed(move(1, 30, 5), now=0.3)
    assert [event.type for event in second] == ["pan"]
    assert second[0].delta_x == 30


def test_swipe_directions() -> None:
    cases = [
        ((100, 0), "right"),
        ((-100, 0), "left"),
        ((0, 100), "down"),
        ((0, -100), "up"),
    ]
    for (dx, dy), expected in cases:
        detector = GestureDetector()
        detector.feed(down(1, 0, 0), now=0.0)
        detector.feed(move(1, dx, dy), now=0.05)
        events = detector.feed(up(1, dx, dy), now=0.1)
        swipes = [event for event in events if event.type == "swipe"]
        assert swipes, (dx, dy)
        assert swipes[0].direction == expected


def test_pinch_scale_from_two_fingers() -> None:
    detector = GestureDetector()
    detector.feed(
        touch(
            "touchstart",
            TouchPoint(identifier=1, x=0, y=0),
            TouchPoint(identifier=2, x=10, y=0),
        ),
        now=0.0,
    )
    events = detector.feed(
        touch("touchmove", TouchPoint(identifier=2, x=30, y=0)),
        now=0.1,
    )
    pinches = [event for event in events if event.type == "pinch"]
    assert pinches
    assert pinches[0].scale == 3
    assert (pinches[0].x, pinches[0].y) == (15, 0)


def test_rotate_angle_from_two_fingers() -> None:
    detector = GestureDetector()
    detector.feed(
        touch(
            "touchstart",
            TouchPoint(identifier=1, x=0, y=0),
            TouchPoint(identifier=2, x=10, y=0),
        ),
        now=0.0,
    )
    events = detector.feed(
        touch("touchmove", TouchPoint(identifier=2, x=0, y=10)),
        now=0.1,
    )
    rotations = [event for event in events if event.type == "rotate"]
    assert rotations
    assert round(rotations[0].rotation) == 90


def test_two_finger_gesture_does_not_end_as_a_tap() -> None:
    detector = GestureDetector()
    detector.feed(
        touch(
            "touchstart",
            TouchPoint(identifier=1, x=0, y=0),
            TouchPoint(identifier=2, x=10, y=0),
        ),
        now=0.0,
    )
    assert detector.feed(touch("touchend", TouchPoint(identifier=2, x=10, y=0)), now=0.1) == []
    assert detector.feed(touch("touchend", TouchPoint(identifier=1, x=0, y=0)), now=0.2) == []


def test_touch_tap_and_cancel() -> None:
    detector = GestureDetector()
    detector.feed(touch("touchstart", TouchPoint(identifier=3, x=2, y=3)), now=0.0)
    events = detector.feed(touch("touchend", TouchPoint(identifier=3, x=2, y=3)), now=0.1)
    assert [event.type for event in events] == ["tap"]

    detector.feed(touch("touchstart", TouchPoint(identifier=4, x=0, y=0)), now=0.2)
    assert detector.active
    assert detector.feed(touch("touchcancel"), now=0.3) == []
    assert not detector.active


def test_event_props_map_to_distinct_event_types() -> None:
    from ruo.events import EVENT_PROPS

    # listenersFromProps walks the props instead of EVENT_PROPS: that is only
    # equivalent while no two props share an event type.
    assert len(set(EVENT_PROPS.values())) == len(EVENT_PROPS)


def test_hover_events_follow_dom_order() -> None:
    from ruo.events import PointerEvent, hoverEvents

    # Paths are target-first: leaf A inside panel P inside root R, then leaf B in P.
    moved = hoverEvents(PointerEvent("pointermove", x=1, y=2), ["a", "p", "r"], ["b", "p", "r"])
    assert [(event.type, path[0]) for event, path in moved] == [
        ("pointerout", "a"),
        ("pointerleave", "a"),
        ("mouseout", "a"),
        ("mouseleave", "a"),
        ("pointerover", "b"),
        ("pointerenter", "b"),
        ("mouseover", "b"),
        ("mouseenter", "b"),
    ]
    assert all(
        isinstance(event, PointerEvent) and (event.x, event.y) == (1, 2) for event, _path in moved
    )
    leave = next(event for event, _path in moved if event.type == "pointerleave")
    assert leave.bubbles is False

    entered = hoverEvents(PointerEvent("pointermove"), [], ["c", "q", "r"])
    # Outermost first; "r" is new too since nothing was hovered before.
    assert [path[0] for event, path in entered if event.type == "pointerenter"] == ["r", "q", "c"]
    assert hoverEvents(PointerEvent("pointermove"), ["a", "r"], ["a", "r"]) == []


def test_enter_listener_does_not_fire_for_bubbled_child_enter() -> None:
    from ruo.events import PointerEvent, dispatch, hoverEvents

    seen: list[str] = []
    listeners = {"p": {"pointerenter": lambda event: seen.append(str(event.target))}}
    for event, path in hoverEvents(PointerEvent("pointermove"), ["p", "r"], ["a", "p", "r"]):
        dispatch(event, path, listeners)
    # Moving from P into its child A does not re-enter P.
    assert seen == []


def test_hover_events_leave_everything_when_the_pointer_exits() -> None:
    from ruo.events import PointerEvent, hoverEvents

    left = hoverEvents(PointerEvent("pointermove"), ["a", "p", "r"], [])
    assert [(event.type, path[0]) for event, path in left if event.type == "pointerleave"] == [
        ("pointerleave", "a"),
        ("pointerleave", "p"),
        ("pointerleave", "r"),
    ]
    assert not any(event.type.endswith(("over", "enter")) for event, _path in left)
