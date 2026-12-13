"""Headless backend and backend conformance kit for Ruo."""

from __future__ import annotations

import math
from collections.abc import Mapping
from dataclasses import dataclass, field
from typing import Any

from ruo.events import (
    AnimationEvent,
    ClipboardEvent,
    CompositionEvent,
    DispatchResult,
    DragEvent,
    Event,
    FocusEvent,
    InputEvent,
    KeyboardEvent,
    Listeners,
    MouseEvent,
    PointerCapture,
    PointerEvent,
    ScrollEvent,
    TouchEvent,
    TouchPoint,
    TransitionEvent,
    WheelEvent,
    dispatch,
    listenersFromProps,
)
from ruo.layout import Frame, Size
from ruo.style import Style

__all__ = ["HeadlessBackend", "Node", "TextNode", "toDict"]


@dataclass
class TextNode:
    """A text node recorded by the headless backend."""

    text: str
    frame: Frame | None = None


@dataclass
class Node:
    """A host node recorded by the headless backend."""

    kind: str
    props: Mapping[str, Any] = field(default_factory=dict)
    children: list[Node | TextNode] = field(default_factory=list)
    frame: Frame | None = None
    # Kept out of repr/equality: it links back to the parent tree.
    parent: Node | None = field(default=None, repr=False, compare=False)


class HeadlessBackend:
    """Host backend that keeps the tree in memory for tests."""

    name = "headless"

    @property
    def capture(self) -> PointerCapture:
        """Implicit pointer capture, created on first use."""
        capture: PointerCapture | None = self.__dict__.get("_capture")
        if capture is None:
            capture = PointerCapture()
            self._capture = capture
        return capture

    def _index(self) -> dict[int, Node]:
        """Created nodes by object id, created on first use (subclasses
        may skip ``__init__``)."""
        index: dict[int, Node] | None = self.__dict__.get("_byId")
        if index is None:
            index = {}
            self._byId = index
        return index

    def createRoot(self) -> Node:
        node = Node("root")
        self._index()[id(node)] = node
        return node

    def createInstance(self, kind: str, props: Mapping[str, Any]) -> Node:
        from ruo.host import hostFactory

        factory = hostFactory(kind)
        if factory is not None:
            # A plugin provides the node for a kind this backend lacks.
            from typing import cast

            return cast(Node, factory(dict(props)))
        node = Node(kind, dict(props))
        self._index()[id(node)] = node
        return node

    def updateInstance(
        self, node: Node, props: Mapping[str, Any], previous: Mapping[str, Any]
    ) -> None:
        node.props = dict(props)

    def appendChild(self, parent: Node, child: Node | TextNode) -> None:
        for index, existing in enumerate(parent.children):
            if existing is child:
                del parent.children[index]
                break
        parent.children.append(child)
        if isinstance(child, Node):
            child.parent = parent

    def removeChild(self, parent: Node, child: Node | TextNode) -> None:
        parent.children.remove(child)
        if isinstance(child, Node) and child.parent is parent:
            child.parent = None

    def createText(self, text: str) -> TextNode:
        return TextNode(text)

    def updateText(self, node: TextNode, text: str) -> None:
        node.text = text

    def setFrame(self, node: Node | TextNode, frame: Frame) -> None:
        node.frame = frame

    # -- events ------------------------------------------------------------

    def _path(self, node: Node) -> list[str]:
        path: list[str] = []
        current: Node | None = node
        while current is not None:
            path.append(str(id(current)))
            current = current.parent
        return path

    def dispatch(self, node: Node, event: Event) -> DispatchResult:
        """Dispatch *event* on *node* with implicit pointer capture."""
        path = self._path(node)
        if isinstance(event, PointerEvent):
            pointerId = event.pointer_id
            if event.type == "pointerdown":
                self.capture.press(pointerId, path)
            elif event.type in ("pointermove", "pointerup", "pointercancel"):
                path = self.capture.route(pointerId, path)
                if event.type in ("pointerup", "pointercancel"):
                    self.capture.release(pointerId)
        listeners: Listeners = {}
        index = self._index()
        for nodeId in path:
            target = index.get(int(nodeId))
            if target is None:
                continue
            found = listenersFromProps(target.props)
            if found:
                listeners[nodeId] = found
        return dispatch(event, path, listeners)

    def pointer(
        self,
        node: Node,
        eventType: str,
        x: float = 0.0,
        y: float = 0.0,
        **fields: Any,
    ) -> DispatchResult:
        """Send a pointer/mouse/wheel event to *node* (see :data:`ruo.events.EVENT_PROPS`)."""
        event: Event
        if eventType == "wheel":
            event = WheelEvent(eventType, x=x, y=y, **fields)
        elif eventType in {"mousedown", "mouseup", "mousemove", "dblclick", "contextmenu"}:
            event = MouseEvent(eventType, x=x, y=y, **fields)
        else:
            event = PointerEvent(eventType, x=x, y=y, **fields)
        return self.dispatch(node, event)

    def key(
        self,
        node: Node,
        eventType: str = "keydown",
        key: str = "",
        code: str = "",
        repeat: bool = False,
        modifiers: frozenset[str] | set[str] = frozenset(),
        **fields: Any,
    ) -> DispatchResult:
        """Send a keyboard event to *node*."""
        return self.dispatch(
            node,
            KeyboardEvent(
                eventType,
                key=key,
                code=code,
                repeat=repeat,
                modifiers=frozenset(modifiers),
                **fields,
            ),
        )

    def focus(
        self,
        node: Node,
        eventType: str = "focus",
        related: str | None = None,
    ) -> DispatchResult:
        """Send focus/blur/focusin/focusout to *node*."""
        return self.dispatch(node, FocusEvent(eventType, related_target=related))

    def input(
        self,
        node: Node,
        data: str | None = None,
        inputType: str = "insertText",
        eventType: str = "input",
        isComposing: bool = False,
    ) -> DispatchResult:
        """Send input/beforeinput/change to *node*."""
        return self.dispatch(
            node,
            InputEvent(
                eventType,
                data=data,
                input_type=inputType,
                is_composing=isComposing,
            ),
        )

    def composition(
        self,
        node: Node,
        eventType: str = "compositionupdate",
        data: str = "",
    ) -> DispatchResult:
        """Send an IME composition event to *node*."""
        return self.dispatch(node, CompositionEvent(eventType, data=data))

    def touch(
        self,
        node: Node,
        eventType: str = "touchstart",
        touches: tuple[TouchPoint, ...] = (),
        changedTouches: tuple[TouchPoint, ...] = (),
        targetTouches: tuple[TouchPoint, ...] = (),
        modifiers: frozenset[str] | set[str] = frozenset(),
    ) -> DispatchResult:
        """Send a touch event to *node*."""
        return self.dispatch(
            node,
            TouchEvent(
                eventType,
                touches=touches,
                changed_touches=changedTouches,
                target_touches=targetTouches,
                modifiers=frozenset(modifiers),
            ),
        )

    def clipboard(
        self,
        node: Node,
        eventType: str = "copy",
        data: str = "",
        types: tuple[str, ...] = (),
    ) -> DispatchResult:
        """Send copy/cut/paste to *node*."""
        return self.dispatch(node, ClipboardEvent(eventType, data=data, types=types))

    def drag(
        self,
        node: Node,
        eventType: str = "dragstart",
        x: float = 0.0,
        y: float = 0.0,
        data: str = "",
        types: tuple[str, ...] = (),
        dropEffect: str = "",
        effectAllowed: str = "",
    ) -> DispatchResult:
        """Send an HTML5 drag-and-drop event to *node*."""
        return self.dispatch(
            node,
            DragEvent(
                eventType,
                x=x,
                y=y,
                data=data,
                types=types,
                drop_effect=dropEffect,
                effect_allowed=effectAllowed,
            ),
        )

    def scroll(
        self,
        node: Node,
        x: float = 0.0,
        y: float = 0.0,
        eventType: str = "scroll",
    ) -> DispatchResult:
        """Send a scroll event carrying the new offsets to *node*."""
        return self.dispatch(node, ScrollEvent(eventType, scroll_x=x, scroll_y=y))

    def animation(
        self,
        node: Node,
        eventType: str = "animationstart",
        name: str = "",
        elapsed: float = 0.0,
        pseudo: str = "",
    ) -> DispatchResult:
        """Send an animation event to *node*."""
        return self.dispatch(
            node,
            AnimationEvent(
                eventType,
                animation_name=name,
                elapsed_time=elapsed,
                pseudo_element=pseudo,
            ),
        )

    def transition(
        self,
        node: Node,
        eventType: str = "transitionrun",
        name: str = "",
        elapsed: float = 0.0,
        pseudo: str = "",
    ) -> DispatchResult:
        """Send a transition event to *node*."""
        return self.dispatch(
            node,
            TransitionEvent(
                eventType,
                property_name=name,
                elapsed_time=elapsed,
                pseudo_element=pseudo,
            ),
        )

    def measureText(self, text: str, style: Style, maxWidth: float) -> Size:
        charWidth = style.fontSize or 8.0
        lineHeight = style.lineHeight if isinstance(style.lineHeight, (int, float)) else 16.0
        width = len(text) * charWidth
        lines = 1
        if maxWidth > 0:
            width = min(width, maxWidth)
            lines = max(1, math.ceil(len(text) * charWidth / maxWidth))
        return Size(width, lines * float(lineHeight))


def toDict(node: Node | TextNode) -> Any:
    """Serialize a headless node for assertions."""
    if isinstance(node, TextNode):
        return node.text
    return {
        "kind": node.kind,
        "props": dict(node.props),
        "children": [toDict(child) for child in node.children],
    }
