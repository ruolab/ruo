"""DOM-like events: payloads, propagation path and dispatch.

Backends translate native input into these events plus a path of node ids
(target first, root last); :func:`dispatch` then runs capture, target and
bubble listeners with the same semantics as the DOM.
"""

from __future__ import annotations

from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass, field, fields
from typing import Any, Literal

__all__ = [
    "EVENT_DEFAULTS",
    "EVENT_PROPS",
    "AnimationEvent",
    "ClipboardEvent",
    "CompositionEvent",
    "DispatchResult",
    "DragEvent",
    "Event",
    "FocusEvent",
    "GestureEvent",
    "InputEvent",
    "KeyboardEvent",
    "Listeners",
    "MouseEvent",
    "PointerCapture",
    "PointerEvent",
    "ScrollEvent",
    "TouchEvent",
    "TouchPoint",
    "TransitionEvent",
    "WheelEvent",
    "dispatch",
    "hoverEvents",
    "listenersFromProps",
]

Phase = Literal["capture", "target", "bubble"]
Handler = Callable[["Event"], Any]
#: node id -> event type -> listener. Capture listeners are keyed
#: ``"capture:<type>"`` so one mapping describes the whole tree.
Listeners = dict[str, dict[str, Handler]]

#: Host prop -> dispatched event type. Capture props use the ``capture:``
#: prefix understood by :func:`dispatch`.
EVENT_PROPS: dict[str, str] = {
    "onPointerDown": "pointerdown",
    "onPointerMove": "pointermove",
    "onPointerUp": "pointerup",
    "onPointerCancel": "pointercancel",
    "onMouseDown": "mousedown",
    "onMouseUp": "mouseup",
    "onMouseMove": "mousemove",
    "onDblClick": "dblclick",
    "onContextMenu": "contextmenu",
    "onWheel": "wheel",
    "onAuxClick": "auxclick",
    # Hover transitions, see :func:`hoverEvents`.
    "onPointerOver": "pointerover",
    "onPointerOut": "pointerout",
    "onPointerEnter": "pointerenter",
    "onPointerLeave": "pointerleave",
    "onMouseOver": "mouseover",
    "onMouseOut": "mouseout",
    "onMouseEnter": "mouseenter",
    "onMouseLeave": "mouseleave",
    "onPointerDownCapture": "capture:pointerdown",
    "onPointerMoveCapture": "capture:pointermove",
    "onPointerUpCapture": "capture:pointerup",
    "onPointerCancelCapture": "capture:pointercancel",
    "onMouseDownCapture": "capture:mousedown",
    "onMouseUpCapture": "capture:mouseup",
    "onMouseMoveCapture": "capture:mousemove",
    "onDblClickCapture": "capture:dblclick",
    "onContextMenuCapture": "capture:contextmenu",
    "onWheelCapture": "capture:wheel",
    # Keyboard
    "onKeyDown": "keydown",
    "onKeyUp": "keyup",
    "onKeyDownCapture": "capture:keydown",
    "onKeyUpCapture": "capture:keyup",
    # Focus. ``onFocus`` stays the framework's boolean focus-state callback;
    # the DOM-shaped FocusEvent uses ``onFocusEvent`` (same convention as the
    # other props whose legacy signature is not event-shaped).
    "onFocusEvent": "focus",
    "onBlur": "blur",
    "onFocusIn": "focusin",
    "onFocusOut": "focusout",
    "onFocusEventCapture": "capture:focus",
    "onBlurCapture": "capture:blur",
    "onFocusInCapture": "capture:focusin",
    "onFocusOutCapture": "capture:focusout",
    # Form. ``onChange``/``onSubmit`` keep their framework value-based
    # signatures; the DOM-shaped variants are suffixed with ``Event``.
    "onInput": "input",
    "onBeforeInput": "beforeinput",
    "onChangeEvent": "change",
    "onSubmitEvent": "submit",
    "onReset": "reset",
    "onInvalid": "invalid",
    "onInputCapture": "capture:input",
    "onBeforeInputCapture": "capture:beforeinput",
    "onChangeEventCapture": "capture:change",
    "onSubmitEventCapture": "capture:submit",
    "onResetCapture": "capture:reset",
    "onInvalidCapture": "capture:invalid",
    # Composition (IME)
    "onCompositionStart": "compositionstart",
    "onCompositionUpdate": "compositionupdate",
    "onCompositionEnd": "compositionend",
    "onCompositionStartCapture": "capture:compositionstart",
    "onCompositionUpdateCapture": "capture:compositionupdate",
    "onCompositionEndCapture": "capture:compositionend",
    # Touch
    "onTouchStart": "touchstart",
    "onTouchMove": "touchmove",
    "onTouchEnd": "touchend",
    "onTouchCancel": "touchcancel",
    "onTouchStartCapture": "capture:touchstart",
    "onTouchMoveCapture": "capture:touchmove",
    "onTouchEndCapture": "capture:touchend",
    "onTouchCancelCapture": "capture:touchcancel",
    # Touch gestures, recognized from the pointer/touch streams by the
    # backends (see ``ruo.gestures.GestureDetector``).
    "onTap": "tap",
    "onDoubleTap": "doubletap",
    "onLongPress": "longpress",
    "onPan": "pan",
    "onSwipe": "swipe",
    "onPinch": "pinch",
    "onRotate": "rotate",
    # Clipboard
    "onCopy": "copy",
    "onCut": "cut",
    "onPaste": "paste",
    "onCopyCapture": "capture:copy",
    "onCutCapture": "capture:cut",
    "onPasteCapture": "capture:paste",
    # HTML5 drag and drop. ``onDragStart``/``onDrag``/``onDragEnd`` belong to
    # the motion gesture API, so the DOM variants carry an ``Event`` suffix.
    "onDragStartEvent": "dragstart",
    "onDragEvent": "drag",
    "onDragEnter": "dragenter",
    "onDragOver": "dragover",
    "onDragLeave": "dragleave",
    "onDrop": "drop",
    "onDragEndEvent": "dragend",
    "onDragStartEventCapture": "capture:dragstart",
    "onDragEventCapture": "capture:drag",
    "onDragEnterCapture": "capture:dragenter",
    "onDragOverCapture": "capture:dragover",
    "onDragLeaveCapture": "capture:dragleave",
    "onDropCapture": "capture:drop",
    "onDragEndEventCapture": "capture:dragend",
    # Scroll
    "onScroll": "scroll",
    "onScrollEnd": "scrollend",
    "onScrollCapture": "capture:scroll",
    "onScrollEndCapture": "capture:scrollend",
    # Animation
    "onAnimationStart": "animationstart",
    "onAnimationEnd": "animationend",
    "onAnimationIteration": "animationiteration",
    "onAnimationCancel": "animationcancel",
    "onAnimationStartCapture": "capture:animationstart",
    "onAnimationEndCapture": "capture:animationend",
    "onAnimationIterationCapture": "capture:animationiteration",
    "onAnimationCancelCapture": "capture:animationcancel",
    # Transition
    "onTransitionRun": "transitionrun",
    "onTransitionStart": "transitionstart",
    "onTransitionEnd": "transitionend",
    "onTransitionCancel": "transitioncancel",
    "onTransitionRunCapture": "capture:transitionrun",
    "onTransitionStartCapture": "capture:transitionstart",
    "onTransitionEndCapture": "capture:transitionend",
    "onTransitionCancelCapture": "capture:transitioncancel",
}

#: DOM ``bubbles``/``cancelable`` defaults per event type. Constructors may
#: still override them explicitly; ``None`` means "use the DOM default".
EVENT_DEFAULTS: dict[str, tuple[bool, bool]] = {
    "pointerenter": (False, False),
    "pointerleave": (False, False),
    "mouseenter": (False, False),
    "mouseleave": (False, False),
    "pointerrawupdate": (True, False),
    "pointercancel": (True, False),
    "gotpointercapture": (True, False),
    "lostpointercapture": (True, False),
    "focus": (False, False),
    "blur": (False, False),
    "focusin": (True, False),
    "focusout": (True, False),
    "input": (True, False),
    "beforeinput": (True, True),
    "change": (True, False),
    "submit": (True, True),
    "reset": (True, True),
    "invalid": (True, False),
    "compositionstart": (True, True),
    "compositionupdate": (True, False),
    "compositionend": (True, False),
    "touchstart": (True, True),
    "touchmove": (True, True),
    "touchend": (True, True),
    "touchcancel": (True, False),
    "tap": (True, False),
    "doubletap": (True, False),
    "longpress": (True, False),
    "pan": (True, False),
    "swipe": (True, False),
    "pinch": (True, False),
    "rotate": (True, False),
    "copy": (True, True),
    "cut": (True, True),
    "paste": (True, True),
    "dragstart": (True, True),
    "drag": (True, True),
    "dragenter": (True, True),
    "dragover": (True, True),
    "dragleave": (True, False),
    "drop": (True, True),
    "dragend": (True, False),
    "scroll": (False, False),
    "scrollend": (False, False),
    "animationstart": (True, False),
    "animationend": (True, False),
    "animationiteration": (True, False),
    "animationcancel": (True, False),
    "transitionrun": (True, False),
    "transitionstart": (True, False),
    "transitionend": (True, False),
    "transitioncancel": (True, False),
}


def listenersFromProps(props: Mapping[str, Any]) -> dict[str, Handler]:
    """The event listeners declared by host *props*, keyed by event type."""
    # Props hold a handful of keys while EVENT_PROPS holds ~100, and no two
    # props share an event type, so walking the props gives the same result.
    listeners: dict[str, Handler] = {}
    for prop, handler in props.items():
        eventType = EVENT_PROPS.get(prop)
        if eventType is not None and callable(handler):
            listeners[eventType] = handler
    return listeners


@dataclass
class PointerCapture:
    """Implicit pointer capture: the node pressed receives move/up until release.

    Paths are target-first node ids, exactly like the ``path`` argument of
    :func:`dispatch`. One entry is kept per pointer id so touch pointers do not
    overwrite each other.
    """

    paths: dict[int, tuple[str, ...]] = field(default_factory=dict)

    def press(self, pointer_id: int, path: Sequence[str]) -> None:
        """Remember *path* as the capture target of *pointer_id*."""
        self.paths[pointer_id] = tuple(path)

    def route(self, pointer_id: int, path: Sequence[str]) -> list[str]:
        """*path* when nothing is captured, else the captured path."""
        captured = self.paths.get(pointer_id)
        return list(captured) if captured else list(path)

    def release(self, pointer_id: int) -> None:
        """Drop the capture of *pointer_id*, if any."""
        self.paths.pop(pointer_id, None)


@dataclass
class Event:
    """A DOM-like event."""

    type: str
    bubbles: bool | None = None
    cancelable: bool | None = None
    target: str | None = None
    phase: Phase = "target"
    default_prevented: bool = False
    propagation_stopped: bool = False
    immediate_stopped: bool = False
    path: tuple[str, ...] = field(default_factory=tuple)

    def __post_init__(self) -> None:
        bubbles, cancelable = EVENT_DEFAULTS.get(self.type, (True, True))
        if self.bubbles is None:
            self.bubbles = bubbles
        if self.cancelable is None:
            self.cancelable = cancelable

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
    """A mouse, pen or touch pointer.

    ``x``/``y`` are local to the event target; ``page_x``/``page_y`` are the
    window (document) coordinates, stable while a dragged handle moves.
    """

    x: float = 0.0
    y: float = 0.0
    page_x: float = 0.0
    page_y: float = 0.0
    button: int = 0
    buttons: int = 0
    pointer_id: int = 0
    pointer_type: str = "mouse"
    modifiers: frozenset[str] = frozenset()
    related_target: str | None = None


@dataclass
class MouseEvent(PointerEvent):
    """A pointer event with click counters."""

    detail: int = 0


@dataclass
class WheelEvent(MouseEvent):
    """A scroll wheel event."""

    delta_x: float = 0.0
    delta_y: float = 0.0
    delta_z: float = 0.0
    delta_mode: int = 0


@dataclass
class KeyboardEvent(Event):
    """A key event."""

    key: str = ""
    code: str = ""
    repeat: bool = False
    modifiers: frozenset[str] = frozenset()
    location: int = 0
    is_composing: bool = False


@dataclass
class TouchPoint:
    """One finger of a touch event, in the target's local coordinates."""

    identifier: int = 0
    x: float = 0.0
    y: float = 0.0
    radius_x: float = 0.0
    radius_y: float = 0.0
    force: float = 0.5
    rotation_angle: float = 0.0
    touch_type: str = "direct"


@dataclass
class TouchEvent(Event):
    """A touch event: every active finger plus the ones that changed."""

    touches: tuple[TouchPoint, ...] = ()
    changed_touches: tuple[TouchPoint, ...] = ()
    target_touches: tuple[TouchPoint, ...] = ()
    modifiers: frozenset[str] = frozenset()


@dataclass
class GestureEvent(Event):
    """A recognized touch gesture (tap, longpress, pan, swipe, pinch, rotate)."""

    x: float = 0.0
    y: float = 0.0
    delta_x: float = 0.0
    delta_y: float = 0.0
    velocity_x: float = 0.0
    velocity_y: float = 0.0
    scale: float = 1.0
    rotation: float = 0.0
    direction: str = ""
    duration: float = 0.0
    pointer_id: int = 0


@dataclass
class FocusEvent(Event):
    """A focus/blur/focusin/focusout event."""

    related_target: str | None = None


@dataclass
class InputEvent(Event):
    """An input/beforeinput event from a text field."""

    data: str | None = None
    input_type: str = ""
    is_composing: bool = False
    data_transfer: Any = None


@dataclass
class CompositionEvent(Event):
    """An IME composition event."""

    data: str = ""


@dataclass
class ClipboardEvent(Event):
    """A copy/cut/paste event."""

    data: str = ""
    types: tuple[str, ...] = ()


@dataclass
class DragEvent(PointerEvent):
    """An HTML5 drag-and-drop event."""

    data: str = ""
    types: tuple[str, ...] = ()
    drop_effect: str = ""
    effect_allowed: str = ""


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
    pseudo_element: str = ""


@dataclass
class TransitionEvent(Event):
    """A transitionrun/end/cancel event."""

    property_name: str = ""
    elapsed_time: float = 0.0
    pseudo_element: str = ""


@dataclass
class DispatchResult:
    """What :func:`dispatch` observed."""

    calls: int = 0
    default_prevented: bool = False


def hoverEvents(
    event: PointerEvent, previous: Sequence[str], current: Sequence[str]
) -> list[tuple[Event, list[str]]]:
    """The over/out/enter/leave events a pointer move from *previous* to *current* fires.

    Paths are target-first. Returns ``(event, path)`` pairs in DOM order:
    ``pointerout``, ``pointerleave`` (deepest first), ``mouseout``, ``mouseleave``,
    then ``pointerover``, ``pointerenter`` (outermost first), ``mouseover``,
    ``mouseenter``. Enter/leave only reach the nodes the pointer entered or left.
    """
    if list(previous[:1]) == list(current[:1]):
        return []
    kept = set(previous) & set(current)
    left = [index for index, node in enumerate(previous) if node not in kept]
    entered = [index for index, node in enumerate(current) if node not in kept]
    pairs: list[tuple[Event, list[str]]] = []
    # Shared payload of every fired event, built once: a pointer move that
    # crosses a boundary fires up to 8 events.
    base = {item.name: getattr(event, item.name) for item in fields(PointerEvent)}
    base.pop("path", None)
    base.pop("immediate_stopped", None)

    def fire(kind: str, path: Sequence[str], mouse: bool) -> None:
        values = dict(base)
        values.update(
            type=kind,
            bubbles=None,
            cancelable=None,
            target=None,
            phase="target",
            default_prevented=False,
            propagation_stopped=False,
        )
        pairs.append(((MouseEvent if mouse else PointerEvent)(**values), list(path)))

    if previous:
        for prefix, mouse in (("pointer", False), ("mouse", True)):
            fire(f"{prefix}out", previous, mouse)
            for index in left:
                fire(f"{prefix}leave", previous[index:], mouse)
    if current:
        for prefix, mouse in (("pointer", False), ("mouse", True)):
            fire(f"{prefix}over", current, mouse)
            for index in reversed(entered):
                fire(f"{prefix}enter", current[index:], mouse)
    return pairs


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
    if not listeners:
        return _finish(event, result)
    for node in reversed(path[1:]):
        event.phase = "capture"
        _run(event, node, f"capture:{event.type}", listeners, result)
        if event.propagation_stopped:
            return _finish(event, result)
    event.phase = "target"
    _run(event, path[0], f"capture:{event.type}", listeners, result)
    if not event.immediate_stopped:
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
    # No default {} here: a miss must not allocate on the hot path.
    nodeListeners = listeners.get(node)
    if nodeListeners is None:
        return
    handler = nodeListeners.get(key)
    if handler is None:
        return
    handler(event)
    result.calls += 1
    if event.immediate_stopped:
        event.propagation_stopped = True


def _finish(event: Event, result: DispatchResult) -> DispatchResult:
    result.default_prevented = event.default_prevented
    return result
