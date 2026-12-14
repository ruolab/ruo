"""Touch gesture recognition: a pure state machine fed by input events.

Backends translate native input into :class:`~ruo.events.PointerEvent` and
:class:`~ruo.events.TouchEvent`; this detector recognizes the higher-level
gestures mobile UIs listen to and returns :class:`~ruo.events.GestureEvent`
payloads. It owns no timer: callers pass the event time (``now``) or call
:meth:`GestureDetector.tick` when their timer fires, so every transition is
reproducible in tests without a display.
"""

from __future__ import annotations

import math
import time
from collections.abc import Callable, Sequence

from ruo.events import Event, GestureEvent, PointerEvent, TouchEvent, TouchPoint

__all__ = ["GESTURE_TYPES", "GestureDetector"]

#: Event types the detector can emit.
GESTURE_TYPES = ("tap", "doubletap", "longpress", "pan", "swipe", "pinch", "rotate")


class _Contact:
    """One finger or pointer currently down."""

    __slots__ = (
        "last_time",
        "last_x",
        "last_y",
        "long_pressed",
        "moved",
        "start_time",
        "start_x",
        "start_y",
        "x",
        "y",
    )

    def __init__(self, x: float, y: float, moment: float) -> None:
        self.x = x
        self.y = y
        self.start_x = x
        self.start_y = y
        self.start_time = moment
        self.last_x = x
        self.last_y = y
        self.last_time = moment
        self.moved = False
        self.long_pressed = False


class GestureDetector:
    """Recognize tap, double tap, long press, pan, swipe, pinch and rotate.

    Feed it every pointer/touch event of one target subtree (``feed``) and call
    ``tick`` from a timer so a long press fires while the finger is held. The
    emitted :class:`~ruo.events.GestureEvent` list is already ordered; the
    backend dispatches each item along the path where the gesture started.
    """

    def __init__(
        self,
        *,
        long_press: float = 0.5,
        double_tap: float = 0.3,
        tap_slop: float = 10.0,
        swipe_distance: float = 30.0,
        swipe_velocity: float = 500.0,
        pinch_slop: float = 0.02,
        rotate_slop: float = 2.0,
        clock: Callable[[], float] = time.monotonic,
    ) -> None:
        self.long_press = long_press
        self.double_tap = double_tap
        self.tap_slop = tap_slop
        self.swipe_distance = swipe_distance
        self.swipe_velocity = swipe_velocity
        self.pinch_slop = pinch_slop
        self.rotate_slop = rotate_slop
        self._clock = clock
        self._contacts: dict[int, _Contact] = {}
        self._last_tap: tuple[float, float, float] | None = None
        self._multi = False
        self._multi_gesture = False
        self._pinch_distance: float | None = None
        self._pinch_angle: float | None = None
        self._last_scale = 1.0
        self._last_rotation = 0.0

    @property
    def active(self) -> bool:
        """Whether at least one pointer is still down."""
        return bool(self._contacts)

    def reset(self) -> None:
        """Drop every contact and pending tap state."""
        self._contacts.clear()
        self._last_tap = None
        self._multi_gesture = False
        self._reset_multi()

    def feed(self, event: Event, now: float | None = None) -> list[GestureEvent]:
        """Update the state with *event* and return the gestures it completed."""
        moment = self._moment(now)
        if isinstance(event, TouchEvent):
            return self._feed_touch(event, moment)
        if isinstance(event, PointerEvent):
            return self._feed_pointer(event, moment)
        return []

    def tick(self, now: float | None = None) -> list[GestureEvent]:
        """Emit a long press if a motionless finger has been held long enough."""
        moment = self._moment(now)
        if len(self._contacts) != 1:
            return []
        contact = next(iter(self._contacts.values()))
        if contact.moved or contact.long_pressed:
            return []
        duration = moment - contact.start_time
        if duration < self.long_press:
            return []
        contact.long_pressed = True
        return [
            GestureEvent(
                "longpress",
                x=contact.x,
                y=contact.y,
                duration=duration,
            )
        ]

    # -- input streams ------------------------------------------------------

    def _moment(self, now: float | None) -> float:
        return self._clock() if now is None else now

    def _feed_pointer(self, event: PointerEvent, moment: float) -> list[GestureEvent]:
        if event.type == "pointerdown":
            return self._down(event.pointer_id, event.x, event.y, moment)
        if event.type == "pointermove":
            return self._move(event.pointer_id, event.x, event.y, moment)
        if event.type == "pointerup":
            return self._up(event.pointer_id, event.x, event.y, moment)
        if event.type == "pointercancel":
            self.reset()
        return []

    def _feed_touch(self, event: TouchEvent, moment: float) -> list[GestureEvent]:
        if event.type == "touchcancel":
            self.reset()
            return []
        if event.type == "touchstart":
            return self._changed(event.changed_touches, "down", moment)
        if event.type == "touchmove":
            return self._changed(event.changed_touches, "move", moment)
        if event.type == "touchend":
            return self._changed(event.changed_touches, "up", moment)
        return []

    def _changed(
        self,
        points: Sequence[TouchPoint],
        phase: str,
        moment: float,
    ) -> list[GestureEvent]:
        events: list[GestureEvent] = []
        for point in points:
            if phase == "down":
                events.extend(self._down(point.identifier, point.x, point.y, moment))
            elif phase == "move":
                events.extend(self._move(point.identifier, point.x, point.y, moment))
            else:
                events.extend(self._up(point.identifier, point.x, point.y, moment))
        return events

    # -- transitions --------------------------------------------------------

    def _down(self, pointer_id: int, x: float, y: float, moment: float) -> list[GestureEvent]:
        self._contacts[pointer_id] = _Contact(x, y, moment)
        if len(self._contacts) == 2:
            self._begin_multi()
        return []

    def _move(self, pointer_id: int, x: float, y: float, moment: float) -> list[GestureEvent]:
        contact = self._contacts.get(pointer_id)
        if contact is None:
            return []
        elapsed = moment - contact.last_time
        velocity_x = (x - contact.last_x) / elapsed if elapsed > 0 else 0.0
        velocity_y = (y - contact.last_y) / elapsed if elapsed > 0 else 0.0
        contact.x = x
        contact.y = y
        contact.last_x = x
        contact.last_y = y
        contact.last_time = moment
        if len(self._contacts) >= 2:
            return self._multi_move()
        delta_x = x - contact.start_x
        delta_y = y - contact.start_y
        if not contact.moved and math.hypot(delta_x, delta_y) >= self.tap_slop:
            contact.moved = True
        if not contact.moved:
            return []
        return [
            GestureEvent(
                "pan",
                x=x,
                y=y,
                delta_x=delta_x,
                delta_y=delta_y,
                velocity_x=velocity_x,
                velocity_y=velocity_y,
                duration=moment - contact.start_time,
                pointer_id=pointer_id,
            )
        ]

    def _up(self, pointer_id: int, x: float, y: float, moment: float) -> list[GestureEvent]:
        multi = self._multi_gesture
        contact = self._contacts.pop(pointer_id, None)
        if contact is None:
            return []
        if self._contacts:
            # Another finger is still down: this one was part of a multi-touch
            # gesture, never a tap or a swipe.
            if len(self._contacts) < 2:
                self._reset_multi()
            return []
        if multi:
            # The last finger of a multi-touch gesture: no tap either.
            self._multi_gesture = False
            self._reset_multi()
            return []
        duration = max(moment - contact.start_time, 0.0)
        delta_x = x - contact.start_x
        delta_y = y - contact.start_y
        distance = math.hypot(delta_x, delta_y)
        speed = distance / duration if duration > 0 else 0.0
        direction = _direction(delta_x, delta_y)
        self._reset_multi()
        if contact.moved:
            if direction and (distance >= self.swipe_distance or speed >= self.swipe_velocity):
                return [
                    GestureEvent(
                        "swipe",
                        x=x,
                        y=y,
                        delta_x=delta_x,
                        delta_y=delta_y,
                        velocity_x=delta_x / duration if duration > 0 else 0.0,
                        velocity_y=delta_y / duration if duration > 0 else 0.0,
                        direction=direction,
                        duration=duration,
                        pointer_id=pointer_id,
                    )
                ]
            return []
        if contact.long_pressed:
            return []
        events = [
            GestureEvent(
                "tap",
                x=x,
                y=y,
                duration=duration,
                pointer_id=pointer_id,
            )
        ]
        previous = self._last_tap
        if (
            previous is not None
            and moment - previous[2] <= self.double_tap
            and math.dist((x, y), (previous[0], previous[1])) <= self.tap_slop
        ):
            events.append(
                GestureEvent(
                    "doubletap",
                    x=x,
                    y=y,
                    duration=duration,
                    pointer_id=pointer_id,
                )
            )
            self._last_tap = None
        else:
            self._last_tap = (x, y, moment)
        return events

    # -- multi-touch --------------------------------------------------------

    def _begin_multi(self) -> None:
        self._multi = True
        self._multi_gesture = True
        first, second = list(self._contacts.values())[:2]
        self._pinch_distance = math.dist((first.x, first.y), (second.x, second.y))
        self._pinch_angle = math.atan2(second.y - first.y, second.x - first.x)
        self._last_scale = 1.0
        self._last_rotation = 0.0

    def _reset_multi(self) -> None:
        self._multi = False
        self._pinch_distance = None
        self._pinch_angle = None
        self._last_scale = 1.0
        self._last_rotation = 0.0

    def _multi_move(self) -> list[GestureEvent]:
        if not self._multi:
            return []
        first, second = list(self._contacts.values())[:2]
        distance = math.dist((first.x, first.y), (second.x, second.y))
        angle = math.atan2(second.y - first.y, second.x - first.x)
        center_x = (first.x + second.x) / 2
        center_y = (first.y + second.y) / 2
        events: list[GestureEvent] = []
        if self._pinch_distance:
            scale = distance / self._pinch_distance
            if abs(scale - self._last_scale) >= self.pinch_slop:
                self._last_scale = scale
                events.append(GestureEvent("pinch", x=center_x, y=center_y, scale=scale))
        if self._pinch_angle is not None:
            rotation = math.degrees(angle - self._pinch_angle)
            rotation = (rotation + 180.0) % 360.0 - 180.0
            if abs(rotation - self._last_rotation) >= self.rotate_slop:
                self._last_rotation = rotation
                events.append(GestureEvent("rotate", x=center_x, y=center_y, rotation=rotation))
        return events


def _direction(delta_x: float, delta_y: float) -> str:
    """Swipe direction of the finger's travel (DOM-ish left/right/up/down)."""
    if abs(delta_x) >= abs(delta_y):
        if delta_x > 0:
            return "right"
        if delta_x < 0:
            return "left"
    else:
        if delta_y > 0:
            return "down"
        if delta_y < 0:
            return "up"
    return ""
