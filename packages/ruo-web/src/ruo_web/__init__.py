"""Web backend for Ruo: a serializable host tree rendered as DOM by a browser.

The Python app owns the state; the browser only paints the tree it receives and
sends events back. This module contains the backend itself, the server lives in
:mod:`ruo_web.server`.
"""

from __future__ import annotations

import itertools
from collections.abc import Mapping
from dataclasses import dataclass, field
from typing import Any

from ruo.events import (
    EVENT_PROPS,
    AnimationEvent,
    ClipboardEvent,
    CompositionEvent,
    DragEvent,
    Event,
    FocusEvent,
    InputEvent,
    KeyboardEvent,
    MouseEvent,
    PointerEvent,
    ScrollEvent,
    TouchEvent,
    TouchPoint,
    TransitionEvent,
    WheelEvent,
)
from ruo.layout import Frame, Size
from ruo.style import Style

__all__ = ["WebBackend", "WebNode", "WebText", "serialize"]

_nextId = itertools.count(1)

#: DOM event types built as :class:`ruo.events.MouseEvent` (not pointer).
_MOUSE_EVENTS = {"mousedown", "mouseup", "mousemove", "dblclick", "contextmenu"}
_KEYBOARD_EVENTS = {"keydown", "keyup"}
_FOCUS_EVENTS = {"focus", "blur", "focusin", "focusout"}
_INPUT_EVENTS = {"input", "beforeinput", "change"}
_COMPOSITION_EVENTS = {"compositionstart", "compositionupdate", "compositionend"}
_TOUCH_EVENTS = {"touchstart", "touchmove", "touchend", "touchcancel"}
_CLIPBOARD_EVENTS = {"copy", "cut", "paste"}
_DRAG_EVENTS = {"dragstart", "drag", "dragenter", "dragover", "dragleave", "drop", "dragend"}
_ANIMATION_EVENTS = {"animationstart", "animationend", "animationiteration", "animationcancel"}
_TRANSITION_EVENTS = {"transitionrun", "transitionstart", "transitionend", "transitioncancel"}


def _number(value: Any, default: float = 0.0) -> float:
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        return float(value)
    return default


def _integer(value: Any, default: int = 0) -> int:
    if isinstance(value, int) and not isinstance(value, bool):
        return value
    return default


def _modifiers(payload: Mapping[str, Any]) -> frozenset[str]:
    """DOM modifier names from the browser's boolean flags."""
    keys = {"ctrlKey": "Control", "shiftKey": "Shift", "altKey": "Alt", "metaKey": "Meta"}
    return frozenset(name for key, name in keys.items() if payload.get(key))


def _strings(value: Any) -> tuple[str, ...]:
    if not isinstance(value, list):
        return ()
    return tuple(item for item in value if isinstance(item, str))


def _touchPoints(value: Any) -> tuple[TouchPoint, ...]:
    if not isinstance(value, list):
        return ()
    points: list[TouchPoint] = []
    for item in value:
        if not isinstance(item, Mapping):
            continue
        points.append(
            TouchPoint(
                identifier=_integer(item.get("identifier")),
                x=_number(item.get("x")),
                y=_number(item.get("y")),
                radius_x=_number(item.get("radiusX")),
                radius_y=_number(item.get("radiusY")),
                force=_number(item.get("force"), 0.5),
                rotation_angle=_number(item.get("rotationAngle")),
                touch_type=str(item.get("touchType") or "direct"),
            )
        )
    return tuple(points)


@dataclass
class WebText:
    """A text node in the web host tree."""

    text: str
    id: int = field(default_factory=lambda: next(_nextId))


@dataclass
class WebNode:
    """A host node in the web tree, rendered as a DOM element."""

    kind: str
    props: dict[str, Any] = field(default_factory=dict)
    children: list[WebNode | WebText] = field(default_factory=list)
    frame: Frame | None = None
    id: int = field(default_factory=lambda: next(_nextId))
    parent: WebNode | None = field(default=None, repr=False)


# Ruo logical shorthands that are not CSS property names as-is.
_CSS_NAMES = {
    "marginHorizontal": "margin-inline",
    "marginVertical": "margin-block",
    "marginStart": "margin-inline-start",
    "marginEnd": "margin-inline-end",
    "paddingHorizontal": "padding-inline",
    "paddingVertical": "padding-block",
    "paddingStart": "padding-inline-start",
    "paddingEnd": "padding-inline-end",
}


# CSS properties whose values are plain numbers, never lengths.
_UNITLESS = {
    "aspect-ratio",
    "column-count",
    "flex",
    "flex-grow",
    "flex-shrink",
    "font-weight",
    "grid-column",
    "grid-row",
    "line-clamp",
    "opacity",
    "order",
    "orphans",
    "widows",
    "z-index",
}


def _cssValue(prop: str, value: Any) -> Any:
    """A Style value as CSS: bare numbers become px lengths."""
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        if prop in _UNITLESS:
            return value
        return f"{value}px"
    return value


def _styleToCss(style: Style) -> dict[str, Any]:
    """Map a Ruo Style to CSS declarations the browser understands."""
    css: dict[str, Any] = {}
    for name, value in vars(style).items():
        if value is None:
            continue
        if name == "display" and value == "flex":
            css["display"] = "flex"
            continue
        if name == "lineClamp":
            # The browser's line clamp is the -webkit-box idiom, not the
            # standard `line-clamp` property.
            css["-webkit-line-clamp"] = str(value)
            css["display"] = "-webkit-box"
            css["-webkit-box-orient"] = "vertical"
            css["overflow"] = "hidden"
            continue
        if name in {"overflowX", "overflowY"}:
            css[f"overflow-{name[-1].lower()}"] = value
            continue
        if name in _CSS_NAMES:
            css[_CSS_NAMES[name]] = _cssValue(_CSS_NAMES[name], value)
            continue
        prop = "".join("-" + char.lower() if char.isupper() else char for char in name)
        css[prop] = _cssValue(prop, value)
    if "border-style" not in css and ("border-width" in css or "border-color" in css):
        # Ruo paints a border whenever a width or color is set; CSS needs a style.
        css["border-style"] = "solid"
    return css


def _serializeNode(node: WebNode | WebText) -> dict[str, Any]:
    if isinstance(node, WebText):
        return {"id": node.id, "text": node.text}
    style = node.props.get("style")
    pressable = callable(node.props.get("onPress"))
    eventTypes: list[str] = []
    for prop, eventType in EVENT_PROPS.items():
        if not callable(node.props.get(prop)):
            continue
        base = eventType.removeprefix("capture:")
        if base not in eventTypes:
            eventTypes.append(base)
    data: dict[str, Any] = {
        "id": node.id,
        "kind": node.kind,
        "children": [_serializeNode(child) for child in node.children],
    }
    className = node.props.get("className")
    if isinstance(className, str) and className.strip():
        # The browser applies the class CSS itself (media queries included);
        # only the element's own inline style is sent along.
        data["className"] = className
        inline = node.props.get("_inline")
        css = _styleToCss(inline) if isinstance(inline, Style) else {}
        if node.kind == "Text":
            css.setdefault("white-space", "pre-wrap")
        if css:
            data["css"] = css
    elif isinstance(style, Style):
        css = _styleToCss(style)
        if node.kind == "Text":
            # Ruo keeps the text as written and uses a 1.4 line box.
            css.setdefault("white-space", "pre-wrap")
            css.setdefault("line-height", 1.4)
        elif node.kind in ("Input", "TextInput"):
            css.setdefault("line-height", 1.4)
        else:
            # Ruo boxes are flex containers, column by default (CSS divs are
            # block): mirror the layout engine so the browser lays out the same.
            css.setdefault("display", "flex")
            if css["display"] == "flex":
                css.setdefault("flex-direction", "column")
            css.setdefault("position", "relative")
        css.setdefault("box-sizing", "border-box")
        data["css"] = css
    if pressable:
        data["press"] = True
    if eventTypes:
        data["events"] = eventTypes
    role = node.props.get("_role")
    if role:
        data["role"] = str(role)
    from ruo.a11y import semanticsOf, webAria

    semantics = semanticsOf(node.kind, node.props, node.children)
    if semantics is not None:
        data["aria"] = webAria(semantics)
    clipboard = node.props.get("clipboard")
    if isinstance(clipboard, str) and clipboard:
        # The app's selection, so a copy event can fill the system clipboard.
        data["clipboard"] = clipboard
    if node.kind in ("Input", "TextInput"):
        data["value"] = str(node.props.get("value") or "")
        data["placeholder"] = str(node.props.get("placeholder") or "")
        if node.props.get("autoFocus"):
            data["autoFocus"] = True
        if callable(node.props.get("onChange")):
            data["change"] = True
    for name in ("src", "href"):
        if node.props.get(name) is not None:
            data[name] = str(node.props[name])
    if node.frame is not None:
        data["frame"] = [node.frame.x, node.frame.y, node.frame.width, node.frame.height]
    return data


def serialize(root: WebNode) -> dict[str, Any]:
    """The JSON tree sent to the browser."""
    return _serializeNode(root)


class WebBackend:
    """Host backend that keeps a serializable tree for the browser."""

    name = "web"

    def __init__(self) -> None:
        self.root: WebNode | None = None
        self._byId: dict[int, WebNode | WebText] = {}
        self.onChange = None
        self.textMeasurer = None

    # -- tree --------------------------------------------------------------

    def _register(self, node: WebNode | WebText) -> None:
        self._byId[node.id] = node

    def createInstance(self, kind: str, props: Mapping[str, Any]) -> WebNode:
        from ruo.host import hostFactory

        factory = hostFactory(kind)
        if factory is not None:
            # A plugin renders this kind: it must return a web node, which is
            # registered like any other so its events (press, change) work.
            custom = factory(dict(props))
            if not isinstance(custom, WebNode):
                raise TypeError(
                    f"host component {kind!r} must build a web node, got {type(custom).__name__}"
                )
            self._register(custom)
            return custom
        node = WebNode(kind, dict(props))
        self._register(node)
        return node

    def updateInstance(
        self, node: WebNode, props: Mapping[str, Any], previous: Mapping[str, Any]
    ) -> None:
        internal = {key: value for key, value in node.props.items() if key.startswith("_")}
        node.props = {**props, **internal}
        # A custom host node can react to its new props (plugin hook).
        updater = getattr(node, "update", None)
        if callable(updater):
            updater(dict(props))

    def appendChild(self, parent: WebNode, child: WebNode | WebText) -> None:
        if isinstance(child, WebNode) and child.parent is not None:
            child.parent.children = [item for item in child.parent.children if item is not child]
        if child in parent.children:
            parent.children.remove(child)
        parent.children.append(child)
        if isinstance(child, WebNode):
            child.parent = parent

    def removeChild(self, parent: WebNode, child: WebNode | WebText) -> None:
        parent.children = [item for item in parent.children if item is not child]

    def createText(self, text: str) -> WebText:
        node = WebText(text)
        self._register(node)
        return node

    def updateText(self, node: WebText, text: str) -> None:
        node.text = text

    def setFrame(self, node: WebNode, frame: Frame) -> None:
        node.frame = frame

    def measureText(self, text: str, style: Style, maxWidth: float) -> Size:
        # Real metrics read from the font the browser was served when
        # fontconfig has it: the browser shapes with that same file.
        from ruo_web.metrics import measureText as fontMeasure

        measured = fontMeasure(text, style, maxWidth)
        if measured is not None:
            return measured
        # Without a font: a rough estimate for layout-driven decisions.
        size = style.fontSize if isinstance(style.fontSize, (int, float)) else 14
        charWidth = float(size) * 0.56
        width = len(text) * charWidth
        if maxWidth > 0 and width > maxWidth:
            lines = max(1, int(-(-width // maxWidth)))
            return Size(maxWidth, lines * float(size) * 1.4)
        return Size(width, float(size) * 1.4)

    # -- events ------------------------------------------------------------

    def nodeById(self, nodeId: int) -> WebNode | WebText | None:
        return self._byId.get(nodeId)

    def press(self, nodeId: int) -> bool:
        """Call the onPress handler of a node; return whether one ran."""
        node = self._byId.get(nodeId)
        if not isinstance(node, WebNode):
            return False
        handler = node.props.get("onPress")
        if not callable(handler):
            return False
        handler()
        return True

    def change(self, nodeId: int, value: str) -> bool:
        node = self._byId.get(nodeId)
        if not isinstance(node, WebNode):
            return False
        handler = node.props.get("onChange")
        if not callable(handler):
            return False
        handler(value)
        return True

    def eventFromPayload(self, payload: Mapping[str, Any]) -> tuple[Event, list[str]] | None:
        """Build an event and its target-first path from a browser payload.

        The browser sends serialized node ids; the runtime listener registry is
        keyed by ``str(id(node))``, so every id is resolved to its live object.
        """
        kind = payload.get("type")
        if not isinstance(kind, str):
            return None
        rawPath = payload.get("path")
        ids: list[int] = []
        if isinstance(rawPath, list):
            ids = [item for item in rawPath if isinstance(item, int) and not isinstance(item, bool)]
        else:
            nodeId = payload.get("id")
            if isinstance(nodeId, int) and not isinstance(nodeId, bool):
                ids = [nodeId]
        path: list[str] = []
        for nodeId in ids:
            node = self._byId.get(nodeId)
            if node is not None:
                path.append(str(id(node)))
        if not path:
            return None
        x = _number(payload.get("x"))
        y = _number(payload.get("y"))
        button = _integer(payload.get("button"))
        buttons = _integer(payload.get("buttons"))
        pointerId = _integer(payload.get("pointerId"))
        pointerType = str(payload.get("pointerType") or "mouse")
        modifiers = _modifiers(payload)
        related: str | None = None
        relatedId = payload.get("relatedTarget")
        if isinstance(relatedId, int) and not isinstance(relatedId, bool):
            relatedNode = self._byId.get(relatedId)
            if relatedNode is not None:
                related = str(id(relatedNode))
        event: Event
        if kind == "wheel":
            event = WheelEvent(
                kind,
                x=x,
                y=y,
                button=button,
                buttons=buttons,
                pointer_id=pointerId,
                pointer_type=pointerType,
                delta_x=_number(payload.get("deltaX")),
                delta_y=_number(payload.get("deltaY")),
                delta_z=_number(payload.get("deltaZ")),
                delta_mode=_integer(payload.get("deltaMode")),
            )
        elif kind in _MOUSE_EVENTS:
            event = MouseEvent(
                kind,
                x=x,
                y=y,
                button=button,
                buttons=buttons,
                pointer_id=pointerId,
                pointer_type=pointerType,
                detail=_integer(payload.get("detail")),
                related_target=related,
            )
        elif kind in _KEYBOARD_EVENTS:
            event = KeyboardEvent(
                kind,
                key=str(payload.get("key") or ""),
                code=str(payload.get("code") or ""),
                repeat=bool(payload.get("repeat")),
                modifiers=modifiers,
                location=_integer(payload.get("location")),
                is_composing=bool(payload.get("isComposing")),
            )
        elif kind in _FOCUS_EVENTS:
            event = FocusEvent(kind, related_target=related)
        elif kind in _INPUT_EVENTS:
            data = payload.get("data")
            if data is None and kind == "change":
                data = payload.get("value")
            event = InputEvent(
                kind,
                data=data if isinstance(data, str) else None,
                input_type=str(payload.get("inputType") or ""),
                is_composing=bool(payload.get("isComposing")),
            )
        elif kind in _COMPOSITION_EVENTS:
            event = CompositionEvent(kind, data=str(payload.get("data") or ""))
        elif kind in _TOUCH_EVENTS:
            event = TouchEvent(
                kind,
                touches=_touchPoints(payload.get("touches")),
                changed_touches=_touchPoints(payload.get("changedTouches")),
                target_touches=_touchPoints(payload.get("targetTouches")),
                modifiers=modifiers,
            )
        elif kind in _CLIPBOARD_EVENTS:
            event = ClipboardEvent(
                kind,
                data=str(payload.get("data") or ""),
                types=_strings(payload.get("types")),
            )
        elif kind in _DRAG_EVENTS:
            event = DragEvent(
                kind,
                x=x,
                y=y,
                button=button,
                buttons=buttons,
                pointer_id=pointerId,
                pointer_type=pointerType,
                related_target=related,
                data=str(payload.get("data") or ""),
                types=_strings(payload.get("types")),
                drop_effect=str(payload.get("dropEffect") or ""),
                effect_allowed=str(payload.get("effectAllowed") or ""),
            )
        elif kind in _ANIMATION_EVENTS:
            event = AnimationEvent(
                kind,
                animation_name=str(payload.get("animationName") or ""),
                elapsed_time=_number(payload.get("elapsedTime")),
                pseudo_element=str(payload.get("pseudoElement") or ""),
            )
        elif kind in _TRANSITION_EVENTS:
            event = TransitionEvent(
                kind,
                property_name=str(payload.get("propertyName") or ""),
                elapsed_time=_number(payload.get("elapsedTime")),
                pseudo_element=str(payload.get("pseudoElement") or ""),
            )
        elif kind in {"submit", "reset", "invalid"}:
            event = Event(kind)
        elif kind in {"scroll", "scrollend"}:
            event = ScrollEvent(
                kind,
                scroll_x=_number(payload.get("scrollX")),
                scroll_y=_number(payload.get("scrollY")),
            )
        else:
            event = PointerEvent(
                kind,
                x=x,
                y=y,
                page_x=_number(payload.get("pageX")),
                page_y=_number(payload.get("pageY")),
                button=button,
                buttons=buttons,
                pointer_id=pointerId,
                pointer_type=pointerType,
                modifiers=modifiers,
                related_target=related,
            )
        return event, path
