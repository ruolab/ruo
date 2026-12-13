"""DOM-like events: payloads, propagation path and dispatch.

Backends translate native input into these events plus a path of node ids
(target first, root last); :func:`dispatch` then runs capture, target and
bubble listeners with the same semantics as the DOM.
"""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass, field
from typing import Any, Literal

__all__ = [
    "AnimationEvent",
    "ClipboardEvent",
    "CompositionEvent",
    "DispatchResult",
    "DragEvent",
    "Event",
    "FocusEvent",
    "InputEvent",
    "KeyboardEvent",
    "Listeners",
    "MouseEvent",
    "PointerEvent",
    "ScrollEvent",
    "TouchEvent",
    "TouchPoint",
    "TransitionEvent",
    "WheelEvent",
    "dispatch",
]

Phase = Literal["capture", "target", "bubble"]
Handler = Callable[["Event"], Any]
#: node id -> event type -> listener. Capture listeners are keyed
#: ``"capture:<type>"`` so one mapping describes the whole tree.
Listeners = dict[str, dict[str, Handler]]


@dataclass
class Event:
    """A DOM-like event."""

    type: str
    bubbles: bool = True
    cancelable: bool = True
    target: str | None = None
    phase: Phase = "target"
    default_prevented: bool = False
    propagation_stopped: bool = False
    immediate_stopped: bool = False
    path: tuple[str, ...] = field(default_factory=tuple)

    def preventDefault(self) -> None:
        """Cancel the backend's default action (when *cancelable*)."""
        if self.cancelable:
            self.default_prevented = True

    def stopPropagation(self) -> None:
        """Do not dispatch to the remaining nodes."""
        self.propagation_stopped = True

    def stopImmediatePropagation(self) -> None:
        """Stop after the current listener."""
        self.propagation_stopped = True
        self.immediate_stopped = True


@dataclass
class PointerEvent(Event):
    """A mouse, pen or touch pointer."""

    x: float = 0.0
    y: float = 0.0
    button: int = 0
    buttons: int = 0
    pointer_id: int = 0
    pointer_type: str = "mouse"
    modifiers: frozenset[str] = frozenset()


@dataclass
class MouseEvent(PointerEvent):
    """A pointer event with click counters."""

    detail: int = 0


@dataclass
class WheelEvent(MouseEvent):
    """A scroll wheel event."""

    delta_x: float = 0.0
    delta_y: float = 0.0


@dataclass
class KeyboardEvent(Event):
    """A key event."""

    key: str = ""
    code: str = ""
    repeat: bool = False
    modifiers: frozenset[str] = frozenset()


@dataclass
class TouchPoint:
    """One finger of a touch event, in the target's local coordinates."""

    identifier: int = 0
    x: float = 0.0
    y: float = 0.0


@dataclass
class TouchEvent(Event):
    """A touch event: every active finger plus the ones that changed."""

    touches: tuple[TouchPoint, ...] = ()
    changed_touches: tuple[TouchPoint, ...] = ()


@dataclass
class FocusEvent(Event):
    """A focus/blur/focusin/focusout event."""

    related_target: str | None = None


@dataclass
class InputEvent(Event):
    """An input/beforeinput event from a text field."""

    data: str | None = None
    input_type: str = ""


@dataclass
class CompositionEvent(Event):
    """An IME composition event."""

    data: str = ""


@dataclass
class ClipboardEvent(Event):
    """A copy/cut/paste event."""

    data: str = ""


@dataclass
class DragEvent(PointerEvent):
    """An HTML5 drag-and-drop event."""

    data: str = ""


@dataclass
class ScrollEvent(Event):
    """A scroll event on a scrollable host."""

    scroll_x: float = 0.0
    scroll_y: float = 0.0


@dataclass
class AnimationEvent(Event):
    """An animationstart/end/iteration event."""

    animation_name: str = ""
    elapsed_time: float = 0.0


@dataclass
class TransitionEvent(Event):
    """A transitionrun/end/cancel event."""

    property_name: str = ""
    elapsed_time: float = 0.0


@dataclass
class DispatchResult:
    """What :func:`dispatch` observed."""

    calls: int = 0
    default_prevented: bool = False


def dispatch(event: Event, path: list[str], listeners: Listeners) -> DispatchResult:
    """Run *event* along *path* (target first) with DOM semantics.

    Capture listeners run root -> target first, then the target's listeners,
    then bubble listeners target -> root when ``event.bubbles`` is true.
    """
    event.path = tuple(path)
    result = DispatchResult()
    if not path:
        return result
    event.target = path[0]
    for node in reversed(path[1:]):
        event.phase = "capture"
        _run(event, node, f"capture:{event.type}", listeners, result)
        if event.propagation_stopped:
            return _finish(event, result)
    event.phase = "target"
    _run(event, path[0], event.type, listeners, result)
    if event.bubbles and not event.propagation_stopped:
        for node in path[1:]:
            event.phase = "bubble"
            _run(event, node, event.type, listeners, result)
            if event.propagation_stopped:
                break
    return _finish(event, result)


def _run(
    event: Event,
    node: str,
    key: str,
    listeners: Listeners,
    result: DispatchResult,
) -> None:
    handler = listeners.get(node, {}).get(key)
    if handler is None:
        return
    handler(event)
    result.calls += 1
    if event.immediate_stopped:
        event.propagation_stopped = True


def _finish(event: Event, result: DispatchResult) -> DispatchResult:
    result.default_prevented = event.default_prevented
    return result
