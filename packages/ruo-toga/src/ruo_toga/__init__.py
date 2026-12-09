"""Toga backend for Ruo.

Maps the Ruo primitives to native Toga widgets. Toga owns widget placement
for now: frames computed by the Ruo layout engine are applied as size hints,
and exact positioning will arrive with the Skia renderer.
"""

from __future__ import annotations

import importlib
import math
from collections.abc import Callable, Mapping
from dataclasses import dataclass, field
from typing import Any

import toga
from toga.style import Pack

from ruo import DEFAULT_THEME, Element, Root, Style, Theme
from ruo.layout import Frame, Size

__all__ = ["TogaBackend", "run"]

_DIRECTIONS = {"row": "row", "column": "column"}
_ALIGNMENTS = {
    "flex-start": "start",
    "start": "start",
    "center": "center",
    "flex-end": "end",
    "end": "end",
}
_JUSTIFY = {
    "flex-start": "start",
    "start": "start",
    "center": "center",
    "flex-end": "end",
    "end": "end",
}
_EDGES = ("Top", "Right", "Bottom", "Left")


@dataclass
class _TextNode:
    """A text child of a ``<Text>`` host node."""

    text: str
    parent: Any


@dataclass
class _TextBox:
    """The box and label that render a ``<Text>``."""

    box: toga.Box
    label: toga.Label
    children: list[_TextNode] = field(default_factory=list)


class TogaBackend:
    """Ruo host backend implemented with Toga."""

    name: str = "toga"

    def __init__(self, theme: Theme = DEFAULT_THEME) -> None:
        self.theme = theme
        self._textBoxes: dict[int, _TextBox] = {}
        self._press: dict[int, Callable[[], None]] = {}
        self._gestures: dict[int, Any] = {}

    # -- tree ---------------------------------------------------------------

    def createInstance(self, kind: str, props: Mapping[str, Any]) -> Any:
        if kind == "View":
            node: Any = toga.Box(style=Pack(direction="column"))
        elif kind == "Text":
            label = toga.Label("")
            box = toga.Box(children=[label], style=Pack(direction="column", align_items="start"))
            self._textBoxes[id(box)] = _TextBox(box, label)
            node = box
        elif kind == "TextInput":
            node = toga.TextInput()
        elif kind == "Image":
            node = toga.ImageView()
        else:
            raise ValueError(f"unknown host component: {kind}")
        self.updateInstance(node, props, {})
        return node

    def updateInstance(
        self, node: Any, props: Mapping[str, Any], previous: Mapping[str, Any]
    ) -> None:
        style = props.get("style")
        textBox = self._textBoxes.get(id(node))
        if isinstance(style, Style):
            if textBox is None:
                self._applyStyle(node, style)
            else:
                self._applyStyle(textBox.box, style)
                self._applyTextStyle(textBox.label, style)

        press = props.get("onPress")
        if press is not previous.get("onPress"):
            self._setPress(node, press if callable(press) else None)

        if isinstance(node, toga.TextInput):
            if props.get("value") != previous.get("value"):
                node.value = str(props.get("value", ""))
            if props.get("placeholder") != previous.get("placeholder"):
                node.placeholder = str(props.get("placeholder", ""))
        if isinstance(node, toga.ImageView) and props.get("src") != previous.get("src"):
            source = props.get("src")
            node.image = toga.Image(str(source)) if source else None

    def appendChild(self, parent: Any, child: Any) -> None:
        textBox = self._textBoxes.get(id(parent))
        if textBox is not None and isinstance(child, _TextNode):
            textBox.children.append(child)
            self._syncText(textBox)
            return
        if child in parent.children:
            parent.remove(child)
        parent.add(child)

    def removeChild(self, parent: Any, child: Any) -> None:
        textBox = self._textBoxes.get(id(parent))
        if textBox is not None and isinstance(child, _TextNode):
            textBox.children.remove(child)
            self._syncText(textBox)
            return
        self._textBoxes.pop(id(child), None)
        self._press.pop(id(child), None)
        self._gestures.pop(id(child), None)
        parent.remove(child)

    def createText(self, text: str) -> _TextNode:
        return _TextNode(text, None)

    def updateText(self, node: _TextNode, text: str) -> None:
        node.text = text
        textBox = self._textBoxes.get(id(node.parent))
        if textBox is not None:
            self._syncText(textBox)

    def setFrame(self, node: Any, frame: Frame) -> None:
        if id(node) in self._textBoxes:
            return
        style = getattr(node, "style", None)
        if not isinstance(style, Pack):
            return
        if frame.width > 0:
            style.width = round(frame.width)
        if frame.height > 0:
            style.height = round(frame.height)

    def measureText(self, text: str, style: Style, maxWidth: float) -> Size:
        fontSize = style.fontSize or 14.0
        charWidth = fontSize * 0.55
        lineHeight = style.lineHeight or fontSize * 1.4
        width = len(text) * charWidth
        lines = 1
        if maxWidth > 0 and width > maxWidth:
            lines = math.ceil(width / maxWidth)
            width = maxWidth
        return Size(width, lines * lineHeight)

    # -- internals ----------------------------------------------------------

    def _syncText(self, textBox: _TextBox) -> None:
        textBox.label.text = "".join(child.text for child in textBox.children)
        for child in textBox.children:
            child.parent = textBox.box

    def _applyStyle(self, widget: Any, style: Style) -> None:
        pack = getattr(widget, "style", None)
        if not isinstance(pack, Pack):
            return
        color = self._color(style.backgroundColor)
        if color is not None:
            pack.background_color = color
        direction = _DIRECTIONS.get(style.flexDirection or "")
        if direction is not None:
            pack.direction = direction
        align = _ALIGNMENTS.get(style.alignItems or "")
        if align is not None:
            pack.align_items = align
        justify = _JUSTIFY.get(style.justifyContent or "")
        if justify is not None:
            pack.justify_content = justify
        gap = self._px(style.gap)
        if gap is not None:
            pack.gap = int(gap)
        if style.flexGrow is not None:
            pack.flex = float(style.flexGrow)
        for edge in _EDGES:
            margin = self._px(getattr(style, f"margin{edge}"))
            if margin is None:
                margin = self._px(style.margin)
            if margin is not None:
                setattr(pack, f"margin_{edge.lower()}", int(margin))
        if style.display == "none":
            pack.display = "none"

    def _applyTextStyle(self, label: toga.Label, style: Style) -> None:
        pack = label.style
        color = self._color(style.color)
        if color is not None:
            pack.color = color
        if style.fontSize is not None:
            pack.font_size = int(style.fontSize)
        weight = _fontWeight(style.fontWeight)
        if weight is not None:
            pack.font_weight = weight
        if style.fontFamily is not None:
            pack.font_family = style.fontFamily
        if style.textAlign is not None:
            pack.text_align = style.textAlign

    def _px(self, value: Any) -> float | None:
        if value is None:
            return None
        resolved = self.theme.resolveLength(value)
        if isinstance(resolved, (int, float)):
            return float(resolved)
        return None

    def _color(self, value: str | None) -> str | None:
        resolved = self.theme.resolveColor(value)
        if resolved is None or "/" in resolved:
            return None
        return resolved

    def _setPress(self, node: Any, handler: Callable[[], None] | None) -> None:
        key = id(node)
        if handler is None:
            self._press.pop(key, None)
            return
        self._press[key] = handler
        if key in self._gestures:
            return
        gtk = _gtk()
        native = getattr(getattr(node, "_impl", None), "native", None)
        if gtk is None or native is None:
            return

        def callback(*_: Any) -> None:
            self._press.get(key, lambda: None)()

        if hasattr(native, "add_controller"):  # GTK4
            gesture = gtk.GestureClick()
            gesture.connect("pressed", callback)
            native.add_controller(gesture)
            self._gestures[key] = gesture
        else:  # GTK3
            gdk = _gdk()
            if gdk is not None:
                native.add_events(gdk.EventMask.BUTTON_PRESS_MASK)
            self._gestures[key] = native.connect("button-press-event", callback)


def _fontWeight(value: int | str | None) -> str | None:
    if value is None:
        return None
    if isinstance(value, int):
        return "bold" if value >= 600 else "normal"
    return value if value in {"normal", "bold"} else None


def _gtk() -> Any:
    try:
        return importlib.import_module("gi.repository.Gtk")
    except ImportError:
        return None


def _gdk() -> Any:
    try:
        return importlib.import_module("gi.repository.Gdk")
    except ImportError:
        return None


def run(
    element: Element,
    *,
    title: str = "Ruo",
    size: tuple[int, int] = (390, 844),
) -> None:
    """Mount *element* in a Toga window and start the event loop."""
    backend = TogaBackend()

    def startup(app: toga.App, **kwargs: Any) -> toga.Widget:
        container = toga.Box(style=Pack(direction="column", flex=1))
        root = Root(backend, container, size=Size(*size))
        root.render(element)

        def onResize(window: toga.Window, **kwargs: Any) -> None:
            current = window.size
            root.setSize(Size(current.width, current.height))

        window = app.main_window
        if not isinstance(window, toga.Window):
            raise RuntimeError("the main window is not available")
        window.size = size
        window.on_resize = onResize
        return container

    app = toga.App(formal_name=title, app_id="org.ruolab.ruo", startup=startup)
    app.main_loop()
